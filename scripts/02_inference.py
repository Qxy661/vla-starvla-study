"""
M3 VLA · 图文推理脚本（Ubuntu 运行）

输入：一张图片 + 一句指令 → 输出：动作/回答。
演示 VLA 核心：视觉+语言 → 决策。

Usage (Ubuntu):
    python scripts/02_inference.py --image test.jpg --prompt "pick up the red block"
"""
import argparse
import sys
from pathlib import Path

STARVLA_DIR = Path("/root/projects/starVLA")
MODEL_DIR = Path("/root/projects/starVLA/playground/Pretrained_models/Qwen3-VL-0.8B-Instruct")


def load_model():
    from transformers import AutoModelForCausalLM, AutoProcessor
    print(f"加载模型: {MODEL_DIR}")
    processor = AutoProcessor.from_pretrained(str(MODEL_DIR))
    model = AutoModelForCausalLM.from_pretrained(
        str(MODEL_DIR), torch_dtype="auto", device_map="auto")
    return processor, model


def infer(processor, model, image_path, prompt):
    from PIL import Image
    image = Image.open(image_path)

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "image", "image": image},
                {"type": "text", "text": prompt},
            ],
        }
    ]
    text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = processor(text, images=[image], return_tensors="pt")

    outputs = model.generate(**inputs, max_new_tokens=128)
    response = processor.decode(outputs[0], skip_special_tokens=True)
    return response


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", required=True, help="输入图片路径")
    parser.add_argument("--prompt", default="Describe the scene and what actions to take",
                        help="语言指令")
    args = parser.parse_args()

    processor, model = load_model()
    print(f"\n📝 指令: {args.prompt}")
    print(f"🖼️  图片: {args.image}")
    print("\n🤖 VLA 输出:")
    response = infer(processor, model, args.image, args.prompt)
    # 去掉系统部分，只显示回答
    if "assistant" in response:
        response = response.split("assistant")[-1]
    print(response.strip())


if __name__ == "__main__":
    main()
