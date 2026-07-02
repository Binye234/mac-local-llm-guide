# 第5章 Prompt工程 —— 控制大模型行为的“唯一接口”

## 本章目标

完成本章后，你应该能够：

- 理解 Prompt 是什么（不是“提问”，而是“指令系统”）
- 掌握 System Prompt / User Prompt 的区别
- 控制模型输出风格与行为
- 让模型稳定输出 JSON
- 理解为什么同一个模型“像不同人”

---

## 1. 为什么 Prompt 很重要？

到目前为止，你已经可以：

- 在 Mac 上运行模型
- 用 API 调用模型
- 写聊天程序

但你会发现一个问题：

> 同一个模型，回答风格是不可控的

例如：

text
你好


有时：

- 正经回答
- 有时很啰嗦
- 有时像客服
- 有时像机器人
- 有时甚至胡说

原因是：

> 你没有“约束模型行为”

---

## 2. Prompt 的本质

Prompt 不是“问题”，而是：

> **对模型状态空间的约束条件**

> 💡 **一句话理解**：Prompt 像你给员工的"工作说明书"——不仅要告诉他要做什么，还要告诉他你是谁、什么风格、输出格式是什么。

可以理解为：


```
text
模型 = 一个概率函数

Prompt = 控制概率分布的条件

```


简单理解：


```
text
没有 Prompt → 模型自由发挥
有 Prompt → 模型按规则输出
```



---

## 3. Prompt 的三种层级

### 3.1 System Prompt（系统级）

最高优先级。

用于定义：

- 角色
- 行为规则
- 输出格式
- 禁止行为

例子：


```
text
你是一个严谨的AI助手，只能用中文回答问题。
```



### 3.2 User Prompt（用户输入）

普通问题：


```
text
帮我解释Token
```



### 3.3 Assistant Prompt（模型历史）

用于多轮对话上下文。

结构：


```
text
System → User → Assistant → User → Assistant
```



---

## 4. 第一个实验：改变“人格”

### 4.1 默认模式


```
python
prompt = "你是谁？"
```



输出可能不稳定。

### 4.2 加 System Prompt


```
python
import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen3:1.7b",
    "prompt": "你是谁？",
    "system": "你是一个严谨的AI助手，只用一句话回答问题，不允许多余解释。"
}

res = requests.post(url, json=data)

print(res.json()["response"])
```



### 4.3 观察变化

你会发现：

- 输出更短
- 更稳定
- 更符合规则

---

## 5. Prompt 控制输出格式（关键能力）

### 5.1 让模型输出 JSON


```
Prompt：

text
请只输出JSON，不要解释。

格式如下：
{
  "name": "",
  "age": "",
  "job": ""
}
```



### 5.2 Python测试


```
python
import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen3:1.7b",
    "prompt": "生成一个用户信息",
    "system": "你只能输出JSON，不能输出任何解释，必须符合标准JSON格式"
}

res = requests.post(url, json=data)

print(res.json()["response"])
```



### 5.3 常见结果问题

模型可能输出：


```
text
这里是JSON：
{
...
}
```



这说明：

> Prompt 约束不够强

---

## 6. Prompt工程的核心技巧

### 技巧1：明确约束

❌ 不好：

text
帮我写一个用户信息


✔ 好：

text
只输出JSON，不允许任何解释


### 技巧2：结构化输出


```
text
必须符合以下格式：
字段：
- name

- age

- job
```



### 技巧3：角色设定


```
text
你是一个资深安全工程师
```



模型回答会明显改变。

### 技巧4：示例驱动（Few-shot）


```
text
输入：你好
输出：Hello

输入：再见
输出：Goodbye

输入：谢谢
输出：

```


---

## 7. Prompt失败的原因（非常重要）

### 7.1 模型不是规则引擎

它是：

> 概率模型

不是：

> if-else程序

### 7.2 Prompt冲突

例如：


```
text
请详细解释

但只能一句话回答
```



模型会“折中”。

### 7.3 约束不够强

模型不会严格执行弱规则。

---

## 8. Prompt vs 程序逻辑

| 程序 | Prompt |
| :--- | :--- |
| 强约束 | 弱约束 |
| 精确执行 | 概率执行 |
| if/else | 自然语言 |

---

## 9. 一个完整 Prompt 模板


```
text
SYSTEM:
你是一个严格遵守规则的AI，只能输出JSON。

USER:
请生成用户信息。

FORMAT:
{
  "name": "",
  "age": "",
  "job": ""
}

RULES:
- 不能解释

- 不能多余文本

- 必须合法JSON
```



---

## 10. 本章实验

必须完成：

### 实验1：改变人格


```
System Prompt：

text
你是一个冷静的分析师
```



观察输出变化

### 实验2：JSON输出

强制输出 JSON

并用 Python 尝试解析

### 实验3：失败案例

尝试：


```
text
既要简短，又要详细解释
```



观察模型冲突行为

---



## 10. 进阶 Prompt 技术

### 10.1 Chain-of-Thought（思维链）

CoT 让模型在给出最终答案前"一步步思考"，能显著提升复杂推理准确率：

运行这段代码，你会看到模型在无 CoT 时可能直接跳过步骤给出错误答案，而有 CoT 时会一步步列出计算过程并得出正确答案。

```python
# 无 CoT：直接回答
prompt = "小明有 12 个苹果，给了小红 3 个，又买了 5 个，现在有多少个？"

# 有 CoT：引导模型分步推理
prompt = """小明有 12 个苹果，给了小红 3 个，又买了 5 个，现在有多少个？
请一步步推理：
1. 初始有 12 个苹果
2. 给了小红 3 个，剩余：
3. 又买了 5 个，现在共有：
"""
```

> **原理**：分解推理步骤帮助模型维护中间计算状态，避免"跳跃式的错误推理"。

### 10.2 Few-shot vs Zero-shot

| 方法 | 含义 | 示例 | 适用场景 |
|------|------|------|---------|
| **Zero-shot** | 不给任何示例，直接提问 | "将这个句子翻译成英文：..." | 模型已掌握的能力 |
| **Few-shot** | 给 2~5 个示例后再提问 | "正面→positive，负面→negative，中性→" | 需要格式控制或新任务 |
| **Many-shot** | 给 10+ 个示例 | 类似 fine-tuning 的上下文学习 | 复杂格式模仿 |

**Few-shot 模板**：

```text
将以下评论分类为正面/负面/中性：

评论：这个产品太棒了！
情感：正面

评论：质量很差，不推荐
情感：负面

评论：一般般吧
情感：中性

评论：性价比还可以，但送货太慢
情感：
```

> **关键理解**：Few-shot 不改变模型权重，但通过上下文示例"引导"模型行为——本质上是在利用模型的 in-context learning 能力。

> ⚠️ **常见误解**：Prompt 越长越精确。
> 事实：过长的 Prompt 会浪费上下文窗口、稀释关键指令。核心规则是"用最少的话给出最清晰的约束"——冗长的描述反而降低模型注意力。

### 10.3 Temperature 与输出多样性

| Temperature | 效果 | 适用场景 |
|-------------|------|---------|
| 0.0~0.3 | 确定性强，重复性高 | 代码生成、事实问答 |
| 0.5~0.7 | 平衡 | 通用对话 |
| 0.8~1.0 | 创造性高，多样性大 | 创意写作、头脑风暴 |

```python
response = client.chat.completions.create(
    model="qwen3:1.7b",
    messages=[{"role": "user", "content": "写一首关于秋天的诗"}],
    temperature=0.8  # 创造性调高
)
```

---

## 11. 常见问题

### Q1：为什么模型不听话？

因为：

> Prompt ≠ 代码

### Q2：为什么JSON经常坏？

因为：

模型不是结构化生成器

### Q3：如何提高稳定性？

方法：

- 更强约束
- 更清晰格式
- 更少歧义

---

## 12. 本章总结

你现在已经掌握：

- Prompt 是控制模型行为的核心接口
- System Prompt > User Prompt
- 可以改变模型“人格”
- 可以控制输出格式
- 模型是概率系统，不是规则系统

---

# 下一章预告

# 第6章：模型文件与HuggingFace结构

你将学会：

- 模型文件到底长什么样
- safetensors 是什么
- GGUF 是什么
- 为什么 Ollama 能跑模型
- 模型如何被加载到内存


这份文档已经可以直接保存并使用。需要我帮你继续撰写下一章关于 模型文件与HuggingFace结构 的具体内容吗？

---

📖 **本文来自《Mac 本地大模型实战指南》**  
从部署到微调，再到 AI Agent 与安全研究  

⭐ **GitHub**: [https://github.com/Binye234/mac-local-llm-guide](https://github.com/Binye234/mac-local-llm-guide)  

> 如果对你有帮助，欢迎 Star ⭐ 和分享

