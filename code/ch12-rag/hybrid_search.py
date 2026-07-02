"""
BM25 + Vector 混合搜索示例
关键词匹配（BM25）与语义检索（向量）的组合
"""
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from collections import Counter
import math


def bm25_score(query, doc, docs):
    """简化的 BM25 评分"""
    query_terms = query.lower().split()
    doc_terms = doc.lower().split()
    doc_len = len(doc_terms)
    avg_doc_len = sum(len(d.split()) for d in docs) / len(docs)
    k1, b = 1.5, 0.75

    score = 0
    for term in query_terms:
        tf = doc_terms.count(term)
        df = sum(1 for d in docs if term in d.lower())
        if df == 0:
            continue
        idf = math.log((len(docs) - df + 0.5) / (df + 0.5) + 1.0)
        score += idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * doc_len / avg_doc_len))
    return score


def hybrid_search(query, docs, index, model, alpha=0.5, k=3):
    """混合搜索：BM25 + Vector"""
    # 向量相似度
    query_embedding = model.encode([query])
    distances, indices = index.search(query_embedding.astype(np.float32), len(docs))
    # 转相似度分数（L2 越小越相似）
    vec_scores = {idx: 1.0 / (1.0 + distances[0][i]) for i, idx in enumerate(indices[0])}

    # BM25 分数（归一化）
    bm25_scores_raw = [bm25_score(query, doc, docs) for doc in docs]
    max_bm25 = max(bm25_scores_raw) if max(bm25_scores_raw) > 0 else 1
    bm25_scores = {i: s / max_bm25 for i, s in enumerate(bm25_scores_raw)}

    # 混合
    final_scores = {}
    for i in range(len(docs)):
        final_scores[i] = alpha * vec_scores.get(i, 0) + (1 - alpha) * bm25_scores.get(i, 0)

    ranked = sorted(final_scores.items(), key=lambda x: x[1], reverse=True)[:k]
    return ranked


if __name__ == "__main__":
    docs = [
        "llama.cpp 是一个轻量级的 C++ 推理引擎",
        "KV Cache 通过缓存避免重复计算",
        "RAG 检索增强生成使用外部知识库",
        "量化可以将模型压缩到原来四分之一大小",
        "FlashAttention 优化了 GPU 显存访问",
    ]

    model_sentence = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = model_sentence.encode(docs)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings.astype(np.float32))

    query = "如何加速模型推理"
    results = hybrid_search(query, docs, index, model_sentence, alpha=0.5, k=3)

    print(f"查询: {query}")
    print("混合检索结果:")
    for idx, score in results:
        print(f"  [{score:.4f}] {docs[idx]}")
