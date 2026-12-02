"""The sponsor-read overlay: "AD" in the top-left corner, the sponsor's logo in the
top-right, as one transparent PNG the size of the frame.

    python -m bpkfigures.ad_overlay <logo.png> --out footage/ad/overlay/ad_overlay.png

Put the PNG on Video 2 of the `Ad` timeline (see PUBLISHING.md § Footage), stretched
over the whole read. A new sponsor is a new run with their logo; nothing else changes.

  * The logo should be a transparent PNG in a LIGHT colour (Displate's
    `logo_plain_wallwhite.png`): each corner sits on a translucent navy box, so a dark
    logo would vanish. `--logo-height` sizes it; its width follows.
  * Text is Inter Bold (the brand `FONT`), white; the box is `BOARD_NAVY`. Every size
    is in pixels of a 1920x1080 frame and scales with `--width`.
  * `--preview <frame.png>` also writes the overlay composited over a frame, to look at.
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFont

from bpkfigures.style import BOARD_NAVY

# Layout, in pixels of a 1920-wide frame.
MARGIN = 40          # frame edge to box edge
PAD_X, PAD_Y = 22, 14
RADIUS = 14
TEXT_SIZE = 40       # "AD"
LOGO_HEIGHT = 40
BOX_ALPHA = 0.72
TEXT_COLOR = (255, 255, 255, 255)
FONT_FILES = ("Inter-Bold.otf", "Inter-Bold.ttf")
FONT_DIRS = (os.path.expanduser("~/Library/Fonts"), "/Library/Fonts",
             "/usr/share/fonts", os.path.expanduser("~/.local/share/fonts"))


def _font(size):
    for d in FONT_DIRS:
        for root, _, files in os.walk(d):
            for f in FONT_FILES:
                if f in files:
                    return ImageFont.truetype(os.path.join(root, f), size)
    raise SystemExit("Inter Bold not found; install Inter (the brand font)")


def _box(draw, x0, y0, w, h, s):
    r, g, b = (int(BOARD_NAVY.to_hex()[i:i + 2], 16) for i in (1, 3, 5))
    draw.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=RADIUS * s,
                           fill=(r, g, b, round(255 * BOX_ALPHA)))


def build(logo_path, width=1920, height=1080, label="AD", logo_height=LOGO_HEIGHT):
    s = width / 1920
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    m, px, py = MARGIN * s, PAD_X * s, PAD_Y * s

    font = _font(round(TEXT_SIZE * s))
    l, t, r, b = draw.textbbox((0, 0), label, font=font)
    tw, th = r - l, b - t
    inner = max(th, logo_height * s)            # both boxes share one height
    bh = inner + 2 * py
    _box(draw, m, m, tw + 2 * px, bh, s)
    draw.text((m + px - l, m + (bh - th) / 2 - t), label, font=font, fill=TEXT_COLOR)

    logo = Image.open(logo_path).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    lh = round(logo_height * s)
    logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    bw = logo.width + 2 * px
    x0 = width - m - bw
    _box(draw, x0, m, bw, bh, s)
    img.alpha_composite(logo, (round(x0 + px), round(m + (bh - lh) / 2)))
    return img


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("logo", help="the sponsor's logo: a transparent, light-coloured PNG")
    ap.add_argument("--out", required=True, help="where to write the overlay PNG")
    ap.add_argument("--label", default="AD")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--logo-height", type=float, default=LOGO_HEIGHT,
                    help="logo height in pixels of a 1920-wide frame")
    ap.add_argument("--preview", metavar="FRAME",
                    help="also write <out>_preview.png: the overlay over this frame")
    a = ap.parse_args(argv)

    img = build(a.logo, a.width, a.height, a.label, a.logo_height)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    img.save(a.out)
    print(f"[ad_overlay] wrote {a.out} ({a.width}x{a.height})")
    if a.preview:
        bg = Image.open(a.preview).convert("RGBA").resize((a.width, a.height))
        bg.alpha_composite(img)
        p = os.path.splitext(a.out)[0] + "_preview.png"
        bg.convert("RGB").save(p)
        print(f"[ad_overlay] wrote {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
