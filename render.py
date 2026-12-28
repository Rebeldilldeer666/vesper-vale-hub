import os, sys, glob, subprocess, datetime
from PIL import Image, ImageDraw

BASE = os.path.expanduser("~/vesper-hub")
AUDIO_DIR = os.path.join(BASE, "audio")
RENDER_DIR = os.path.join(BASE, "renders")
os.makedirs(AUDIO_DIR, exist_ok=True)
os.makedirs(RENDER_DIR, exist_ok=True)

ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
img_arg = sys.argv[1] if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else None
hook_text = " ".join(sys.argv[2:]).strip() if len(sys.argv) > 2 else "Zero studio. Built on a phone. Watch what Vesper Vale just unlocked. Link in bio."

if not img_arg:
    dl_imgs = sorted(
        glob.glob("/sdcard/Download/*.jpg") + glob.glob("/sdcard/Download/*.png") +
        glob.glob("/sdcard/Pictures/*.jpg") + glob.glob("/sdcard/Pictures/*.png"),
        key=os.path.getmtime, reverse=True
    )
    if dl_imgs:
        img_arg = dl_imgs[0]
    else:
        img_arg = os.path.join(RENDER_DIR, f"card_{ts}.png")
        im = Image.new("RGB", (1080, 1920), (12, 12, 18))
        d = ImageDraw.Draw(im)
        d.rectangle([40, 40, 1040, 1880], outline=(225, 29, 72), width=8)
        d.text((140, 820), "VESPER VALE // VIP VAULT", fill=(255, 255, 255))
        d.text((140, 920), "POWERED BY DEZREBEL MEDIA", fill=(251, 113, 133))
        d.text((140, 1020), "LINK IN BIO -> DEC 31 CUTOFF", fill=(161, 161, 170))
        im.save(img_arg)

mp3_file = os.path.join(AUDIO_DIR, f"vesper_{ts}.mp3")
subprocess.run(["edge-tts", "--voice", "en-US-AvaNeural", "--rate=+5%", "--text", hook_text, "--write-media", mp3_file], check=True)

out_mp4 = os.path.join(RENDER_DIR, f"vesper_reel_{ts}.mp4")
subprocess.run([
    "ffmpeg", "-y", "-loop", "1", "-i", img_arg, "-i", mp3_file,
    "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0008,1.12)':d=180:s=1080x1920",
    "-c:v", "libx264", "-tune", "stillimage", "-c:a", "aac", "-b:a", "192k",
    "-pix_fmt", "yuv420p", "-shortest", out_mp4
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

subprocess.run(["cp", out_mp4, "/sdcard/Download/"], check=False)
print(f"\n[REEL RENDERED] {out_mp4}")
print(f"[GALLERY READY] Copied to /sdcard/Download/{os.path.basename(out_mp4)}\n")
