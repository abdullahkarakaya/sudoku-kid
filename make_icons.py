"""PWA simgelerini üretir: icons/*.png (bir kez çalıştırmak yeterli)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "icons"
OUT.mkdir(exist_ok=True)
BG, LINE, CELL = (255, 183, 3), (106, 76, 147), (255, 255, 255)
EMOJI = ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf", 109)  # renkli emoji yalnızca 109 px'te çizilir


def icon(size, maskable):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0) if not maskable else BG + (255,))
    d = ImageDraw.Draw(img)
    if not maskable:
        d.rounded_rectangle([0, 0, size - 1, size - 1], radius=size // 5, fill=BG + (255,))
    m = size * (0.2 if maskable else 0.12)
    s = (size - 2 * m) / 2
    d.rounded_rectangle([m, m, size - m, size - m], radius=int(s * 0.18), fill=CELL, outline=LINE, width=max(2, size // 40))
    d.line([(size / 2, m), (size / 2, size - m)], fill=LINE, width=max(2, size // 40))
    d.line([(m, size / 2), (size - m, size / 2)], fill=LINE, width=max(2, size // 40))
    for (r, c), t in {(0, 0): "🍎", (1, 1): "🍌", (0, 1): "🍇", (1, 0): "🥝"}.items():
        g = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((70, 70), t, font=EMOJI, embedded_color=True, anchor="mm")
        k = int(s * 0.7)
        g = g.resize((k, k), Image.LANCZOS)
        img.alpha_composite(g, (int(m + c * s + (s - k) / 2), int(m + r * s + (s - k) / 2)))
    return img


for s in (192, 512):
    icon(s, False).save(OUT / f"icon-{s}.png")
    icon(s, True).save(OUT / f"maskable-{s}.png")
icon(180, True).convert("RGB").save(OUT / "apple-touch-icon.png")
icon(64, False).save(OUT / "favicon.png")
print(sorted(p.name for p in OUT.iterdir()))
