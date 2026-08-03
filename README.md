# VLA 核心动手 · starVLA 实操 🧠

> VLA（视觉-语言-动作）：让机器人"听懂指令、看懂场景、做出动作"。
> 基于 starVLA 框架（乐高式：backbone + action head 自由组合）。
> **在 Ubuntu 上运行**（本地小模型，8GB GPU）。

## 🎯 作品集理念

```
知识概念(懂原理) + 闭环能力(会落地) + 精选项目(能设计)
```

## 📂 项目结构

```
vla-starvla-study/
├── README.md            # 本文件（使用指南）
├── docs/                # 知识概念（VLA 原理）
│   ├── 01-VLA是什么
│   ├── 02-VLA架构
│   ├── 03-动作头流派
│   ├── 04-数据层
│   ├── 05-VLA训练
│   └── 06-评估
├── scripts/             # 闭环能力（可运行脚本）
│   ├── 00_download_model.sh  # 下载 Qwen3-VL-0.8B
│   ├── 01_check_env.py       # 环境验证
│   ├── 02_inference.py       # 图文推理
│   └── 03_data_preview.py    # LIBERO 数据理解
└── notebooks/           # 实验记录
```

## 🚀 快速开始（Ubuntu）

```bash
# 1. 下载模型（Qwen3-VL-0.8B，约 2GB）
bash scripts/00_download_model.sh

# 2. 验证环境
python scripts/01_check_env.py

# 3. 图文推理（VLA 核心演示）
python scripts/02_inference.py --image test.jpg --prompt "pick up the red block"
```

## ✅ 可完成部分

| 步骤 | 脚本 | 说明 |
|---|---|---|
| 下载模型 | 00_download_model.sh | hf-mirror 国内快 |
| 环境验证 | 01_check_env.py | 4 项检查 |
| 图文推理 | 02_inference.py | VLA 核心演示 |
| 数据理解 | 03_data_preview.py | LIBERO 格式 |

## 📚 文档导航

- 方案：`references/m3-vla-plan.md`（作品集设计版）
- 教学：docs/（VLA 原理 6 篇）

## 与主线衔接

```
M1/M2 看懂图片(CNN/YOLO) → M3 看懂+听懂→动作(VLA)
                              ↑
                       ViT 视觉编码器（M2 tutorial 08）
```

## License

MIT
