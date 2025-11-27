from agent_core.intent_agent import ask_gemini
from utils.logger import logger

def summarize_text(text: str, max_tokens:int=150) -> str:
    prompt = f"Summarize the following in a short paragraph:\n\n{text}"
    logger.info("Asking Gemini to summarize")
    return ask_gemini(prompt, temperature=0.1)
