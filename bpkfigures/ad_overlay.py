"""The sponsor-read overlay: "AD" in the top-left corner, the sponsor's logo in the
top-right, as one transparent PNG the size of the frame.

    python -m bpkfigures.ad_overlay <logo.png> --out footage/ad/overlay/<name>.png

Put the PNG on Video 2 of the `Ad` timeline (see PUBLISHING.md § Footage), stretched
over the whole read. A new sponsor is a new run with their logo.

  * The look (the user's calls, 2026-12-02): black Inter Bold "AD" and the logo, with
    NOTHING behind them, so the logo is a transparent PNG in BLACK.
  * The LOGO matches where the SPONSOR's own stock footage puts its logo: give its
    width and its right and top margins with `--logo-width/--logo-right/--logo-top`.
    The defaults are Displate's: its `Custom_Displate_How_To_Make.mp4` carries the
    "Metal Posters" logo 244 x 65 px, 136 px from the right edge and 110 px from the
    top (measured 2026-12-02 by fitting `Displate_Logo_Descriptor` to the average of
    64 frames, correlation 0.87). Measure again for a new sponsor.
  * "AD" mirrors the logo: the same margin from the LEFT edge, centred on the logo's
    vertical centre.
  * Every size is in pixels of a 1920x1080 frame and scales with `--width`.
  * `--preview <frame.png>` also writes the overlay composited over a frame, to look at.
  * DaVinci caches media by PATH: when replacing an overlay already in the edit, write
    it under a NEW file name (PUBLISHING.md § Scripting the user's open DaVinci project).
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFont

# In pixels of a 1920x1080 frame.
LOGO_WIDTH = 244     # Displate's stock footage (see the docstring)
LOGO_RIGHT = 136
LOGO_TOP = 110
TEXT_SIZE = 78       # "AD"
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


def build(logo_path, width=1920, height=1080, label="AD", logo_width=LOGO_WIDTH,
          logo_right=LOGO_RIGHT, logo_top=LOGO_TOP, text_size=TEXT_SIZE):
    s = width / 1920
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))

    logo = Image.open(logo_path).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    lw = round(logo_width * s)
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    lx, ly = round(width - logo_right * s - lw), round(logo_top * s)
    img.alpha_composite(logo, (lx, ly))

    draw = ImageDraw.Draw(img)
    font = _font(round(text_size * s))
    l, t, r, b = draw.textbbox((0, 0), label, font=font)
    mid = ly + logo.height / 2
    draw.text((logo_right * s - l, mid - (b - t) / 2 - t), label, font=font, fill=TEXT_COLOR)
    return img


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("logo", help="the sponsor's logo: a transparent PNG in black")
    ap.add_argument("--out", required=True, help="where to write the overlay PNG")
    ap.add_argument("--label", default="AD")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--logo-width", type=float, default=LOGO_WIDTH)
    ap.add_argument("--logo-right", type=float, default=LOGO_RIGHT)
    ap.add_argument("--logo-top", type=float, default=LOGO_TOP)
    ap.add_argument("--text-size", type=float, default=TEXT_SIZE)
    ap.add_argument("--preview", metavar="FRAME",
                    help="also write <out>_preview.png: the overlay over this frame")
    a = ap.parse_args(argv)

    img = build(a.logo, a.width, a.height, a.label, a.logo_width, a.logo_right,
                a.logo_top, a.text_size)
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
