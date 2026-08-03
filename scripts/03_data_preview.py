"""
M3 VLA · LIBERO 数据预览脚本（Ubuntu 运行）

理解 LIBERO 数据集格式（RLDS/LeRobot）：图像 + 语言指令 + 动作。
可视化一个样本的三元组。

Usage (Ubuntu):
    python scripts/03_data_preview.py --data /path/to/libero_data
"""
import argparse
from pathlib import Path


def preview_lerobot(path):
    """预览 LeRobot 格式数据（starVLA 使用的格式）."""
    import json

    data_dir = Path(path)
    print(f"数据目录: {data_dir}")

    # LeRobot 格式：meta/info.json + data/chunk-0/
    info_path = data_dir / "meta" / "info.json"
    if info_path.exists():
        with open(info_path) as f:
            info = json.load(f)
        print(f"✅ meta/info.json:")
        print(f"  - 任务数: {len(info.get('tasks', []))}")
        print(f"  - 任务示例: {info.get('tasks', ['?'])[:3]}")
        print(f"  - 特征: {list(info.get('features', {}).keys())[:5]}")

    # 数据特征
    features_path = data_dir / "meta" / "features.json"
    if features_path.exists():
        with open(features_path) as f:
            features = json.load(f)
        print(f"\n数据特征（VLA 三元组）:")
        for k, v in features.items():
            print(f"  - {k}: {v.get('dtype', '?')}")

    # 样本统计
    chunk_dir = data_dir / "data"
    if chunk_dir.exists():
        chunks = list(chunk_dir.glob("chunk-*"))
        print(f"\n数据块: {len(chunks)} 个")
        if chunks:
            sample_files = list(chunks[0].glob("*.parquet"))
            print(f"  首块文件: {[f.name for f in sample_files][:5]}")

    print("\n✅ LIBERO 数据结构已预览")
    print("VLA 三元组 = 图像(observation) + 指令(language_instruction) + 动作(action)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="LIBERO 数据目录")
    args = parser.parse_args()
    preview_lerobot(args.data)


if __name__ == "__main__":
    main()
