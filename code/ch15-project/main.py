"""
本地 LLM 问答系统 —— FastAPI 服务
集成 llama.cpp + RAG + Agent
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="本地 LLM 问答系统", version="1.0.0")


class ChatRequest(BaseModel):
    message: str
    stream: bool = False
    use_rag: bool = False


class ChatResponse(BaseModel):
    response: str
    sources: Optional[List[str]] = None


OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "qwen3:1.7b"


def query_ollama(messages, stream=False):
    """调用 Ollama API"""
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": DEFAULT_MODEL,
                "messages": messages,
                "stream": stream
            },
            timeout=60
        )
        response.raise_for_status()
        return response.json()["message"]["content"]
    except requests.exceptions.ConnectionError:
        raise HTTPException(status_code=503, detail="Ollama 服务未启动")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def get_rag_context(query: str) -> str:
    """模拟 RAG 检索（实际部署需要 FAISS + Embedding）"""
    knowledge_base = {
        "llama.cpp": "llama.cpp 是一个轻量级 C++ 推理引擎",
        "KV Cache": "KV Cache 缓存历史 Key 和 Value 避免重复计算",
        "RAG": "RAG 检索增强生成通过外部知识库增强模型回答",
    }
    for keyword, context in knowledge_base.items():
        if keyword in query:
            return f"[参考信息] {context}"
    return ""


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """聊天接口"""
    logger.info(f"收到请求: {request.message[:50]}...")

    messages = [{"role": "user", "content": request.message}]

    if request.use_rag:
        context = get_rag_context(request.message)
        if context:
            messages = [
                {"role": "system", "content": f"请基于以下信息回答：{context}"},
                {"role": "user", "content": request.message}
            ]

    response = query_ollama(messages)
    return ChatResponse(response=response)


@app.get("/health")
def health():
    """健康检查"""
    try:
        requests.get("http://localhost:11434/api/tags", timeout=5)
        return {"status": "ok", "ollama": "connected"}
    except:
        return {"status": "degraded", "ollama": "disconnected"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
