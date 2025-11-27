from typing import List, Dict
from .session_state import load_state, save_state
from utils import config
from utils.logger import logger

def append_memory(conversation_chunk: Dict):
    state = load_state()
    mem = state.get("memory", [])
    mem.append(conversation_chunk)
    state["memory"] = mem
    save_state(state)
    logger.info("Appended memory chunk")
    # compact if too long
    if len(mem) > config.MEMORY_COMPACT_THRESHOLD:
        compact_memory(state)

def compact_memory(state: Dict):
    """
    Simple compaction: keep last N, and compress older into a summary placeholder.
    For prototype, we do naive compaction.
    """
    mem = state.get("memory", [])
    keep_last = 4
    if len(mem) <= keep_last:
        return
    older = mem[:-keep_last]
    # naive concatenation summary
    summarized = {"type": "summary", "text": " ".join([m.get("text","")[:200] for m in older])}
    new_mem = [summarized] + mem[-keep_last:]
    state["memory"] = new_mem
    save_state(state)
    logger.info("Compacted memory")
