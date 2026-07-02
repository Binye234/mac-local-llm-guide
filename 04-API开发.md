# 第4章 API开发 —— 让你的本地模型变成“可编程服务”

## 本章目标

完成本章后，你应该能够：

- 理解什么是 LLM API
- 用 Python 调用本地 Ollama 模型
- 实现一个最简单的聊天程序
- 理解“流式输出（streaming）”
- 知道 ChatGPT 类产品的本质结构

---

## 1. 为什么必须学 API？

到目前为止，你是这样用模型的：


```
bash
ollama run qwen3:1.7b
```



这是：

> 人工交互模式（CLI）

但真实世界中：

- ChatGPT
- Claude
- Copilot
- 各类 AI 应用

都不是这样用模型的。

它们是：

> **通过 API 调用模型**

---

## 2. 什么是 API（用最简单理解）

API = 程序调用接口

> 💡 **一句话理解**：API 就是"一个程序的电话号码"——你按格式发出请求、对方返回结果，不用关心对方内部怎么工作的。

可以理解为：

text
你（程序）
  ↓
发送请求
  ↓
模型服务
  ↓
返回结果


在 Ollama 中：


```
text
http://localhost:11434
```



就是你的本地 API 服务。

---

## 3. 启动 Ollama API 服务

如果你已经运行过：


```
bash
ollama serve
```



说明 API 已经在运行。

默认地址：


```
text
http://localhost:11434
```



---

## 4. 第一个 API 请求（curl）

### 4.1 测试接口是否正常


```
bash
curl http://localhost:11434/api/tags
```



你会看到模型列表 JSON。

### 4.2 发送对话请求


```
bash
curl http://localhost:11434/api/generate -d '{
  "model": "qwen3:1.7b",
  "prompt": "你好"
}'
```



### 4.3 你会看到

类似输出：


```
json
{
  "response": "你好！有什么可以帮你的吗？"
}
```



---

## 5. Python 调用 Ollama

现在进入真正开发。

### 5.1 安装依赖


```
bash
pip3 install requests
```



### 5.2 创建文件


```
bash
touch chat.py
```



### 5.3 最简单 Python 调用


```
python
import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen3:1.7b",
    "prompt": "你好"
}

res = requests.post(url, json=data)

print(res.json()["response"])
```



### 5.4 运行


```
bash
python3 chat.py

```


输出：

text
你好！有什么可以帮你的？


---

## 6. 做一个“真正的聊天程序”

现在升级。

### 6.1 支持多轮输入


```
python
import requests

url = "http://localhost:11434/api/generate"

while True:
    user_input = input("你：")

    if user_input == "exit":
        break

    data = {
        "model": "qwen3:1.7b",
        "prompt": user_input
    }

    res = requests.post(url, json=data)
    print("AI:", res.json()["response"])
```



### 6.2 运行效果

text
你：你好
AI：你好！

你：你是谁
AI：我是一个AI模型


---

## 7. Streaming（流式输出）

真实 ChatGPT 是一边生成一边输出的。

### 7.1 开启流式模式


```
python
import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen3:1.7b",
    "prompt": "写一首诗",
    "stream": True
}

res = requests.post(url, json=data, stream=True)

for line in res.iter_lines():
    if line:
        print(line.decode("utf-8"))
```



### 7.2 你会看到

逐步输出 Token：

text
风
吹
过
山
林


---

## 8. ChatGPT 的本质结构

你现在已经可以理解：

text
前端 UI（ChatGPT界面）
        ↓
API（HTTP请求）
        ↓
模型推理服务（Ollama）
        ↓
LLM（Qwen/Llama）
        ↓
Token生成


---

## 9. 一个真正“AI应用”的最小结构

你现在已经拥有：

- 模型（Ollama）
- API（HTTP）
- 客户端（Python）

完整结构：

text
chat.py
   ↓
HTTP API
   ↓
Ollama
   ↓
LLM


---



## 9. 进阶：错误处理与生产级 API 调用

真实环境中，API 调用可能因网络、负载、模型等因素失败。以下是建议的健壮调用模式：

### 9.1 重试机制

运行这段代码，你会看到模型回答正常输出；如果故意断开网络，它会自动重试 3 次并打印每次的失败信息。

```python
import time
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def chat_with_retry(messages, max_retries=3, delay=1):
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

print(chat_with_retry([{"role": "user", "content": "你好"}]))
```

### 9.2 异步并发调用

当需要同时处理多个请求时，异步比同步快数倍：

```python
import asyncio
from openai import AsyncOpenAI

client = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

async def ask(question: str) -> str:
    response = await client.chat.completions.create(
        model="qwen3:1.7b",
        messages=[{"role": "user", "content": question}]
    )
    return response.choices[0].message.content

async def main():
    questions = ["什么是 Transformer？", "Python 的 GIL 是什么？", "解释一下 KV Cache"]
    tasks = [ask(q) for q in questions]
    results = await asyncio.gather(*tasks)
    for q, a in zip(questions, results):
        print(f"Q: {q}\nA: {a}\n")

asyncio.run(main())
```

> **关键理解**：异步可以并发处理多个请求，显著提升吞吐量，适合需要同时调用模型的场景。

---

## 10. 常见问题

### Q1：连接失败？

检查：


```
bash
ollama serve
```



是否运行。

### Q2：返回为空？

模型是否下载：


```
bash
ollama list
```



### Q3：很慢？

原因：

- CPU推理
- 模型太大

建议：

👉 用 1B 模型

---

## 11. 本章实验

必须完成：

### 1. curl请求成功


```
bash
curl http://localhost:11434/api/tags
```


### 2. Python调用成功

输出一句 AI 回复

### 3. 写一个循环聊天程序

支持 exit 退出

### 4. 开启 streaming

看到逐字输出

---

## 12. 本章总结

你现在已经完成：

- 理解 API 概念
- 会用 curl 调用模型
- 会用 Python 调用模型
- 能写一个简单聊天机器人
- 理解 ChatGPT 的基本架构

---

# 下一章预告

# 第5章：Prompt工程

你将学会：

- 如何控制模型行为
- System Prompt 的作用
- 如何让模型稳定输出 JSON
- 为什么同一个模型会“性格不同”

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

