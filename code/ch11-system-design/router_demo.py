"""
简单的 LLM 模型路由演示
根据问题类型选择不同模型或处理策略
"""
import requests


class LLMRouter:
    def __init__(self):
        self.models = {
            "math": "qwen3:1.7b",      # 数学推理
            "code": "deepseek-r1:1.5b", # 代码生成
            "chat": "llama3.2:1b",       # 通用对话
        }

    def classify(self, question: str) -> str:
        """简单关键词路由分类"""
        keywords = {
            "math": ["计算", "等于", "方程", "导数", "积分", "+", "-", "*", "/"],
            "code": ["代码", "函数", "bug", "python", "javascript", "写一个", "实现"],
        }
        for category, words in keywords.items():
            if any(w in question for w in words):
                return category
        return "chat"

    def ask(self, question: str) -> str:
        category = self.classify(question)
        model = self.models.get(category, self.models["chat"])
        print(f"[Router] 分类: {category}, 选择模型: {model}")

        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": model,
                "messages": [{"role": "user", "content": question}],
                "stream": False
            }
        )
        return response.json()["message"]["content"]


if __name__ == "__main__":
    router = LLMRouter()

    questions = [
        "25 * 48 等于多少？",
        "用 Python 写一个快速排序",
        "今天天气怎么样？",
    ]

    for q in questions:
        print(f"\n用户: {q}")
        answer = router.ask(q)
        print(f"模型: {answer[:100]}...")
