# 02 · VLA 架构

> VLA = 视觉编码器(ViT) + 语言模型(LLM) + 动作头(Action Head)。
> starVLA 是"乐高式"框架：各组件可自由组合。

## 一、VLA 整体架构

```
输入图像 ─→ 视觉编码器(ViT) ─→ 视觉特征 ─┐
                                         ├→ 融合 → 动作头 → 动作输出
输入指令 ─→ 语言模型(LLM) ─→ 文本特征 ─┘
```

## 二、三大组件

### 1. 视觉编码器（ViT）
- 把图像切成 patch → 自注意力 → 全局特征
- **作用**：看懂场景（M2 tutorial 08 已学）
- 常见：Qwen3-VL 的 ViT、SigLIP

### 2. 语言模型（LLM）
- 理解自然语言指令
- **作用**：听懂"把红色方块放过去"
- 常见：Qwen3-VL、Florence-2（小）

### 3. 动作头（Action Head）
- 把"理解"转成"动作"
- **作用**：输出机械臂/小车的控制指令
- **多种流派**（下章详述）

## 三、starVLA 的"乐高式"设计

starVLA 的核心：**每个组件可独立替换**（backbone + action head 自由组合）

```
starVLA 组合示例：
  Qwen3-VL-0.8B backbone + GR00T 动作头
  Qwen3-VL-2B backbone + FAST 动作头
  Florence-2 backbone + OFT 动作头
```

**价值**：同一套代码，换 backbone 或 action head 就是新模型 → 快速原型。

## 四、数据流

```
1. 图像 → ViT → 视觉 token 序列
2. 指令 → LLM → 文本 token
3. 视觉 + 文本 token 融合（在 LLM 里）
4. LLM 输出 → 动作头 → 动作（离散 token 或连续向量）
```

## 五、为什么用 ViT 做视觉（vs CNN）

| 维度 | CNN | ViT |
|---|---|---|
| 视野 | 局部 | 全局 |
| 多模态 | 弱 | 天然支持（token统一）|
| VLA 适配 | 需额外 | 直接融合 |

**关键**：ViT 的全局视野 + token 统一，让它成为 VLA 视觉 backbone 的标准选择。

## 六、本项目实操

```
Qwen3-VL-0.8B（ViT + LLM 一体）
  + starVLA 框架（加载/推理/微调）
  → LIBERO 桌面操作任务
```

## 探究练习

1. 如果换掉视觉编码器（ViT→CNN），VLA 会怎样？
2. 动作头为什么有"多种流派"？（不同动作表示方式）
3. starVLA"乐高式"的价值是什么？

---
*下一章：03-动作头流派（FAST/OFT/PI/GR00T）*
