# Code — 本地大模型实战指南配套代码

书中所有可运行的 Python 代码和 Shell 脚本，按章节组织。

## 环境要求

- Python 3.10+
- [Ollama](https://ollama.com)（所有 API 示例需要）
- macOS 14+（Apple Silicon 推荐）

## 安装依赖

```bash
pip install -r requirements.txt
```

## 目录说明

| 目录 | 对应章节 | 内容 |
|------|---------|------|
| `ch04-api/` | 第4章 API开发 | Ollama API 调用、流式输出、重试机制、异步并发 |
| `ch05-prompt/` | 第5章 Prompt工程 | Chain-of-Thought 对比实验 |
| `ch08-acceleration/` | 第8章 推理加速 | 同步/异步批处理性能对比 |
| `ch11-system-design/` | 第11章 系统设计 | 基于关键词的模型路由 |
| `ch12-rag/` | 第12章 RAG系统 | FAISS 向量库构建、混合搜索 |
| `ch13-agent/` | 第13章 Agent | Function Calling 模拟、ReAct 循环 |
| `ch15-project/` | 第15章 项目实验 | FastAPI + RAG + Agent 完整项目 |
| `scripts/` | 辅助脚本 | 环境配置、模型下载、llama.cpp 编译 |

## 运行方式

```bash
# 确保 Ollama 正在运行
ollama serve &

# 运行任意脚本
python ch04-api/chat_basic.py
python ch05-prompt/cot_demo.py
python ch12-rag/build_vector_store.py

# 启动项目
cd ch15-project && python main.py
```

## 注意

- 所有 API 调用默认使用 `qwen3:1.7b` 模型，可通过 `ollama pull` 切换
- 需要联网的功能（模型下载、HuggingFace 访问）请确保网络通畅
- 国内用户可配置 HuggingFace 镜像：`export HF_ENDPOINT=https://hf-mirror.com`
