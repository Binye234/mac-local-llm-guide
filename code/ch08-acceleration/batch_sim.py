import time
import asyncio
import requests


def sync_request(question):
    """同步请求模拟"""
    start = time.time()
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen3:1.7b",
            "messages": [{"role": "user", "content": question}],
            "stream": False
        }
    )
    elapsed = time.time() - start
    return elapsed, response.json()["message"]["content"]


async def async_request(question):
    """异步请求模拟"""
    import aiohttp
    start = time.time()
    async with aiohttp.ClientSession() as session:
        async with session.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "qwen3:1.7b",
                "messages": [{"role": "user", "content": question}],
                "stream": False
            }
        ) as resp:
            data = await resp.json()
    elapsed = time.time() - start
    return elapsed, data["message"]["content"]


def test_sync(count=5):
    """同步发送多个请求，测量总耗时"""
    questions = [f"问题 {i+1}: 什么是大模型？" for i in range(count)]
    print(f"同步发送 {count} 个请求...")
    start = time.time()
    for q in questions:
        elapsed, answer = sync_request(q)
        print(f"  耗时: {elapsed:.2f}s")
    total = time.time() - start
    print(f"总耗时: {total:.2f}s, 平均: {total/count:.2f}s")


async def test_async(count=5):
    """异步并发发送多个请求"""
    questions = [f"问题 {i+1}: 什么是大模型？" for i in range(count)]
    print(f"异步并发发送 {count} 个请求...")
    start = time.time()
    tasks = [async_request(q) for q in questions]
    results = await asyncio.gather(*tasks)
    for i, (elapsed, answer) in enumerate(results):
        print(f"  请求 {i+1} 耗时: {elapsed:.2f}s")
    total = time.time() - start
    print(f"总耗时: {total:.2f}s, 平均: {total/count:.2f}s")


if __name__ == "__main__":
    # 小批量测试（避免 OOM）
    test_sync(3)
    print()
    asyncio.run(test_async(3))
