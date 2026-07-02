#!/bin/bash
# llama.cpp 编译脚本（macOS + Metal 加速）

set -e

echo "=== 编译 llama.cpp（Metal 加速） ==="

# 克隆仓库
if [ ! -d "llama.cpp" ]; then
    echo "克隆 llama.cpp..."
    git clone https://github.com/ggerganov/llama.cpp.git
fi

cd llama.cpp

# 编译（启用 Metal 加速）
echo "编译中..."
cmake -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DGGML_METAL=ON \
    -DGGML_METAL_EMBED_LIBRARY=ON

cmake --build build --config Release -j$(sysctl -n hw.ncpu)

echo ""
echo "✅ 编译完成"
echo ""
echo "运行模型："
echo "  ./build/bin/main -m ../models/qwen3-1.7b-q4_k_m.gguf -p "你好" -n 128"
echo ""
echo "启动服务模式："
echo "  ./build/bin/server -m ../models/qwen3-1.7b-q4_k_m.gguf --host 0.0.0.0 --port 8080"
