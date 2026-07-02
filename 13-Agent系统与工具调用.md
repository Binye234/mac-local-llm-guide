
# 第13章 Agent系统与工具调用 —— 让大模型从“回答问题”走向“执行任务”


## 本章目标

完成本章后，你应该能够：

- 理解 Agent 与普通 LLM 的本质区别
- 理解 Function Calling 的执行机制
- 掌握 ReAct（Reason + Act）框架
- 理解工具调用如何嵌入推理循环
- 能实现一个最小可运行的本地 Agent（Mac）

---

# 1. 为什么需要 Agent？

---

## 1.1 纯 LLM 的能力边界

到目前为止你已经知道：

- LLM = 概率生成模型
- RAG = 外部知识增强
- KV Cache = 推理加速
- vLLM = 高并发系统

但 LLM 仍然有一个本质限制：

> 它只能“生成文本”，不能“直接执行世界动作”

---

## 1.2 举例问题

```

帮我查一下今天新加坡天气，然后写个总结

```

纯 LLM 会：

- ❌ 编造天气
- ❌ 或假装知道

---

## 1.3 Agent 的本质

Agent =

> “会使用工具的 LLM”

> 💡 **一句话理解**：Agent = LLM + 手和脚。普通 LLM 只会"说"，Agent 会"做"——它可以查天气、发邮件、写文件，像人类一样调用工具完成任务。

```

LLM + Tools + Loop

```

---

# 2. 第一性原理：Agent 是什么？

---

## 2.1 状态机视角

Agent 本质是：

```

state(t) → LLM → action → environment → state(t+1)

```

---

## 2.2 核心循环

```

Think → Decide → Act → Observe → Repeat

```

---

## 2.3 与普通 LLM 区别

| 模型类型 | 行为 |
|----------|------|
| LLM | 生成文本 |
| Agent | 生成行动 + 使用工具 |

---

# 3. Function Calling（工具调用）

---

## 3.1 本质

Function Calling =

> LLM 输出“结构化动作指令”

---

## 3.2 示例

```

用户：查天气
模型输出：
{
"tool": "weather_api",
"args": {
"city": "Singapore"
}
}

```

---

## 3.3 执行流程

```

User input
↓
LLM decides tool
↓
System executes tool
↓
Tool result
↓
LLM summarizes

```

---

## 3.4 第一性原理

> Function calling = “文本生成 → 结构化控制信号”

---

# 4. ReAct 框架（核心Agent思想🔥）

---

## 4.1 ReAct = Reason + Act

```

Reasoning → Action → Observation

```

---

## 4.2 工作流程

```

Thought: 我需要查天气
Action: weather_api(Singapore)
Observation: 28°C, rainy
Thought: 我可以总结
Answer: ...

```

---

## 4.3 核心优势

- 减少幻觉
- 可外部验证
- 可循环执行

---

# 5. Agent系统结构

---

## 5.1 总体架构

```

User
↓
LLM (Planner)
↓
Tool Selector
↓
Tool Executor
↓
Environment
↓
Observation
↓
LLM

```

---

## 5.2 三大组件

| 组件 | 作用 |
|------|------|
| Planner | 决策 |
| Tools | 执行 |
| Memory | 状态 |

---

# 6. 工具系统（Tools）

---

## 6.1 常见工具类型

- API调用
- 搜索引擎
- Python执行器
- 数据库查询
- 文件读写

---

## 6.2 工具本质

> Tool = 外部函数接口

```

f(x) → y

```

---

## 6.3 工具注册模型

```

tools = [
weather_api,
calculator,
search,
database_query
]

````

---

# 7. Mac本地最小Agent实验

---

## 7.1 环境安装

```bash
pip install requests
````

---

## 7.2 简单工具定义

``````python
def weather_api(city):
    return {
        "Singapore": "28°C, rainy"
    }.get(city, "unknown")
```

---

## 7.3 Agent核心循环

运行这段代码，你会看到 Agent 接收用户请求后输出一个 Thought→Action→Observation 的 ReAct 循环，最后给出最终回答。

``````python
import json

def agent(user_input):
    # 1. 模拟LLM输出 tool call
    if "天气" in user_input:
        tool_call = {
            "tool": "weather_api",
            "args": {"city": "Singapore"}
        }

        result = weather_api(**tool_call["args"])

        # 2. 再交给LLM总结（模拟）
        return f"新加坡天气是 {result}"

    return "无法处理"
```

---

## 7.4 运行

```python
print(agent("查一下天气"))
```

---

# 8. Agent失败模式（非常重要）

---

## 8.1 工具幻觉

LLM：

* 编造工具不存在

---

## 8.2 错误参数

```
weather_api("新加坡天气今天") ❌
```

---

## 8.3 循环失败

Agent进入：

```
Think → Act → Think → Act（无终止）
```

---

## 8.4 上下文污染

工具输出污染 prompt

---

# 9. Agent工程优化

---

## 9.1 约束输出

强制 JSON schema：

````
tool必须来自列表
``````

---

## 9.2 stop condition

- max steps
- confidence threshold

---

## 9.3 memory设计

- short-term memory
- long-term memory

---

# 10. Agent vs RAG vs LLM

---

## 对比

| 系统 | 能力 |
|------|------|
| LLM | 生成 |
| RAG | 检索 |
| Agent | 行动 |

---

## 第一性原理总结

````

LLM = 思考引擎
RAG = 记忆系统
Agent = 执行系统

```

---

# 11. Agent系统的真实应用

---

- AutoGPT
- LangChain Agents
- OpenAI function calling
- Claude tools
- Devin（软件工程Agent）

---

# 12. 本章实验（必须做）

---

## 实验1：工具调用模拟

实现：

- calculator
- weather
- search

---

## 实验2：ReAct循环

手动实现：

```

Thought → Action → Observation

```

---

## 实验3：多工具Agent

组合：

- weather + calculator + summarizer

---



## 12. 多 Agent 编排

单一 Agent 有知识和能力边界。复杂任务通常需要**多个 Agent 协作**：

### 12.1 编排模式

```
模式一：主管-工人（Supervisor-Worker）
  主管Agent  →  分解任务
              ↓
          Worker1 (搜索) Worker2 (计算) Worker3 (总结)
              ↓
  主管Agent  →  合并结果

模式二：流水线（Pipeline）
  Agent1 (分析问题) → Agent2 (搜索资料) → Agent3 (撰写回答)

模式三：辩论（Debate）
  AgentA (正方)  ←→  AgentB (反方)
              ↓
          AgentC (裁判，给出最终结论)
```

### 12.2 Agent 记忆架构

Agent 需要记住历史交互以实现连续性：

```python
class AgentMemory:
    def __init__(self):
        self.short_term = []       # 当前会话记忆（上限 ~10 轮）
        self.long_term = []        # 跨会话记忆（向量化存储）
        self.tool_results = {}     # 工具调用结果缓存

    def add(self, role, content):
        self.short_term.append({"role": role, "content": content})
        if len(self.short_term) > 10:
            # 将最早的对话总结后存入长期记忆
            summary = self.summarize(self.short_term[:5])
            self.long_term.append(summary)
            self.short_term = self.short_term[5:]
```

### 13. MCP 协议简介

**MCP（Model Context Protocol）** 是 Anthropic 提出的 Agent 工具调用标准协议：

- 统一了"模型如何发现工具"、"如何调用工具"、"如何获取结果"的接口
- Agent 通过 MCP 客户端连接 MCP 服务器获取工具能力
- 类似"AI 世界的 USB 协议"——即插即用

```
Agent → MCP Client → MCP Server（文件系统）
                   → MCP Server（数据库）
                   → MCP Server（Web 搜索）
```

MCP 正在成为 Agent 工具调用的行业标准，值得关注。

---


## 本章习题

### 一、选择题

1. Function Calling 的核心机制是？
   A. 模型直接执行代码
   B. 模型输出结构化的函数调用指令，由外部系统执行
   C. 模型自动选择使用什么编程语言
   D. 模型修改自身权重

2. ReAct 框架中的"Observation"代表什么？
   A. 模型对问题的初步理解
   B. 工具调用返回的结果
   C. 用户的情绪状态
   D. 模型的内部状态

### 二、填空题

1. Agent = ______ + ______ + Loop。
2. MCP（Model Context Protocol）是______提出的 Agent 工具调用标准协议。

### 三、动手题

1. 实现一个带记忆功能的 Agent：让它记住用户之前的提问（如"我叫张三"），后续对话中能正确引用用户名字。
2. 为你的 Agent 添加两个工具：一个天气查询（模拟），一个计算器，并用 ReAct 循环让模型自主决定调用哪个工具。

---


## 本章总结

你已经掌握：

- Agent = LLM + Tools + Loop
- Function calling = 结构化动作输出
- ReAct = 推理+行动循环
- Tool = 外部能力扩展接口
- Agent = 可执行智能系统

---

# 下一章预告

# 第14章：LLM安全、对齐与攻击（Prompt Injection / Jailbreak）

你将学习：

- Prompt Injection 原理
- Jailbreak 攻击方式
- RAG污染攻击
- Agent工具滥用风险
- LLM安全边界系统设计
```

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

