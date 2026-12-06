"""The sponsor-read QR overlay: a QR code in the BOTTOM-RIGHT corner with a caption under
it, as one transparent PNG the size of the frame, to sit on a video track above the
"AD" overlay (`ad_overlay.py`) while the read mentions the code.

    python -m bpkfigures.qr_overlay <url> --caption "(filler QR code)" \\
        --out footage/ad/overlay/qr_<name>.png

  * Placement (the user's call, 2026-12-02): bottom right, mirroring the AD overlay's
    logo in the top right: the same right margin (`ad_overlay.LOGO_RIGHT`), and the
    caption's bottom as far from the frame's bottom as the logo's top is from its top
    (`ad_overlay.LOGO_TOP`). `--size`, `--right`, `--bottom` change it, in pixels of
    a 1920x1080 frame.
  * The code is black on a white square with a quiet zone, which scanners need
    whatever is behind it; the caption is black Inter Bold, centred under it.
  * The QR itself comes from macOS Core Image (`qr_png.swift`), so this runs on the
    Macs only. Error correction M by default.
  * DaVinci caches media by PATH: a changed QR gets a NEW file name.
  * `--image <png>` places a code the SPONSOR supplied (their artwork, e.g. a logo in
    the middle) instead of generating one; the url argument is then left out. The
    image is kept as given, except that its own background colour is extended until
    the quiet zone is QUIET modules wide (module size read off the top-left finder
    pattern, which is 7 modules), and it is scaled smoothly to `--size`. Check it
    still scans (PUBLISHING.md). First used 2026-12-06 for wheel-of-fortune's
    Displate code.
"""
import argparse
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

from bpkfigures.ad_overlay import LOGO_RIGHT, LOGO_TOP, LOGO_WIDTH, _font

QR_SIZE = LOGO_WIDTH                 # the white square, quiet zone included
QR_BOTTOM = LOGO_TOP                 # frame bottom to the bottom of the caption
QUIET = 4                            # modules of white around the code (the QR spec's)
CAPTION_SIZE = 30
CAPTION_GAP = 12
INK = (0, 0, 0, 255)
SWIFT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qr_png.swift")


def qr_modules(text, level="M"):
    """The QR code as a 1-pixel-per-module black/white image (no quiet zone)."""
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "qr.png")
        subprocess.run(["swift", SWIFT, text, out, level], check=True,
                       capture_output=True, text=True)
        img = Image.open(out).convert("L")
        img.load()
    return img.crop(Image.eval(img, lambda v: 255 - v).getbbox())   # trim CI's margin


def supplied_code(path):
    """A sponsor's QR image, its margin widened in its own background colour to QUIET
    modules. Returns (image, modules across the code)."""
    src = Image.open(path).convert("RGB")
    dark = Image.eval(src.convert("L"), lambda v: 255 if v < 100 else 0)
    l, t, r, b = dark.getbbox()
    y, x, run = t + 1, l, 0                      # top-left finder: 7 dark modules wide
    while x < r and dark.getpixel((x, y)):
        x, run = x + 1, run + 1
    module = run / 7
    need = round(QUIET * module)
    pad = max(0, need - min(l, t, src.width - r, src.height - b))
    bg = src.getpixel((1, 1))
    out = Image.new("RGB", (src.width + 2 * pad, src.height + 2 * pad), bg)
    out.paste(src, (pad, pad))
    return out, round((r - l) / module)


def build_supplied(path, caption, width=1920, height=1080, size=QR_SIZE, bottom=QR_BOTTOM,
                   right=LOGO_RIGHT):
    s = width / 1920
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    code, n = supplied_code(path)
    box = round(size * s)
    cap_h, font = 0, None
    if caption:
        font = _font(round(CAPTION_SIZE * s))
        l, t, r, b = draw.textbbox((0, 0), caption, font=font)
        cap_h = CAPTION_GAP * s + (b - t)
    x0 = round(width - right * s - box)
    y0 = round(height - bottom * s - cap_h - box)
    img.paste(code.resize((box, box), Image.LANCZOS).convert("RGBA"), (x0, y0))
    if caption:
        draw.text((x0 + (box - (r - l)) / 2 - l, y0 + box + CAPTION_GAP * s - t), caption,
                  font=font, fill=INK)
    return img, n


def build(text, caption, width=1920, height=1080, size=QR_SIZE, bottom=QR_BOTTOM,
          right=LOGO_RIGHT, level="M"):
    s = width / 1920
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    mods = qr_modules(text, level)
    n = mods.width + 2 * QUIET
    px = round(size * s) // n                      # whole pixels per module: crisp
    box = px * n

    cap_h, font = 0, None
    if caption:
        font = _font(round(CAPTION_SIZE * s))
        l, t, r, b = draw.textbbox((0, 0), caption, font=font)
        cap_h = CAPTION_GAP * s + (b - t)
    x0 = round(width - right * s - box)
    y0 = round(height - bottom * s - cap_h - box)

    draw.rectangle((x0, y0, x0 + box - 1, y0 + box - 1), fill=(255, 255, 255, 255))
    code = mods.resize((mods.width * px, mods.height * px), Image.NEAREST)
    img.paste(Image.new("RGBA", code.size, INK), (x0 + QUIET * px, y0 + QUIET * px),
              Image.eval(code, lambda v: 255 - v))
    if caption:
        draw.text((x0 + (box - (r - l)) / 2 - l, y0 + box + CAPTION_GAP * s - t), caption,
                  font=font, fill=INK)
    return img, mods.width


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("url", nargs="?", help="what the QR code encodes (not with --image)")
    ap.add_argument("--image", help="a supplied QR image to place instead of generating one")
    ap.add_argument("--caption", default="", help="text under the code")
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--size", type=float, default=QR_SIZE)
    ap.add_argument("--bottom", type=float, default=QR_BOTTOM)
    ap.add_argument("--right", type=float, default=LOGO_RIGHT)
    ap.add_argument("--level", default="M", choices="LMQH")
    ap.add_argument("--preview", metavar="FRAME",
                    help="also write <out>_preview.png over this frame (with any other "
                         "overlay PNGs given by --under)")
    ap.add_argument("--under", nargs="*", default=[], help="overlays to draw first in the preview")
    a = ap.parse_args(argv)

    if bool(a.url) == bool(a.image):
        ap.error("give a url, or --image, not both")
    if a.image:
        img, n = build_supplied(a.image, a.caption, a.width, a.height, a.size, a.bottom,
                                a.right)
    else:
        img, n = build(a.url, a.caption, a.width, a.height, a.size, a.bottom, a.right,
                       a.level)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    img.save(a.out)
    print(f"[qr_overlay] wrote {a.out}: {a.image or a.url!r}, {n}x{n} modules")
    if a.preview:
        bg = Image.open(a.preview).convert("RGBA").resize((a.width, a.height))
        for u in a.under:
            bg.alpha_composite(Image.open(u).convert("RGBA"))
        bg.alpha_composite(img)
        p = os.path.splitext(a.out)[0] + "_preview.png"
        bg.convert("RGB").save(p)
        print(f"[qr_overlay] wrote {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
