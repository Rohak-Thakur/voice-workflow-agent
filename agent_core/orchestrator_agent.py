import asyncio
from datetime import datetime, timedelta
from agent_core.tools import gmail_tool, calendar_tool, search_tool, summary_tool
from memory.memory_bank import append_memory
from utils.logger import logger
from agent_core.intent_agent import ask_gemini

async def handle_create_event(params: dict):
    # Use LLM to extract event details (title, start_iso, end_iso, attendees)
    text = params.get("text","")
    prompt = f"""Extract JSON with keys: summary, start_iso (YYYY-MM-DDTHH:MM:SS), end_iso, attendees (list of emails).
User text: \"{text}\""""
    parsed = ask_gemini(prompt)
    import json
    try:
        obj = json.loads(parsed)
    except Exception:
        # fallback: create tomorrow 1 hour event
        start = datetime.utcnow() + timedelta(days=1, hours=1)
        end = start + timedelta(hours=1)
        obj = {"summary": text[:60], "start_iso": start.isoformat(), "end_iso": end.isoformat(), "attendees": []}
    created = calendar_tool.create_event(obj["summary"], obj["start_iso"], obj["end_iso"], obj.get("attendees", []))
    append_memory({"type":"event_created","text":str(obj)})
    return {"status":"ok","created":created}

async def handle_send_email(params: dict):
    text = params.get("text","")
    # Ask LLM to extract to, subject, body
    prompt = f"""Extract JSON: to, subject, body from this user instruction: \"{text}\""""
    parsed = ask_gemini(prompt)
    import json
    try:
        obj = json.loads(parsed)
        res = gmail_tool.send_email(obj["to"], obj["subject"], obj["body"])
    except Exception as e:
        logger.exception("Failed send email")
        return {"status":"error", "error": str(e)}
    append_memory({"type":"email_sent","text":text})
    return {"status":"ok", "result": res}

async def handle_summarize(params: dict):
    text = params.get("text","")
    summary = summary_tool.summarize_text(text)
    append_memory({"type":"summary", "text": summary})
    return {"status":"ok", "summary": summary}

async def handle_search(params: dict):
    query = params.get("text","")
    # show how to run parallel agents: search + quick summary
    search_task = asyncio.to_thread(search_tool.web_search, query)
    summary_task = asyncio.to_thread(summary_tool.summarize_text, query)
    search_res, summary_res = await asyncio.gather(search_task, summary_task)
    append_memory({"type":"search", "text": query, "results": search_res[:3]})
    return {"status":"ok", "search": search_res, "summary": summary_res}

async def orchestrate(parsed_intent: dict):
    action = parsed_intent.get("action")
    params = parsed_intent.get("params", {})
    if action == "create_event":
        return await handle_create_event(params)
    if action == "send_email":
        return await handle_send_email(params)
    if action == "summarize":
        return await handle_summarize(params)
    if action == "search":
        return await handle_search(params)
    return {"status":"unknown_action"}
