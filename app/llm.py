from google import genai
from app.config import Config
from app.logger import logger

# Create a Gemini client
client = genai.Client(api_key=Config.GEMINI_API_KEY)

def call_llm(messages):
    logger.info("Calling Gemini LLM...")

    # Gemini expects plain text, not OpenAI-style messages
    user_message = messages[-1]["content"]

    # Generate response
    response = client.models.generate_content(
        model=Config.MODEL_NAME,
        contents=user_message
    )

    return response
