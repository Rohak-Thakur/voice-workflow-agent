import os
import json
import requests
from utils.config import GEMINI_API_KEY
from utils.logger import logger

GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent"

def ask_gemini(prompt: str, temperature: float = 0.2) -> str:
    """
    Send a prompt to Gemini and return text output (strict JSON expected).
    """
    logger.info("Asking Gemini for intent")

    url = f"{GEMINI_API_URL}?key={GEMINI_API_KEY}"
    headers = {"Content-Type": "application/json"}

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": temperature,
            "maxOutputTokens": 512
        }
    }

    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=20)
        resp.raise_for_status()
        data = resp.json()

        # Gemini target text
        text = (
            data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
        )
        return text.strip()

    except Exception as e:
        logger.exception("Gemini call failed")
        return f"ERROR: Gemini call failed: {e}"


def parse_intent(transcription: str) -> dict:
    """
    Runs a strong parsing prompt so Gemini returns STRICT JSON:
    - action
    - params.summary
    - params.start_iso
    - params.end_iso
    - params.attendees
    """

    prompt = f"""
Return ONLY valid JSON. No prose. No markdown. No explanation.

Fill this JSON object based on the user message:

{{
  "action": "",
  "params": {{
    "summary": "",
    "start_iso": "",
    "end_iso": "",
    "attendees": []
  }}
}}

Rules:
1. User message: "{transcription}"
2. "action" must be one of:
   ["create_event", "send_email", "search", "summarize", "unknown"]

3. If action="create_event":
   - Extract a short 3–7 word summary (e.g., "Meeting with Ravi")
   - Convert dates like "tomorrow" into actual ISO date in Asia/Kolkata
   - Convert times like "10am" into ISO-8601
   - end_iso = start_iso + 1 hour (unless explicitly stated)
   - attendees = list of names or emails found in message

4. Output EXACT JSON. No text outside JSON.
"""

    response_text = ask_gemini(prompt)

    # Try to load JSON
    try:
        return json.loads(response_text)

    except Exception:
        logger.warning("Gemini did not return JSON. Falling back.")

        low = transcription.lower()

        if "meeting" in low or "schedule" in low:
            return {
                "action": "create_event",
                "params": {
                    "summary": transcription[:40],
                    "start_iso": None,
                    "end_iso": None,
                    "attendees": []
                }
            }

        if "email" in low or "mail" in low:
            return {"action": "send_email", "params": {"text": transcription}}

        if "search" in low:
            return {"action": "search", "params": {"text": transcription}}

        if "summarize" in low:
            return {"action": "summarize", "params": {"text": transcription}}

        return {"action": "unknown", "params": {"text": transcription}}
