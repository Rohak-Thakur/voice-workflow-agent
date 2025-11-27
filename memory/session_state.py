import json
import os
from typing import Dict, Any

STATE_FILE = "memory/session_state.json"
os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)

def load_state() -> Dict[str, Any]:
    if not os.path.exists(STATE_FILE):
        return {}
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_state(state: Dict[str, Any]):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
