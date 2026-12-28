import os, sys, json, subprocess, datetime

BASE = os.path.expanduser("~/vesper-hub")
STATE_FILE = os.path.join(BASE, "data", "state.json")
CHANNELS = ["tiktok", "instagram", "threads", "facebook"]

if len(sys.argv) < 3:
    print("Usage: win <tiktok|instagram|threads|facebook> <click|sub|ref> [count]")
    sys.exit(1)

ch = sys.argv[1].lower()
action = sys.argv[2].lower()
qty = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 1

if ch not in CHANNELS:
    print("Channel must be: tiktok, instagram, threads, or facebook")
    sys.exit(1)

if not os.path.exists(STATE_FILE):
    subprocess.run(["python", os.path.join(BASE, "dezrebel_brain.py")], check=False)

with open(STATE_FILE, "r") as f:
    state = json.load(f)

if action in ("click", "clicks", "c"):
    state["channels"][ch]["clicks"] += qty
    label = f"+{qty} click(s)"
elif action in ("sub", "subs", "s"):
    state["channels"][ch]["subs"] += qty
    label = f"+{qty} subscriber(s)"
elif action in ("ref", "referral", "r"):
    state["referrals"] = state.get("referrals", 0) + qty
    state["channels"][ch]["subs"] += qty
    label = f"+{qty} creator referral(s) [FV-1N4NQ2]"
else:
    print("Action must be click, sub, or ref")
    sys.exit(1)

now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
state.setdefault("history", []).append({"time": now, "channel": ch, "event": label})
state["history"] = state["history"][-50:]

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

print(f"[WIN LOGGED] {ch.upper()} -> {label}")
subprocess.run(["python", os.path.join(BASE, "dezrebel_brain.py")], check=False)
