<div align="center">

# 🌐 360° Panorama Prompts

**可直接探索、复用的 AI 全景提示词与生成案例。**
Browse practical prompts and examples for equirectangular 360° scenes.

[浏览全部案例](PROMPTS_LIST.md) · [在线浏览](https://huimeng8090-byte.github.io/Awesome-360-Panorama-Prompts/) · [网站画廊](https://www.diysq.com/gallery)

![License](https://img.shields.io/badge/license-MIT-2f6f62?style=flat-square)
![Format](https://img.shields.io/badge/format-JSON-6b7280?style=flat-square)
![Panorama](https://img.shields.io/badge/360%C2%B0-equirectangular-6b7280?style=flat-square)

</div>

---

## 精选案例

先看效果，再打开提示词。图片和提示词文件均来自本仓库。

| 579 · 山林晨雾 | 578 · 林间阳光 |
|:---:|:---:|
| <img src="images/case579/output.jpg" width="420" height="210" alt="全景案例 579"> | <img src="images/case578/output.jpg" width="420" height="210" alt="全景案例 578"> |
| [查看提示词 JSON](prompts/case579.json) | [查看提示词 JSON](prompts/case578.json) |

| 577 · 林间落樱 | 576 · 雪滴花原野 |
|:---:|:---:|
| <img src="images/case577/output.jpg" width="420" height="210" alt="全景案例 577"> | <img src="images/case576/output.jpg" width="420" height="210" alt="全景案例 576"> |
| [查看提示词 JSON](prompts/case577.json) | [查看提示词 JSON](prompts/case576.json) |

## 快速使用

1. 在[完整案例目录](PROMPTS_LIST.md)中挑选场景，或用[在线浏览页](https://huimeng8090-byte.github.io/Awesome-360-Panorama-Prompts/)按分类筛选。
2. 打开对应 JSON，复制 `prompt` 内容到图像生成工具。
3. 检查输出是否为 **2:1 等距柱状投影**，并在全景查看器中检查接缝与地平线。

提示词结构会因来源和模型而异；使用前请按目标工具调整字段与参数。

## 项目内容

- `prompts/`：567+ 条案例提示词 JSON
- `images/`：对应生成图像
- [完整提示词目录](PROMPTS_LIST.md)：按编号浏览所有案例
- [全景接缝修复指南](docs/seam-fix.md)：常见问题与处理方法

仓库案例同步自 [DIYSQ.com](https://www.diysq.com)，网站包含更多全景案例与在线画廊。

<!-- AUTO:START -->

### 最近更新

网站新增案例会自动同步到这里。更多内容请浏览[完整案例目录](PROMPTS_LIST.md)或 [DIYSQ.com](https://www.diysq.com/gallery)。

<div align="center">

<table>
<tr>
<td align="center" valign="top" width="50%" style="padding:12px">
<a href="https://www.diysq.com/archives/9094"><img src="data/thumbs/case9094.jpg" width="420" height="210" alt="晨雾金光·温带针叶混交林 360° 全景渲染" style="display:block;width:100%;height:auto;border-radius:8px;border:1px solid #ddd"/></a>
<br/><strong style="font-size:12px">晨雾金光·温带针叶混交林 360° 全景渲染</strong>
<br/><small>2026-12-01 · <a href="https://www.diysq.com/archives/9094">查看原文</a></small>
</td>
<td align="center" valign="top" width="50%" style="padding:12px">
<a href="https://www.diysq.com/archives/9091"><img src="data/thumbs/case9091.jpg" width="420" height="210" alt="晨光入林｜金色光束下的深秋森林秘境" style="display:block;width:100%;height:auto;border-radius:8px;border:1px solid #ddd"/></a>
<br/><strong style="font-size:12px">晨光入林｜金色光束下的深秋森林秘境</strong>
<br/><small>2026-12-01 · <a href="https://www.diysq.com/archives/9091">查看原文</a></small>
</td>
</tr>
<tr>
<td align="center" valign="top" width="50%" style="padding:12px">
<a href="https://www.diysq.com/archives/9087"><img src="data/thumbs/case9087.jpg" width="420" height="210" alt="深秋高山翠湖：360° 全景自然秘境" style="display:block;width:100%;height:auto;border-radius:8px;border:1px solid #ddd"/></a>
<br/><strong style="font-size:12px">深秋高山翠湖：360° 全景自然秘境</strong>
<br/><small>2026-12-01 · <a href="https://www.diysq.com/archives/9087">查看原文</a></small>
</td>
<td align="center" valign="top" width="50%" style="padding:12px">
<a href="https://www.diysq.com/archives/9083"><img src="data/thumbs/case9083.jpg" width="420" height="210" alt="深秋秘境 · 翠湖映金山｜藏在群山之间的秋日童话" style="display:block;width:100%;height:auto;border-radius:8px;border:1px solid #ddd"/></a>
<br/><strong style="font-size:12px">深秋秘境 · 翠湖映金山｜藏在群山之间的秋日童话</strong>
<br/><small>2026-12-01 · <a href="https://www.diysq.com/archives/9083">查看原文</a></small>
</td>
</tr>
</table>

</div>

<!-- SYNC-FP: b2579bf3805ba28e -->
*更新于 2026-12-07 10:58 UTC+8 · 共 4 条*

<!-- AUTO:END -->

网站新增案例由 GitHub Actions 每日同步，此处最多展示 4 条；更多内容请浏览[完整案例目录](PROMPTS_LIST.md)或 [DIYSQ.com 画廊](https://www.diysq.com/gallery)。

## 参与贡献

欢迎提交新案例、修正提示词或改进文档。请先阅读[贡献指南](CONTRIBUTING.md)。

## License

[MIT](LICENSE)
