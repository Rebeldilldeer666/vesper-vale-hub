import os, glob, json, subprocess

BASE = os.path.expanduser("~/vesper-hub")
STATE_FILE = os.path.join(BASE, "data", "state.json")
RENDER_DIR = os.path.join(BASE, "renders")

if not os.path.exists(STATE_FILE):
    subprocess.run(["python", os.path.join(BASE, "dezrebel_brain.py")], check=False)

with open(STATE_FILE, "r") as f:
    state = json.load(f)

channels = state.get("channels", {})
ranked = sorted(channels.items(), key=lambda x: x[1].get("weight", 1.0), reverse=True)
top_ch = ranked[0][0] if ranked else "tiktok"

reels = sorted(glob.glob(os.path.join(RENDER_DIR, "vesper_reel_*.mp4")), key=os.path.getmtime, reverse=True)
if not reels:
    subprocess.run(["python", os.path.join(BASE, "render.py")], check=True)
    reels = sorted(glob.glob(os.path.join(RENDER_DIR, "vesper_reel_*.mp4")), key=os.path.getmtime, reverse=True)

latest_reel = reels[0]
hub_link = "https://rebeldilldeer666.github.io/vesper-vale-hub/?utm_source=" + top_ch + "&utm_medium=post"

caption = (
    "She's not real. The obsession is. Built 100% on a phone—unlock Vesper Vale's "
    "private vault before the Dec 31 cutoff. Link in bio -> " + hub_link + " "
    "#aigirl #virtualmodel #aiinfluencer #digitalmuse #vespervale #dezrebel"
)

copied = False
try:
    p = subprocess.Popen(["termux-clipboard-set"], stdin=subprocess.PIPE)
    p.communicate(input=caption.encode())
    copied = (p.returncode == 0)
except Exception:
    pass

print("\n" + "=" * 58)
print(f"  DEZREBEL ONE-TAP LAUNCHER  //  TARGET: {top_ch.upper()}")
print("=" * 58)
print("VIDEO ARMED : " + latest_reel)
print("CLIPBOARD   : " + ("CAPTION COPIED (LONG-PRESS & PASTE)" if copied else "COPY BELOW:"))
print("-" * 58)
print(caption)
print("-" * 58)

try:
    subprocess.Popen(["termux-share", "-a", "send", latest_reel])
    print("[ANDROID SHARE SHEET TRIGGERED] Select TikTok, IG, or Threads!")
except Exception:
    print("[GALLERY READY] File is in /sdcard/Download/" + os.path.basename(latest_reel))

subprocess.run(["python", os.path.join(BASE, "win.py"), top_ch, "click", "5"], check=False)
print("=" * 58 + "\n")
