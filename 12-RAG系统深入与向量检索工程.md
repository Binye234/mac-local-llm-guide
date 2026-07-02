# 第12章 RAG系统深入与向量检索工程 —— 让大模型“真正具备外部记忆”



## 本章目标

完成本章后，你应该能够：

- 理解 embedding 的本质计算机制
- 掌握 chunking（文本切分）的工程策略
- 构建一个可运行的本地 RAG 系统（Mac）
- 理解向量检索（ANN）为什么能加速语义搜索
- 理解 Hybrid Search（BM25 + Vector）
- 理解 Rerank 模型在RAG中的关键作用

---

# 1. 为什么需要 RAG？

---

## 1.1 LLM 的根本限制

从第一性原理看：

> LLM 的知识 = 训练参数中的统计压缩

问题：

- ❌ 不更新实时知识
- ❌ 容易“幻觉”
- ❌ 无法访问私有数据

---

## 1.2 RAG 的本质

RAG =

> 用“外部可检索记忆”补足模型知识

> 💡 **一句话理解**：RAG = 开卷考试。模型不再凭记忆答题，而是先翻书（检索相关文档），再根据翻到的内容作答。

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

## 1.3 第一性原理定义

> RAG = “概率模型 + 外部可检索数据库”

---

# 2. Embedding 的本质

---

## 2.1 embedding 是什么？

embedding =

> 将文本映射到高维向量空间

```

text → vector (e ∈ R^d)

```

---

## 2.2 第一性原理

embedding 的目标：

> 让“语义相似”的文本在空间中更接近

---

## 2.3 数学表达

```

sim(a, b) = cos(e_a, e_b)

```

---

## 2.4 为什么能表示语义？

因为：

> Transformer 在训练中学习了“上下文分布结构”

---

# 3. Chunking（文本切分）

---

## 3.1 为什么必须 chunk？

LLM context 有限制：

- 2K / 4K / 8K / 32K tokens

---

## 3.2 chunking 本质

> 把长文本拆成“可检索语义单元”

---

## 3.3 常见策略

### ✔ 固定长度切分

```

每 500 tokens 一块

```

---

### ✔ 语义切分（推荐）

- 按段落
- 按标题
- 按语义边界

---

### ✔ sliding window

```

overlap chunk

```

---

## 3.4 工程经验

| 策略 | 效果 |
|------|------|
| 固定切分 | 简单但粗糙 |
| 语义切分 | 最优 |
| overlap | 防止信息丢失 |

---

# 4. 向量数据库（Vector DB）

---

## 4.1 本质

Vector DB =

> 支持“近似最近邻搜索”的高维索引系统

---

## 4.2 核心问题

暴力搜索：

```

O(n)

```

太慢

---

## 4.3 ANN（Approximate Nearest Neighbor）

```

用近似代替精确搜索

```

---

## 4.4 常见实现

- FAISS（本地最强）
- HNSW（图结构）
- IVF（聚类索引）

---

## 4.5 第一性原理

> 向量检索 = 高维空间的“快速近似排序”

---

# 5. RAG完整流程

---

## 5.1 标准流程

```

Document
↓
Chunking
↓
Embedding
↓
Vector DB
↓
Query embedding
↓
Similarity search
↓
Top-K context
↓
LLM generation

```

---

## 5.2 核心公式

```

argmax similarity(query, doc_i)

````

---

# 6. Mac本地RAG实验（可运行）

---

## 6.1 安装依赖

```bash
pip install faiss-cpu sentence-transformers numpy
````

---

## 6.2 构建向量库

运行这段代码，你会看到 FAISS 创建一个包含 5 个文档的向量索引，然后对输入查询返回最相似的 2 个文档及其相似度分数。

``````python
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

docs = [
    "llama.cpp 是一个轻量级推理引擎",
    "KV Cache 用于加速 transformer 推理",
    "RAG 是检索增强生成方法"
]

embeddings = model.encode(docs)

index = faiss.IndexFlatL2(384)
index.add(np.array(embeddings))
```

---

## 6.3 查询

``````python
query = "什么是KV cache"

q_emb = model.encode([query])

D, I = index.search(np.array(q_emb), k=2)

for i in I[0]:
    print(docs[i])
```

---

# 7. Hybrid Search（混合检索）

---

## 7.1 为什么需要？

向量检索问题：

* ❌ 对精确关键词不敏感

---

## 7.2 BM25（关键词检索）

````
词频 + 文档频率
``````

---

## 7.3 Hybrid Search

````

score = α * vector + β * BM25

```

---

## 7.4 本质

> 语义 + 关键词的融合检索

---

# 8. Rerank（重排序模型🔥）

---

## 8.1 问题

Top-K 召回：

- 有噪声
- 有误差

---

## 8.2 rerank作用

```

query + doc → relevance score

```

---

## 8.3 流程

```

retrieval (fast)
↓
rerank (accurate)
↓
top-N context

```

---

## 8.4 本质

> rerank = “精排模型”

---

# 9. RAG失败的根本原因

---

## 9.1 chunk错误

信息被切断

---

## 9.2 embedding质量差

语义空间不稳定

---

## 9.3 retrieval noise

召回不准

---

## 9.4 context污染

无关内容进入 prompt

---

# 10. RAG系统工程优化

---

## 10.1 优化方向

- chunk优化
- embedding升级
- ANN索引优化
- rerank增强
- prompt压缩

---

## 10.2 最佳实践

| 层 | 优化 |
|----|------|
| chunk | 语义切分 |
| embedding | 专用模型 |
| retrieval | hybrid |
| rerank | cross-encoder |

---

# 11. RAG系统本质总结

---

## 第一性原理

RAG =

```

LLM（概率生成器）
+
Vector DB（语义记忆）
+
Retriever（检索函数）

```

---

## 核心认知

> RAG = 给LLM加“外部可查询记忆系统”

---

# 12. 本章实验（必须做）

---

## 实验1：FAISS本地检索

- 建立 100 条文档
- 做 embedding
- 查询语义相似结果

---

## 实验2：chunk策略对比

- 固定长度
- 语义切分
- overlap

---

## 实验3：hybrid search模拟

- keyword + embedding

---



## 12. RAG 系统评测方法

没有评测，就无法优化。RAG 的核心评测维度如下：

### 12.1 检索质量

| 指标 | 含义 | 计算方法 |
|------|------|---------|
| **Context Precision** | 检索到的文档有多少是相关的 | 相关文档数 / 总检索文档数 |
| **Context Recall** | 所有相关文档中有多少被检索到 | 检索到的相关文档数 / 总相关文档数 |
| **MRR** | 第一个相关结果的排名倒数均值 | 1 / rank_first_relevant 的平均值 |

### 12.2 生成质量

| 指标 | 含义 |
|------|------|
| **Faithfulness（忠实度）** | 模型回答是否基于检索到的文档，而非幻觉 |
| **Answer Relevance** | 回答是否回答了用户的问题 |
| **Answer Correctness** | 回答在事实上是否正确 |

### 12.3 构建简易评测集

```python
eval_data = [
    {
        "question": "什么是 KV Cache？",
        "relevant_docs": ["doc_3.md", "doc_7.md"],
        "expected_answer": "KV Cache 是 Transformer 推理中...",
    },
    # ...
]

def evaluate_retrieval(rag_system, eval_data):
    scores = []
    for item in eval_data:
        retrieved = rag_system.retrieve(item["question"])
        hits = sum(1 for d in retrieved if d in item["relevant_docs"])
        scores.append(hits / len(retrieved))
    return sum(scores) / len(scores)
```

### 13. 高级分块策略

分块方式直接影响检索质量：

```
固定长度切分（500 tokens）：
  [文档1]  [文档2]  [文档3]
  ↑ 实现简单，但可能切断语义连贯的段落

重叠切分（chunk 200, overlap 50）：
  [---chunk1---]
       [---chunk2---]
  ↑ 减少信息丢失，但增加存储

语义切分：
  [段落1]  [段落2]  [段落3]
  ↑ 按自然段落/语义边界切分，质量最高

基于 LLM 的 Agentic Chunking：
  LLM 自动识别文档结构、主题边界
  ↑ 质量最好，但有额外计算成本
```

### 14. 多模态 RAG 展望

RAG 不只是文本检索，现代系统支持多种数据类型：

```
文本 → Embedding 模型 → 向量
图像 → CLIP / SigLIP → 向量
音频 → Whisper → 文本 → Embedding → 向量
代码 → Code Embedding → 向量
```

不同类型的向量可以存入同一个向量数据库，实现**跨模态检索**（如"找一张日落图片，并配上一段描述文字"）。

---


## 本章习题

### 一、选择题

1. RAG 系统中，Embedding 模型的作用是？
   A. 生成最终回答
   B. 将文本转换为向量表示
   C. 存储文档
   D. 重排序结果

2. Hybrid Search（BM25 + Vector）的优势是？
   A. 更快
   B. 同时利用关键词匹配和语义相似度
   C. 使用更少内存
   D. 不需要 Embedding 模型

### 二、填空题

1. ANN（近似最近邻）相比精确搜索的优势是______。
2. RAG 评估中，Faithfulness 衡量的是______。

### 三、动手题

1. 构建一个最小 RAG 系统：用 Sentence-Transformers 生成 Embedding，FAISS 做检索，用本地模型生成回答。测试 3 个不同的问题。
2. 对比 fixed-size chunking（500 tokens）和 overlap chunking（500 tokens，overlap 50）的检索质量差异。

---


## 本章总结

你已经掌握：

- embedding = 语义向量化
- chunking = 信息结构化
- vector DB = 语义索引系统
- ANN = 近似最近邻加速
- rerank = 精排过滤器
- RAG = 外部记忆增强系统

---

# 下一章预告

# 第13章：Agent系统与工具调用（Tool Use & Function Calling）

你将学习：

- LLM如何调用工具
- function calling机制
- ReAct框架
- agent循环结构
- 多工具协同系统
```

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

