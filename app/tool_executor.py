from app.tools import TOOLS
from app.logger import logger

def execute_tool(tool_name: str, **kwargs):
    if tool_name not in TOOLS:
        logger.error(f"Tool {tool_name} not found.")
        return None
    try:
        return TOOLS[tool_name](**kwargs)
    except Exception as e:
        logger.error(f"Error executing {tool_name}: {e}")
        return None
