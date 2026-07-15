def get_weather(location: str) -> str:
    # Dummy tool
    return f"The weather in {location} is sunny with 30°C."
    
def calculate_sum(a: int, b: int) -> int:
    return a + b

TOOLS = {
    "get_weather": get_weather,
    "calculate_sum": calculate_sum
}
