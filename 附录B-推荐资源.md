# 附录B：推荐资源

## 官方文档

- **[llama.cpp GitHub](https://github.com/ggerganov/llama.cpp)** — 推理引擎的核心，源码和文档都在这里
- **[Ollama 官方文档](https://github.com/ollama/ollama)** — Ollama 的使用指南、API 参考
- **[Hugging Face 文档](https://huggingface.co/docs)** — 模型库、datasets、transformers 库的官方文档
- **[vLLM 文档](https://docs.vllm.ai)** — 生产级推理框架的架构说明

## 学习路径

### 理论篇

- **《Attention Is All You Need》**（Vaswani et al., 2017）— Transformer 原始论文，每一行都值得读
- **《The Annotated Transformer》**（Harvard NLP）— 带代码实现的 Transformer 解析
- **《3Blue1Brown: Neural Networks》**— 直观的神经网络可视化讲解

### 工程篇

- **《LLM 推理优化综述》**（针对推理加速的各种技术整理）
- **《vLLM: PagedAttention 论文》**（Kwon et al., 2023）— 理解 PagedAttention 的原始出处
- **llama.cpp 源码中的 examples** — 各种用法的实际示例

### 安全篇

- **OWASP Top 10 for LLM Applications** — LLM 应用安全的十大风险
- **Lakera AI 的 Prompt Injection 指南** — 红队测试的实践教程

## 本地推荐模型

| 模型 | 参数 | 量化后内存 | 推荐用途 |
|------|------|-----------|---------|
| Qwen3-1.7B | 1.7B | ~1 GB | 中文通用，学习首选 |
| Qwen3-4B | 4B | ~2.5 GB | 中文能力更强 |
| Llama 3.2-1B | 1B | ~0.7 GB | 英文轻量，速度快 |
| Llama 3.2-3B | 3B | ~2 GB | 英文通用 |
| DeepSeek-R1-1.5B | 1.5B | ~1 GB | 推理/编程能力突出 |
| Phi-3-mini | 3.8B | ~2.2 GB | 小模型标杆 |

## 开发工具

- **OpenAI Python SDK** — Ollama 兼容，用统一接口调用本地模型
- **LangChain / LangGraph** — RAG 和 Agent 的开发框架
- **FAISS** — 本地向量检索库
- **Chroma** — 轻量级向量数据库（适合学习）
- **Milvus** — 生产级向量数据库
