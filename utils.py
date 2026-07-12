import json
import os

SAVE_PATH = "data/save.json"

def save_game(data):
    with open(SAVE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_game():
    if not os.path.exists(SAVE_PATH):
        return None

    with open(SAVE_PATH, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except:
            return None