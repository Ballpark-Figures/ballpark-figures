"""The sponsor-read overlay: "AD" in the top-left corner, the sponsor's logo in the
top-right, as one transparent PNG the size of the frame.

    python -m bpkfigures.ad_overlay <logo.png> --out footage/ad/overlay/ad_overlay.png

Put the PNG on Video 2 of the `Ad` timeline (see PUBLISHING.md § Footage), stretched
over the whole read. A new sponsor is a new run with their logo; nothing else changes.

  * The look (the user's call, 2026-12-02): black Inter Bold text and the logo, with
    NOTHING behind them, so the logo should be a transparent PNG in BLACK (Displate's
    `logo_plain_black.png`). The two share one height and one vertical centre.
  * Every size is in pixels of a 1920x1080 frame and scales with `--width`;
    `--logo-height` sizes the logo, its width follows.
  * `--preview <frame.png>` also writes the overlay composited over a frame, to look at.
  * DaVinci caches media by PATH: when replacing an overlay already in the edit, write
    it under a NEW file name (PUBLISHING.md § Scripting the user's open DaVinci project).
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFont

# Layout, in pixels of a 1920-wide frame.
MARGIN = 48          # frame edge to the text / logo
TEXT_SIZE = 56       # "AD"
LOGO_HEIGHT = 52
TEXT_COLOR = (0, 0, 0, 255)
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


def build(logo_path, width=1920, height=1080, label="AD", logo_height=LOGO_HEIGHT):
    s = width / 1920
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    m = MARGIN * s

    font = _font(round(TEXT_SIZE * s))
    l, t, r, b = draw.textbbox((0, 0), label, font=font)
    th = b - t
    lh = round(logo_height * s)
    row = max(th, lh)                            # both centred on one line
    draw.text((m - l, m + (row - th) / 2 - t), label, font=font, fill=TEXT_COLOR)

    logo = Image.open(logo_path).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    img.alpha_composite(logo, (round(width - m - logo.width), round(m + (row - lh) / 2)))
    return img


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("logo", help="the sponsor's logo: a transparent PNG in black")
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
