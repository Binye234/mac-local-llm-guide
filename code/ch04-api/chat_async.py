import asyncio
from openai import AsyncOpenAI

client = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


async def ask(question: str) -> str:
    """异步调用单个问答"""
    response = await client.chat.completions.create(
        model="qwen3:1.7b",
        messages=[{"role": "user", "content": question}]
    )
    return response.choices[0].message.content


async def main():
    """并发发送多个请求"""
    questions = [
        "什么是 Transformer？",
        "Python 的 GIL 是什么？",
        "解释一下 KV Cache"
    ]
    tasks = [ask(q) for q in questions]
    results = await asyncio.gather(*tasks)
    for q, a in zip(questions, results):
        print(f"Q: {q}\nA: {a}\n")


if __name__ == "__main__":
    asyncio.run(main())
