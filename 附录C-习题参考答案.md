# 附录C：习题参考答案

## 第1章

**选择题**：1.B  2.B（7B×2bytes=14GB） 3.B

**填空题**：1. Token（或数字/向量），Tokenizer 2. 权重（weights），偏置（biases）

**挑战题**：FP16 需要 16GB ÷ 2bytes/参数 = 8B 参数，所以最多 8B 参数。4-bit 量化 = 0.5bytes/参数，16GB ÷ 0.5bytes/参数 = 32B 参数，所以最多 32B 参数（但受推理框架限制，实际可运行 7B~13B）。

## 第2章

**选择题**：1.B  2.B

**填空题**：1. /usr/local, /opt/homebrew 2. Metal Performance Shaders（MPS）可用，GPU 加速生效

## 第3章

**选择题**：1.B  2.B

**填空题**：1. ollama list 2. ollama rm qwen3:1.7b

## 第4章

**选择题**：1.C（learning_rate 是训练参数） 2.B

**填空题**：1. http://localhost:11434/api/chat 或 /v1/chat/completions 2. role, content（name 可选）

## 第5章

**选择题**：1.A  2.D

**填空题**：1. 确定，创造 2. 分步推理再给出答案

## 第6章

**选择题**：1.B  2.C

**填空题**：1. 词汇表（Tokenizer），权重参数 2. Git LFS

## 第7章

**选择题**：1.B  2.C

**填空题**：1. Rotary Position Embedding，位置编码 2. Q4_K_M，Q5_K_M

## 第8章

**选择题**：1.B  2.B

**填空题**：1. 快速预测候选 token，验证并接受正确 token 2. 分页（paging）

## 第9章

**选择题**：1.B  2.B

**填空题**：1. Sampler 2. Transformer 前向传播（或 llama_eval_internal）

## 第10章

**选择题**：1.B  2.B

**填空题**：1. PagedAttention 2. 相同的前缀

## 第11章

**选择题**：1.B  2.C

**填空题**：1. 小模型，缓存结果 2. vLLM

## 第12章

**选择题**：1.B  2.B

**填空题**：1. 搜索速度更快（召回速度 vs 精确度权衡） 2. 模型回答是否基于检索到的文档

## 第13章

**选择题**：1.B  2.B

**填空题**：1. LLM，Tools 2. Anthropic

## 第14章

**选择题**：1.B  2.B

**填空题**：1. 外部知识库（RAG 数据源） 2. 宪法原则（Constitutional Principles）

## 第15章

**选择题**：1.B  2.C

**填空题**：1. API 服务，RAG 检索 2. Docker volume
