# 第3章 Ollama部署 —— 运行你的第一个本地大模型

## 本章目标

完成本章后，你应该能够：

- 理解 Ollama 在整个 LLM 体系中的位置
- 在 Mac 上成功运行第一个模型
- 学会下载、切换、删除模型
- 理解模型文件是如何被加载的
- 知道“聊天”本质上发生了什么

---

## 1. 你现在处在整个系统的哪里？

在上一章，你搭好了环境。

现在是关键一步：

> **让模型真正“动起来”**

整个结构是：

text
用户
  ↓
Ollama（管理器）
  ↓
llama.cpp（推理引擎）
  ↓
GGUF模型文件
  ↓
CPU / GPU计算
  ↓
输出Token


注意：

> Ollama 不是模型
> Ollama 是“启动模型的人”

> 💡 **一句话理解**：Ollama = 模型管家。你告诉它要哪个模型，它负责下载、启动、管理内存，就像 Docker 管理容器一样。

---

## 2. 为什么用 Ollama？

如果不用 Ollama，你需要：

- 下载模型
- 转换格式（GGUF）
- 编译 llama.cpp
- 写推理代码
- 管理 GPU / CPU 调度

对新手来说几乎不可用。

Ollama 做了三件事：

### ① 一键运行模型


```
bash
ollama run qwen3:1.7b
```



### ② 自动下载模型

不用手动找文件。

### ③ 自动管理推理框架

底层自动调用 llama.cpp。

---

## 3. 安装 Ollama（如果你已经装过可跳过）


```
bash
brew install ollama
```



验证：


```
bash
ollama --version
```



---

## 4. 运行第一个模型

### 4.1 启动模型


```
bash
ollama run qwen3:1.7b
```



如果第一次运行，会自动下载。

### 4.2 第一次对话

输入：

text
你好


模型输出：

text
你好！有什么可以帮你的吗？


### 4.3 再问几个问题

建议测试：

text
你是谁？


text
你是如何工作的？


text
2+2等于多少？


---

## 5. 发生了什么？

当你输入：

text
你好


系统内部发生：

text
你好
  ↓
Tokenizer
  ↓
Token ID
  ↓
模型计算
  ↓
预测下一个Token
  ↓
再预测
  ↓
再预测
  ↓
生成完整句子


重点：

> 模型不是一次生成一句话
> 而是一个 Token 一个 Token 生成

---

## 6. 查看已下载模型


```
bash
ollama list
```



你会看到：


```
text
NAME            SIZE
qwen3:1.7b      1.4GB
```



---

## 7. 删除模型（释放空间）


```
bash
ollama rm qwen3:1.7b
```



---

## 8. 下载其他模型

### 8.1 小模型（推荐）


```
bash
ollama run gemma3:1b
```



### 8.2 更强模型


```
bash
ollama run llama3
```



---

## 9. 模型存在哪里？

查看目录：


```
bash
ls ~/.ollama
```



你会看到：


```
text
models/
blobs/
manifests/
```



### 9.1 blobs

存储：

> 模型参数数据块

### 9.2 manifests

存储：

> 模型结构描述

### 9.3 models

逻辑引用

---

## 10. 内存为什么会占用这么多？

模型加载过程：

text
磁盘（GGUF）
   ↓
加载到内存
   ↓
CPU/GPU计算


所以：

> 模型大小 ≈ 内存占用

例如：

| 模型 | 内存 |
| :--- | :--- |
| 1B | ~1-2GB |
| 3B | ~3-6GB |
| 7B | ~6-12GB |

---

## 11. Ollama serve（后台模式）

如果你想让模型变成服务：


```
bash
ollama serve
```

终止服务：

```
温和终止（推荐，允许优雅退出）
pkill ollama
或指定 SIGTERM
killall ollama

如果上述无效，强制杀掉
pkill -9 ollama
```


然后它会监听：


```
text
http://localhost:11434
```



---

## 12. HTTP API 测试

### 12.1 获取模型列表


```
bash
curl http://localhost:11434/api/tags
```



### 12.2 发送请求


```
bash
curl http://localhost:11434/api/generate -d '{
  "model": "qwen3:1.7b",
  "prompt": "你好"
}'
```



---

## 13. 本章实验

必须完成以下 5 项：

### 1. 成功运行模型


```
bash
ollama run qwen3:1.7b
```



### 2. 连续对话

至少问 5 个问题

### 3. 查看模型列表


```
bash
ollama list
```



### 4. 删除一个模型


```
bash
ollama rm gemma3:1b

```


### 5. API调用成功


```
curl 返回 JSON
```


---



## 13. Modelfile：自定义模型行为

Ollama 允许通过 **Modelfile** 自定义模型的系统提示词、参数模板等——类似 Dockerfile 的"模型版本控制"。

### 创建 Modelfile

```dockerfile
FROM qwen3:1.7b

# 设置系统级系统提示词
SYSTEM """你是一个专业的 Python 编程助手，用中文回答。回答需包含代码示例。"""

# 调整推理参数
PARAMETER temperature 0.3
PARAMETER top_p 0.9
```

### 构建并运行自定义模型

```bash
ollama create my-coder -f ./Modelfile
ollama run my-coder
```

### 查看已创建的模型

```bash
ollama list
```

> **关键理解**：Modelfile 不改变模型权重，只改变模型的"行为配置"。相当于给模型戴上一个"角色面具"。

---

> ⚠️ **常见误解**：模型系列越新越好。
> 事实：新模型（如 Qwen3）在老硬件上可能不如旧模型（如 Llama 3.2）流畅。选择模型时，优先考虑"你的 Mac 能流畅运行的版本"而非盲目追新。

## 13.2 主流模型系列对比

不同模型系列在设计目标上各有侧重：

| 模型系列 | 特点 | 适合场景 | 推荐本地版本 |
|----------|------|---------|-------------|
| **Qwen（通义千问）** | 中文能力极强，多语言均衡 | 中文对话、代码、通用场景 | Qwen3-1.7B / 4B |
| **Llama 3** | 英文最强，开源生态最活跃 | 英文任务、微调、研究 | Llama 3.2-1B / 3B |
| **DeepSeek** | 数学/推理能力突出，MoE 架构 | 编程、数学推理 | DeepSeek-R1-1.5B |
| **Mistral** | 参数效率高，速度快 | 对话、英文任务 | Mistral-7B |
| **Phi（Microsoft）** | 小模型表现惊人 | 教育、轻量部署 | Phi-3-mini（3.8B） |

> **选择建议**：中文场景首选 Qwen，编程场景看 DeepSeek，通用英文选 Llama。从 1B~3B 模型开始，确保 Mac 流畅运行。

---

## 14. 常见问题

### Q1：下载太慢？

原因：模型大 + GitHub/HF网络慢

解决：
- 多试几次
- 或换模型（1B优先）

### Q2：ollama command not found

解决：


```
bash
eval "$(/opt/homebrew/bin/brew shellenv)"
```



### Q3：模型卡住

可能原因：
- 内存不足
- 模型太大

解决：
换 1B 模型

---

## 15. 本章总结

你现在已经完成：

- 安装并运行本地大模型
- 理解 Ollama 作用
- 看到模型“真正运行”
- 接触 API
- 理解模型加载机制

---

# 下一章预告

# 第4章：API开发

你将学会：

- Python 调用 Ollama
- 构建聊天程序
- 实现流式输出
- 做你的第一个 AI 应用

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

