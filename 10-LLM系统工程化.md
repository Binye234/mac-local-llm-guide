# 第10章 LLM系统工程化 —— 从单机推理到生产级服务架构



## 本章目标

完成本章后，你应该能够：

- 理解为什么“单机跑模型”和“生产可用”之间差了一个数量级
- 理解 vLLM / Ollama 这类推理框架在做什么工程优化
- 理解 Continuous Batching（连续批处理）
- 理解 KV Cache 在多用户场景下的调度方式
- 理解 LLM Serving 的核心架构（Scheduler / Worker / Cache）
- 建立“LLM = 高并发状态机系统”的工程认知

---

# 1. 从 llama.cpp 到生产系统的差距

你已经掌握：

- 单请求推理（llama.cpp）
- KV Cache
- decode loop
- sampling
- Transformer执行机制

但现实生产系统是：

> 同时服务 1000+ 用户 + 低延迟 + 高吞吐

---

## 核心矛盾

```

单请求优化 ≠ 多请求优化

```

---

## 三个关键问题

| 问题 | 本质 |
|------|------|
| 多用户并发 | 如何共享 GPU |
| 延迟控制 | 如何避免排队 |
| 吞吐最大化 | 如何批量计算 |

---

# 2. LLM Serving 的本质模型

---

## 2.1 第一性原理

LLM 服务本质是：

> 一个“不断接收 token request 的调度系统”

> 💡 **一句话理解**：生产环境的 LLM 服务 = 餐厅厨房。请求像订单一样进来，调度系统决定谁先做、谁拼单（batching）、谁用哪个锅（GPU）。

```

Request → Scheduler → GPU Worker → KV Cache → Output

```

---

## 2.2 状态机扩展

单用户：

```

state(t) → model → state(t+1)

```

多用户：

```

S1(t), S2(t), S3(t)
↓
共享 model
↓
并行/批处理执行

```

---

# 3. Continuous Batching（核心革命🔥）

---

## 3.1 传统 batching 问题

```

Batch = 固定大小

```

问题：

- 等人凑 batch（延迟高）
- GPU利用率不稳定

---

## 3.2 Continuous Batching

核心思想：

> 不等 batch 结束，动态插入新请求

---

## 3.3 执行方式

```

t0: user A,B,C
t1: A finished → D加入
t2: B,C,D
t3: E加入

```

---

## 3.4 本质

> GPU 始终保持“满负载矩阵计算”

---

## 3.5 效果

| 指标 | 改进 |
|------|------|
| GPU利用率 | ↑↑↑ |
| 吞吐 | ↑↑ |
| 延迟 | ↓ |

---

# 4. KV Cache 在多用户系统中的问题

---

## 4.1 单用户

```

1 KV Cache

```

---

## 4.2 多用户

```

N users → N KV Cache

```

问题：

- 显存爆炸
- 内存碎片化

---

## 4.3 解决方案：Paged KV Cache

类似操作系统：

```

KV Cache → 分页管理

```

---

## 4.4 vLLM 的核心创新

> PagedAttention

特点：

- KV 按 block 存储
- 动态分配
- 避免碎片

---

## 4.5 本质

> KV Cache = GPU上的“虚拟内存系统”

---

# 5. vLLM 架构拆解

---

## 5.1 三大组件

```

Scheduler
Worker
KV Cache Manager

```

---

## 5.2 Scheduler（调度器）

负责：

- 请求排序
- batch 组合
- token step 调度

---

## 5.3 Worker（执行单元）

负责：

- forward pass
- attention
- sampling

---

## 5.4 KV Cache Manager

负责：

- 分配 block
- 回收 memory
- 管理分页

---

# 6. Ollama vs vLLM vs llama.cpp

---

## 6.1 llama.cpp

- 单机推理
- CPU/Metal
- 极简设计

---

## 6.2 Ollama

- 封装 llama.cpp
- 提供 API
- 简化部署

---

## 6.3 vLLM

- 生产级 serving
- GPU optimized
- continuous batching
- paged attention

---

## 对比表

| 系统 | 定位 | 并发能力 |
|------|------|----------|
| llama.cpp | 本地推理 | 低 |
| Ollama | 本地服务 | 中 |
| vLLM | 生产服务 | 高 |

---

# 7. LLM 请求生命周期（生产视角）

---

## 7.1 全流程

```

HTTP Request
↓
API Gateway
↓
Scheduler
↓
Batch Formation
↓
GPU Execution
↓
KV Cache Update
↓
Token Stream Output

```

---

## 7.2 Streaming 输出

```

token 1 → client
token 2 → client
token 3 → client

```

---

# 8. GPU 利用率优化核心逻辑

---

## 8.1 GPU 空闲原因

- batch 太小
- request 不齐
- memory wait

---

## 8.2 优化目标

> 让 GPU 永远在做矩阵乘法

---

## 8.3 方法

- continuous batching
- KV cache reuse
- kernel fusion
- flash attention

---

# 9. Speculative + Batch 结合

---

## 9.1 双层优化

```

Batching + Speculative decoding

````

---

## 9.2 效果

- 更高吞吐
- 更低 latency
- 更高 GPU utilization

---

# 10. LLM Serving 的瓶颈模型

---

## 10.1 三大瓶颈

### 1. GPU compute

---

### 2. Memory bandwidth

KV cache bottleneck

---

### 3. Scheduler overhead

request management

---

# 11. 系统级优化思维

---

## 11.1 核心思想

> LLM serving = 操作系统 + GPU调度器

---

## 11.2 类比 OS

| OS概念 | LLM系统 |
|--------|--------|
| process | request |
| memory | KV cache |
| scheduler | batch scheduler |
| page | KV block |

---

# 12. 本章实验（建议实践）

---

## 实验1：Ollama API 并发测试

```python
asyncio + requests
``````

观察：

- latency变化
- 排队现象

---

## 实验2：模拟 batching 效果

对比：

- 单请求
- 并发请求

---

## 实验3：KV cache 影响

长对话 vs 短对话

---



## 12. 推理性能关键指标

量化 LLM 服务性能的三个核心指标：

| 指标 | 全称 | 含义 | 理想值 |
|------|------|------|--------|
| **TTFT** | Time to First Token | 用户发起请求到收到第一个 token 的延迟 | < 500ms |
| **TPOT** | Time Per Output Token | 生成每个 token 的平均耗时 | < 50ms |
| **ITL** | Inter-Token Latency | token 之间的间隔时间（通常 = TPOT） | 稳定无抖动 |

### 影响这些指标的因素

```
TTFT = Prefill Time（Prompt 处理时间）
     ≈ prompt_length × 单 token 计算时间

TPOT = Decode Time（逐 token 生成时间）
     ≈ 单次 Transformer 前向传播时间
     ≈ 显存带宽瓶颈
```

### 在 llama.cpp 中查看这些指标

```bash
./main -m model.gguf -p "请写一篇 500 字的文章" -n 512
# 输出中会显示：
# - prompt tokens: 15 =    XX ms / XX tokens
# - generated tokens: 512 = XX ms / XX tokens
```

### 13. Prefix Caching：前缀缓存

当多个请求共享相同的系统提示词或对话历史时：

```
请求1: [System Prompt] + "今天天气怎么样？"
请求2: [System Prompt] + "明天会下雨吗？"
                  ↑
           共享的 KV Cache
```

- vLLM 和 Ollama（0.5+）支持 automatic prefix caching
- 相同前缀的计算结果自动复用，可节省 30~70% 的首 token 延迟
- 在长对话、RAG 场景中效果显著

---


## 本章习题

### 一、选择题

1. Continuous Batching 解决了什么问题？
   A. 模型推理速度慢
   B. GPU 利用率低（传统批处理必须等所有请求完成）
   C. 模型精度不足
   D. 内存不足

2. 以下哪个指标衡量"从发送请求到收到第一个 token"的延迟？
   A. TPOT
   B. TTFT
   C. ITL
   D. TPS

### 二、填空题

1. vLLM 的核心创新______通过类似分页的方式管理 KV Cache。
2. Prefix Caching 节省计算量的前提是不同请求共享______。

### 三、动手题

1. 用 Python 写一个脚本，向 Ollama API 同时发送 10 个请求，计算总耗时。对比同步和异步两种方式的性能差异。

---


## 本章总结

你现在已经理解：

- LLM serving 是调度系统，不是单模型运行
- continuous batching 是吞吐核心
- KV cache 是“GPU内存系统”
- vLLM 是生产级优化代表
- LLM = 高并发状态机系统

---

# 下一章预告

# 第11章：LLM完整系统设计（从0到API服务）

你将进入：

- API网关设计
- 多模型路由
- embedding + RAG系统
- 向量数据库
- 企业级LLM架构设计
````

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

