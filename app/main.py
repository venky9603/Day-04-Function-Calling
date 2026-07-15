from app.llm import call_llm
from app.prompts import SYSTEM_PROMPT
from app.tool_executor import execute_tool
from app.logger import logger

def run():
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "What is the weather in Hyderabad?"}
    ]

    response = call_llm(messages)

    # Simulate tool execution
    tool_result = execute_tool("get_weather", location="Hyderabad")
    logger.info(f"Tool result: {tool_result}")

if __name__ == "__main__":
    run()
