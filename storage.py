import json
from pathlib import Path
from datetime import datetime, timezone

DATA = Path(__file__).resolve().parent.parent / "data"
DATA.mkdir(exist_ok=True)
FILE = DATA / "state.json"
DEFAULT = {"materials": [], "chunks": [], "sessions": []}

def load():
    if not FILE.exists():
        save(DEFAULT)
    try:
        return json.loads(FILE.read_text(encoding="utf-8"))
    except Exception:
        return DEFAULT.copy()

def save(state):
    FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")

def add(key, value):
    state = load()
    state.setdefault(key, []).append(value)
    save(state)
    return value

def now():
    return datetime.now(timezone.utc).isoformat()
