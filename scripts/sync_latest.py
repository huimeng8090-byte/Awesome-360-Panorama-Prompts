#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sync_latest.py v2 — 从 diysq.com 拉取最新全景案例，生成 README 自动区块。

升级点:
  1. 内容指纹去重：网站数据没变化时不改动 README（避免每日空提交）
  2. 并发抓取缩略图 + 失败重试（提速、更稳）
  3. 数据落地到 data/latest-cases.json，供其他工具复用
  4. 动态统计：自动写入网站案例总数徽章
  5. 单张图片失败不影响整体区块生成

只读取网站公开 WP REST API（GET），不做任何写操作。
生成区块由 README 中 <!-- AUTO:START --> / <!-- AUTO:END --> 标记包裹。

用法:
    python scripts/sync_latest.py            # 写入 README
    python scripts/sync_latest.py --dry-run  # 只打印，不写入
    python scripts/sync_latest.py --force    # 忽略指纹，强制写入
"""

import sys
import os
import json
import time
import hashlib
import re
import html as htmlmod
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone, timedelta
from io import BytesIO
from PIL import Image

SITE = "https://www.diysq.com"
API = SITE + "/wp-json/wp/v2"
CATEGORY_ID = 5          # 360全景视觉
POST_LIMIT = 4           # README 仅展示最新 4 条
TIMEOUT = 20
RETRIES = 3

MARK_START = "<!-- AUTO:START -->"
MARK_END = "<!-- AUTO:END -->"
README = "README.md"
DATA_FILE = os.path.join("data", "latest-cases.json")
FP_FILE = os.path.join("data", ".sync-fingerprint")


# ---------- 网络层 ----------

def fetch_json(url, retries=RETRIES):
    """GET 一个 URL 并返回 JSON，带重试。"""
    last_err = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Awesome-360-Sync/2.0", "Accept": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            last_err = e
            if attempt < retries:
                time.sleep(2 ** (attempt - 1))  # 1s, 2s 退避
    raise last_err


def get_recent_posts(limit=POST_LIMIT):
    """拉取最新全景案例，同时返回总数（来自 X-WP-Total 响应头）。"""
    url = (
        f"{API}/posts?per_page={limit}&categories={CATEGORY_ID}"
        f"&orderby=date&order=desc"
        f"&_fields=id,date,title,link,featured_media"
    )
    req = urllib.request.Request(
        url, headers={"User-Agent": "Awesome-360-Sync/2.0", "Accept": "application/json"}
    )
    last_err = None
    for attempt in range(1, RETRIES + 1):
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                total = resp.headers.get("X-WP-Total")
                return data, total
        except Exception as e:
            last_err = e
            if attempt < RETRIES:
                time.sleep(2 ** (attempt - 1))
    raise last_err


def get_thumbnail(media_id):
    """取缩略图 URL，失败返回空串（不致命）。"""
    if not media_id:
        return ""
    url = f"{API}/media/{media_id}?_fields=source_url,media_details"
    try:
        data = fetch_json(url, retries=2)
    except Exception:
        return ""
    sizes = data.get("media_details", {}).get("sizes", {})
    for key in ("medium", "thumbnail", "full"):
        if key in sizes and sizes[key].get("source_url"):
            return sizes[key]["source_url"]
    return data.get("source_url", "")


def fetch_thumbs_concurrent(media_ids):
    """并发抓取所有缩略图，返回 {media_id: url}。"""
    result = {}
    with ThreadPoolExecutor(max_workers=6) as ex:
        futures = {ex.submit(get_thumbnail, mid): mid for mid in media_ids if mid}
        for fut in as_completed(futures):
            mid = futures[fut]
            try:
                result[mid] = fut.result()
            except Exception:
                result[mid] = ""
    return result


def download_thumb(post_id, url):
    """把远程缩略图下载到本地 data/thumbs/case<post_id>.jpg。

    又拍云有防盗链，GitHub camo 代理取图时会 403 显示破图，
    因此带 diysq.com referer 抓原图落地，README 引用本地文件。
    成功返回仓库内相对路径，失败返回空串。
    """
    if not url:
        return ""
    dest_dir = os.path.join("data", "thumbs")
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, f"case{post_id}.jpg")
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0",
            "Referer": SITE + "/",
        })
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            raw = resp.read()
        if not raw:
            return ""
        # 统一缩略图为精确 2:1，裁切居中，避免 GitHub README 卡片比例不一。
        with Image.open(BytesIO(raw)) as source:
            image = source.convert("RGB")
            target_ratio = 2.0
            ratio = image.width / image.height
            if ratio > target_ratio:
                crop_width = int(round(image.height * target_ratio))
                left = (image.width - crop_width) // 2
                image = image.crop((left, 0, left + crop_width, image.height))
            elif ratio < target_ratio:
                crop_height = int(round(image.width / target_ratio))
                top = (image.height - crop_height) // 2
                image = image.crop((0, top, image.width, top + crop_height))
            image.save(dest, "JPEG", quality=88, optimize=True)
        # URL/仓库路径统一用正斜杠，避免 Windows 反斜杠在 GitHub 上失效
        return f"data/thumbs/case{post_id}.jpg"
    except Exception as e:
        print(f"WARN: 缩略图落地失败 case{post_id}: {e}", file=sys.stderr)
        return ""


def download_thumbs(posts, thumbs):
    """返回 {post_id: 本地相对路径}，供 build_block 引用。"""
    local = {}
    for p in posts:
        pid = p.get("id")
        url = thumbs.get(p.get("featured_media", 0), "")
        if pid and url:
            local[pid] = download_thumb(pid, url)
    return local


# ---------- 工具函数 ----------

def clean_title(h):
    return htmlmod.unescape(re.sub(r"<[^>]+>", "", h)).strip()


def esc(s):
    return (s.replace("&", "&amp;").replace('"', "&quot;")
             .replace("<", "&lt;").replace(">", "&gt;"))


def compute_fingerprint(posts, total):
    """内容指纹：只依据案例本身的数据，不含时间戳。"""
    core = {
        "total": total,
        "items": [{"id": p.get("id"), "date": p.get("date"), "link": p.get("link")} for p in posts],
    }
    raw = json.dumps(core, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def load_prev_fp():
    try:
        with open(FP_FILE, "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return ""


def save_fp(fp):
    os.makedirs(os.path.dirname(FP_FILE), exist_ok=True)
    with open(FP_FILE, "w", encoding="utf-8") as f:
        f.write(fp)


def save_data(posts, thumbs, total, fp):
    """落地结构化数据供复用。"""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    items = []
    for p in posts:
        items.append({
            "id": p.get("id"),
            "title": clean_title(p.get("title", {}).get("rendered", "")),
            "date": p.get("date", ""),
            "link": p.get("link", ""),
            "thumbnail": thumbs.get(p.get("featured_media", 0), ""),
        })
    payload = {
        "source": SITE,
        "category_id": CATEGORY_ID,
        "total_cases": int(total) if total and str(total).isdigit() else None,
        "fingerprint": fp,
        "synced_at": datetime.now(timezone(timedelta(hours=8))).isoformat(),
        "items": items,
    }
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def build_block(posts, thumbs, total, fp, local_thumbs=None):
    """生成自动区块 Markdown/HTML。图片优先用已落地到本地的缩略图。"""
    local_thumbs = local_thumbs or {}
    lines = []
    lines.append("### 最近更新")
    lines.append("")

    lines.append("网站新增案例会自动同步到这里。更多内容请浏览[完整案例目录](PROMPTS_LIST.md)或 [DIYSQ.com](https://www.diysq.com/gallery)。")
    lines.append("")
    lines.append('<div align="center">')
    lines.append("")
    lines.append("<table>")
    lines.append("<tr>")

    count = 0
    for p in posts:
        title = clean_title(p.get("title", {}).get("rendered", ""))
        link = p.get("link", "")
        date = p.get("date", "")[:10]
        thumb = local_thumbs.get(p.get("id"), "") or thumbs.get(p.get("featured_media", 0), "")

        lines.append('<td align="center" valign="top" style="padding:8px">')
        if thumb:
            lines.append(
                f'<a href="{esc(link)}"><img src="{esc(thumb)}" width="240" height="120" '
                f'alt="{esc(title)}" style="display:block;width:100%;aspect-ratio:2/1;object-fit:contain;'
                f'border-radius:8px;border:1px solid #ddd;background:#f6f8fa"/></a>'
            )
        else:
            lines.append('<div style="width:180px;height:120px;background:#f0f0f0;border-radius:8px"></div>')
        lines.append(f'<br/><strong style="font-size:12px">{esc(title)}</strong>')
        lines.append(f'<br/><small>{date} · <a href="{esc(link)}">查看原文</a></small>')

        lines.append("</td>")

        count += 1
        if count % 4 == 0 and count < len(posts):
            lines.append("</tr><tr>")

    lines.append("</tr>")
    lines.append("</table>")
    lines.append("")
    lines.append("</div>")
    lines.append("")

    now = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M UTC+8")
    lines.append(f"<!-- SYNC-FP: {fp} -->")
    lines.append(
        f"*更新于 {now} · 共 {len(posts)} 条*"
    )
    lines.append("")
    return "\n".join(lines)


def main():
    dry_run = "--dry-run" in sys.argv
    force = "--force" in sys.argv

    # 1. 拉文章
    try:
        posts, total = get_recent_posts()
    except Exception as e:
        print(f"ERROR: 拉取文章失败: {e}", file=sys.stderr)
        sys.exit(1)
    if not posts:
        print("ERROR: 没有拉到任何文章", file=sys.stderr)
        sys.exit(1)
    print(f"✅ 拉取到 {len(posts)} 条最新案例" + (f"，全站共 {total} 案例" if total else ""))

    # 2. 并发抓缩略图
    media_ids = [p.get("featured_media", 0) for p in posts]
    thumbs = fetch_thumbs_concurrent(media_ids)
    ok = sum(1 for v in thumbs.values() if v)
    print(f"✅ 缩略图抓取完成：{ok}/{len(media_ids)} 成功")

    # 2b. 缩略图落地到本地（绕开又拍云防盗链，避免 GitHub camo 代理 403 破图）
    local_thumbs = download_thumbs(posts, thumbs)
    ok_local = sum(1 for v in local_thumbs.values() if v)
    print(f"✅ 缩略图本地落地：{ok_local}/{len(posts)} 成功")

    # 3. 指纹去重
    fp = compute_fingerprint(posts, total)
    prev_fp = load_prev_fp()
    if fp == prev_fp and not force and not dry_run:
        print("ℹ️ 网站数据无变化（指纹一致），跳过更新，避免空提交")
        return

    block = build_block(posts, thumbs, total, fp, local_thumbs)

    if dry_run:
        print("\n===== DRY RUN 预览 =====\n")
        print(block)
        return

    # 4. 写 README
    try:
        with open(README, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"ERROR: 找不到 {README}", file=sys.stderr)
        sys.exit(1)

    if MARK_START not in content or MARK_END not in content:
        print(f"ERROR: README.md 缺少 {MARK_START} / {MARK_END} 标记", file=sys.stderr)
        sys.exit(1)

    start = content.index(MARK_START) + len(MARK_START)
    end = content.index(MARK_END)
    new_content = content[:start] + "\n\n" + block + "\n" + content[end:]

    with open(README, "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"✅ {README} 自动区块已更新")

    # 5. 落地数据 + 指纹
    save_data(posts, thumbs, total, fp)
    save_fp(fp)
    print(f"✅ 数据已保存到 {DATA_FILE}")


if __name__ == "__main__":
    main()
