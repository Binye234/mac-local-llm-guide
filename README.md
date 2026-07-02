# Mac 本地大模型实战指南

> 从部署到微调，再到 AI Agent 与安全研究
> A hands-on guide to running LLMs locally on Mac — from deployment and fine-tuning to AI agents and security research.

## 内容导航

本书共 15 章 + 3 个附录，按"螺旋上升"结构编排：

| 阶段 | 章节 | 内容 |
|------|------|------|
| **基础** | Ch1~3 | LLM 基础概念、Mac 环境配置、Ollama 部署 |
| **深入** | Ch4~7 | API 开发、Prompt 工程、模型文件结构、llama.cpp 推理原理 |
| **加速** | Ch8~11 | Transformer 推理加速、llama.cpp 源码解析、系统工程化、系统设计 |
| **进阶** | Ch12~14 | RAG 系统、Agent 系统与工具调用、LLM 安全与对齐 |
| **实践** | Ch15 | 综合项目实验：从 0 构建完整本地 LLM 系统 |

附录：术语表 / 推荐资源 / 习题参考答案

## 前置要求

| 项目 | 要求 |
|------|------|
| 硬件 | Apple Silicon Mac（M1/M2/M3/M4），推荐 16GB+ 内存 |
| 软件 | macOS 14+，Python 3.10+ |
| 知识 | 基础 Python 语法、基本命令行操作 |

## 快速开始

```bash
# 1. 安装 Ollama
brew install ollama

# 2. 启动并下载模型
ollama serve &
ollama pull qwen3:1.7b

# 3. 验证
ollama run qwen3:1.7b "你好"
```

## 代码使用

`code/` 目录包含书中所有可运行代码，按章节组织：

```bash
cd code

# 安装依赖
pip install -r requirements.txt

# 运行示例（确保 Ollama 已运行）
python ch04-api/chat_basic.py
python ch05-prompt/cot_demo.py
```

每个脚本均有 `if __name__ == "__main__":` 入口，可直接运行。

## 目录结构

```
.
├── 00-前言.md ~ 15-项目实验.md     # 全书 15 章 + 附录
├── images/                          # 图片资源
├── wechat-export/                   # 微信公众号发布格式（HTML）
├── code/                            # 可运行代码
│   ├── ch04-api/                    # API 调用示例
│   ├── ch05-prompt/                 # Prompt 工程
│   ├── ch08-acceleration/           # 推理加速
│   ├── ch11-system-design/          # 系统设计
│   ├── ch12-rag/                    # RAG 系统
│   ├── ch13-agent/                  # Agent 系统
│   ├── ch15-project/                # 完整项目代码
│   └── scripts/                     # 环境配置脚本
└── README.md
```

## 许可协议

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) — 署名-非商业使用
