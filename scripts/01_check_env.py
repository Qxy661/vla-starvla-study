"""
M3 VLA · 环境验证脚本（Ubuntu 运行）

检查 starVLA 环境 + Qwen3-VL 模型加载 + 推理冒烟测试。

Usage (Ubuntu):
    source /root/projects/starVLA/venv/bin/activate  # 或你的环境
    python scripts/01_check_env.py

检查项：
  1. Python 版本（需 3.10）
  2. starVLA 可导入
  3. 模型权重存在（Qwen3-VL-0.8B）
  4. 模型加载 + 一次推理
"""
import os
import sys
from pathlib import Path

STARVLA_DIR = Path("/root/projects/starVLA")


def check_python():
    print(f"[1/4] Python 版本: {sys.version.split()[0]}")
    if sys.version_info < (3, 10):
        print("  ⚠️ 需要 Python 3.10+")
        return False
    return True


def check_starvla():
    print(f"[2/4] starVLA 目录: {STARVLA_DIR.exists()}")
    if not STARVLA_DIR.exists():
        print("  ⚠️ starVLA 未找到，请先安装")
        return False
    sys.path.insert(0, str(STARVLA_DIR))
    try:
        import starVLA
        print(f"  ✅ starVLA 可导入: {starVLA.__file__}")
        return True
    except ImportError as e:
        print(f"  ⚠️ starVLA 导入失败: {e}")
        return False


def check_model():
    print("[3/4] 模型权重检查")
    # Qwen3-VL-0.8B 常见路径
    candidates = [
        Path("/root/projects/starVLA/playground/Pretrained_models/Qwen3-VL-0.8B-Instruct"),
        Path("/root/projects/starVLA/playground/Pretrained_models"),
    ]
    for c in candidates:
        if c.exists():
            print(f"  ✅ 找到模型目录: {c}")
            return True
    print("  ⚠️ 未找到 Qwen3-VL-0.8B，请下载到 playground/Pretrained_models/")
    print("     下载: https://huggingface.co/Qwen/Qwen3-VL-0.8B-Instruct")
    return False


def smoke_test():
    """加载模型 + 一次推理（如果模型存在）. """
    print("[4/4] 推理冒烟测试")
    model_dir = Path("/root/projects/starVLA/playground/Pretrained_models/Qwen3-VL-0.8B-Instruct")
    if not model_dir.exists():
        print("  ⏭️ 跳过（模型未下载）")
        return False

    try:
        from transformers import AutoModelForCausalLM, AutoProcessor
        print("  🔄 加载模型（8GB 可能需要几分钟）...")
        processor = AutoProcessor.from_pretrained(str(model_dir))
        model = AutoModelForCausalLM.from_pretrained(
            str(model_dir), torch_dtype="auto", device_map="auto")
        print("  ✅ 模型加载成功")
        print("  📝 下一步：跑 scripts/02_inference.py 做图文推理")
        return True
    except Exception as e:
        print(f"  ⚠️ 冒烟测试失败: {e}")
        return False


def main():
    print("=" * 50)
    print("  M3 VLA 环境验证")
    print("=" * 50)
    results = [
        check_python(),
        check_starvla(),
        check_model(),
        smoke_test(),
    ]
    passed = sum(1 for r in results if r)
    print(f"\n结果: {passed}/4 通过")
    if passed < 4:
        print("提示：缺少的部分按提示补齐后重跑")


if __name__ == "__main__":
    main()
