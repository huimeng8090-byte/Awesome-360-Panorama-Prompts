# 🤝 贡献指南 / Contributing Guide

> **让这个仓库变得更好！我们欢迎所有形式的贡献。**
>
> **Make this repo better! We welcome all forms of contribution.**

---

## 📋 目录 / Table of Contents

- [如何贡献 / How to Contribute](#如何贡献--how-to-contribute)
- [贡献什么 / What to Contribute](#贡献什么--what-to-contribute)
- [提示词格式规范 / Prompt Format Specification](#提示词格式规范--prompt-format-specification)
- [提交规范 / Submission Guidelines](#提交规范--submission-guidelines)
- [审核流程 / Review Process](#审核流程--review-process)

---

## 🎯 如何贡献 / How to Contribute

### 方法 1：提交新提示词 / Method 1: Submit New Prompt

**适合：/ Suitable for:**
- 你有优秀的 360° 全景图提示词 / You have excellent 360° panorama prompts
- 你想分享你的提示词 / You want to share your prompts

**步骤 / Steps:**

1. **Fork 本仓库 / Fork this repository**
   ```bash
   # 点击 GitHub 页面右上角的 "Fork" 按钮
   # Click "Fork" button at top-right of GitHub page
   ```

2. **创建新分支 / Create new branch**
   ```bash
   git clone https://github.com/YOUR-USERNAME/Awesome-360-Panorama-Prompts.git
   cd Awesome-360-Panorama-Prompts
   git checkout -b add-new-prompt
   ```

3. **创建提示词文件 / Create prompt file**
   - 文件位置 / File location: `prompts/caseXXX.json`
   - 图片位置 / Image location: `images/caseXXX/output.png`

4. **提交 Pull Request / Submit Pull Request**
   ```bash
   git add prompts/caseXXX.json images/caseXXX/output.png
   git commit -m "Add: 新的全景提示词 - caseXXX"
   git push origin add-new-prompt
   # 然后在 GitHub 上创建 PR
   # Then create PR on GitHub
   ```

---

### 方法 2：改进现有提示词 / Method 2: Improve Existing Prompt

**适合：/ Suitable for:**
- 你发现某个提示词可以改进 / You found a prompt that can be improved
- 你测试后发现效果更好 / You tested and found better results

**步骤 / Steps:**

1. **找到要改进的提示词 / Find the prompt to improve**
   - 浏览 `prompts/` 目录 / Browse `prompts/` directory
   - 找到对应的 JSON 文件 / Find the corresponding JSON file

2. **修改提示词 / Modify the prompt**
   - 保持 JSON 结构不变 / Keep JSON structure unchanged
   - 只修改 `prompt` 字段和 `notes` 字段 / Only modify `prompt` and `notes` fields

3. **提交改进 / Submit improvement**
   ```bash
   git add prompts/caseXXX.json
   git commit -m "Improve: 优化 caseXXX 提示词 - 更好的接缝处理"
   git push origin main
   # 创建 PR
   # Create PR
   ```

---

### 方法 3：修复 Bug / Method 3: Fix Bugs

**适合：/ Suitable for:**
- 你发现文档错误 / You found documentation errors
- 你发现提示词格式问题 / You found prompt format issues

**步骤 / Steps:**

1. **创建 Issue / Create Issue**
   - 描述问题 / Describe the problem
   - 提供修复建议 / Provide fix suggestion

2. **提交修复 / Submit fix**
   ```bash
   git checkout -b fix-bug-description
   # 修复问题 / Fix the issue
   git add .
   git commit -m "Fix: 修复问题描述"
   git push origin fix-bug-description
   # 创建 PR
   # Create PR
   ```

---

### 方法 4：添加翻译 / Method 4: Add Translations

**适合：/ Suitable for:**
- 你想帮助翻译成其他语言 / You want to help translate to other languages
- 你发现翻译错误 / You found translation errors

**支持的语言 / Supported languages:**
- ✅ 中文（简体）/ Chinese (Simplified)
- ✅ English / 英语
- 🔜 日语 / Japanese（计划中 / Planned）
- 🔜 韩语 / Korean（计划中 / Planned）

---

## 📝 贡献什么 / What to Contribute

### ✅ 欢迎的贡献 / Welcome Contributions

1. **新提示词 / New prompts**
   - 未覆盖的场景 / Uncovered scenes
   - 更好的提示词（优于现有）/ Better prompts (better than existing)

2. **文档改进 / Documentation improvements**
   - 更清晰的解释 / Clearer explanations
   - 更多示例 / More examples
   - 翻译 / Translations

3. **Bug 修复 / Bug fixes**
   - 错误的提示词 / Wrong prompts
   - 格式问题 / Format issues
   - 链接失效 / Broken links

4. **新功能 / New features**
   - 新的文档 / New documents
   - 新的工具 / New tools
   - 新的分类 / New categories

---

### ❌ 不欢迎的贡献 / Unwelcome Contributions

1. **低质量提示词 / Low-quality prompts**
   - 没有包含 3 个约束 / Without 3 constraints
   - 生成的图片有明显缺陷 / Generated image has obvious defects

2. **重复内容 / Duplicate content**
   - 与现有提示词基本相同 / Basically same as existing prompts
   - 没有实质性改进 / No substantial improvement

3. **无关内容 / Irrelevant content**
   - 不是 360° 全景图相关 / Not related to 360° panorama
   - 广告或垃圾内容 / Ads or spam content

---

## 📋 提示词格式规范 / Prompt Format Specification

**⚠️ 重要：所有提示词必须遵循此格式！**
**⚠️ Important: All prompts MUST follow this format!**

### 必需字段 / Required Fields

```json
{
  "id": "caseXXX",
  "title": {
    "zh": "中文标题",
    "en": "English Title"
  },
  "model": "GPT Image / Nano Banana / FLUX / Midjourney",
  "style": {
    "zh": "中文风格描述",
    "en": "English style description"
  },
  "constraints": [
    "equirectangular",
    "seamless",
    "360 panorama"
  ],
  "prompt": {
    "zh": "中文提示词...",
    "en": "English prompt..."
  },
  "camera": {
    "projection": "equirectangular",
    "fov": "360x180",
    "aspect_ratio": "2:1"
  },
  "rendering": {
    "engine": "ray tracing / path tracing / ...",
    "lighting": "HDRI / sunset / ...",
    "resolution": "8K / 4K / ..."
  },
  "tags": ["interior", "hotel", "luxury"],
  "notes": {
    "zh": "中文备注（可选）",
    "en": "English notes (optional)"
  }
}
```

---

### 约束检查清单 / Constraint Checklist

**提交前，请确保 / Before submitting, please ensure:**

- [ ] ✅ 包含 `equirectangular` 约束 / Contains `equirectangular` constraint
- [ ] ✅ 包含 `seamless` 约束 / Contains `seamless` constraint
- [ ] ✅ 包含 `360 panorama` 约束 / Contains `360 panorama` constraint
- [ ] ✅ 指定了相机参数 / Specified camera parameters
- [ ] ✅ 提示词经过测试 / Prompt has been tested
- [ ] ✅ 生成的图片无明显缺陷 / Generated image has no obvious defects
- [ ] ✅ JSON 格式正确 / JSON format is correct
- [ ] ✅ 包含中英文标题 / Contains Chinese and English titles

---

### 图片要求 / Image Requirements

1. **格式 / Format:** PNG 或 JPG / PNG or JPG
2. **分辨率 / Resolution:** 至少 2048x1024 / At least 2048x1024
3. **宽高比 / Aspect ratio:** 必须是 2:1 / Must be 2:1
4. **文件大小 / File size:** 小于 5MB / Less than 5MB
5. **命名 / Naming:** `output.png` 或 `output.jpg` / `output.png` or `output.jpg`

---

## 📏 提交规范 / Submission Guidelines

### Commit 消息格式 / Commit Message Format

**格式 / Format:** `<type>: <description>`

**类型 / Types:**

| 类型 Type | 说明 Description | 示例 Example |
|:---|:---|:---|
| `Add` | 添加新内容 / Add new content | `Add: 新的酒店大堂提示词` |
| `Improve` | 改进现有内容 / Improve existing content | `Improve: 优化 case001 提示词` |
| `Fix` | 修复问题 / Fix issues | `Fix: 修复 case002 JSON 格式错误` |
| `Docs` | 文档更新 / Documentation update | `Docs: 更新 README 中的示例` |
| `Translate` | 翻译相关 / Translation related | `Translate: 添加日文翻译` |

---

### Pull Request 模板 / Pull Request Template

**创建 PR 时，请使用以下模板：**
**When creating PR, please use the following template:**

```markdown
## 📝 描述 / Description

<!-- 简要描述你的改动 / Briefly describe your changes -->


## 🎯 类型 / Type

- [ ] 新提示词 / New prompt
- [ ] 改进提示词 / Improve prompt
- [ ] 文档更新 / Documentation update
- [ ] Bug 修复 / Bug fix
- [ ] 其他 / Other

## ✅ 检查清单 / Checklist

- [ ] 提示词包含 3 个约束 / Prompt contains 3 constraints
- [ ] JSON 格式正确 / JSON format is correct
- [ ] 图片已添加到 `images/` 目录 / Image added to `images/` directory
- [ ] 已测试提示词 / Prompt has been tested
- [ ] 无重复内容 / No duplicate content

## 📷 效果展示 / Result Showcase

<!-- 如果可能，请添加生成的图片 / If possible, add generated image -->
```

---

## 🔍 审核流程 / Review Process

### 审核标准 / Review Criteria

**所有 PR 会通过以下检查：**
**All PRs will pass the following checks:**

1. **格式检查 / Format check**
   - JSON 格式正确 / Correct JSON format
   - 包含所有必需字段 / Contains all required fields

2. **约束检查 / Constraint check**
   - 包含 3 个约束 / Contains 3 constraints
   - 约束拼写正确 / Constraints spelled correctly

3. **图片质量检查 / Image quality check**
   - 无明显接缝 / No obvious seams
   - 地平线平直 / Horizon is flat
   - 环境一致 / Environment is consistent

4. **重复性检查 / Duplication check**
   - 与现有提示词不重复 / Not duplicate of existing prompts

---

### 审核时间 / Review Timeline

- **首次回复 / First response:** 48 小时内 / Within 48 hours
- **审核完成 / Review complete:** 1 周内 / Within 1 week
- **合并 / Merge:** 审核通过后 1~3 天 / 1~3 days after approval

---

## 💬 遇到问题？/ Encounter Problems?

### 寻求帮助 / Seek Help

1. **查看已有 Issue / Check existing Issues**
   - 可能已有答案 / Answer might already exist

2. **创建新 Issue / Create new Issue**
   - 选择对应模板 / Choose corresponding template
   - 详细描述问题 / Describe problem in detail

3. **加入讨论 / Join discussion**
   - [GitHub Discussions](https://github.com/huimeng8090-byte/Awesome-360-Panorama-Prompts/discussions)

---

## 🙏 致谢 / Acknowledgments

**所有贡献者都会被添加到 README 的贡献者列表中。**
**All contributors will be added to the contributor list in README.**

谢谢你的贡献！🎉
Thank you for your contribution! 🎉

---

[🔙 返回 README](README.md)
