import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAMPIONS_FILE = os.path.join(BASE_DIR, "config", "champions.json")
CHOSEN_FILE = os.path.join(BASE_DIR, "output", "chosen.json")

def load_champions():
    with open(CHAMPIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def load_chosen():
    if os.path.exists(CHOSEN_FILE):
        with open(CHOSEN_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_chosen(chosen):
    os.makedirs(os.path.join(BASE_DIR, "output"), exist_ok=True)
    with open(CHOSEN_FILE, "w", encoding="utf-8") as f:
        json.dump(chosen, f, ensure_ascii=False, indent=2)