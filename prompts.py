import datetime

now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

prompts = [
    ("01. Cyber-Noir VIP Cover", "Editorial night portrait of Vesper Vale, moody neon crimson and electric blue rim lighting, fitted black leather jacket, intense eye contact, rain-slicked city bokeh, 85mm f/1.4, photorealistic, 8k"),
    ("02. Late-Night Studio POV", "Candid over-the-shoulder shot of Vesper Vale at a glowing dual-monitor creator desk, warm amber desk lamp, messy dark waves, soft film grain, natural skin texture, shallow depth of field, cinematic"),
    ("03. Penthouse Velvet Drop", "High-fashion luxury penthouse interior at dusk, Vesper Vale in dark burgundy satin, floor-to-ceiling skyline windows, golden hour rim light, Vogue editorial style, 50mm lens, ultra-detailed"),
    ("04. Neon Arcade Teaser", "Retro-futuristic neon arcade at midnight, Vesper Vale leaning against a glowing cabinet, magenta and cyan reflections on skin, playful smirk, 35mm street photography, crisp focus, 8k"),
    ("05. Morning Coffee Intimate", "Soft morning sunlight streaming through sheer curtains, Vesper Vale wrapped in an oversized knit sweater holding a black ceramic mug, natural minimal makeup, warm cozy tones, 85mm portrait"),
    ("06. Red Carpet Flash", "Paparazzi flash photography style, Vesper Vale stepping out in a sleek black evening dress, dramatic high-contrast lighting, confident pose, glossy magazine aesthetic, sharp detail"),
    ("07. Rooftop Sunset Silhouette", "Golden sunset on a downtown rooftop, Vesper Vale looking back toward camera, wind in dark hair, warm lens flare, cinematic color grading, anamorphic widescreen"),
    ("08. Cyberpunk Hologram Loop (Kling/Video)", "Smooth 5-second slow-motion video of Vesper Vale turning toward the camera in a neon-lit loft, subtle hair movement, holographic UI reflections in her eyes, cinematic 24fps"),
    ("09. Silk & Shadow Close-Up", "Dramatic chiaroscuro studio close-up portrait of Vesper Vale, Venetian blind shadow stripes across face, smoldering gaze, crisp catchlights in eyes, medium format camera, 8k"),
    ("10. New Year's Eve Countdown VIP", "Glamorous midnight celebration aesthetic, Vesper Vale holding a sparkling glass under warm gold bokeh lights, metallic accents, celebratory luxury vibe, editorial portrait, 8k")
]

print("\n" + "█" * 58)
print(f"  VESPER VALE // 10-DROP VISUAL ARSENAL ({now})")
print("█" * 58 + "\n")

for title, p in prompts:
    print(f"[{title}]")
    print(f"  {p}\n")

print("█" * 58)
print("  TIP: Pair any render with 'play' hooks & log hits with 'win'")
print("█" * 58 + "\n")
