import os
from dotenv import load_dotenv
from openai import OpenAI
from tools import get_weather, get_news

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Tool registry
TOOLS = {
    "get_weather": get_weather,
    "get_news": get_news
}

def run_agent(user_query: str):
    # Step 1: Ask LLM to decide plan + which tool to use
    system_prompt = """
    You are an intelligent assistant. You can call these tools:
    1. get_weather(city) -> gives current weather
    2. get_news(topic) -> gives top 3 news headlines
    
    When user asks something:
    - If it needs a tool, return JSON: {"tool": "tool_name", "input": "..."}
    - If you can answer directly, return {"tool": "none", "answer": "..."}
    """
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ]
    )
    
    plan = response.choices[0].message.content
    print("🤖 Plan:", plan)

    # Step 2: Execute tool if needed
    import json
    plan_dict = json.loads(plan)
    
    if plan_dict["tool"] == "none":
        return plan_dict["answer"]
    else:
        tool = TOOLS[plan_dict["tool"]]
        result = tool(plan_dict["input"])
        return result

if __name__ == "__main__":
    while True:
        query = input("Ask me something (type 'exit' to quit): ")
        if query == "exit":
            break
        print("✅ Answer:", run_agent(query))
