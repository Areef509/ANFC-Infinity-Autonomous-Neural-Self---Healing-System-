import json, os

DB = "incidents.json"

ALL_ACTIONS = [
    "restart_service",
    "cleanup_disk",
    "rotate_logs",
    "clear_cache",
    "scale_service",
    "reroute_traffic",
    "rollback_release",
    "inspect"
]

def load_history():
    if os.path.exists(DB):
        with open(DB, "r") as f:
            return json.load(f)
    return {}

def choose_best_action(root_cause):
    history = load_history()

    scores = {}
    for action in ALL_ACTIONS:
        key = f"{root_cause}:{action}"
        scores[action] = history.get(key, 0)

    best = max(scores, key=scores.get)

    if scores[best] == 0:
        return "inspect"   # no prior knowledge yet

    return best