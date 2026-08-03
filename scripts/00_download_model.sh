#!/bin/bash
# M3 VLA · 下载 Qwen3-VL-0.8B 模型（Ubuntu 运行）
# 使用 hf-mirror（国内快）或 git clone + lfs

set -e

MODEL_NAME="Qwen/Qwen3-VL-0.8B-Instruct"
DEST="/root/projects/starVLA/playground/Pretrained_models/Qwen3-VL-0.8B-Instruct"

echo "=== 下载 Qwen3-VL-0.8B 到 $DEST ==="
mkdir -p "$(dirname "$DEST")"

# 方式1：huggingface_hub（推荐，支持断点续传）
if command -v huggingface-cli &>/dev/null; then
    echo "使用 huggingface-cli (hf-mirror)"
    export HF_ENDPOINT=https://hf-mirror.com
    huggingface-cli download "$MODEL_NAME" --local-dir "$DEST"
else
    echo "huggingface-cli 未安装，尝试 pip 安装"
    pip install -U "huggingface_hub[cli]" -i https://pypi.tuna.tsinghua.edu.cn/simple
    export HF_ENDPOINT=https://hf-mirror.com
    huggingface-cli download "$MODEL_NAME" --local-dir "$DEST"
fi

echo "=== 下载完成 ==="
echo "下一步: python scripts/01_check_env.py"

# 备选：git clone（如果上面失败）
# git clone https://hf-mirror.com/Qwen/Qwen3-VL-0.8B-Instruct "$DEST"
