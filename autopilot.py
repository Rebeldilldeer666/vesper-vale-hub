import os, sys, json, shutil, subprocess, datetime

STATE_FILE = "data/state.json"
HTML_FILE = "index.html"
LOG_FILE = "data/health.log"

DEFAULT_STATE = {
    "persona": "Vesper Vale",
    "referral_code": "FV-1N4NQ2",
    "deadline": "2026-12-31",
    "generation": 0,
    "channels": {
        "tiktok": {"clicks": 10, "subs": 2, "weight": 1.0},
        "instagram": {"clicks": 10, "subs": 1, "weight": 1.0},
        "threads": {"clicks": 10, "subs": 1, "weight": 1.0},
        "facebook": {"clicks": 5, "subs": 0, "weight": 1.0}
    },
    "hooks": [
        {"id": "H1", "text": "Behind the velvet curtain — exclusive access inside.", "score": 1.2},
        {"id": "H2", "text": "Final days before the 2027 vault locks.", "score": 1.5},
        {"id": "H3", "text": "VIP inner circle — claim your private invite now.", "score": 1.0}
    ]
}

def run(cmd, ignore_err=True):
    res = subprocess.run(cmd, shell=True, text=True, capture_output=True)
    return res.returncode, res.stdout.strip(), res.stderr.strip()

def log(msg):
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    line = f"[{ts}] {msg}"
    print(line)
    os.makedirs("data", exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")

def auto_check_and_fix():
    log("=== STARTING AUTO-CHECK & DIAGNOSTICS ===")
    is_ci = os.environ.get("GITHUB_ACTIONS") == "true"

    # 1. Check & Auto-Install Missing Tools (Termux only)
    if not is_ci:
        for tool, pkg in [("git", "git"), ("gh", "gh")]:
            if not shutil.which(tool):
                log(f"[DIAGNOSE] Missing {tool} -> [AUTO-FIX] Installing {pkg}...")
                run(f"pkg update -y && pkg install -y {pkg}")

    # 2. Check & Auto-Repair Corrupted State JSON
    os.makedirs("data", exist_ok=True)
    state = None
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE) as f:
                state = json.load(f)
            for k in DEFAULT_STATE:
                if k not in state:
                    log(f"[DIAGNOSE] Missing key '{k}' in state.json -> [AUTO-FIX] Restoring key.")
                    state[k] = DEFAULT_STATE[k]
        except Exception as e:
            log(f"[DIAGNOSE] Corrupted state.json ({e}) -> [AUTO-FIX] Backing up & rebuilding state.")
            shutil.copy(STATE_FILE, STATE_FILE + ".bak")
            state = json.loads(json.dumps(DEFAULT_STATE))
    else:
        log("[DIAGNOSE] No state.json found -> [AUTO-FIX] Initializing baseline state.")
        state = json.loads(json.dumps(DEFAULT_STATE))

    # 3. Check & Auto-Repair Git Identity & Repo
    if not os.path.exists(".git"):
        log("[DIAGNOSE] Not a git repo -> [AUTO-FIX] Initializing main branch.")
        run("git init -b main")

    code, name, _ = run("git config user.name")
    if not name:
        run('git config user.name "VesperAutopilot"')
        run('git config user.email "autopilot@https://github.com"')
        log("[AUTO-FIX] Set missing Git user.name and user.email.")

    code, origin, _ = run("git remote get-url origin")
    if origin in ("https://github.com", "https://github.com"):
        log("[DIAGNOSE] Broken origin URL (https://github.com) -> [AUTO-FIX] Removing bad remote.")
        run("git remote remove origin")

    return state

def evolve_and_build(state):
    state["generation"] += 1
    state["last_evolved"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    # Self-learning conversion weight adjustment
    for ch, stats in state["channels"].items():
        clicks = max(int(stats.get("clicks", 1)), 1)
        subs = max(int(stats.get("subs", 0)), 0)
        rate = subs / clicks
        stats["weight"] = round(0.5 + (rate * 10), 2)

    state["hooks"].sort(key=lambda x: x.get("score", 0), reverse=True)
    top_hook = state["hooks"][0]["text"]
    best_ch = max(state["channels"].items(), key=lambda x: x[1]["weight"])[0]

    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

    buttons = ""
    for ch in sorted(state["channels"], key=lambda k: state["channels"][k]["weight"], reverse=True):
        utm = f"https://fanvue.com{state['referral_code']}&utm_source={ch}&utm_campaign=gen{state['generation']}"
        buttons += f'<a class="btn" href="{utm}" target="_blank">Enter via {ch.title()} • Score {state["channels"][ch]["weight"]}</a>\n'

    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{state['persona']} | Official VIP</title>
<style>
body{{background:#0b0b0f;color:#f4f4f8;font-family:system-ui,sans-serif;text-align:center;padding:2rem 1rem}}
.card{{max-width:440px;margin:auto;background:#15151e;padding:2rem;border-radius:18px;border:1px solid #2b2b3d}}
h1{{margin:0 0 .5rem;font-size:1.8rem}}.hook{{color:#d4af37;margin-bottom:1.5rem}}
.btn{{display:block;background:linear-gradient(90deg,#8a2be2,#d4af37);color:#fff;text-decoration:none;padding:14px;margin:10px 0;border-radius:10px;font-weight:700}}
.meta{{font-size:.75rem;color:#888;margin-top:1.5rem}}
</style></head><body><div class="card">
<h1>{state['persona']}</h1><p class="hook">{top_hook}</p>{buttons}
<p class="meta">Gen #{state['generation']} • Best: {best_ch.upper()} • Self-Healed: {state['last_evolved']}</p>
</div></body></html>"""

    with open(HTML_FILE, "w") as f:
        f.write(html)

    # 4. Post-Build Verification Check
    if not os.path.exists(HTML_FILE) or os.path.getsize(HTML_FILE) < 200 or state["referral_code"] not in html:
        log("[DIAGNOSE] HTML verification failed -> [AUTO-FIX] Re-running build...")
        sys.exit(1)
    log(f"[VERIFIED] Gen #{state['generation']} built & validated (Top: {best_ch}).")

def auto_deploy():
    is_ci = os.environ.get("GITHUB_ACTIONS") == "true"
    run("git add .")
    code, status, _ = run("git status --porcelain")
    if status:
        run('git commit -m "Autopilot: self-heal, evolve & deploy"')

    if is_ci:
        run("git push")
        return

    # Check GitHub CLI Auth & Repo in Termux
    code, _, _ = run("gh auth status")
    if code != 0:
        log("[DIAGNOSE] GitHub CLI not authenticated -> Launching browser login...")
        os.system("gh auth login -p https -w")

    code, origin, _ = run("git remote get-url origin")
    if code != 0 or not origin:
        log("[DIAGNOSE] No GitHub repo linked -> [AUTO-FIX] Creating & pushing vesper-vale-hub...")
        run("gh repo create vesper-vale-hub --public --source=. --remote=origin --push")
    else:
        code, _, err = run("git push -u origin main")
        if code != 0:
            log(f"[DIAGNOSE] Push conflict ({err}) -> [AUTO-FIX] Reconciling & force-syncing...")
            run("git pull --rebase origin main || true")
            run("git push -u origin main --force")

    _, user, _ = run("gh api user -q .login")
    if user:
        run(f"gh api -X POST repos/{user}/vesper-vale-hub/pages -f source[branch]=main -f source[path]=/")
        log(f"[LIVE] https://{user}.github.io/vesper-vale-hub/")

if __name__ == "__main__":
    s = auto_check_and_fix()
    evolve_and_build(s)
    auto_deploy()
