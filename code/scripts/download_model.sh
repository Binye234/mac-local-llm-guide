#!/bin/bash
# HuggingFace 模型下载脚本
# 支持镜像站和 hf_transfer 加速

set -e

MODEL_NAME="${1:-Qwen/Qwen3-1.7B}"
OUTPUT_DIR="${2:-./models}"

echo "=== 下载模型: $MODEL_NAME ==="
echo "输出目录: $OUTPUT_DIR"

# 安装依赖
pip install huggingface_hub hf_transfer 2>/dev/null

# 使用镜像（国内用户取消注释）
# export HF_ENDPOINT=https://hf-mirror.com

# 启用 hf_transfer 加速（下载大文件时快 3-10 倍）
export HF_HUB_ENABLE_HF_TRANSFER=1

mkdir -p "$OUTPUT_DIR"

echo "开始下载..."
huggingface-cli download "$MODEL_NAME" \
    --local-dir "$OUTPUT_DIR/$MODEL_NAME"

echo ""
echo "✅ 下载完成"
echo "模型文件保存在: $OUTPUT_DIR/$MODEL_NAME"
