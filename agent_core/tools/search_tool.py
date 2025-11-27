import requests
from utils.logger import logger

def web_search(query: str, top_n=3) -> list:
    logger.info(f"Searching web for: {query}")
    # Prototype: return stub result. Replace with SerpAPI or Google Custom Search integration.
    return [{"title":"Result 1", "snippet":"Snippet...", "link":"https://example.com"}]
