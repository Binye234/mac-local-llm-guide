# 第7章 llama.cpp 与推理原理 —— 本地大模型的"执行引擎"

## 本章目标

完成本章后，你应该能够：

- 理解 llama.cpp 在整个推理链路中的位置

- 在 Mac 上编译并运行 llama.cpp

- 理解 Transformer 推理的真实执行过程

- 掌握 KV Cache 的本质与性能意义

- 理解 Attention 在推理阶段的计算方式

- 理解量化（Quantization）如何让模型在本地运行

## 1. 为什么需要 llama.cpp？

到目前为止，你已经可以：

- 用 Ollama 跑模型

- 用 API 调用模型

- 用 Prompt 控制输出

但你还缺一个关键认知：

你"在使用模型"，但没有接触"模型是如何执行的"

推理系统分层


```
应用层（Chat / API）
↓
推理框架（Ollama / vLLM）
↓
执行引擎（llama.cpp / CUDA kernel）
↓
矩阵计算（GEMM / Attention）
↓
CPU / GPU
```



llama.cpp 的位置

llama.cpp 是：最接近 Transformer "原始执行过程"的工程实现

特点：

- 不依赖 PyTorch

- 直接操作 tensor 内存

- 手写 Attention / FFN / Sampling

- 支持 CPU + Metal（Mac GPU）

## 2. 第一性原理：推理到底在做什么？

核心只有一句话：

根据历史 token，预测下一个 token

> 💡 **一句话理解**：推理 = 接龙游戏。模型每次只看前面所有词，猜下一个词是什么，然后把猜到的词加到历史里继续猜——直到猜出你想要的长度。

数学形式：


```
P(x_t | x_1, x_2, ..., x_{t-1})
```


推理循环本质


```
输入 tokens
↓
Transformer forward
↓
logits（词表概率）
↓
sampling（top-k / top-p / temperature）
↓
生成 token
↓
追加输入
↓
循环
```



关键理解

推理不是一次计算，而是"循环计算过程"

## 3. llama.cpp 架构

整体流程


```
GGUF 模型文件
↓
Tokenizer
↓
Embedding
↓
Transformer Blocks × N
↓
Attention + FFN
↓
LM Head
↓
Logits
```



各模块本质


| 模块 | 本质 |
| --- | --- |
|  Embedding | 查表  |
|  Attention |  信息加权 |
|  FFN |  非线性变换 |
|  LM |  Head 映射词表 |



## 4. Mac 安装 llama.cpp（实战）

### 4.1 安装依赖


```
brew install cmake git
```



### 4.2 下载源码


```
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
```



### 4.3 编译（启用 Metal）


```
cmake -B build -DGGML_METAL=ON
cmake --build build -j
```



### 4.4 验证


```
./build/bin/llama-cli --help
```



## 5. 下载 GGUF 模型

GGUF 是什么？

GGUF = llama.cpp 专用模型格式

包含：

- 权重

- tokenizer

- 量化信息

- 网络结构

下载示例


```
huggingface-cli download \
  TheBloke/Mistral-7B-Instruct-v0.2-GGUF \
  mistral-7b-instruct-v0.2.Q4_K_M.gguf \
  --local-dir ./models
```



## 6. 第一个推理实验

运行模型


```
./build/bin/llama-cli \
  -m ./models/mistral-7b-instruct-v0.2.Q4_K_M.gguf \
  -p "Explain KV cache in simple terms" \
  -n 200
```


你会看到

- tokens/s

- prompt eval time

- decode speed

关键现象

prompt 慢，decode 快

原因：KV Cache

## 7. Attention 的本质

数学公式

![](<images/img_1c181e00.png>)




第一性原理解释

每个 token 在问：

"历史 token 中谁最重要？"

计算流程


```
embedding
  ↓
Q K V projection
  ↓
Q × K^T
  ↓
softmax
  ↓
加权 V
```



本质

Attention = 信息筛选机制

## 8. KV Cache（核心🔥）

### 8.1 没有 KV Cache

每生成一个 token：
重新计算所有历史 attention
O(n²)


### 8.2 有 KV Cache

缓存：
- Key
- Value

每次只计算：新 token 的 Q


复杂度变化 ：O(n²) → O(n)


直觉理解

KV Cache = 记住历史计算结果，避免重复计算

在 llama.cpp 中，分为两阶段：

- prompt eval（构建 KV）

- decode（复用 KV）

## 9. Token 生成机制

流程


```
logits
  ↓
softmax
  ↓
sampling
  ↓
token 输出
```


sampling 方法



| 方法 | 特点 |
| --- | --- |
| greedy  |  最确定 |
|  top-k  | 限制候选  |
|  top-p | 概率截断  |
|  temperature | 控制随机性  |




实验


```
./llama-cli \
  -m model.gguf \
  -p "Write a joke" \
  -n 100 \
  --temp 0.7 \
  --top-p 0.9
```



## 10. 量化（Quantization）

第一性原理

模型权重：

```
FP32 / FP16 matrix

```


问题

太大 → 无法本地运行

解决方案


```
32-bit → 4-bit / 5-bit
```



常见量化
| 类型     | 精度 | 速度 | 内存 |
| ------ | -- | -- | -- |
| FP16   | 高  | 慢  | 大  |
| Q8_0   | 高  | 中  | 中  |
| Q4_K_M | 平衡 | 快  | 小  |
| Q3_K_S | 低  | 很快 | 很小 |



本质

用低精度近似权重分布

11. 量化实验

对比


```
./llama-cli -m model.Q4_K_M.gguf -p "Hello"
./llama-cli -m model.Q8_0.gguf   -p "Hello"
```



观察

- Q4 更快

- Q8 更稳定

- Q4 更容易发散

## 12. KV Cache 可视化

开启 verbose

```

./llama-cli \
  -m model.gguf \
  -p "Hello world" \
  -n 50 \
  --verbose
```



你会看到

- prompt eval time

- token eval time

- KV cache size

结论

- prompt 越长 → KV cache 越大

- decode 阶段几乎线性稳定



## 12. 推理中的关键组件：RoPE 与 RMSNorm

### 12.1 RoPE（旋转位置编码）

位置编码让模型知道 token 在序列中的位置顺序。RoPE 是目前 LLM 最主流的位置编码方案：

- **设计思想**：在 Attention 计算中，通过旋转矩阵对 query 和 key 施加"位置依赖的旋转"
- **优势**：支持相对位置编码（模型能感知 token 间的距离），天然支持外推（可处理比训练时更长的序列）
- **代码层面**：llama.cpp 在 `llama_rope()` 函数中实现，每个 token 的旋转角度取决于其位置索引

```cpp
// 伪代码示意
float theta = pow(10000.0, -2.0 * i / d);
float cos = cos(position * theta);
float sin = sin(position * theta);
q[i] = q[i] * cos + q[d/2 + i] * sin;
```

### 12.2 RMSNorm（均方根归一化）

现代 LLM 几乎全部使用 RMSNorm 替代 LayerNorm：

```
LayerNorm:  x = (x - mean) / sqrt(var + eps) * gamma + beta
RMSNorm:    x = x / sqrt(mean(x^2) + eps) * gamma
```

- 省去了计算均值的步骤，速度更快
- 在 Transformer 中，每个 Attention 层和 FFN 层之后都会接一个 RMSNorm
- llama.cpp 的 `llm_normalize()` 函数实现此操作

### 12.3 量化级别选择指南

选择不同的量化级别 = 在"模型质量"和"推理速度/内存"之间做权衡：

| 量化格式 | 每参数位数 | 7B 模型内存 | 质量损失 | 推荐场景 |
|----------|-----------|-------------|---------|---------|
| Q8_0 | 8 bit | ~7 GB | 几乎无损 | 高质量推理（M 系列芯片首选） |
| Q6_K | 6 bit | ~5.5 GB | 极少 | 平衡质量和资源 |
| Q5_K_M | 5 bit | ~4.5 GB | 轻微 | 通用推荐（性价比最高） |
| Q4_K_M | 4 bit | ~3.8 GB | 可感知 | 内存紧张的首选 |
| Q3_K_M | 3 bit | ~3 GB | 明显 | 极端内存受限 |
| Q2_K | 2 bit | ~2.2 GB | 显著 | 仅用于探索性测试 |

> **实用建议**：在 Mac 16GB 内存上，推荐使用 Q4_K_M 或 Q5_K_M，能在质量和速度间取得最佳平衡。

---
## 13. 本章总结

你已经掌握：

- llama.cpp = 本地推理引擎

- 推理 = token 循环生成

- Attention = 信息加权机制

- KV Cache = 推理加速核心

- Quantization = 模型压缩技术

# 下一章预告

# 第8章：Transformer 推理加速机制

你将学习：

- FlashAttention

- Speculative Decoding

- Batch 推理

- GPU kernel 优化思想

- KV Cache 工程优化

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

