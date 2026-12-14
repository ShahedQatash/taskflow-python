import json
from pathlib import Path

DATA = Path("tasks.json")

def save_tasks(tasks):
    with open(DATA,"w") as f:
        json.dump(tasks,f)

def load_tasks():
    if not DATA.exists():
        return[]
    try:
        with open(DATA,"r") as f:
            return json.load(f)

    except json.JSONDecodeError:
        DATA.rename("tasks.backup.json")
        return []
    
