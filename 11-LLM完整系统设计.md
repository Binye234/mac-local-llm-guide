# 第11章 LLM完整系统设计 —— 从模型到可用产品的全链路架构



## 本章目标

完成本章后，你应该能够：

- 理解一个“可上线的LLM系统”由哪些组件构成
- 设计 API + 推理 + RAG + 向量数据库的完整链路
- 理解 LLM 应用为什么不仅仅是“调用模型”
- 掌握多模型路由与降级策略
- 建立企业级 LLM 架构的第一性原理视角

---

# 1. 为什么“会用模型” ≠ “能做系统”

你目前已经掌握：

- llama.cpp 本地推理
- Ollama API 服务
- KV Cache / Attention / 量化
- vLLM 并发架构
- Prompt Engineering

但现实系统是：

> 一个可扩展、可控、可观测、可降级的 AI 服务体系

---

## 核心差距

| 能力 | 单模型调用 | 生产系统 |
|------|------------|----------|
| 推理 | ✔ | ✔ |
| 并发 | ❌ | ✔ |
| 可控性 | ❌ | ✔ |
| 知识更新 | ❌ | ✔ |
| 稳定性 | ❌ | ✔ |

---

# 2. 第一性原理：LLM系统本质是什么？

---

## 2.1 抽象模型

LLM系统本质：

> 一个“概率模型 + 外部知识系统 + 调度系统”的组合体

> 💡 **一句话理解**：LLM 系统 = 大脑（模型）+ 书柜（RAG）+ 管家（调度器）。大脑负责思考，书柜负责查资料，管家负责安排工作顺序。

```

User Query
↓
Router
↓
LLM / RAG / Tools
↓
Response Composer
↓
User

```

---

## 2.2 三大核心子系统

| 子系统 | 作用 |
|--------|------|
| 推理系统 | 生成 token |
| 知识系统 | 提供外部信息 |
| 调度系统 | 控制请求流 |

---

# 3. 典型LLM系统架构

---

## 3.1 全链路结构

```

```
      ┌──────────────┐
      │  API Gateway │
      └──────┬───────┘
             ↓
    ┌─────────────────┐
    │ Request Router  │
    └──────┬──────────┘
   ┌────────┴─────────┐
   ↓                  ↓
```

┌────────────┐   ┌────────────┐
│  LLM Model │   │   RAG      │
│ (vLLM/Ollama)│  │ Retrieval  │
└──────┬─────┘   └─────┬──────┘
↓                ↓
┌──────────┐   ┌────────────┐
│ KV Cache │   │ Vector DB  │
└──────────┘   └────────────┘
↓                ↓
└──────┬────────┘
↓
Response Composer
↓
User

```

---

# 4. API Gateway 层（系统入口）

---

## 4.1 职责

- 鉴权（API Key）
- 限流（Rate Limit）
- 日志记录
- 请求路由

---

## 4.2 第一性原理

> API Gateway = 系统的“神经入口”

---

## 4.3 常见设计

- Nginx
- Kong
- FastAPI Gateway

---

# 5. Request Router（核心决策层）

---

## 5.1 为什么需要 Router？

不同请求需要不同模型：

| 请求类型 | 模型 |
|----------|------|
| 简单问答 | 小模型 |
| 代码生成 | 中模型 |
| 推理任务 | 大模型 |
| 知识问答 | RAG |

---

## 5.2 路由逻辑

```

if simple:
use small model
elif factual:
use RAG
else:
use large model

```

---

## 5.3 第一性原理

> Router = 成本与质量的最优控制器

---

# 6. LLM推理层（Model Serving）

---

## 6.1 可选后端

| 系统 | 特点 |
|------|------|
| llama.cpp | 本地轻量 |
| Ollama | 易用封装 |
| vLLM | 高性能并发 |

---

## 6.2 推理职责

- KV Cache 管理
- Token generation
- Sampling
- Batch inference

---

# 7. RAG系统（Retrieval-Augmented Generation）

---

## 7.1 为什么需要 RAG？

LLM 问题：

> 参数 ≠ 最新知识

---

## 7.2 RAG 本质

```

User Query
↓
Embedding
↓
Vector Search
↓
Context Injection
↓
LLM

```

---

## 7.3 第一性原理

> RAG = “外部记忆系统”

---

# 8. 向量数据库（Vector DB）

---

## 8.1 核心作用

存储：

- 文档 embedding
- 语义向量

---

## 8.2 常见系统

- FAISS（本地）
- Milvus
- Pinecone
- Weaviate

---

## 8.3 相似度搜索

```

cosine similarity
dot product
L2 distance

```

---

# 9. Response Composer（结果融合层）

---

## 9.1 作用

将：

- LLM输出
- RAG结果
- Tools输出

融合为最终回答

---

## 9.2 示例

```

LLM answer + retrieved docs + tool result
→ final response

```

---

# 10. 多模型系统（Multi-Model Architecture）

---

## 10.1 为什么需要多个模型？

因为：

> 不同任务成本不同

---

## 10.2 架构

```

Small Model → fast tasks
Medium Model → general tasks
Large Model → complex reasoning

```

---

## 10.3 成本优化

| 模型 | 成本 | 质量 |
|------|------|------|
| 小模型 | 低 | 中 |
| 大模型 | 高 | 高 |

---

# 11. 工程关键问题

---

## 11.1 延迟控制

- KV cache reuse
- batching
- model routing

---

## 11.2 可用性

- fallback model
- retry机制

---

## 11.3 可扩展性

- stateless API
- horizontal scaling

---

# 12. LLM系统 = 计算 + 检索 + 调度

---

## 12.1 第一性原理总结

```

LLM系统 =
probabilistic model

* external memory (RAG)
* scheduling system

```

---

# 13. 本章实验（强烈建议）

---

## 实验1：搭建最小RAG系统

流程：

```

文本 → embedding → FAISS → query → LLM

```

---

## 实验2：简单Router

根据关键词选择模型：

- math → large model
- chat → small model

---

## 实验3：Ollama + API Gateway

构建：

- FastAPI
- 多模型调用

---



## 13. 可观测性：LLM 系统的"仪表盘"

生产级 LLM 系统必须能回答三个问题：

1. **系统健康吗？** → 延迟、错误率、吞吐量
2. **模型表现好吗？** → 响应质量、幻觉率、用户满意度
3. **哪里出了问题？** → 请求链路追踪、日志排查

### 13.1 关键监控指标

```
请求层面：
  - 请求量（RPM / TPM）
  - P50 / P95 / P99 响应延迟
  - 错误率（超时/空回复/格式错误）
  - Token 使用量统计

模型层面：
  - 生成长度分布
  - 重复生成率
  - 拒绝率（安全过滤触发次数）
```

### 13.2 降级与熔断策略

当推理服务不可用时，系统需要优雅降级：

```python
class LLMRouter:
    async def chat(self, request):
        try:
            # 主模型
            return await self.primary_model(request)
        except OverloadedError:
            # 降级到小模型
            return await self.fallback_model(request)
        except TimeoutError:
            # 缓存命中的话返回缓存
            cached = await self.cache.get(request.query)
            if cached: return cached
            # 否则返回友好提示
            return "服务暂时繁忙，请稍后再试"
```

### 13.3 成本评估

不同架构的长期运行成本差异巨大：

| 方案 | 初始投入 | 月运行成本 | 适合场景 |
|------|---------|-----------|---------|
| Ollama（Mac 本地） | 0 | 电费~30 元 | 个人/小团队 |
| vLLM（单 GPU 云） | 0 | ~2000 元 | 生产测试 |
| API 调用（商业） | 0 | 按量付费 | 快速原型 |
| 自建 GPU 集群 | 50w+ | ~5000 元 | 大规模生产 |

---


## 本章习题

### 一、选择题

1. LLM 系统中 API Gateway 的主要作用是？
   A. 运行模型推理
   B. 统一入口、路由、限流、鉴权
   C. 存储对话历史
   D. 向量检索

2. 以下哪个不是 LLM 系统可观测性的关键指标？
   A. P99 延迟
   B. 错误率
   C. 模型参数量
   D. Token 使用量

### 二、填空题

1. LLM 系统的降级策略指当主模型不可用时，回退到______或______。
2. 大规模生产系统中，推荐使用______作为主推理引擎，比 Ollama 的单机方案吞吐量更高。

### 三、动手题

1. 画出一个 LLM 系统架构图（API Gateway → Router → Cache → RAG → Inference），标注每个组件的作用。

---


## 本章总结

你现在已经理解：

- LLM系统不是“模型”，是“系统工程”
- API Gateway 是入口
- Router 是决策核心
- RAG 是外部记忆系统
- Vector DB 是语义存储层
- vLLM/Ollama 是推理执行层

---

# 下一章预告

# 第12章：RAG系统深入与向量检索工程

你将学习：

- embedding模型原理
- chunking策略
- 向量召回优化
- hybrid search（BM25 + vector）
- rerank模型
```

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

