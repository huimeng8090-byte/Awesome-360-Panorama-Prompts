"""生成同步效果演示页 demo.html — 浅色风格，参考 awesome-gpt-image-2 库布局"""
import json
from pathlib import Path
from collections import defaultdict

REPO = Path(__file__).resolve().parent
cache = json.load(open(REPO / ".data_cache.json", "r", encoding="utf-8"))

items = []
for wid, item in cache.items():
    cid = item.get("case_id")
    if not cid:
        continue
    prompt_path = REPO / "prompts" / f"{cid}.json"
    prompt_data = {}
    if prompt_path.exists():
        try:
            prompt_data = json.load(open(prompt_path, "r", encoding="utf-8"))
        except:
            pass
    img_path = REPO / "images" / cid / "output.jpg"
    items.append({
        "id": cid,
        "title": item.get("title", cid),
        "model": item.get("model", "GPT Image"),
        "category": item.get("category", "未分类"),
        "image": f"images/{cid}/output.jpg" if img_path.exists() else "",
        "website_id": wid,
        "updated": item.get("website_updated_at", "")[:10],
        "prompt": prompt_data.get("prompt", {}),
    })

items.sort(key=lambda x: x["id"])
total = len(items)
with_image = sum(1 for x in items if x["image"])
structured = sum(1 for x in items if x["prompt"] and "_raw_prompt" not in x["prompt"] and isinstance(x["prompt"], dict))

# 按分类分组
by_cat = defaultdict(list)
for it in items:
    by_cat[it["category"]].append(it)

# 分类排序：有图的优先，然后按数量
cat_order = sorted(by_cat.keys(), key=lambda c: (-len(by_cat[c]), c))

# 分类 emoji
cat_emoji = {
    "景区": "🏔️", "人物": "👤", "古建筑": "🏯", "动物": "🦌",
    "旧版": "📦", "未分类": "📌",
}

def get_emoji(cat):
    return cat_emoji.get(cat, "🖼️")

# 生成 prompt 纯文本（从 JSON 转为可读文本）
def prompt_to_text(p):
    if not p or not isinstance(p, dict):
        return "(无 prompt)"
    # 原始文本格式（_raw_prompt）
    if "_raw_prompt" in p:
        return p["_raw_prompt"]
    lines = []
    for section, content in p.items():
        lines.append(f"【{section}】")
        if isinstance(content, dict):
            for k, v in content.items():
                if isinstance(v, (dict, list)):
                    lines.append(f"  {k}:")
                    if isinstance(v, dict):
                        for sk, sv in v.items():
                            lines.append(f"    - {sk}: {sv}")
                    elif isinstance(v, list):
                        for item in v:
                            if isinstance(item, dict):
                                for ik, iv in item.items():
                                    lines.append(f"    - {ik}: {iv}")
                            else:
                                lines.append(f"    - {item}")
                else:
                    lines.append(f"  {k}: {v}")
        elif isinstance(content, list):
            for item in content:
                if isinstance(item, dict):
                    for ik, iv in item.items():
                        lines.append(f"  - {ik}: {iv}")
                else:
                    lines.append(f"  - {item}")
        else:
            lines.append(f"  {content}")
        lines.append("")
    return "\n".join(lines).strip()

# 为每个条目预生成 prompt 文本
for it in items:
    it["prompt_text"] = prompt_to_text(it["prompt"])
    if it["prompt"] and "_raw_prompt" in it["prompt"]:
        it["prompt_json"] = it["prompt"]["_raw_prompt"]
        it["is_raw"] = True
    else:
        it["prompt_json"] = json.dumps(it["prompt"], ensure_ascii=False, indent=2)
        it["is_raw"] = False

items_json = json.dumps(items, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>360° Panorama Atlas — 全景提示词图鉴</title>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
:root {{ --bg:#11130f; --panel:#191c17; --line:#30362c; --ink:#f0efe7; --muted:#a8aa9b; --lime:#d5ed75; }}
body {{
  font-family: Inter, 'Avenir Next', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.6;
}}
.container {{ max-width: 1380px; margin: 0 auto; padding: 0 40px; }}

/* Hero 区域 */
.hero {{
  padding: 28px 0 48px;
  border-bottom: 1px solid var(--line);
}}
.topline {{ display:flex; justify-content:space-between; padding:18px 0 44px; color:var(--muted); font-size:.72em; letter-spacing:.18em; }}
.topline strong {{ color:var(--ink); }}
.hero-grid {{ display:grid; grid-template-columns:.9fr 1.1fr; gap:54px; align-items:center; }}
.hero-copy {{ text-align:left; }}
.eyebrow {{ color:var(--lime); font-size:.75em; letter-spacing:.2em; margin-bottom:20px; }}
.hero h1 {{
  font-family:Georgia, 'Times New Roman', serif; font-size:clamp(3.4em,6.5vw,6.5em); font-weight:400; margin-bottom:24px; letter-spacing:-.055em; line-height:.95;
}}
.hero h1 .accent {{
  color:var(--lime); display:block; font-style:italic;
}}
.hero .subtitle {{ color:var(--muted); font-size:1em; margin-bottom:24px; max-width:450px; }}
.hero-stats {{ display:flex; align-items:baseline; gap:10px; margin:22px 0 25px; }}
.hero-num {{
  font-family:Georgia,serif; font-size:2.8em; font-weight:400; letter-spacing:-2px; line-height:1; color:var(--lime);
}}
.hero-num-label {{ color:var(--muted); font-size:.9em; font-weight:400; }}
.badges {{ display:flex; gap:8px; flex-wrap:wrap; }}
.badge {{
  display: inline-flex; align-items: center; gap: 4px;
  padding:6px 10px; border-radius:2px; font-size:.7em; font-weight:500;
  border:1px solid var(--line); background:transparent; color:var(--muted);
}}
.hero-art {{ position:relative; padding:11px; border:1px solid #42483a; background:var(--panel); transform:rotate(1deg); box-shadow:0 25px 80px #0008; }}
.hero-art img {{ display:block; width:100%; aspect-ratio:2/1; object-fit:contain; background:#0b0d0a; }}
.hero-art-label {{ display:flex; justify-content:space-between; padding:12px 3px 1px; color:var(--muted); font-size:.72em; }}
.hero-art-label strong {{ color:var(--ink); font-weight:500; }}

/* 工具栏 */
.toolbar {{ display:flex; gap:10px; margin:24px 0 16px; flex-wrap:wrap; align-items:center; position:sticky; top:0; background:#fff; padding:12px 0; z-index:10; border-bottom:1px solid #eaeef2; }}
.toolbar input {{ flex:1; min-width:200px; padding:8px 12px; border:1px solid #d0d7de; border-radius:6px; font-size:0.9em; background:#fff; }}
.toolbar input:focus {{ outline:none; border-color:#0969da; box-shadow:0 0 0 3px rgba(9,105,218,.15); }}
.toolbar select {{ padding:8px 12px; border:1px solid #d0d7de; border-radius:6px; font-size:0.9em; background:#fff; }}
.view-toggle {{ display:flex; gap:0; }}
.view-btn {{ padding:7px 14px; border:1px solid #d0d7de; background:#f6f8fa; color:#656d76; cursor:pointer; font-size:0.88em; }}
.view-btn:first-child {{ border-radius:6px 0 0 6px; }}
.view-btn:last-child {{ border-radius:0 6px 6px 0; }}
.view-btn.active {{ background:#0969da; color:#fff; border-color:#0969da; }}

/* 分类导航 */
.cat-nav {{ display:flex; gap:6px; flex-wrap:wrap; margin-bottom:24px; }}
.cat-nav a {{
  padding:5px 12px; border-radius:16px; font-size:0.85em; text-decoration:none;
  background:#f6f8fa; border:1px solid #d0d7de; color:#1f2328;
}}
.cat-nav a:hover {{ background:#ddf4ff; border-color:#54aeff; color:#0969da; }}
.cat-nav a .cnt {{ color:#656d76; font-size:0.9em; }}

/* 分类区块 */
.cat-section {{ margin-bottom:36px; }}
.cat-section > h2 {{
  font-size:1.25em; padding-bottom:8px; border-bottom:2px solid #0969da;
  margin-bottom:16px; display:flex; align-items:center; gap:8px;
}}
.cat-section > h2 .cnt {{ font-size:0.7em; color:#656d76; font-weight:400; }}

/* 案例卡片 */
.case {{ border:1px solid #d0d7de; border-radius:10px; margin-bottom:16px; overflow:hidden; background:#fff; }}
.case-header {{ padding:14px 18px; background:#f6f8fa; border-bottom:1px solid #d0d7de; display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; }}
.case-header h3 {{ font-size:1em; color:#1f2328; }}
.case-header h3 .cid {{ color:#0969da; font-family:monospace; font-size:0.9em; margin-right:8px; }}
.case-tags {{ display:flex; gap:6px; }}
.case-tags span {{ padding:2px 8px; border-radius:4px; font-size:0.78em; font-weight:600; }}
.tag-model {{ background:#ddf4ff; color:#0969da; }}
.tag-cat {{ background:#fbefff; color:#8250df; }}
.case-body {{ padding:16px 18px; }}
.case-img {{ width:100%; aspect-ratio:2 / 1; margin-bottom:14px; overflow:hidden; border-radius:8px; background:#f6f8fa; }}
.case-img img {{ display:block; width:100%; height:100%; object-fit:contain; border:1px solid #d0d7de; }}
.case-img .no-img {{ padding:40px; color:#8c959f; background:#f6f8fa; border-radius:8px; font-size:0.9em; }}
.case-prompt-toggle {{
  display:inline-block; padding:6px 14px; border:1px solid #d0d7de; border-radius:6px;
  background:#fff; color:#0969da; cursor:pointer; font-size:0.88em; font-weight:600;
}}
.case-prompt-toggle:hover {{ background:#ddf4ff; }}
.case-prompt {{ display:none; margin-top:12px; }}
.case-prompt.show {{ display:block; }}
.case-prompt pre {{
  background:#f6f8fa; border:1px solid #d0d7de; border-radius:8px;
  padding:14px; overflow-x:auto; font-size:0.82em; line-height:1.55;
  font-family:'Cascadia Code', Consolas, 'Courier New', monospace;
  white-space:pre-wrap; word-break:break-word; max-height:400px; overflow-y:auto;
}}
.case-prompt .tabs {{ display:flex; gap:4px; margin-bottom:8px; }}
.case-prompt .tab {{ padding:4px 10px; border-radius:4px; font-size:0.8em; cursor:pointer; border:1px solid #d0d7de; background:#fff; }}
.case-prompt .tab.active {{ background:#0969da; color:#fff; border-color:#0969da; }}

/* 列表视图 */
.gallery-view {{ display:none; }}
.list-view {{ display:none; }}
.list-view.active {{ display:block; }}
.gallery-view.active {{ display:block; }}
table {{ width:100%; border-collapse:collapse; border:1px solid #d0d7de; border-radius:10px; overflow:hidden; }}
th, td {{ padding:10px 14px; text-align:left; border-bottom:1px solid #eaeef2; font-size:0.9em; }}
th {{ background:#f6f8fa; color:#656d76; font-weight:600; font-size:0.85em; }}
tr {{ cursor:pointer; }}
tr:hover {{ background:#f6f8fa; }}
td code {{ background:#f6f8fa; padding:2px 6px; border-radius:4px; font-size:0.85em; color:#0969da; }}

/* 弹窗 */
.modal {{ display:none; position:fixed; inset:0; background:rgba(0,0,0,.4); z-index:100; align-items:center; justify-content:center; padding:20px; }}
.modal.active {{ display:flex; }}
.modal-content {{ background:#fff; border:1px solid #d0d7de; border-radius:12px; max-width:800px; width:100%; max-height:88vh; overflow-y:auto; box-shadow:0 8px 32px rgba(0,0,0,.15); }}
.modal-header {{ padding:18px 22px; border-bottom:1px solid #d0d7de; display:flex; justify-content:space-between; align-items:flex-start; }}
.modal-header h2 {{ font-size:1.15em; color:#1f2328; }}
.modal-close {{ background:none; border:none; color:#656d76; font-size:1.4em; cursor:pointer; line-height:1; }}
.modal-close:hover {{ color:#1f2328; }}
.modal-body {{ padding:18px 22px; }}
.viewer-hint {{ color:var(--muted);font-size:.76em;margin:-4px 0 16px;letter-spacing:.04em }}
#panoViewer .pnlm-container {{ border-radius:4px }}
.modal-body img {{ display:block; width:100%; aspect-ratio:2 / 1; object-fit:contain; border-radius:8px; margin-bottom:14px; border:1px solid #d0d7de; background:#f6f8fa; }}
.modal-meta {{ display:flex; gap:8px; margin-bottom:14px; flex-wrap:wrap; }}
.modal-meta span {{ padding:3px 10px; border-radius:5px; font-size:0.82em; font-weight:600; }}
.modal-body pre {{ background:#f6f8fa; border:1px solid #d0d7de; border-radius:8px; padding:14px; font-size:0.8em; overflow-x:auto; white-space:pre-wrap; word-break:break-word; max-height:350px; overflow-y:auto; }}

.footer {{ text-align:center; padding:28px; color:#656d76; font-size:0.85em; border-top:1px solid #d0d7de; margin-top:40px; }}
/* Atlas component system */
.hero {{ background:transparent; border-color:var(--line); text-align:left; }}
.topline {{ display:flex; justify-content:space-between; padding:16px 0 42px; color:var(--muted); font-size:.72em; letter-spacing:.18em; }}
.topline strong {{ color:var(--ink); }}
.hero-grid {{ display:grid; grid-template-columns:.9fr 1.1fr; gap:54px; align-items:center; }}
.hero-copy {{ text-align:left; }}
.eyebrow {{ color:var(--lime); font-size:.75em; letter-spacing:.2em; margin-bottom:18px; }}
.hero h1 {{ font-family:Georgia,serif; font-size:clamp(3.4em,6.5vw,6.5em); font-weight:400; line-height:.95; letter-spacing:-.055em; }}
.hero h1 .accent {{ color:var(--lime); display:block; font-style:italic; background:none; -webkit-text-fill-color:initial; }}
.hero .subtitle {{ color:var(--muted); max-width:450px; margin:20px 0 24px; }}
.hero-stats {{ justify-content:flex-start; margin:20px 0 24px; }}
.hero-num {{ font-family:Georgia,serif; font-size:2.8em; font-weight:400; color:var(--lime); background:none; -webkit-text-fill-color:initial; }}
.hero-num-label {{ color:var(--muted); }} .badges {{ justify-content:flex-start; }}
.badge,.badge.blue,.badge.green,.badge.purple,.badge.orange {{ border:1px solid var(--line); background:transparent; color:var(--muted); border-radius:2px; font-size:.7em; }}
.hero-art {{ padding:11px; border:1px solid #42483a; background:var(--panel); transform:rotate(1deg); box-shadow:0 25px 80px #0008; }}
.hero-art img {{ display:block; width:100%; aspect-ratio:2/1; object-fit:contain; background:#0b0d0a; }}
.hero-art-label {{ display:flex; justify-content:space-between; padding:12px 3px 1px; color:var(--muted); font-size:.72em; }}
.hero-art-label strong {{ color:var(--ink); font-weight:500; }}
.toolbar {{ background:rgba(17,19,15,.94); backdrop-filter:blur(14px); border-color:var(--line); }}
.toolbar input,.toolbar select {{ border-color:var(--line); border-radius:2px; background:var(--panel); color:var(--ink); }} .toolbar input:focus {{ border-color:var(--lime); box-shadow:none; }}
.view-btn {{ border-color:var(--line); background:transparent; color:var(--muted); }} .view-btn.active {{ background:var(--lime); color:#171910; border-color:var(--lime); }}
.cat-nav a {{ background:var(--panel); border-color:var(--line); border-radius:2px; color:var(--muted); }} .cat-nav a:hover {{ background:#292e23; border-color:var(--lime); color:var(--lime); }} .cat-nav a .cnt {{ color:#74796b; }}
.cat-section > h2 {{ color:var(--ink); font:400 1.65em Georgia,serif; border-color:var(--line); }} .cat-section > h2 .cnt {{ color:var(--muted); }}
.gallery-grid {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:16px; }}
.case {{ background:var(--panel); border:1px solid var(--line); border-radius:2px; margin:0; cursor:pointer; transition:transform .22s,border-color .22s; }} .case:hover {{ transform:translateY(-4px); border-color:#778453; }}
.case-header {{ padding:11px 13px 0; background:transparent; border:0; }} .case-header h3 {{ color:var(--ink); font-size:.87em; font-weight:500; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }} .case-header h3 .cid {{ color:var(--lime); }}
.case-tags span {{ padding:3px 7px; border-radius:2px; font-size:.66em; font-weight:500; background:#282d23!important; color:#c0c5ae!important; }}
.case-body {{ padding:9px 12px 12px; }} .case-img {{ width:100%; aspect-ratio:2/1; margin-bottom:9px; overflow:hidden; border-radius:2px; background:#0b0d0a; }} .case-img img {{ display:block; width:100%; height:100%; object-fit:contain; border:0; }}
.case-img .no-img {{ display:grid; place-items:center; height:100%; color:var(--muted); background:var(--panel); }} .case-meta {{ display:flex; justify-content:space-between; color:var(--muted); font-size:.7em; }} .case-meta .open {{ color:var(--lime); }} .case-prompt-toggle {{ display:none; }}
table {{ border-color:var(--line); color:var(--ink); }} th,td {{ border-color:var(--line); }} th {{ background:var(--panel); color:var(--muted); }} tr:hover {{ background:var(--panel); }} td code {{ background:#282d23; color:var(--lime); }}
.modal {{ background:rgba(4,5,4,.84); backdrop-filter:blur(8px); }} .modal-content {{ background:var(--panel); border-color:#42483a; border-radius:3px; box-shadow:0 25px 100px #000b; color:var(--ink); }}
.modal-header {{ border-color:var(--line); }} .modal-header h2 {{ color:var(--ink); font:400 1.3em Georgia,serif; }} .modal-close {{ color:var(--muted); }} .modal-close:hover {{ color:var(--lime); }}
.modal-body img {{ aspect-ratio:2/1; object-fit:contain; border-color:var(--line); background:#0b0d0a; }} .modal-meta span {{ background:#282d23!important; color:var(--muted)!important; }} .modal-body pre {{ background:#10120f; border-color:var(--line); color:#d9dccd; }} .footer {{ border-color:var(--line); color:var(--muted); }}
@media(max-width:760px) {{ .container {{padding:0 18px}} .hero-grid {{grid-template-columns:1fr;gap:24px}} .topline {{padding-bottom:28px}} .hero h1 {{font-size:3.6em}} .gallery-grid {{grid-template-columns:1fr}} .hero-art {{transform:none}} }}
:root {{ --bg:#f3f0e8; --panel:#fffdf8; --line:#ded8ca; --ink:#26271f; --muted:#77766b; --lime:#667344; }}
body {{
  font-family: Inter, 'Avenir Next', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.6;
}}
.container {{ max-width: 1380px; margin: 0 auto; padding: 0 40px; }}

/* Hero 区域 */
.hero {{
  padding: 28px 0 48px;
  border-bottom: 1px solid var(--line);
}}
.topline {{ display:flex; justify-content:space-between; padding:18px 0 44px; color:var(--muted); font-size:.72em; letter-spacing:.18em; }}
.topline strong {{ color:var(--ink); }}
.hero-grid {{ display:grid; grid-template-columns:.9fr 1.1fr; gap:54px; align-items:center; }}
.hero-copy {{ text-align:left; }}
.eyebrow {{ color:#667344; font-size:.75em; letter-spacing:.2em; margin-bottom:20px; }}
.hero h1 {{
  font-family:Georgia, 'Times New Roman', serif; font-size:clamp(3.4em,6.5vw,6.5em); font-weight:400; margin-bottom:24px; letter-spacing:-.055em; line-height:.95;
}}
.hero h1 .accent {{
  color:#667344; display:block; font-style:italic;
}}
.hero .subtitle {{ color:var(--muted); font-size:1em; margin-bottom:24px; max-width:450px; }}
.hero-stats {{ display:flex; align-items:baseline; gap:10px; margin:22px 0 25px; }}
.hero-num {{
  font-family:Georgia,serif; font-size:2.8em; font-weight:400; letter-spacing:-2px; line-height:1; color:#667344;
}}
.hero-num-label {{ color:var(--muted); font-size:.9em; font-weight:400; }}
.badges {{ display:flex; gap:8px; flex-wrap:wrap; }}
.badge {{
  display: inline-flex; align-items: center; gap: 4px;
  padding:6px 10px; border-radius:2px; font-size:.7em; font-weight:500;
  border:1px solid var(--line); background:transparent; color:var(--muted);
}}
.hero-art {{ position:relative; padding:11px; border:1px solid #42483a; background:var(--panel); transform:rotate(1deg); box-shadow:0 22px 55px #625a431f; }}
.hero-art img {{ display:block; width:100%; aspect-ratio:2/1; object-fit:contain; background:#e8e3d7; }}
.hero-art-label {{ display:flex; justify-content:space-between; padding:12px 3px 1px; color:var(--muted); font-size:.72em; }}
.hero-art-label strong {{ color:var(--ink); font-weight:500; }}

/* 工具栏 */
.toolbar {{ display:flex; gap:10px; margin:24px 0 16px; flex-wrap:wrap; align-items:center; position:sticky; top:0; background:#fff; padding:12px 0; z-index:10; border-bottom:1px solid #eaeef2; }}
.toolbar input {{ flex:1; min-width:200px; padding:8px 12px; border:1px solid #d0d7de; border-radius:6px; font-size:0.9em; background:#fff; }}
.toolbar input:focus {{ outline:none; border-color:#0969da; box-shadow:0 0 0 3px rgba(9,105,218,.15); }}
.toolbar select {{ padding:8px 12px; border:1px solid #d0d7de; border-radius:6px; font-size:0.9em; background:#fff; }}
.view-toggle {{ display:flex; gap:0; }}
.view-btn {{ padding:7px 14px; border:1px solid #d0d7de; background:#f6f8fa; color:#656d76; cursor:pointer; font-size:0.88em; }}
.view-btn:first-child {{ border-radius:6px 0 0 6px; }}
.view-btn:last-child {{ border-radius:0 6px 6px 0; }}
.view-btn.active {{ background:#0969da; color:#fff; border-color:#0969da; }}

/* 分类导航 */
.cat-nav {{ display:flex; gap:6px; flex-wrap:wrap; margin-bottom:24px; }}
.cat-nav a {{
  padding:5px 12px; border-radius:16px; font-size:0.85em; text-decoration:none;
  background:#f6f8fa; border:1px solid #d0d7de; color:#1f2328;
}}
.cat-nav a:hover {{ background:#ddf4ff; border-color:#54aeff; color:#0969da; }}
.cat-nav a .cnt {{ color:#656d76; font-size:0.9em; }}

/* 分类区块 */
.cat-section {{ margin-bottom:36px; }}
.cat-section > h2 {{
  font-size:1.25em; padding-bottom:8px; border-bottom:2px solid #0969da;
  margin-bottom:16px; display:flex; align-items:center; gap:8px;
}}
.cat-section > h2 .cnt {{ font-size:0.7em; color:#656d76; font-weight:400; }}

/* 案例卡片 */
.case {{ border:1px solid #d0d7de; border-radius:10px; margin-bottom:16px; overflow:hidden; background:#fff; }}
.case-header {{ padding:14px 18px; background:#f6f8fa; border-bottom:1px solid #d0d7de; display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; }}
.case-header h3 {{ font-size:1em; color:#1f2328; }}
.case-header h3 .cid {{ color:#0969da; font-family:monospace; font-size:0.9em; margin-right:8px; }}
.case-tags {{ display:flex; gap:6px; }}
.case-tags span {{ padding:2px 8px; border-radius:4px; font-size:0.78em; font-weight:600; }}
.tag-model {{ background:#ddf4ff; color:#0969da; }}
.tag-cat {{ background:#fbefff; color:#8250df; }}
.case-body {{ padding:16px 18px; }}
.case-img {{ width:100%; aspect-ratio:2 / 1; margin-bottom:14px; overflow:hidden; border-radius:8px; background:#f6f8fa; }}
.case-img img {{ display:block; width:100%; height:100%; object-fit:contain; border:1px solid #d0d7de; }}
.case-img .no-img {{ padding:40px; color:#8c959f; background:#f6f8fa; border-radius:8px; font-size:0.9em; }}
.case-prompt-toggle {{
  display:inline-block; padding:6px 14px; border:1px solid #d0d7de; border-radius:6px;
  background:#fff; color:#0969da; cursor:pointer; font-size:0.88em; font-weight:600;
}}
.case-prompt-toggle:hover {{ background:#ddf4ff; }}
.case-prompt {{ display:none; margin-top:12px; }}
.case-prompt.show {{ display:block; }}
.case-prompt pre {{
  background:#f6f8fa; border:1px solid #d0d7de; border-radius:8px;
  padding:14px; overflow-x:auto; font-size:0.82em; line-height:1.55;
  font-family:'Cascadia Code', Consolas, 'Courier New', monospace;
  white-space:pre-wrap; word-break:break-word; max-height:400px; overflow-y:auto;
}}
.case-prompt .tabs {{ display:flex; gap:4px; margin-bottom:8px; }}
.case-prompt .tab {{ padding:4px 10px; border-radius:4px; font-size:0.8em; cursor:pointer; border:1px solid #d0d7de; background:#fff; }}
.case-prompt .tab.active {{ background:#0969da; color:#fff; border-color:#0969da; }}

/* 列表视图 */
.gallery-view {{ display:none; }}
.list-view {{ display:none; }}
.list-view.active {{ display:block; }}
.gallery-view.active {{ display:block; }}
table {{ width:100%; border-collapse:collapse; border:1px solid #d0d7de; border-radius:10px; overflow:hidden; }}
th, td {{ padding:10px 14px; text-align:left; border-bottom:1px solid #eaeef2; font-size:0.9em; }}
th {{ background:#f6f8fa; color:#656d76; font-weight:600; font-size:0.85em; }}
tr {{ cursor:pointer; }}
tr:hover {{ background:#f6f8fa; }}
td code {{ background:#f6f8fa; padding:2px 6px; border-radius:4px; font-size:0.85em; color:#0969da; }}

/* 弹窗 */
.modal {{ display:none; position:fixed; inset:0; background:rgba(0,0,0,.4); z-index:100; align-items:center; justify-content:center; padding:20px; }}
.modal.active {{ display:flex; }}
.modal-content {{ background:#fff; border:1px solid #d0d7de; border-radius:12px; max-width:800px; width:100%; max-height:88vh; overflow-y:auto; box-shadow:0 8px 32px rgba(0,0,0,.15); }}
.modal-header {{ padding:18px 22px; border-bottom:1px solid #d0d7de; display:flex; justify-content:space-between; align-items:flex-start; }}
.modal-header h2 {{ font-size:1.15em; color:#1f2328; }}
.modal-close {{ background:none; border:none; color:#656d76; font-size:1.4em; cursor:pointer; line-height:1; }}
.modal-close:hover {{ color:#1f2328; }}
.modal-body {{ padding:18px 22px; }}
.modal-body img {{ display:block; width:100%; aspect-ratio:2 / 1; object-fit:contain; border-radius:8px; margin-bottom:14px; border:1px solid #d0d7de; background:#f6f8fa; }}
.modal-meta {{ display:flex; gap:8px; margin-bottom:14px; flex-wrap:wrap; }}
.modal-meta span {{ padding:3px 10px; border-radius:5px; font-size:0.82em; font-weight:600; }}
.modal-body pre {{ background:#f6f8fa; border:1px solid #d0d7de; border-radius:8px; padding:14px; font-size:0.8em; overflow-x:auto; white-space:pre-wrap; word-break:break-word; max-height:350px; overflow-y:auto; }}

.footer {{ text-align:center; padding:28px; color:#656d76; font-size:0.85em; border-top:1px solid #d0d7de; margin-top:40px; }}
/* Atlas component system */
.hero {{ background:transparent; border-color:var(--line); text-align:left; }}
.topline {{ display:flex; justify-content:space-between; padding:16px 0 42px; color:var(--muted); font-size:.72em; letter-spacing:.18em; }}
.topline strong {{ color:var(--ink); }}
.hero-grid {{ display:grid; grid-template-columns:.9fr 1.1fr; gap:54px; align-items:center; }}
.hero-copy {{ text-align:left; }}
.eyebrow {{ color:#667344; font-size:.75em; letter-spacing:.2em; margin-bottom:18px; }}
.hero h1 {{ font-family:Georgia,serif; font-size:clamp(3.4em,6.5vw,6.5em); font-weight:400; line-height:.95; letter-spacing:-.055em; }}
.hero h1 .accent {{ color:#667344; display:block; font-style:italic; background:none; -webkit-text-fill-color:initial; }}
.hero .subtitle {{ color:var(--muted); max-width:450px; margin:20px 0 24px; }}
.hero-stats {{ justify-content:flex-start; margin:20px 0 24px; }}
.hero-num {{ font-family:Georgia,serif; font-size:2.8em; font-weight:400; color:#667344; background:none; -webkit-text-fill-color:initial; }}
.hero-num-label {{ color:var(--muted); }} .badges {{ justify-content:flex-start; }}
.badge,.badge.blue,.badge.green,.badge.purple,.badge.orange {{ border:1px solid var(--line); background:transparent; color:var(--muted); border-radius:2px; font-size:.7em; }}
.hero-art {{ padding:11px; border:1px solid #42483a; background:var(--panel); transform:rotate(1deg); box-shadow:0 22px 55px #625a431f; }}
.hero-art img {{ display:block; width:100%; aspect-ratio:2/1; object-fit:contain; background:#e8e3d7; }}
.hero-art-label {{ display:flex; justify-content:space-between; padding:12px 3px 1px; color:var(--muted); font-size:.72em; }}
.hero-art-label strong {{ color:var(--ink); font-weight:500; }}
.toolbar {{ background:rgba(243,240,232,.94); backdrop-filter:blur(14px); border-color:var(--line); }}
.toolbar input,.toolbar select {{ border-color:var(--line); border-radius:2px; background:var(--panel); color:var(--ink); }} .toolbar input:focus {{ border-color:#667344; box-shadow:none; }}
.view-btn {{ border-color:var(--line); background:transparent; color:var(--muted); }} .view-btn.active {{ background:var(--lime); color:white; border-color:#667344; }}
.cat-nav a {{ background:var(--panel); border-color:var(--line); border-radius:2px; color:var(--muted); }} .cat-nav a:hover {{ background:#e8eadb; border-color:#667344; color:#667344; }} .cat-nav a .cnt {{ color:#74796b; }}
.cat-section > h2 {{ color:var(--ink); font:400 1.65em Georgia,serif; border-color:var(--line); }} .cat-section > h2 .cnt {{ color:var(--muted); }}
.gallery-grid {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:16px; }}
.case {{ background:var(--panel); border:1px solid var(--line); border-radius:2px; margin:0; cursor:pointer; transition:transform .22s,border-color .22s; }} .case:hover {{ transform:translateY(-4px); border-color:#a2a985; }}
.case-header {{ padding:11px 13px 0; background:transparent; border:0; }} .case-header h3 {{ color:var(--ink); font-size:.87em; font-weight:500; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }} .case-header h3 .cid {{ color:#667344; }}
.case-tags span {{ padding:3px 7px; border-radius:2px; font-size:.66em; font-weight:500; background:#eeecdf!important; color:#686b57!important; }}
.case-body {{ padding:9px 12px 12px; }} .case-img {{ width:100%; aspect-ratio:2/1; margin-bottom:9px; overflow:hidden; border-radius:2px; background:#e8e3d7; }} .case-img img {{ display:block; width:100%; height:100%; object-fit:contain; border:0; }}
.case-img .no-img {{ display:grid; place-items:center; height:100%; color:var(--muted); background:var(--panel); }} .case-meta {{ display:flex; justify-content:space-between; color:var(--muted); font-size:.7em; }} .case-meta .open {{ color:#667344; }} .case-prompt-toggle {{ display:none; }}
table {{ border-color:var(--line); color:var(--ink); }} th,td {{ border-color:var(--line); }} th {{ background:var(--panel); color:var(--muted); }} tr:hover {{ background:var(--panel); }} td code {{ background:#eeecdf; color:#667344; }}
.modal {{ background:rgba(43,39,30,.48); backdrop-filter:blur(8px); }} .modal-content {{ background:var(--panel); border-color:#42483a; border-radius:3px; box-shadow:0 24px 80px #332b1e33; color:var(--ink); }}
.modal-header {{ border-color:var(--line); }} .modal-header h2 {{ color:var(--ink); font:400 1.3em Georgia,serif; }} .modal-close {{ color:var(--muted); }} .modal-close:hover {{ color:#667344; }}
.modal-body img {{ aspect-ratio:2/1; object-fit:contain; border-color:var(--line); background:#e8e3d7; }}
.viewer-hint {{ color:var(--muted);font-size:.76em;margin:-4px 0 16px;letter-spacing:.04em }}
#panoViewer .pnlm-container {{ border-radius:4px }} .modal-meta span {{ background:#eeecdf!important; color:var(--muted)!important; }} .modal-body pre {{ background:#f4f1e8; border-color:var(--line); color:#393a31; }} .footer {{ border-color:var(--line); color:var(--muted); }}
@media(max-width:760px) {{ .container {{padding:0 18px}} .hero-grid {{grid-template-columns:1fr;gap:24px}} .topline {{padding-bottom:28px}} .hero h1 {{font-size:3.6em}} .gallery-grid {{grid-template-columns:1fr}} .hero-art {{transform:none}} }}

</style>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pannellum@2.5.6/build/pannellum.css">
<script src="https://cdn.jsdelivr.net/npm/pannellum@2.5.6/build/pannellum.js"></script>
</head>
<body>
<div class="container">

  <div class="hero">
    <div class="topline"><strong>FIELD NOTES / 360°</strong><span>AI PANORAMA PROMPT ATLAS</span></div>
    <div class="hero-grid"><div class="hero-copy">
    <div class="eyebrow">A VISUAL LIBRARY FOR SPHERICAL WORLDS</div>
    <h1>把世界，<span class="accent">展开。</span></h1>
    <div class="subtitle">从真实案例出发，探索可复用的 360° 全景提示词。每一幅图，都是一个完整空间。</div>
    <div class="hero-stats">
      <span class="hero-num">{total}</span>
      <span class="hero-num-label">360° 全景提示词</span>
    </div>
    <div class="badges">
      <span class="badge blue">GPT IMAGE</span>
      <span class="badge green">2:1 EQUIRECTANGULAR</span>
      <span class="badge purple">OPEN PROMPTS</span>
    </div></div><div class="hero-art" id="heroArt"></div></div>
  </div>

  <div class="toolbar">
    <input type="text" id="search" placeholder="🔍 搜索标题、分类、模型..." oninput="filterItems()">
    <select id="catFilter" onchange="filterItems()">
      <option value="">全部分类</option>
    </select>
    <div class="view-toggle">
      <button class="view-btn active" onclick="switchView('gallery')">卡片视图</button>
      <button class="view-btn" onclick="switchView('list')">列表视图</button>
    </div>
  </div>

  <div class="cat-nav" id="catNav"></div>

  <div class="gallery-view active" id="gallery"></div>
  <div class="list-view" id="listView">
    <table>
      <thead><tr><th>ID</th><th>标题</th><th>模型</th><th>分类</th><th>更新</th><th>图</th></tr></thead>
      <tbody id="listBody"></tbody>
    </table>
  </div>

</div>

<div class="modal" id="modal" onclick="if(event.target===this)closeModal()">
  <div class="modal-content">
    <div class="modal-header">
      <h2 id="modalTitle"></h2>
      <button class="modal-close" onclick="closeModal()">&times;</button>
    </div>
    <div class="modal-body">
      <div id="panoViewer" style="width:100%;aspect-ratio:2/1;background:#e8e3d7;border-radius:4px;overflow:hidden"></div>
      <div class="viewer-hint">拖动旋转 · 滚轮缩放 · 双击全屏</div>
      <div class="modal-meta" id="modalMeta"></div>
      <h3 style="font-size:1em;margin-bottom:8px;color:#1f2328;">📝 Prompt</h3>
      <pre id="modalJson"></pre>
    </div>
  </div>
</div>

<div class="footer">
  🌍 Awesome 360° Panorama Prompts · 最大的开源全景图提示词库
</div>

<script>
const DATA = {items_json};
const byCat = {{}};
DATA.forEach(it => {{ if(!byCat[it.category]) byCat[it.category]=[]; byCat[it.category].push(it); }});

function renderCatNav() {{
  const nav = document.getElementById('catNav');
  const cats = Object.keys(byCat).sort((a,b) => byCat[b].length - byCat[a].length);
  nav.innerHTML = cats.map(c =>
    `<a href="#cat-${{c}}">${{getEmoji(c)}} ${{c}} <span class="cnt">(${{byCat[c].length}})</span></a>`
  ).join('');
}}

function getEmoji(c) {{
  const m = {{"景区":"🏔️","人物":"👤","古建筑":"🏯","动物":"🦌","旧版":"📦","未分类":"📌"}};
  return m[c] || "🖼️";
}}

function renderGallery(items) {{
  const g = document.getElementById('gallery');
  const cats = [...new Set(items.map(x=>x.category))].sort((a,b)=>{{
    const la=items.filter(x=>x.category===a).length, lb=items.filter(x=>x.category===b).length;
    return lb-la;
  }});
  g.innerHTML = cats.map(cat => {{
    const list = items.filter(x=>x.category===cat).slice(0,2);
    return `<div class="cat-section" id="cat-${{cat}}">
      <h2>${{getEmoji(cat)}} ${{cat}} <span class="cnt">(${{list.length}} 个案例)</span></h2>
      <div class="gallery-grid">${{list.map(it => `
      <article class="case" onclick="openModal('${{it.id}}')">
        <div class="case-header">
          <h3><span class="cid">${{it.id}}</span>${{it.title}}</h3>
          <div class="case-tags">
            <span class="tag-model">${{it.model}}</span>
            ${{it.category ? `<span class="tag-cat">${{it.category}}</span>` : ''}}
            ${{it.is_raw ? '<span style="background:#fff8c5;color:#9a6700;">原始文本</span>' : '<span style="background:#dafbe1;color:#1a7f37;">结构化</span>'}}
          </div>
        </div>
        <div class="case-body">
          <div class="case-img">
            ${{it.image ? `<img src="${{it.image}}" alt="${{it.title}}" loading="lazy">` : '<div class="no-img">暂无预览图</div>'}}
          </div>
          <div class="case-meta"><span>${{it.updated || '360° PANORAMA'}}</span><span class="open">查看提示词 ↗</span></div>
          <div class="case-prompt" id="prompt-${{it.id}}">
            <pre>${{escapeHtml(it.prompt_json)}}</pre>
          </div>
        </div>
      </article>`).join('')}}</div>
    </div>`;
  }}).join('');
}}

function renderList(items) {{
  const tb = document.getElementById('listBody');
  tb.innerHTML = items.map(it => `
    <tr onclick="openModal('${{it.id}}')">
      <td><code>${{it.id}}</code></td>
      <td>${{it.title}}</td>
      <td><span class="tag-model" style="padding:2px 8px;border-radius:4px;font-size:.8em;background:#ddf4ff;color:#0969da;">${{it.model}}</span></td>
      <td>${{it.category || '-'}}</td>
      <td>${{it.updated || '-'}}</td>
      <td>${{it.image ? '🖼️' : '-'}}</td>
    </tr>
  `).join('');
}}

function togglePrompt(id, btn) {{
  const el = document.getElementById('prompt-'+id);
  el.classList.toggle('show');
  btn.textContent = el.classList.contains('show') ? '收起 Prompt' : '📝 查看 Prompt';
}}

function escapeHtml(s) {{
  const d = document.createElement('div');
  d.textContent = s;
  return d.innerHTML;
}}

function initFilters() {{
  const cats = [...new Set(DATA.map(x=>x.category).filter(Boolean))].sort();
  const sel = document.getElementById('catFilter');
  cats.forEach(c => {{ const o=document.createElement('option'); o.value=c; o.textContent=c; sel.appendChild(o); }});
}}

function filterItems() {{
  const q = document.getElementById('search').value.toLowerCase();
  const cat = document.getElementById('catFilter').value;
  const filtered = DATA.filter(it =>
    (!cat || it.category===cat) &&
    (!q || it.title.toLowerCase().includes(q) || it.model.toLowerCase().includes(q) || (it.category||'').toLowerCase().includes(q))
  );
  renderGallery(filtered);
  renderList(filtered);
}}

function switchView(view) {{
  document.querySelectorAll('.view-btn').forEach((b,i)=>b.classList.toggle('active', (view==='gallery')===(i===0)));
  document.querySelector('.gallery-view').classList.toggle('active', view==='gallery');
  document.querySelector('.list-view').classList.toggle('active', view==='list');
}}

function openModal(id) {{
  const it = DATA.find(x=>x.id===id);
  if(!it) return;
  document.getElementById('modalTitle').textContent = it.id + ' · ' + it.title;
  if(window.panoInstance) {{ window.panoInstance.destroy(); window.panoInstance=null; }}
  const pano=document.getElementById('panoViewer');
  pano.innerHTML='';
  if(it.image && window.pannellum) {{
    window.panoInstance=pannellum.viewer('panoViewer',{{type:'equirectangular',panorama:it.image,autoLoad:true,showControls:true,showFullscreenCtrl:true,mouseZoom:true,compass:false,hfov:100}});
  }} else {{ pano.innerHTML='全景播放器加载失败，请检查网络后刷新'; }}
  document.getElementById('modalMeta').innerHTML = `
    <span style="background:#ddf4ff;color:#0969da;">${{it.model}}</span>
    ${{it.category?`<span style="background:#fbefff;color:#8250df;">${{it.category}}</span>`:''}}
    ${{it.updated?`<span style="background:#f6f8fa;color:#656d76;border:1px solid #d0d7de;">更新: ${{it.updated}}</span>`:''}}
  `;
  document.getElementById('modalJson').textContent = it.prompt_json;
  document.getElementById('modal').classList.add('active');
  document.body.style.overflow='hidden';
}}

function closeModal() {{
  document.getElementById('modal').classList.remove('active');
  if(window.panoInstance) {{ window.panoInstance.destroy(); window.panoInstance=null; }}
  document.body.style.overflow='';
}}

document.addEventListener('keydown', e=>{{ if(e.key==='Escape') closeModal(); }});
initFilters();
renderCatNav();
const heroItem = [...DATA].reverse().find(x=>x.image);
if(heroItem) {{
  document.getElementById('heroArt').innerHTML = `<img src="${{heroItem.image}}" alt="${{heroItem.title}}" loading="eager"><div class="hero-art-label"><strong>${{heroItem.title}}</strong><span>${{heroItem.id}} · 360° EQUIRECTANGULAR</span></div>`;
}}
// URL参数筛选
const urlParams = new URLSearchParams(window.location.search);
const urlCat = urlParams.get('category');
const urlSearch = urlParams.get('search');
if(urlCat) document.getElementById('catFilter').value = urlCat;
if(urlSearch) document.getElementById('search').value = urlSearch;
if(urlCat || urlSearch) filterItems();
else {{ renderGallery(DATA); renderList(DATA); }}
</script>
</body>
</html>"""

out = REPO / "demo.html"
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"演示页已生成: {out}")
print(f"共 {total} 条，{with_image} 条含图，{len(cat_order)} 个分类")
