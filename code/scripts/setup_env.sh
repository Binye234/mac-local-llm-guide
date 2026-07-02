#!/bin/bash
# Mac 本地大模型环境一键配置脚本
# 适用于 Apple Silicon Mac (M1/M2/M3/M4)

set -e

echo "=== Mac 本地大模型环境配置 ==="

# 1. 检查 Homebrew
if ! command -v brew &> /dev/null; then
    echo "安装 Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
    eval "$(/opt/homebrew/bin/brew shellenv)"
else
    echo "✅ Homebrew 已安装"
fi

# 2. 安装 Ollama
if ! command -v ollama &> /dev/null; then
    echo "安装 Ollama..."
    brew install ollama
else
    echo "✅ Ollama 已安装"
fi

# 3. 安装 Python 工具
echo "安装 Python 依赖..."
pip3 install --upgrade pip
pip3 install openai sentence-transformers faiss-cpu numpy fastapi uvicorn httpx aiohttp

# 4. 启动 Ollama 并下载模型
echo "启动 Ollama 服务..."
ollama serve &
sleep 3

echo "下载推荐模型（~1GB）..."
ollama pull qwen3:1.7b

echo ""
echo "=== 环境配置完成 ==="
echo "运行下面命令验证："
echo "  ollama run qwen3:1.7b"
