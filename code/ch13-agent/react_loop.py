"""
ReAct（Reason + Act）循环实现
Agent 交替进行推理和工具调用
"""
import json


class ReActAgent:
    def __init__(self):
        self.tools = {
            "weather": self.weather_api,
            "calculator": self.calculator,
        }
        self.history = []

    def weather_api(self, city):
        data = {"新加坡": "28°C", "北京": "15°C", "东京": "20°C"}
        return data.get(city, "unknown")

    def calculator(self, expr):
        try:
            return eval(expr, {"__builtins__": {}}, {})
        except:
            return "error"

    def think(self, task):
        """模拟 LLM 推理"""
        print(f"Thought: 用户需要我完成: {task}")

        if "天气" in task:
            city = task.replace("天气", "").strip() or "新加坡"
            action = ("weather", {"city": city})
        elif "计算" in task:
            expr = task.replace("计算", "").strip()
            action = ("calculator", {"expr": expr})
        else:
            action = (None, {})

        print(f"Action: {action[0]} 参数: {action[1]}")
        return action

    def act(self, action):
        """执行工具调用"""
        tool_name, params = action
        if tool_name is None:
            return "暂时无法处理这个请求"

        if tool_name in self.tools:
            result = self.tools[tool_name](**params)
            print(f"Observation: {result}")
            return result
        return "工具不存在"

    def run(self, task, max_steps=3):
        """执行 ReAct 循环"""
        print(f"\nTask: {task}")
        step = 0
        while step < max_steps:
            print(f"\n--- Step {step + 1} ---")
            action = self.think(task)
            observation = self.act(action)
            self.history.append((action, observation))
            step += 1
            # 简单终止条件
            if action[0] is None or step >= max_steps:
                final = f"最终回答: {observation}"
                print(final)
                return final


if __name__ == "__main__":
    agent = ReActAgent()
    agent.run("新加坡天气")
    print("\n" + "=" * 40)
    agent.run("计算 42 * 168")
