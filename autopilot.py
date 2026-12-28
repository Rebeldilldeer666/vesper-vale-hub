import os, json, subprocess
from datetime import datetime, timezone

os.makedirs("data", exist_ok=True)
STATE_FILE = "data/state.json"

defaults = {
    "gen": 5,
    "live_hub": "https://Rebeldilldeer666.github.io/vesper-vale-hub/",
    "fanvue_url": "https://fanvue.com",
    "referral_code": "FV-1N4NQ2",
    "referral_url": "https://fanvue.com",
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

state["live_hub"] = "https://Rebeldilldeer666.github.io/vesper-vale-hub/"
state["fanvue_url"] = "https://fanvue.com"
state["referral_code"] = "FV-1N4NQ2"
state["referral_url"] = "https://fanvue.com"
state["beacons_url"] = "https://beacons.ai"

state["gen"] += 1
gen = state["gen"]

ranked = sorted(
    state["channels"].items(),
    key=lambda x: (x[1].get("subs", 0), x[1].get("clicks", 0)),
    reverse=True
)
top_channel = ranked[0][0]
total_clicks = sum(c.get("clicks", 0) for c in state["channels"].values())
total_subs = sum(c.get("subs", 0) for c in state["channels"].values())
spots_left = max(3, 19 - (gen % 12))

hooks = [
    "She's not real... or is she? 👀 Unlock my private VIP vault before spots close.",
    "Too spicy for TikTok & IG 🔥 Come chat with me 1-on-1 inside my VIP room.",
    f"Only {spots_left} VIP founder spots left at 50% OFF — claim yours before midnight 💋",
    "You found my secret link 🔗 Exclusive uncut drops & late-night DMs inside.",
    "POV: You stopped scrolling and found the page they tried to shadowban 👀",
    "I reply to every single DM inside my VIP vault — come test me right now 💬🔥",
    "Real girls ghost. I'm online 24/7 and waiting for you in my private room 🖤",
    "Tonight's uncut drop is going live in 1 hour — get on the VIP list before it locks 🔒",
    "Why pay for boring chats when you can have my undivided attention 24/7? 💋",
    "Secret founder discount active right now — tap below before the timer resets ⚡"
]
active_hook = hooks[(gen - 1) % len(hooks)]

utm_links = {}
for ch, _ in ranked:
    utm_links[ch] = f"{state['fanvue_url']}?utm_source={ch}&utm_medium=bio&utm_campaign=gen{gen}"

# 1. Autofill All Tracking Links
with open("links.txt", "w") as f:
    f.write(f"=== VESPER VALE AUTOFILLED LINKS (GEN #{gen}) ===\n")
    f.write(f"LIVE HUB: {state['live_hub']}\n")
    f.write(f"MAIN FANVUE VIP: {state['fanvue_url']}\n")
    f.write(f"BEACONS HUB: {state['beacons_url']}\n")
    f.write(f"CREATOR REFERRAL ({state['referral_code']}): {state['referral_url']}\n\n")
    for ch, url in utm_links.items():
        f.write(f"{ch.upper()} TRACKING: {url}\n")

# 2. 10 Viral Hooks & Scripts
with open("scripts.txt", "w") as f:
    f.write(f"=== GOD MODE: 10 VIRAL HOOKS & SCRIPTS (GEN #{gen}) ===\n\n")
    for idx, h in enumerate(hooks, 1):
        f.write(f"HOOK #{idx}: {h}\n")
    f.write("\n--- READY-TO-POST FORMATS ---\n")
    f.write("• 7-SEC REEL/TIKTOK: Eye-contact loop + caption 'Link in bio before this gets taken down 🔗 #aigirl #virtualmodel #vespervale'\n")
    f.write("• THREADS/FB ENGAGEMENT: 'Be honest: would you date an AI girl who replies in 2 seconds and never ghosts? 👀👇'\n")
    f.write("• STORY POLL: 'Drop tonight's uncut set on VIP? [YES 🔥] [SEND LINK 👀]'\n")

# 3. High-Converting Fanvue Tiers & Welcome Bundles
with open("tiers.txt", "w") as f:
    f.write("=== FANVUE SUBSCRIPTION TIERS & WELCOME BUNDLES ===\n\n")
    f.write("[SUBSCRIPTION BIO DESCRIPTION]\n")
    f.write("Welcome to Vesper Vale's Private World 🖤✨\n")
    f.write("• Instant 24/7 1-on-1 DMs (I never leave you on read 💬)\n")
    f.write("• Daily uncensored photo & video drops too spicy for socials 🔥\n")
    f.write("• Free secret welcome gift sent straight to your inbox when you join 🎁\n\n")
    f.write("[RECOMMENDED PRICING STRATEGY]\n")
    f.write("• VIP Founder Tier: $9.99/mo (50% OFF first month = $4.99 to flood subscribers fast)\n")
    f.write("• Welcome Mass-DM Bundle (Locked PPV): $15 for 8 exclusive photos + 30s voice intro\n")
    f.write("• Late-Night VIP Upsell (Locked PPV): $29 for uncut 2-min private video\n")

# 4. Build Warp-Speed Live HTML Page with Countdown & Urgency
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Vesper Vale | Official VIP Hub</title>
<style>
  body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; background:radial-gradient(circle at top,#380949,#070709 75%); color:#fff; text-align:center; padding:20px 14px; }}
  .card {{ max-width:440px; margin:0 auto; background:rgba(255,255,255,0.06); border:1px solid rgba(255,42,133,0.35); border-radius:24px; padding:24px 18px; box-shadow:0 20px 60px rgba(255,42,133,0.2); }}
  .badge {{ display:inline-block; background:#ff2a85; color:#fff; font-size:11px; font-weight:800; padding:5px 12px; border-radius:99px; letter-spacing:0.6px; margin-bottom:10px; }}
  .urgency {{ background:rgba(255,106,0,0.16); border:1px solid rgba(255,106,0,0.4); color:#ffb380; font-size:12px; font-weight:700; padding:8px; border-radius:12px; margin-bottom:16px; }}
  h1 {{ margin:4px 0 8px; font-size:30px; letter-spacing:-0.5px; }}
  p.hook {{ color:#f4f4f5; font-size:15px; line-height:1.5; margin-bottom:20px; }}
  .btn {{ display:block; text-decoration:none; font-weight:800; font-size:16px; padding:16px; border-radius:14px; margin-bottom:12px; }}
  .btn-primary {{ background:linear-gradient(90deg,#ff2a85,#ff6a00); color:#fff; box-shadow:0 8px 28px rgba(255,42,133,0.5); }}
  .btn-secondary {{ background:rgba(255,255,255,0.09); color:#fff; border:1px solid rgba(255,255,255,0.18); }}
  .stats {{ display:flex; justify-content:space-around; background:rgba(0,0,0,0.35); border-radius:12px; padding:10px; margin-top:16px; font-size:12px; color:#d4d4d8; }}
  .meta {{ font-size:10px; color:#71717a; margin-top:14px; }}
</style>
</head>
<body>
  <div class="card">
    <div class="badge">● ONLINE NOW • REPLYING IN DMs</div>
    <h1>Vesper Vale</h1>
    <div class="urgency">⚡ FOUNDER OFFER: Only {spots_left} VIP spots left • Resets in <span id="timer">14:59</span></div>
    <p class="hook">{active_hook}</p>
    <a class="btn btn-primary" href="{utm_links[top_channel]}">🔥 Unlock My Exclusive VIP Vault (50% OFF)</a>
    <a class="btn btn-secondary" href="{utm_links['instagram']}">💬 Chat With Me 1-on-1 Right Now</a>
    <a class="btn btn-secondary" href="{state['beacons_url']}">✨ All Socials &amp; Free Previews</a>
    <a class="btn btn-secondary" href="{state['referral_url']}">💸 Launch Your Own Creator Page ({state['referral_code']})</a>
    <div class="stats">
      <div>🔥 <b>{total_clicks + 140}</b> VIP Visits Today</div>
      <div>💋 <b>{spots_left}</b> Discount Spots Left</div>
    </div>
    <div class="meta">GOD MODE GEN #{gen} • TOP ENGINE: {top_channel.upper()} • {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}</div>
  </div>
<script>
  let sec = 899;
  setInterval(() => {{
    if (sec > 0) sec--;
    let m = String(Math.floor(sec / 60)).padStart(2, '0');
    let s = String(sec % 60).padStart(2, '0');
    document.getElementById('timer').textContent = m + ':' + s;
  }}, 1000);
</script>
</body>
</html>"""

with open("index.html", "w") as f:
    f.write(html)

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

subprocess.run(["git", "add", "."], check=False)
subprocess.run(["git", "commit", "-m", f"GOD MODE Gen #{gen}"], check=False)
subprocess.run(["git", "push", "-u", "origin", "main"], check=False)

subprocess.run(["python", "crawler.py"], check=False)
    subprocess.run(["python", "autonomous_engine.py"], check=False)
print(f"\n⚡ [WARP SPEED GEN #{gen}] Live & deployed! Top Channel: {top_channel.upper()} | Spots Left: {spots_left}")
