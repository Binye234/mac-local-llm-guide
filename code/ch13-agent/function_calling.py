"""
Function Calling 演示：Agent 通过结构化输出调用工具
"""
import json


def weather_api(city):
    """模拟天气查询工具"""
    data = {
        "新加坡": "28°C, 雷阵雨",
        "北京": "15°C, 晴",
        "东京": "20°C, 多云",
    }
    return data.get(city, "unknown")


def calculator(expr):
    """简单计算器工具"""
    try:
        return eval(expr, {"__builtins__": {}}, {})
    except:
        return "计算错误"


def agent_tool_call(user_input):
    """
    模拟 LLM 的 Function Calling 输出
    在实际场景中，这部分由模型生成
    """
    if "天气" in user_input:
        # 模型输出结构化工具调用
        city = user_input.replace("天气", "").strip()
        if not city:
            city = "新加坡"
        return {
            "function": "weather_api",
            "params": {"city": city},
            "result": weather_api(city)
        }
    elif "计算" in user_input:
        expr = user_input.replace("计算", "").strip()
        return {
            "function": "calculator",
            "params": {"expr": expr},
            "result": calculator(expr)
        }
    else:
        return {"function": None, "params": {}, "result": "我不确定你想做什么"}


if __name__ == "__main__":
    test_inputs = [
        "新加坡天气怎么样？",
        "计算 125 * 37",
        "北京天气",
    ]

    for inp in test_inputs:
        print(f"\n用户: {inp}")
        result = agent_tool_call(inp)
        print(f"工具: {result['function']}")
        print(f"参数: {result['params']}")
        print(f"结果: {result['result']}")
