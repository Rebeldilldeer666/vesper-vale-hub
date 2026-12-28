import os, json, subprocess
from datetime import datetime, timezone

os.makedirs("data", exist_ok=True)
STATE_FILE = "data/state.json"

defaults = {
    "gen": 3,
    "fanvue_url": "https://fanvue.com",
    "referral_code": "FV-1N4NQ2",
    "beacons_url": "https://beacons.ai",
    "channels": {
        "tiktok": {"clicks": 12, "subs": 2},
        "instagram": {"clicks": 5, "subs": 1},
        "threads": {"clicks": 3, "subs": 0},
        "facebook": {"clicks": 2, "subs": 0}
    }
}

state = {}
if os.path.exists(STATE_FILE):
    try:
        with open(STATE_FILE, "r") as f:
            state = json.load(f)
    except Exception:
        state = {}

for k, v in defaults.items():
    if k not in state or not isinstance(state[k], type(v)):
        state[k] = v

state["gen"] += 1
gen = state["gen"]

ranked = sorted(
    state["channels"].items(),
    key=lambda x: (x[1].get("subs", 0), x[1].get("clicks", 0)),
    reverse=True
)
top_channel = ranked[0][0]

hooks = [
    "She's not real... or is she? 👀 Unlock my private VIP vault before spots close.",
    "Too spicy for TikTok & IG 🔥 Come chat with me 1-on-1 inside my VIP room.",
    "Only 15 VIP founder spots left at 50% OFF — claim yours before midnight 💋",
    "You found my secret link 🔗 Exclusive uncut drops & late-night DMs inside."
]
active_hook = hooks[(gen - 1) % len(hooks)]

live_hub = "https://github.io"
ref_url = f"https://fanvue.com{state['referral_code']}"

utm_links = {}
for ch, _ in ranked:
    utm_links[ch] = f"{state['fanvue_url']}?utm_source={ch}&utm_medium=bio&utm_campaign=gen{gen}"

with open("links.txt", "w") as f:
    f.write(f"=== VESPER VALE TRACKING LINKS (GEN #{gen}) ===\n")
    f.write(f"LIVE HUB: {live_hub}\n")
    f.write(f"CREATOR REFERRAL ({state['referral_code']}): {ref_url}\n\n")
    for ch, url in utm_links.items():
        f.write(f"{ch.upper()}: {url}\n")

with open("scripts.txt", "w") as f:
    f.write(f"=== COPY-PASTE VIRAL SCRIPTS (GEN #{gen}) ===\n\n")
    f.write("1. TIKTOK / REELS (7-SEC LOOP):\n")
    f.write("Visual: Slow zoom eye-contact + wink.\n")
    f.write("On-Screen Text: POV: You finally found the secret page they tried to hide 👀\n")
    f.write("Caption: Link in bio before this gets taken down 🔗 #aigirl #virtualmodel #vespervale\n\n")
    f.write("2. THREADS / X ENGAGEMENT BAIT:\n")
    f.write("Be honest: would you date an AI girl who replies in 2 seconds and never ghosts? 👀👇\n\n")
    f.write("3. STORY POLL:\n")
    f.write("Should I drop tonight's uncut set on VIP? [YES 🔥] [SEND LINK 👀]\n")

with open("dm_closers.txt", "w") as f:
    f.write("=== COPY-PASTE DM MONEY CLOSERS ===\n\n")
    f.write("WHEN THEY SAY 'HEY':\n")
    f.write(f"Hey babe 😘 I barely check DMs here because it gets crazy—come message me on my VIP page where I actually reply to everyone + send a free welcome gift 🎁: {utm_links[top_channel]}\n\n")
    f.write("WHEN THEY ASK FOR PICS:\n")
    f.write(f"I can't send those here without getting banned 😅 Everything uncensored is waiting for you right here: {utm_links[top_channel]}\n\n")
    f.write("CREATOR REFERRAL PITCH (EARN PASSIVE %):\n")
    f.write(f"Want to launch your own AI or creator page? Use my VIP invite code {state['referral_code']} for fast-track approval: {ref_url}\n")

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Vesper Vale | Official VIP Hub</title>
<style>
  body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; background:radial-gradient(circle at top,#2b0938,#09090b 70%); color:#fff; text-align:center; padding:24px 16px; }}
  .card {{ max-width:440px; margin:0 auto; background:rgba(255,255,255,0.06); border:1px solid rgba(255,255,255,0.12); border-radius:24px; padding:28px 20px; box-shadow:0 20px 50px rgba(0,0,0,0.6); }}
  .badge {{ display:inline-block; background:#ff2a85; color:#fff; font-size:12px; font-weight:700; padding:5px 12px; border-radius:99px; letter-spacing:0.5px; margin-bottom:12px; }}
  h1 {{ margin:4px 0 8px; font-size:28px; letter-spacing:-0.5px; }}
  p.hook {{ color:#e4e4e7; font-size:15px; line-height:1.5; margin-bottom:24px; }}
  .btn {{ display:block; text-decoration:none; font-weight:700; font-size:16px; padding:16px; border-radius:14px; margin-bottom:12px; }}
  .btn-primary {{ background:linear-gradient(90deg,#ff2a85,#ff6a00); color:#fff; box-shadow:0 8px 25px rgba(255,42,133,0.4); }}
  .btn-secondary {{ background:rgba(255,255,255,0.1); color:#fff; border:1px solid rgba(255,255,255,0.18); }}
  .meta {{ font-size:11px; color:#71717a; margin-top:20px; }}
</style>
</head>
<body>
  <div class="card">
    <div class="badge">● ONLINE NOW • VIP OPEN</div>
    <h1>Vesper Vale</h1>
    <p class="hook">{active_hook}</p>
    <a class="btn btn-primary" href="{utm_links[top_channel]}">🔥 Unlock My Exclusive VIP Vault</a>
    <a class="btn btn-secondary" href="{utm_links['instagram']}">💬 Chat With Me 1-on-1</a>
    <a class="btn btn-secondary" href="{state['beacons_url']}">✨ All Socials &amp; Free Previews</a>
    <a class="btn btn-secondary" href="{ref_url}">💸 Start Your Own Creator Page (Code: {state['referral_code']})</a>
    <div class="meta">Auto-Evolved Gen #{gen} • Top Traffic: {top_channel.upper()} • Updated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}</div>
  </div>
</body>
</html>"""

with open("index.html", "w") as f:
    f.write(html)

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

subprocess.run(["git", "add", "."], check=False)
subprocess.run(["git", "commit", "-m", f"Auto-evolve Gen #{gen}"], check=False)
subprocess.run(["git", "push", "-u", "origin", "main"], check=False)

print(f"\n[EVOLVED GEN #{gen}] Top Channel: {top_channel.upper()}")
print(f"[LIVE SITE] {live_hub}")
print("[READY FILES] links.txt | scripts.txt | dm_closers.txt\n")
