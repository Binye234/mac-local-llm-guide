"""
FAISS 向量库构建 + 语义检索示例
"""
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


def build_vector_store(docs):
    """构建 FAISS 向量索引"""
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = model.encode(docs)
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype(np.float32))
    return index, model


def search(index, model, query, docs, k=2):
    """检索最相似的文档"""
    query_embedding = model.encode([query])
    distances, indices = index.search(query_embedding.astype(np.float32), k)
    print(f"查询: {query}")
    print(f"检索到 {k} 个结果:")
    for i, idx in enumerate(indices[0]):
        print(f"  {i+1}. [{distances[0][i]:.4f}] {docs[idx]}")
    return [docs[idx] for idx in indices[0]]


if __name__ == "__main__":
    # 示例文档库
    docs = [
        "llama.cpp 是一个轻量级推理引擎，支持 CPU 和 GPU 推理",
        "KV Cache 用于加速 Transformer 推理，避免重复计算",
        "RAG（检索增强生成）通过外部知识库增强模型回答",
        "Quantization 将模型权重从 FP16 压缩为 INT4 以减少内存",
        "FlashAttention 通过 tiling 技术加速 Attention 计算",
    ]

    index, model = build_vector_store(docs)
    print(f"向量索引构建完成，维度: {index.d}")
    print(f"文档数: {index.ntotal}")

    query = "如何加速大模型推理？"
    results = search(index, model, query, docs, k=2)
