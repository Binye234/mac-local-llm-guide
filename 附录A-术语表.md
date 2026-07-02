# 附录A：术语表

| 术语 | 英文 | 含义 |
|------|------|------|
| 参数 | Parameter | 神经网络中可学习的权重和偏置，决定了模型的知识容量 |
| Token | — | 模型处理文本的最小单位，一个 token 可以是一个字、一个词或一个子词 |
| Tokenizer | — | 将文本切分为 token 的工具，决定了模型的词汇表 |
| 推理 | Inference | 用训练好的模型生成输出的过程 |
| 训练 | Training | 用大量数据调整模型参数的过程 |
| 上下文长度 | Context Length | 模型单次能处理的最大 token 数量 |
| 量化 | Quantization | 将模型权重的数值精度降低以减小模型体积和内存占用的技术 |
| KV Cache | Key-Value Cache | Transformer 推理中缓存历史 token 的 Key 和 Value 矩阵，避免重复计算 |
| Attention | — | 让模型在生成每个 token 时关注输入序列中不同位置的机制 |
| Embedding | — | 将离散的 token 映射为连续向量的过程 |
| RAG | Retrieval-Augmented Generation | 检索增强生成，通过外部知识库增强模型回答 |
| Agent | — | 能自主调用工具、执行多步任务的 LLM 系统 |
| Function Calling | — | 模型输出结构化函数调用指令的机制 |
| ReAct | Reason + Act | 一种让模型交替"推理"和"行动"的 Agent 框架 |
| Fine-tuning | 微调 | 在预训练模型基础上用特定数据继续训练以适应特定任务 |
| Alignment | 对齐 | 使模型行为符合人类价值观和期望的技术 |
| Prompt Injection | — | 通过输入恶意指令操控模型行为的攻击方式 |
| Jailbreak | — | 突破模型安全对齐限制的攻击技术 |
| GGUF | — | llama.cpp 使用的模型文件格式，支持多种量化级别 |
| safetensors | — | Hugging Face 推荐的安全张量存储格式 |
| MCP | Model Context Protocol | Anthropic 提出的 Agent 工具调用标准协议 |
| FlashAttention | — | 通过 tiling 技术加速 Attention 计算并减少显存占用的算法 |
| Speculative Decoding | 推测解码 | 用小模型预测、大模型验证的方式来加速推理 |
| Continuous Batching | 连续批处理 | 动态将请求组合成批次以提高 GPU 利用率的技术 |
