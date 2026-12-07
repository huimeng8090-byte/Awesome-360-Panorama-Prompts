# 🔧 接缝修复指南

> **AI 生成的 360° 全景图经常有接缝问题。本指南教你如何修复。**
>
> **AI-generated 360° panoramas often have seam problems. This guide teaches you how to fix them.**

---

## 📋 目录 / Table of Contents

- [什么是接缝问题？ / What is Seam Problem?](#什么是接缝问题--what-is-seam-problem)
- [为什么会出现接缝？/ Why Do Seams Appear?](#为什么会出现接缝--why-do-seams-appear)
- [修复方法 / Fixing Methods](#修复方法--fixing-methods)
- [工具推荐 / Recommended Tools](#工具推荐--recommended-tools)
- [预防方法 / Prevention Methods](#预防方法--prevention-methods)

---

## 🤔 什么是接缝问题？/ What is Seam Problem?

### 你看到的 What You See

> 接缝问题示意：把全景图左右两端直接拼接，观察 0°/360° 边界处是否出现错位或色差。

- 在 0°/360° 边界处，天空渐变突然偏移
- 建筑在边缘处被截断
- 在 VR 头显中可见"疤痕"

- Sky gradient suddenly shifts at 0°/360° boundary
- Buildings cut off mid-way at edges
- Visible "scar" when viewing in VR headset

### 实际发生的 What's Actually Happening

```
AI 从左到右、从上到下生成像素。
它完全不知道 pixel[0, y] 和 pixel[2048, y] 是球面上的同一点。
结果：独立生成 → 边缘不匹配。

AI generates pixels left-to-right, top-to-bottom.
It has NO concept that pixel[0, y] and pixel[2048, y] are the SAME point on a sphere.
Result: Independent generation → mismatch at edges.
```

---

## 🧐 为什么会出现接缝？/ Why Do Seams Appear?

### 原因 1：缺少 `seamless` 约束 / Reason 1: Missing `seamless` Constraint

**❌ 错误方法 Wrong approach:**
```json
{
  "prompt": "360 panorama",
  "constraints": ["equirectangular", "360 panorama"]
  // 缺少 / Missing: "seamless"
}
```

**✅ 正确方法 Correct approach:**
```json
{
  "prompt": "360° panorama, equirectangular projection, seamless edges, ...",
  "constraints": ["equirectangular", "seamless", "360 panorama"]
}
```

---

### 原因 2：AI 不理解球面拓扑 / Reason 2: AI Doesn't Understand Spherical Topology

**问题 / Problem:**
- AI 的训练数据全部是透视投影照片
- 它从未见过"左边缘 = 右边缘"的训练样本
- 结果：左右边缘独立生成

- AI's training data is all perspective projection photos
- It has never seen training samples where "left edge = right edge"
- Result: Left and right edges generated independently

**解决方案 / Solution:**
- 在提示词中显式声明 `seamless`
- 使用结构化 JSON 格式
- 测试多次，选择最佳结果

- Explicitly declare `seamless` in prompt
- Use structured JSON format
- Test multiple times, choose the best result

---

### 原因 3：模型能力不足 / Reason 3: Model Capability Insufficient

**不同模型的接缝处理能力：**
**Seam handling capability by model:**

| 模型 Model | 成功率 Success Rate | 说明 Description |
|:---|:---:|:---|
| **GPT Image** | 95%+ | 最佳 / Best |
| **Nano Banana** | 70%+ | 良好 / Good |
| **FLUX** | 20%+ | 差（需后处理）/ Poor (needs post-processing) |
| **Midjourney** | 5%+ | 极差 / Very poor |

**建议 / Recommendation:**
- 专业用途：使用 GPT Image
- 预算有限：使用 Nano Banana，多次重试
- 避免使用：Midjourney（接缝几乎总是断裂）

- Professional use: Use GPT Image
- Budget limited: Use Nano Banana, retry multiple times
- Avoid: Midjourney (seams almost always broken)

---

## 🔧 修复方法 / Fixing Methods

### 方法 1：使用 PTGui 修复 / Method 1: Use PTGui to Fix

**PTGui 是专业的全景图拼接软件，可以修复接缝问题。**
**PTGui is professional panorama stitching software that can fix seam problems.**

#### 步骤 Steps:

1. **打开 PTGui / Open PTGui**
   - 导入 AI 生成的全景图 / Import AI-generated panorama
   - File → Open Source Images / 文件 → 打开源图像

2. **设置投影类型 / Set Projection Type**
   - Projection: Equirectangular / 投影：等距柱状
   - HFOV: 360° / 水平视场角：360°
   - VFOV: 180° / 垂直视场角：180°

3. **对齐图像 / Align Images**
   - 点击 "Align Images" / 点击"对齐图像"
   - PTGui 会自动检测特征点 / PTGui will auto-detect feature points

4. **手动调整控制点 / Manually Adjust Control Points**
   - 在 0°/360° 边界处添加控制点 / Add control points at 0°/360° boundary
   - 确保左右边缘匹配 / Ensure left and right edges match

5. **重新投影 / Re-project**
   - Tools → Re-project / 工具 → 重新投影
   - Output format: Equirectangular / 输出格式：等距柱状

6. **导出 / Export**
   - File → Create Panorama / 文件 → 创建全景图
   - 保存为 PNG 或 JPG / Save as PNG or JPG

**总时间 / Total time:** 10~30 分钟 / minutes

---

### 方法 2：使用 Photoshop 修复 / Method 2: Use Photoshop to Fix

**适合轻微的接缝问题。**
**Suitable for minor seam problems.**

#### 步骤 Steps:

1. **打开图像 / Open Image**
   - File → Open / 文件 → 打开

2. **选择 0°/360° 边界区域 / Select 0°/360° Boundary Region**
   - 使用矩形选框工具 / Use Rectangular Marquee Tool
   - 选择左右边缘各 100 像素 / Select 100 pixels from left and right edges

3. **使用内容识别填充 / Use Content-Aware Fill**
   - Edit → Content-Aware Fill / 编辑 → 内容识别填充
   - Photoshop 会自动修复接缝 / Photoshop will auto-fix the seam

4. **手动修饰 / Manual Touch-up**
   - 使用仿制图章工具 / Use Clone Stamp Tool
   - 修饰残留的不自然区域 / Touch up remaining unnatural areas

5. **保存 / Save**
   - File → Save As / 文件 → 另存为

**总时间 / Total time:** 5~15 分钟 / minutes

---

### 方法 3：使用 AI inpainting 修复 / Method 3: Use AI Inpainting to Fix

**适合复杂的接缝问题。**
**Suitable for complex seam problems.**

#### 步骤 Steps:

1. **使用 Stable Diffusion inpainting / Use Stable Diffusion inpainting**
   - 模型 / Model: SDXL, SD1.5
   - 脚本 / Script: Inpaint

2. **遮罩接缝区域 / Mask Seam Region**
   - 遮罩 0°/360° 边界 / Mask 0°/360° boundary
   - 遮罩宽度：50~100 像素 / Mask width: 50~100 pixels

3. **输入提示词 / Input Prompt**
   ```
   seamless sky gradient, continuous clouds, matching edges, equirectangular, 360 panorama
   ```

4. **生成 / Generate**
   - 生成 4~8 个变体 / Generate 4~8 variants
   - 选择最佳结果 / Choose the best result

5. **拼接回原图 / Composite Back to Original**
   - 使用 Photoshop 或 GIMP / Use Photoshop or GIMP

**总时间 / Total time:** 10~20 分钟 / minutes

---

## 🛠️ 工具推荐 / Recommended Tools

### 1. PTGui (推荐 / Recommended)

**官网 / Official website:** https://www.ptgui.com/

**优点 Pros:**
- ✅ 专业级全景图拼接 / Professional-grade panorama stitching
- ✅ 支持等距柱状投影 / Supports equirectangular projection
- ✅ 可精确控制控制点 / Precise control over control points

**缺点 Cons:**
- ❌ 付费软件（约 $150）/ Paid software (around $150)
- ❌ 学习曲线陡峭 / Steep learning curve

---

### 2. Photoshop (推荐 / Recommended)

**官网 / Official website:** https://www.adobe.com/products/photoshop.html

**优点 Pros:**
- ✅ 广泛使用，教程丰富 / Widely used, rich tutorials
- ✅ 内容识别填充强大 / Powerful content-aware fill

**缺点 Cons:**
- ❌ 付费订阅（约 $10/月）/ Paid subscription (around $10/month)
- ❌ 不是专门为全景图设计 / Not specifically designed for panoramas

---

### 3. GIMP (免费 / Free)

**官网 / Official website:** https://www.gimp.org/

**优点 Pros:**
- ✅ 完全免费 / Completely free
- ✅ 开源 / Open-source

**缺点 Cons:**
- ❌ 功能不如 Photoshop 强大 / Less powerful than Photoshop
- ❌ 没有内容识别填充 / No content-aware fill

---

### 4. Hugin (免费 / Free)

**官网 / Official website:** http://hugin.sourceforge.net/

**优点 Pros:**
- ✅ 完全免费 / Completely free
- ✅ 开源 / Open-source
- ✅ 专门为全景图设计 / Specifically designed for panoramas

**缺点 Cons:**
- ❌ 界面陈旧 / Outdated interface
- ❌ 学习曲线陡峭 / Steep learning curve

---

## 🛡️ 预防方法 / Prevention Methods

### 1. 使用正确的提示词 / Use Correct Prompts

**✅ 推荐 / Recommended:**
```json
{
  "prompt": "360° panorama, equirectangular projection, seamless edges, spherical wrap-around, ...",
  "constraints": ["equirectangular", "seamless", "360 panorama"]
}
```

**关键：确保包含全部 3 个约束！**
**Key: Ensure ALL 3 constraints are included!**

---

### 2. 使用强大的模型 / Use Powerful Models

**推荐顺序 / Recommendation order:**
1. **GPT Image** - 95%+ 成功率 / 95%+ success rate
2. **Nano Banana** - 70%+ 成功率 / 70%+ success rate
3. **FLUX** - 20%+ 成功率（需后处理）/ 20%+ success rate (needs post-processing)
4. **⚠️ 避免使用 Midjourney** - 5%+ 成功率 / 5%+ success rate

---

### 3. 生成多次，选择最佳结果 / Generate Multiple Times, Choose Best Result

**建议 / Recommendation:**
- 每个提示词生成 3~5 次 / Generate each prompt 3~5 times
- 使用 PTGui 或 Pannellum 检查接缝 / Use PTGui or Pannellum to check seams
- 选择接缝最不明显的结果 / Choose the result with least obvious seam

---

### 4. 使用后处理脚本 / Use Post-Processing Scripts

**Python 脚本示例 / Python script example:**

```python
import cv2
import numpy as np

def fix_seam(image_path, output_path, seam_width=50):
    """
    修复 0°/360° 边界处的接缝
    Fix seam at 0°/360° boundary
    """
    # 读取图像 / Read image
    img = cv2.imread(image_path)
    h, w, c = img.shape

    # 提取左右边缘 / Extract left and right edges
    left_edge = img[:, :seam_width, :]
    right_edge = img[:, w-seam_width:, :]

    # 混合边缘 / Blend edges
    blended = cv2.addWeighted(left_edge, 0.5, right_edge, 0.5, 0)

    # 写回图像 / Write back to image
    img[:, :seam_width, :] = blended
    img[:, w-seam_width:, :] = blended

    # 保存 / Save
    cv2.imwrite(output_path, img)

    return output_path

# 使用 / Usage
fix_seam("input.png", "output_fixed.png", seam_width=50)
```

**注意 / Note:**
- 这只适用于轻微接缝问题
- 严重的接缝问题需要使用 PTGui

- This only works for minor seam problems
- Severe seam problems need PTGui

---

## 📊 修复效果对比 / Fix Effect Comparison

| 方法 Method | 适用场景 Suitable Scenario | 时间 Time | 成本 Cost | 效果 Effect |
|:---|:---|:---:|:---:|:---|
| **PTGui** | 严重接缝 / Severe seam | 10~30 min | $150 | ★★★★★ |
| **Photoshop** | 轻微接缝 / Minor seam | 5~15 min | $10/month | ★★★★☆ |
| **AI Inpainting** | 复杂接缝 / Complex seam | 10~20 min | 免费 Free | ★★★★☆ |
| **Python 脚本** | 轻微接缝 / Minor seam | 1~2 min | 免费 Free | ★★★☆☆ |

---

## 🤝 贡献 / Contributing

发现更好的修复方法？请提交 PR 或开启 Issue！

Found better fixing method? Please submit a PR or open an Issue!

---

[🔙 返回 README](README.md)
