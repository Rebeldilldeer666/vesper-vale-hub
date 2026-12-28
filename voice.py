import os, sys, subprocess, datetime

OUT_DIR = os.path.expanduser("~/vesper-hub/audio")
os.makedirs(OUT_DIR, exist_ok=True)

text = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else "Zero studio. Built on a phone. Watch what Vesper Vale just unlocked. Link in bio."
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
out_file = os.path.join(OUT_DIR, f"vesper_{ts}.mp3")

subprocess.run([
    "edge-tts",
    "--voice", "en-US-AvaNeural",
    "--rate=+5%",
    "--text", text,
    "--write-media", out_file
], check=True)

print(f"\n[VOICEOVER READY] Saved to: {out_file}")
print("Tip: Copy to your phone's Download folder with:")
print(f"  cp {out_file} /sdcard/Download/\n")
