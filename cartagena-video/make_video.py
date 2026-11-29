#!/usr/bin/env python3
"""Build a ~60s surprise slideshow: photos with Ken Burns + crossfades, then a Cartagena trip reveal.

Usage: python3 make_video.py <photos_dir> <output.mp4> [--music song.mp3] [--fps 30]
Photos are used in filename order (prefix them 01_, 02_, ... to control the sequence).
"""
import argparse
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

try:
    import pillow_heif

    pillow_heif.register_heif_opener()
except ImportError:
    pass

W, H = 1920, 1080
TOTAL = 60.0
XFADE = 0.8
FONT_BOLD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
FONT_LIGHT = "/usr/share/fonts/opentype/inter/InterDisplay-Light.otf"

# (seconds, [(text, size, bold)], palette) — order is the story arc.
INTRO = [(4.0, [("Para Papá y Mamá", 110, True), ("con todo nuestro amor", 54, False)], "dusk")]
OUTRO = [
    (3.5, [("Tantos años juntos…", 96, True), ("merecen celebrarse a lo grande", 54, False)], "dusk"),
    (4.5, [("¡Nos vamos a Cartagena!", 120, True), ("los 4", 64, False)], "caribe"),
    (4.5, [("Jueves 21 → Domingo 24", 104, True), ("de enero", 64, False)], "caribe"),
    (5.0, [("Feliz aniversario", 120, True), ("Santiago y Camilo ♥", 60, False)], "sunset"),
]
PALETTES = {
    "dusk": ((24, 40, 72), (196, 98, 88)),
    "caribe": ((0, 109, 135), (64, 196, 190)),
    "sunset": ((236, 120, 80), (250, 196, 110)),
}


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype("DejaVuSans-Bold.ttf" if "Bold" in path else "DejaVuSans.ttf", size)


def gradient(top, bottom):
    col = Image.new("RGB", (1, H))
    for y in range(H):
        t = y / (H - 1)
        col.putpixel((0, y), tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)))
    return col.resize((W, H))


def card(lines, palette):
    img = gradient(*PALETTES[palette])
    d = ImageDraw.Draw(img)
    fonts = [font(FONT_BOLD if bold else FONT_LIGHT, size) for _, size, bold in lines]
    heights = [d.textbbox((0, 0), t, font=f)[3] for (t, _, _), f in zip(lines, fonts)]
    gap = 34
    y = (H - sum(heights) - gap * (len(lines) - 1)) // 2
    for (text, _, _), f, h in zip(lines, fonts, heights):
        x = (W - d.textlength(text, font=f)) // 2
        d.text((x + 3, y + 4), text, font=f, fill=(0, 0, 0, 90))
        d.text((x, y), text, font=f, fill=(255, 255, 255))
        y += h + gap
    return img


def photo_slide(path, scale=1.12):
    """Photo fitted on a blurred copy of itself, rendered oversized for Ken Burns movement."""
    sw, sh = int(W * scale), int(H * scale)
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    bg = ImageOps.fit(im, (sw, sh)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (0, 0, 0)), 0.35)
    fg = im.copy()
    fg.thumbnail((sw, sh), Image.LANCZOS)
    bg.paste(fg, ((sw - fg.width) // 2, (sh - fg.height) // 2))
    return bg


def ken_burns(slide, t, i):
    """t in [0,1]. Alternate zoom-in / zoom-out with a gentle drift."""
    ease = 0.5 - 0.5 * math.cos(math.pi * t)
    z = ease if i % 2 == 0 else 1 - ease
    sw, sh = slide.size
    cw, ch = W + (sw - W) * (1 - z), H + (sh - H) * (1 - z)
    dx = (sw - cw) * (0.5 + 0.3 * (ease - 0.5) * (1 if i % 3 else -1))
    dy = (sh - ch) * 0.5
    return slide.resize((W, H), Image.BILINEAR, box=(dx, dy, dx + cw, dy + ch))


def text_anim(img, t, dur):
    """Gentle zoom on text cards."""
    z = 1 + 0.04 * (t / dur)
    cw, ch = W / z, H / z
    return img.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("photos")
    ap.add_argument("out")
    ap.add_argument("--music")
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()

    exts = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp"}
    photos = sorted(p for p in Path(a.photos).iterdir() if p.suffix.lower() in exts)
    if not photos:
        sys.exit("no photos found")

    text_time = sum(d for d, _, _ in INTRO + OUTRO)
    # Every segment overlaps the next by XFADE, so add those back to hit TOTAL.
    n_seg = len(INTRO) + len(OUTRO) + len(photos)
    per_photo = (TOTAL + XFADE * (n_seg - 1) - text_time) / len(photos)
    print(f"{len(photos)} photos x {per_photo:.2f}s", file=sys.stderr)

    segs = [("card", d, card(lines, pal)) for d, lines, pal in INTRO]
    segs += [("photo", per_photo, photo_slide(p)) for p in photos]
    segs += [("card", d, card(lines, pal)) for d, lines, pal in OUTRO]

    def frame(seg_idx, t):
        kind, dur, img = segs[seg_idx]
        return ken_burns(img, t / dur, seg_idx) if kind == "photo" else text_anim(img, t, dur)

    fps = a.fps
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(fps), "-i", "-"]
    if a.music:
        cmd += ["-i", a.music, "-af", f"afade=t=in:d=1.5,afade=t=out:st={TOTAL - 3}:d=3", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    cmd += ["-c:a", "aac", "-b:a", "192k"] if a.music else []
    cmd += ["-t", str(TOTAL), a.out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    starts, s = [], 0.0
    for _, dur, _ in segs:
        starts.append(s)
        s += dur - XFADE
    black = Image.new("RGB", (W, H))
    for n in range(int(TOTAL * fps)):
        gt = n / fps
        active = [i for i, st in enumerate(starts) if st <= gt < st + segs[i][1]]
        if not active:
            img = black
        else:
            i = active[-1]
            img = frame(i, gt - starts[i])
            if len(active) > 1:  # crossfade from previous segment
                j = active[-2]
                alpha = min(1.0, (gt - starts[i]) / XFADE)
                img = Image.blend(frame(j, gt - starts[j]), img, alpha)
        # fade in from / out to black
        fade = min(1.0, gt / 1.0, (TOTAL - gt) / 1.5)
        if fade < 1.0:
            img = Image.blend(black, img, max(0.0, fade))
        ff.stdin.write(img.tobytes())
    ff.stdin.close()
    sys.exit(ff.wait())


if __name__ == "__main__":
    main()
