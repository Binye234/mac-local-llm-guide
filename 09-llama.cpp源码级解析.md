
# 第9章 llama.cpp源码级解析 —— 从“能跑模型”到“看懂推理引擎”


## 本章目标

完成本章后，你应该能够：

- 理解 llama.cpp 的完整推理调用链
- 看懂 main 推理循环（decode loop）
- 理解 token 生成的工程实现细节
- 理解 KV Cache 在代码中的真实结构
- 理解 sampler（采样器）如何影响输出
- 建立“模型推理 = 程序状态机”的认知

---

# 1. 为什么要看源码？

到目前为止你已经知道：

- Transformer 原理
- KV Cache
- Attention
- 量化
- FlashAttention / Speculative decoding

但仍然缺一个关键能力：

> 把“理论结构”映射到“真实代码执行路径”

---

## 第一性原理视角

llama.cpp 本质是：

> 一个“逐 token 状态机”

> 💡 **一句话理解**：llama.cpp 像"流水线工人"——每来一个 token，就把它放进 Transformer 生产线走一圈，产出下一个 token，然后重复。

```

state(t) → model → state(t+1)

```

---

# 2. llama.cpp 整体架构

---

## 核心文件结构（简化）

```

llama.cpp
├── main.cpp              # CLI入口
├── llama.cpp             # 核心推理逻辑
├── llama-context.h/cpp   # 上下文管理
├── llama-model.h/cpp     # 模型加载
├── llama-kv-cache        # KV缓存
├── llama-sampling        # 采样器

```

---

## 执行链路

```

main()
↓
load model
↓
build context
↓
tokenize prompt
↓
llama_decode loop
↓
sampling
↓
print token

```

---

# 3. main.cpp：入口逻辑

---

## 3.1 核心职责

main.cpp 做三件事：

1. 解析参数
2. 初始化模型
3. 启动推理循环

---

## 3.2 简化逻辑

```

int main()
{
load_model();
init_context();
tokenize_input();

```
while (not finished) {
    llama_decode();
    sample_next_token();
}
```

}

```

---

# 4. 推理核心：decode loop

---

## 4.1 最关键结构

```

for each token:
forward()
sample()
append()

```

---

## 4.2 真正执行流程

```

prompt tokens
↓
llama_decode()
↓
transformer_forward()
↓
logits
↓
llama_sample()
↓
next token
↓
append to context

```

---

## 4.3 第一性原理

> decode loop = 状态转移函数

```

S(t+1) = F(S(t))

```

---

# 5. KV Cache 在源码中的结构

---

## 5.1 KV Cache 是什么？

在代码中：

> 每一层 transformer 都有自己的 KV buffer

---

## 5.2 结构（简化）

```

layer 0:
K: [seq_len, dim]
V: [seq_len, dim]

layer 1:
K: ...
V: ...

```

---

## 5.3 为什么要分层？

因为：

> 每一层 attention 是独立计算的

---

## 5.4 推理时行为

```

新 token →
只追加 K/V
不重算历史

```

---

## 5.5 性能意义

| 操作 | 成本 |
|------|------|
| 重算 attention | O(n²) |
| KV cache | O(n) |

---

# 6. llama_decode() 核心逻辑

---

## 6.1 伪代码

```

llama_decode(context, token):
build_qkv(token)
for each layer:
attention_with_kv_cache()
feed_forward()
return logits

```

---

## 6.2 关键点

### ✔ forward 不再是全序列

而是：

> “只处理新增 token”

---

## 6.3 这是性能核心

没有 KV cache：

```

每一步重新算全序列

```

有 KV cache：

```

只算新 token

```

---

# 7. Sampling（采样器）源码逻辑

---

## 7.1 logits 处理流程

```

logits
↓
apply repetition penalty
↓
top-k filtering
↓
top-p filtering
↓
temperature scaling
↓
sample

```

---

## 7.2 greedy sampling

```

argmax(logits)

```

---

## 7.3 top-p sampling

```

累计概率 ≥ p 的 token 集合

```

---

## 7.4 本质

> sampling = 概率分布裁剪器

---

# 8. Transformer forward 在代码中的映射

---

## 8.1 Attention

```

Q = XWq
K = XWk
V = XWv

Attention = softmax(QK^T)V

```

---

## 8.2 FFN

```

SwiGLU / GELU MLP

```

---

## 8.3 layer stack

```

for layer in layers:
attention()
mlp()

```

---

# 9. GGUF 模型加载流程

---

## 9.1 加载步骤

```

open file
read header
read tensor metadata
map weights to memory

```

---

## 9.2 本质

GGUF =

> “带结构信息的权重二进制”

---

## 9.3 为什么快？

- mmap 读取
- lazy load
- 不反序列化整个模型

---

# 10. 推理系统状态机模型（关键认知）

---

## 10.1 llama.cpp 本质

```

state = context (tokens + KV cache)

loop:
state → model → state'

```

---

## 10.2 与传统程序区别

| 系统 | 行为 |
|------|------|
| if-else | 确定性 |
| LLM推理 | 概率状态机 |

---

# 11. 性能瓶颈在哪里？

---

## 11.1 三大瓶颈

### 1. Attention

O(n²)

---

### 2. Memory bandwidth

KV cache 访问

---

### 3. Sampling

CPU 小瓶颈

---

# 12. 本章实验（强烈建议）

---

## 实验1：观察 decode speed

```

长 prompt vs 短 prompt

```

结论：

- prompt 影响 KV 构建
- decode 基本恒定

---

## 实验2：不同模型结构

```

7B vs 13B vs 1.7B

```

观察：

- layer 数影响 latency

---

## 实验3：关闭/开启 KV cache（概念验证）

理解：

- 为什么 KV cache 是必须的

---



## 14. 实用调试技巧

### 14.1 开启详细日志

```bash
# 查看 llama.cpp 推理的完整执行流程
./main -m model.gguf -p "你好" --log-disable false -lv 1

# 或设置环境变量
LLAMA_LOG_LEVEL=1 ./main -m model.gguf -p "你好"
```

### 14.2 查看模型结构

```bash
# 输出模型各层的详细参数信息
./main -m model.gguf --print-model-info

# 查看 GGUF 文件元数据
python3 -c "
import gguf
reader = gguf.GGUFReader('model.gguf')
print(reader.fields)
"
```

### 14.3 性能分析关键位置

在 `main.cpp` 中，以下是性能最关键的代码路径：

| 代码位置 | 函数 | 含义 |
|---------|------|------|
| `main()` | decode loop | 整体推理循环，占总时间的 95%+ |
| `llama_decode()` | 模型前向传播 | 单次 Transformer 计算 |
| `llama_eval_internal()` | 逐层推理 | 内部逐层执行 Attention + FFN |
| `ggml_mul_mat()` | 矩阵乘法 | 最耗时的计算原语 |

> **调试经验**：如果推理慢，优先检查 `llama_decode()` 的单次耗时和 KV Cache 是否命中。

---


## 本章习题

### 一、选择题

1. llama.cpp 中 decode loop 的核心逻辑是？
   A. 一次性生成所有 token
   B. 逐个 token 生成，每个 token 依赖前一个 token
   C. 并行生成所有 token
   D. 随机采样所有 token

2. GGUF 文件在加载时主要使用什么机制？
   A. 全部读入内存
   B. mmap（内存映射文件）
   C. 网络流式加载
   D. 逐行读取

### 二、填空题

1. llama.cpp 中负责采样（决定下一个 token）的组件是______。
2. 推理循环中，每生成一个 token 需要执行一次______计算。

### 三、动手题

1. 阅读 llama.cpp 的 main.cpp 文件，找出 decode loop 的核心代码位置。画出 token 生成的执行流程图。

---


## 本章总结

你现在已经从“使用者”进入：

> 推理引擎阅读者

你理解了：

- main.cpp = 控制入口
- decode loop = 状态机核心
- KV cache = 性能关键结构
- sampling = 概率决策器
- GGUF = 模型内存布局

---

# 下一章预告

# 第10章：LLM系统工程化（Ollama / vLLM / 推理服务架构）

你将进入：

- 多用户并发推理
- continuous batching
- GPU调度
- KV cache 管理系统
- 生产级 LLM 服务架构
```

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

