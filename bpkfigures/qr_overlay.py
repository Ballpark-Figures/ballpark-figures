"""The sponsor-read QR overlay: a QR code in the top-right corner with a caption under
it, as one transparent PNG the size of the frame, to sit on a video track above the
"AD" overlay (`ad_overlay.py`) while the read mentions the code.

    python -m bpkfigures.qr_overlay <url> --caption "(filler QR code)" \\
        --out footage/ad/overlay/qr_<name>.png

  * Placement (2026-12-02): right-aligned with the ad overlay's logo and the same
    width, just UNDER it (`ad_overlay.LOGO_*`), so the two can show together.
    `--top` / `--size` move and size it, in pixels of a 1920x1080 frame.
  * The code is black on a white square with a quiet zone, which scanners need
    whatever is behind it; the caption is black Inter Bold, centred under it.
  * The QR itself comes from macOS Core Image (`qr_png.swift`), so this runs on the
    Macs only. Error correction M by default.
  * DaVinci caches media by PATH: a changed QR gets a NEW file name.
"""
import argparse
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

from bpkfigures.ad_overlay import LOGO_RIGHT, LOGO_TOP, LOGO_WIDTH, _font

QR_SIZE = LOGO_WIDTH                 # the white square, quiet zone included
QR_TOP = LOGO_TOP + 65 + 28          # under the 65 px-tall logo, with a gap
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


def build(text, caption, width=1920, height=1080, size=QR_SIZE, top=QR_TOP,
          right=LOGO_RIGHT, level="M"):
    s = width / 1920
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    mods = qr_modules(text, level)
    n = mods.width + 2 * QUIET
    box = round(size * s)
    px = box // n                                  # whole pixels per module: crisp
    box = px * n
    x0, y0 = round(width - right * s - box), round(top * s)
    draw = ImageDraw.Draw(img)
    draw.rectangle((x0, y0, x0 + box - 1, y0 + box - 1), fill=(255, 255, 255, 255))
    code = mods.resize((mods.width * px, mods.height * px), Image.NEAREST)
    black = Image.new("RGBA", code.size, INK)
    img.paste(black, (x0 + QUIET * px, y0 + QUIET * px), Image.eval(code, lambda v: 255 - v))
    if caption:
        font = _font(round(CAPTION_SIZE * s))
        l, t, r, b = draw.textbbox((0, 0), caption, font=font)
        draw.text((x0 + (box - (r - l)) / 2 - l, y0 + box + CAPTION_GAP * s - t), caption,
                  font=font, fill=INK)
    return img, mods.width


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("url", help="what the QR code encodes")
    ap.add_argument("--caption", default="", help="text under the code")
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--size", type=float, default=QR_SIZE)
    ap.add_argument("--top", type=float, default=QR_TOP)
    ap.add_argument("--right", type=float, default=LOGO_RIGHT)
    ap.add_argument("--level", default="M", choices="LMQH")
    ap.add_argument("--preview", metavar="FRAME",
                    help="also write <out>_preview.png over this frame (with any other "
                         "overlay PNGs given by --under)")
    ap.add_argument("--under", nargs="*", default=[], help="overlays to draw first in the preview")
    a = ap.parse_args(argv)

    img, n = build(a.url, a.caption, a.width, a.height, a.size, a.top, a.right, a.level)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    img.save(a.out)
    print(f"[qr_overlay] wrote {a.out}: {a.url!r}, {n}x{n} modules")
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
