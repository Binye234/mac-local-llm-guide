import requests


def ask_ollama(messages, temperature=0):
    """调用 Ollama API"""
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen3:1.7b",
            "messages": messages,
            "stream": False,
            "options": {"temperature": temperature}
        }
    )
    return response.json()["message"]["content"]


if __name__ == "__main__":
    question = "小明有 12 个苹果，给了小红 3 个，又买了 5 个，现在有多少个？"

    print("=" * 40)
    print("无 CoT（直接回答）:")
    print("=" * 40)
    answer1 = ask_ollama([{"role": "user", "content": question}])
    print(answer1)

    print("\n" + "=" * 40)
    print("有 CoT（分步推理）:")
    print("=" * 40)
    cot_prompt = question + """
请一步步推理：
1. 初始有 12 个苹果
2. 给了小红 3 个，剩余：
3. 又买了 5 个，现在共有：
"""
    answer2 = ask_ollama([{"role": "user", "content": cot_prompt}])
    print(answer2)
