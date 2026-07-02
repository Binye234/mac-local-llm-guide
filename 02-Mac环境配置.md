# 第2章 Mac 环境配置

## 本章目标

完成本章后，你应该能够：

- 理解 Apple Silicon（M1/M2/M3）为什么适合本地大模型
- 安装 Homebrew
- 安装 Python、Git、VS Code
- 安装 Ollama
- 验证整个环境是否正常
- 理解后续学习需要的工具链

---

## 1. 为什么 Mac 能跑大模型？

很多人第一次接触大模型时会问：

> “不是必须有 NVIDIA 显卡吗？”

答案是：**不一定**。

Apple Silicon（M1/M2/M3）有两个重要特点：

- **统一内存（Unified Memory）**：CPU 和 GPU 共用同一块内存。

> 💡 **一句话理解**：统一内存 = CPU 和 GPU 共用同一个"桌面"——不用把数据搬来搬去。这就是 Mac 能跑大模型而普通 PC 需要独立显卡的关键原因。

- **Metal GPU**：苹果自己的 GPU 计算框架。

因此，小模型（1B~7B）完全可以在 Mac 上流畅运行。

### 推荐配置

| 机器 | 建议 |
| :--- | :--- |
| M1/M2/M3 | ✅ 可以学习 |
| 16GB 内存 | ✅ 推荐 |
| 32GB 内存 | ✅ 非常舒服 |
| 8GB 内存 | ⚠️ 只能跑较小模型 |

---

## 2. 我们到底要安装什么？

先建立整体地图：

### Mac 本地大模型开发环境

**开发工具**

- **Homebrew**：包管理器
- **Python**：写 AI 程序
- **Git**：版本管理
- **VS Code**：代码编辑器

**运行时**

- **Ollama**：本地模型启动器
- **Qwen / Gemma / Llama**：真正的大模型

---

## 3. 安装 Homebrew

### 3.1 什么是 Homebrew？

你可以把它理解为：

> “Mac 的应用商店（开发版）”

以后安装几乎所有开发工具都会用到它。

### 3.2 安装命令

在终端执行：

```

bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```



### 3.3 验证

执行：


```
bash
brew --version
```



如果看到类似 `Homebrew 4.x.x`，说明成功。

---

## 4. 安装 Python

### 4.1 为什么必须学 Python？

因为后面所有 AI 应用都会用它：

- 调用模型 API
- RAG
- 向量数据库
- Agent
- LoRA 微调

### 4.2 安装

执行：


```
bash
brew install python
```



### 4.3 验证

执行：


```
bash
python3 --version
pip3 --version
```



---

## 5. 安装 Git

Git 用来管理你的学习代码。

### 5.1 安装

执行：


```
bash
brew install git
```



### 5.2 验证

执行：


```
bash
git --version
```



---

## 6. 安装 VS Code

推荐从[官网](https://code.visualstudio.com/)下载。

安装后，建议安装插件：

- Python
- Markdown All in One
- GitLens

---

## 7. 安装 Ollama

### 7.1 什么是 Ollama？

很多人以为：

> Ollama = 大模型

这是错误的。真正的关系是：

text
你（输入问题）
  ↓
Ollama（模型启动器 / 管理器）
  ↓
llama.cpp（真正执行推理的框架）
  ↓
Qwen / Gemma / Llama（模型参数文件）


### 7.2 安装

执行：

bash
brew install ollama


### 7.3 验证

执行：


```
bash
ollama --version
```



---

## 8. 创建学习目录

在终端执行：


```
bash
mkdir -p ~/llm-lab
cd ~/llm-lab
git init
```



以后所有代码都放这里。

---

## 9. 本章实验

### 必须完成的 5 个验证

1. **Homebrew**
   
```
   bash
   brew --version
```


2. **Python**

```
   bash
   python3 --version
```


3. **Git**

```
   bash
   git --version
```


4. **Ollama**

```
   bash
   ollama --version
```


5. **学习目录**

```
   bash
   ls ~/llm-lab
```



---

## 10. 常见错误

### `brew: command not found`

**原因**：环境变量未生效。

**解决**：


```
bash
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```



---



## 9. 推荐 VS Code 扩展

编辑 Markdown 和 Python 代码时，以下扩展能显著提升效率：

| 扩展名 | 用途 |
|--------|------|
| Python（Microsoft） | Python 语法高亮、调试、IntelliSense |
| Markdown Preview Enhanced | 实时预览 Markdown 渲染效果 |
| markdownlint | Markdown 格式规范检查 |
| GitLens | Git 历史可视化 |

安装方式：在 VS Code 扩展面板搜索安装，或通过命令行：`code --install-extension <扩展名>`

## 10. Git LFS：大文件管理

模型文件（safetensors / GGUF）通常有 1GB~几十 GB，远超 Git 的默认处理能力。

解决方案：**Git LFS（Large File Storage）**：

```bash
brew install git-lfs
git lfs install
```

在 Hugging Face 上，模型仓库默认使用 LFS 管理模型权重文件。当你 `git clone` 一个模型仓库时，LFS 会自动下载大文件。

---

## 11. 本章总结

你现在已经拥有：

- Homebrew
- Python
- Git
- VS Code
- Ollama
- 学习仓库

下一章，我们终于开始：

> **运行你的第一个本地大模型 —— Qwen3-1.7B，真正开始聊天。**

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

