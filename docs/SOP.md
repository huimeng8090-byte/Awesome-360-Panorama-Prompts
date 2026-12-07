# Awesome-360-Panorama-Prompts 仓库 SOP

> 版本 v1.0 · 2026-12-07 · 基准 commit `2e61428`
>
> **一句话**:这个仓库把 [diysq.com](https://www.diysq.com) 新发的 360° 全景文章,自动抓成「提示词 JSON + 配图」存进 GitHub,再用网页和 GitHub Pages 展示。

---

## 一、先记住三个地方(最重要)

| 位置 | 用途 | 能不能 push |
|---|---|---|
| `C:\Users\huimeng\WorkBuddy\2026-12-07-10-20-32\Awesome-360-Panorama-Prompts` | **主线克隆**,唯一干活的地方 | ✅ 可以 |
| `D:\开发\开源库\Awesome-360-Panorama-Prompts` | 旧快照,历史已经分叉 | ❌ **永久禁止** |
| https://github.com/huimeng8090-byte/Awesome-360-Panorama-Prompts | 线上唯一真相 | — |

**旧快照为什么不能用**:它只有 132 个案例、图片是 `.png`、还带 2 个 `cyiiot` 提交;线上是 567 个案例、图片全是 `.jpg`。从旧快照强推会丢 400 多个案例、带回错误作者、README 里图片全变坏链。要继续开发一律以主线克隆为准,旧快照只当历史留档。

**本机 git 全局身份是 `cyiiot <cyiiot@qq.com>`**。直接 `git commit` 会带上这个错误作者。每次提交都必须显式覆盖(见第五节)。

---

## 二、数据怎么流动

```
diysq.com 新文章
   ↓ GitHub Actions「Sync from DIYSQ」每天 UTC 0:00(北京时间 8:00)自动跑
scripts/sync.py           抓文章 + 下载配图 → prompts/*.json、images/caseN/output.jpg、PROMPTS_LIST.md
   ↓
scripts/sync_latest.py    更新 README「最近更新」区块(最多 4 条,缩略图落到 data/thumbs/)
   ↓
gen_demo.py               重新生成 demo.html → 复制成 index.html(GitHub Pages 首页)
   ↓
git-auto-commit-action    自动提交并推送,提交身份 huimeng8090-byte
```

**关键设计**:`data/.sync-fingerprint` 是数据指纹。网站内容没变时,同步跑完不产生空提交。所以「Actions 显示 success 但没有新 commit」是正常现象,不是故障。

---

## 三、目录速查表

| 路径 | 是什么 | 改动注意事项 |
|---|---|---|
| `prompts/caseN.json` | 每条案例的提示词(JSON) | 567 个,不要删 |
| `images/caseN/output.jpg` | 对应全景配图 | 564 张,**全是 `.jpg`**,没有 `.png` |
| `PROMPTS_LIST.md` | 完整案例目录(1134+ 引用) | **由脚本生成**,别手改,改了会被覆盖 |
| `README.md` | 简洁首页 | 只有 `<!-- AUTO:START -->` 到 `<!-- AUTO:END -->` 之间由脚本管,其余手动维护 |
| `data/thumbs/caseN.jpg` | README「最近更新」的本地缩略图 | 绕开又拍云防盗链用的,别删 |
| `data/latest-cases.json` | 最近 4 条的元数据 | 脚本生成 |
| `data/.sync-fingerprint` | 数据指纹 | 去重靠它,别手改 |
| `.data_cache.json` | 网站文章缓存 | 脚本生成 |
| `.github/workflows/sync.yml` | 自动同步配置 | 改它之前先看第六节 |
| `scripts/sync.py` | 主同步脚本 | 会重写 PROMPTS_LIST.md |
| `scripts/sync_latest.py` | 首页「最近更新」脚本 | 限 4 条,带缩略图本地化 |
| `scripts/update_readme_stats.py` | 旧脚本 | ⚠️ **已弃用**,它会往 README 塞统计徽章和 6 图表格,把首页撑长,不要接回 workflow |
| `docs/seam-fix.md` | 全景接缝修复指南 | 手动维护 |
| `index.html` / `demo.html` | 静态浏览页 | 由 `gen_demo.py` 生成 |

**数据对不上是正常的**:567 个 JSON 对 564 张图,差的 3 个是 `case457 / case530 / case532`——网站有文章但配图没抓下来。目录里这三条显示「暂无预览图」是刻意修复过的,不要手动改回 `output.jpg` 坏链(见第六节)。

---

## 四、同步机制速查

### 触发方式

| 方式 | 怎么做 | `full_sync` |
|---|---|---|
| 自动 | 每天北京时间 8:00 | false(增量) |
| 手动(页面) | Actions → Sync from DIYSQ → Run workflow | 可勾选 true(全量) |
| 手动(命令) | 见下方命令 | 可传 `true` |

```bash
# 触发一次手动同步(命令行)
TOKEN=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
curl -s -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Accept: application/vnd.github+json" \
  -H "Content-Type: application/json" \
  -d '{"ref":"main","inputs":{"full_sync":false}}' \
  "https://api.github.com/repos/huimeng8090-byte/Awesome-360-Panorama-Prompts/actions/workflows/sync.yml/dispatches"
# 成功返回 HTTP 204
```

### 脚本参数

| 命令 | 作用 |
|---|---|
| `python scripts/sync.py` | 增量同步(默认) |
| `python scripts/sync.py --full` | 强制全量,忽略缓存 |
| `python scripts/sync.py --limit 5` | 只处理前 5 篇,**调试用,会写文件** |
| `python scripts/sync_latest.py --dry-run` | 只预览,不写 README(校验首选) |
| `python scripts/sync_latest.py --force` | 忽略指纹,强制重写 README 区块 |

### workflow硬性要求(改 `sync.yml` 时逐条对照)

- Python **3.11**(`requirements.txt`: requests>=2.31.0、Pillow>=10.0.0)
- `permissions.contents: write`
- README 更新步骤必须是 `python scripts/sync_latest.py`,**不能换回 `update_readme_stats.py`**
- commit file_pattern 必须包含 `data/`(缩略图和指纹在这)
- `commit_user_name` / `commit_user_email` 必须是 `huimeng8090-byte` 那组

---

## 五、标准操作流程

### 5.1 改文档 / 改脚本并推到线上

```bash
cd /c/Users/huimeng/WorkBuddy/2026-12-07-10-20-32/Awesome-360-Panorama-Prompts

# 1) 确认基线
git status --short                 # 必须是干净的
git rev-parse --short HEAD

# 2) 改文件 → 检查
git diff --check                   # 必须无输出

# 3) 本地校验(改了同步脚本时必跑)
/c/Users/huimeng/.workbuddy/binaries/python/envs/default/Scripts/python.exe scripts/sync_latest.py --dry-run

# 4) 暂存前看清范围,别夹带无关改动
git add <明确的文件名>
git diff --cached --stat

# 5) 提交 —— 显式覆盖本机 cyiiot 身份,这一步不能省
git -c user.name='huimeng8090-byte' \
    -c user.email='279894848+huimeng8090-byte@users.noreply.github.com' \
    commit -m '类型: 改动说明'

# 6) 核对作者再推
git log -1 --pretty=format:'%h | author: %an <%ae> | committer: %cn <%ce>'
git push origin main
# 如报 schannel: failed to receive handshake，说明 Git 代理端口与环境代理不一致。
# 先 hostname/env 查代理端口，再临时覆盖（不动全局配置）：
# git -c http.proxy=http://127.0.0.1:61411 -c https.proxy=http://127.0.0.1:61411 push origin main
```

### 5.2 查询实时运行状态(别信网页)

Actions 汇总网页有约 15 分钟缓存,会显示旧的「In progress」。以 API 为准:

```bash
TOKEN=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
curl -s -H "Authorization: Bearer $TOKEN" -H "Accept: application/vnd.github+json" \
  "https://api.github.com/repos/huimeng8090-byte/Awesome-360-Panorama-Prompts/actions/runs?per_page=5"
# 看 status / conclusion / head_sha,conclusion=success 才是真跑完
```

### 5.3 提交前验收清单

- [ ] `git diff --check` 无输出
- [ ] 暂存文件全是本次相关,没有 `PROMPTS_LIST.md` 之外的意外内容
- [ ] 提交作者和 committer 都是 `huimeng8090-byte`,没有 `cyiiot`
- [ ] 案例数 567、图片数 564 没变(没误删数据)
- [ ] README 精选案例的图片和 JSON 路径真实存在
- [ ] 本地引用扫描失效数为 0(方法见下)
- [ ] push 后 `git ls-remote origin HEAD` 与本地 HEAD 一致

```bash
# 本地引用体检:扫描四个 markdown 里的本地路径是否都存在
/c/Users/huimeng/.workbuddy/binaries/python/envs/default/Scripts/python.exe - <<'PY'
import re
from pathlib import Path
pat = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)|src="([^"]+)"')
for md in map(Path, ['README.md','PROMPTS_LIST.md','CONTRIBUTING.md','docs/seam-fix.md']):
    txt = md.read_text(encoding='utf-8')
    refs = [a or b for a,b in pat.findall(txt)]
    local = [r for r in refs if not r.startswith(('http://','https://','#','mailto:'))]
    bad = [r for r in local if r and not Path(r.split('#')[0].split('?')[0]).exists()]
    print(f'{md}: 本地引用 {len(local)}, 失效 {len(bad)}')
    for b in bad[:10]: print('  BAD', b)
PY
```

---

## 六、故障处理 Runbook

| 现象 | 原因 | 处理 |
|---|---|---|
| README 又被撑长、出现一堆徽章和 6 图表格 | workflow 被换回 `update_readme_stats.py` | 改回 `scripts/sync_latest.py`,确认 `<!-- AUTO:START/END -->` 标记还在 |
| README 最近更新的 4 张图在 GitHub 上是破图 | 又拍云 `youpai.diysq.com` 防盗链:带 diysq referer 才 200,GitHub 的 camo 图片代理不带 → 403 | `sync_latest.py` 带 referer 把图下载到 `data/thumbs/`,README 引本地路径。不要改回远程 URL |
| PROMPTS_LIST 里 case457/530/532 显示坏链 | 这 3 案有 JSON 无图片目录;旧的 `sync.py` 默认写死 `.jpg` | 保持「暂无预览图」。`sync.py` 已改成缺图就不生成链接,别手改回去 |
| 生成的图片路径是 `data\thumbs\...` | Windows 反斜杠在 GitHub(Unix)上失效 | 路径统一用正斜杠 `data/thumbs/...`;本地写文件用 `os.path.join` 可以,但返回给 README 的必须正斜杠 |
| Actions 页面一直显示 In progress、没有新提交 | 网页 15 分钟缓存 + 指纹去重(数据没变不提交) | 用 5.2 的 API 查真实状态;job 详情页比汇总页更新及时 |
| 提交作者变成 `cyiiot <cyiiot@qq.com>` | 忘了显式覆盖本机全局身份 | 用 5.1 第 5 步的 `git -c ... commit`;已推错的,用 `git commit --amend --author=...` 后强推需仓库所有者确认 |
| 从旧快照 push 被拒或案例凭空少了 | 历史分叉(旧快照与线上不共线) | 立即停手,回到主线克隆操作;**不要 force push 去"修"** |
| 匿名 API 查询被限流 | GitHub 未认证请求有配额 | 带 `Authorization: Bearer $TOKEN` 再查 |

---

## 七、红线(Do NOT)

1. **不要**从 `D:\开发\开源库` 那个旧快照 push 或 force push。
2. **不要**用 `cyiiot <cyiiot@qq.com>` 作为提交作者或提交者。
3. **不要**删除案例 JSON 或图片来"修复"对不上的数量。
4. **不要**把 `update_readme_stats.py` 接回 workflow。
5. **不要**手动编辑 `PROMPTS_LIST.md`(会被脚本覆盖),要改就改 `scripts/sync.py` 的生成逻辑。
6. **不要**为了"测试一下"去 POST 任何会落盘的线上接口。验证服务状态只用 GET。
7. **不要**在 README 里恢复 youpai.diysq.com 远程缩略图 URL。
8. **不要**把 `.data_cache.json`、`data/`、`sync_errors.log` 之外的临时文件随手提交(后者已在 `.gitignore`)。

---

## 八、认证与工具备注

- `gh` CLI **没装**。走 `git credential fill` 从 Windows 凭据管理器取 token,再配 `curl` 调 GitHub REST API。
- 带 token 的 `curl` / `python urllib` 有时被本机安全策略拦截;读公开信息可退回到网页读取。
- GitHub Pages 展示地址:https://huimeng8090-byte.github.io/Awesome-360-Panorama-Prompts/
- 线上画廊:https://www.diysq.com/gallery

---

## 九、快速恢复场景

**场景:本地主线克隆弄乱了,想重来**

```bash
cd /c/Users/huimeng/WorkBuddy/2026-12-07-10-20-32
git clone https://github.com/huimeng8090-byte/Awesome-360-Panorama-Prompts.git
```
用新克隆继续,不要去修旧快照。

**场景:改坏了 README 自动区块,想让脚本重新生成**

```bash
python scripts/sync_latest.py --force
# 会覆盖 <!-- AUTO:START --> 到 <!-- AUTO:END --> 之间的内容,不动其他章节
```

**场景:改坏了 PROMPTS_LIST,想按缓存重建**

```bash
/c/Users/huimeng/.workbuddy/binaries/python/envs/default/Scripts/python.exe - <<'PY'
import sys, json
sys.path.insert(0, 'scripts')
import sync
sync.generate_prompts_list(json.load(open('.data_cache.json', encoding='utf-8')))
PY
```
