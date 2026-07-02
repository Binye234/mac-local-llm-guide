import time
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def chat_with_retry(messages, max_retries=3, delay=1):
    """带重试机制的聊天调用（指数退避）"""
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model="qwen3:1.7b",
                messages=messages
            )
            return response.choices[0].message.content
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"第 {attempt + 1} 次失败: {e}，{delay} 秒后重试...")
                time.sleep(delay)
                delay *= 2  # 指数退避
            else:
                raise e  # 最后一次失败则向上抛出


if __name__ == "__main__":
    result = chat_with_retry([{"role": "user", "content": "你好"}])
    print(result)
