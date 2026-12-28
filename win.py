import sys, json, subprocess

STATE_FILE = "data/state.json"
if len(sys.argv) < 2:
    print("Usage: win tiktok | win ig | win threads | win fb  (add 'sub' at the end for a paid subscriber!)")
    sys.exit(0)

mapping = {"tt": "tiktok", "tiktok": "tiktok", "ig": "instagram", "instagram": "instagram", "threads": "threads", "fb": "facebook", "facebook": "facebook"}
ch = mapping.get(sys.argv[1].lower())
if not ch:
    print("Use: tiktok, ig, threads, or fb")
    sys.exit(1)

is_sub = len(sys.argv) > 2 and sys.argv[2].lower().startswith("sub")

with open(STATE_FILE, "r") as f:
    state = json.load(f)

state["channels"].setdefault(ch, {"clicks": 0, "subs": 0})
if is_sub:
    state["channels"][ch]["subs"] += 1
    state["channels"][ch]["clicks"] += 1
    print(f"[+1 PAID SUB] Logged for {ch.upper()}! Re-ranking and deploying...")
else:
    state["channels"][ch]["clicks"] += 1
    print(f"[+1 CLICK] Logged for {ch.upper()}! Re-ranking and deploying...")

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

subprocess.run(["python", "autopilot.py"], check=False)
