import requests

def chat(question):
    """调用 Ollama API 发送聊天请求（非流式）"""
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen3:1.7b",
            "messages": [{"role": "user", "content": question}],
            "stream": False
        }
    )
    return response.json()["message"]["content"]


def chat_stream(question):
    """流式输出，逐字打印"""
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen3:1.7b",
            "messages": [{"role": "user", "content": question}],
            "stream": True
        },
        stream=True
    )
    for line in response.iter_lines():
        if line:
            import json
            chunk = json.loads(line)
            content = chunk.get("message", {}).get("content", "")
            if content:
                print(content, end="", flush=True)
    print()


if __name__ == "__main__":
    # 基础调用
    answer = chat("什么是 Transformer？")
    print(f"回答: {answer}")

    print("\n--- 流式输出 ---")
    chat_stream("用一句话解释 KV Cache")
