"""A block of text for a sponsor read (an offer, a price list), as one transparent PNG
the size of the frame, in the BOTTOM-LEFT corner opposite the QR overlay.

    python -m bpkfigures.text_overlay --row "1-2 Displates|26% off" \\
        --row "3+ Displates|36% off" --row "1/e|36.8%" \\
        --out footage/ad/overlay/offer_<name>.png

  * Each `--row` is one line; a `|` splits it into columns, each column left-aligned
    on a shared x, so the values line up. The text is the caller's, drawn exactly as
    given (it computes nothing).
  * Placement (2026-12-02): bottom left, mirroring the QR overlay in the bottom right:
    the AD overlay's side margin (`ad_overlay.LOGO_RIGHT`) from the left edge, and the
    last line's bottom at the QR caption's bottom (`qr_overlay.QR_BOTTOM`).
    `--left`, `--bottom`, `--size` change it, in pixels of a 1920x1080 frame.
  * VERSIONS THAT CUT INTO EACH OTHER keep the same rows: a version with a line left
    out passes that line with a leading `~` (`--row "~1/e|36.8%"`), which is measured
    but not drawn, so every other line AND the white tab stay exactly as they were
    (wheel-of-fortune's `offer_displate*.png`, 2026-12-02).
  * Black Inter Bold on a white tab running in from the frame's left edge (the
    user's call, 2026-12-02); `--no-panel` drops the tab.
  * DaVinci caches media by PATH: a changed overlay gets a NEW file name.
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw

from bpkfigures.ad_overlay import LOGO_RIGHT, _font
from bpkfigures.qr_overlay import QR_BOTTOM

TEXT_SIZE = 46
LINE_GAP = 0.35        # extra space between lines, as a fraction of the text size
COL_GAP = 0.9          # space between columns, as a fraction of the text size
INK = (0, 0, 0, 255)
# The white tab the text sits on (the user's call, 2026-12-02): it runs in from the
# frame's LEFT edge, square there and rounded on its right end.
PANEL = (255, 255, 255, 255)
PANEL_PAD_X = 40       # last column's end to the tab's right end
PANEL_PAD_Y = 26       # first line's top / last line's bottom to the tab's edge
PANEL_RADIUS = 18
COVER_MARGIN = 10     # label_tab: past what it covers, each side


def build(rows, width=1920, height=1080, left=LOGO_RIGHT, bottom=QR_BOTTOM, size=TEXT_SIZE,
          panel=True, top=None, lead=0.0):
    """`rows` are lines, `|` between columns. A row starting with `~` is laid out and
    measured but NOT drawn, so a version without it keeps the same positions and the
    same tab as the version with it. A row with NO `|` spans every column (a heading:
    it widens the tab if it must, never the first column). `top` (pixels) anchors the
    tab's TOP edge there instead of the block's bottom at `bottom`, so added rows grow
    it downward; `lead` (pixels) is extra space between the tab's top and the first line
    (room for something drawn over the tab, e.g. the AD label). A row starting with `+`
    is ADDED to the version without it: the tab's top stays where that version has it,
    and the `+` row pushes the rows after it and the tab's bottom down."""
    s = width / 1920
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = _font(round(size * s))
    added = [r.startswith("+") for r in rows]
    rows = [r[1:] if a else r for r, a in zip(rows, added)]
    hidden = [r.startswith("~") for r in rows]
    cells = [r.lstrip("~").split("|") for r in rows]
    ncol = max(len(c) for c in cells)
    span = [len(c) == 1 and ncol > 1 for c in cells]
    colw = [max((draw.textbbox((0, 0), c[i], font=font)[2]
                 for c, sp in zip(cells, span) if len(c) > i and not sp), default=0)
            for i in range(ncol)]
    textw = sum(colw) + COL_GAP * size * s * (ncol - 1)
    textw = max([textw] + [draw.textbbox((0, 0), c[0], font=font)[2]
                           for c, sp in zip(cells, span) if sp])
    asc, desc = font.getmetrics()
    step = (asc + desc) + LINE_GAP * size * s
    pad_y = PANEL_PAD_Y * s if panel else 0
    if top is None:
        # Lines share baselines; the block's bottom (the last line's descender, plus the
        # tab's padding when there is a tab) sits `bottom` above the frame edge.
        # rows marked `+` do not count: the tab's top stays where the version without
        # them puts it, and they push the rows below them (and the tab's bottom) down
        n = len(cells) - sum(added)
        base = height - bottom * s - pad_y - desc - step * (n - 1)
        tab_top = base - asc - pad_y - lead * s
        tab_bottom = base + step * (len(cells) - 1) + desc + pad_y
    else:
        tab_top = top * s
        base = tab_top + pad_y + lead * s + asc
        tab_bottom = base + step * (len(cells) - 1) + desc + pad_y
    if panel:
        right = left * s + textw + PANEL_PAD_X * s
        r = PANEL_RADIUS * s
        draw.rounded_rectangle((-2 * r, tab_top, right, tab_bottom), radius=r, fill=PANEL)
    for k, row in enumerate(cells):
        if hidden[k]:
            continue
        x = left * s
        for i, text in enumerate(row):
            draw.text((x, base + k * step), text, font=font, fill=INK, anchor="ls")
            x += colw[i] + COL_GAP * size * s
    return img


def label_tab(img, label_overlay, cover, margin=COVER_MARGIN):
    """Onto `img`: a white tab from the frame's left edge just big enough to cover
    `cover` (x0, y0, x1, y1 in 1920x1080 pixels) by `margin` on each side, with the AD
    overlay's label on it, pixel for pixel where that overlay puts it (copied from its
    LEFT half; the logo is on the right). For footage with something to hide where the
    label sits (wheel-of-fortune's "UP TO 36% OFF!" badge, the user, 2026-12-09)."""
    width, height = img.size
    s = width / 1920
    x0, y0, x1, y1 = cover
    lab = Image.open(label_overlay).convert("RGBA").resize((width, height))
    lab = lab.crop((0, 0, width // 2, height))
    l, t, r, b = lab.getbbox()
    top, bottom = min(y0, t / s) - margin, max(y1, b / s) + margin
    right = max(x1, r / s) + margin
    rad = PANEL_RADIUS * s
    tab = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(tab).rounded_rectangle((-2 * rad, top * s, right * s, bottom * s),
                                          radius=rad, fill=PANEL)
    tab.alpha_composite(lab, (0, 0))
    img.alpha_composite(tab)
    return img


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--row", action="append", default=[],
                    help="one line; '|' separates columns; a leading '+' adds it to the "
                         "version without it, growing the tab down")
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--left", type=float, default=LOGO_RIGHT)
    ap.add_argument("--bottom", type=float, default=QR_BOTTOM)
    ap.add_argument("--size", type=float, default=TEXT_SIZE)
    ap.add_argument("--top", type=float, default=None,
                    help="the tab's top edge, in pixels (in place of --bottom); rows grow it down")
    ap.add_argument("--lead", type=float, default=0.0,
                    help="extra pixels between the tab's top and the first line")
    ap.add_argument("--label-from", metavar="AD_OVERLAY",
                    help="also a small tab with this AD overlay's label, in its place, "
                         "covering --cover")
    ap.add_argument("--cover", metavar="X0,Y0,X1,Y1",
                    help="what the label tab must cover, in pixels (with --label-from)")
    ap.add_argument("--no-panel", action="store_true", help="no white tab behind the text")
    ap.add_argument("--preview", metavar="FRAME")
    ap.add_argument("--under", nargs="*", default=[], help="overlays to draw first in the preview")
    a = ap.parse_args(argv)
    if not a.row and not a.label_from:
        ap.error("give --row, --label-from, or both")

    if a.row:
        img = build(a.row, a.width, a.height, a.left, a.bottom, a.size, not a.no_panel,
                    a.top, a.lead)
    else:
        img = Image.new("RGBA", (a.width, a.height), (0, 0, 0, 0))
    if a.label_from:
        cover = tuple(float(v) for v in a.cover.split(",")) if a.cover else (0, 0, 0, 0)
        label_tab(img, a.label_from, cover)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    img.save(a.out)
    print(f"[text_overlay] wrote {a.out} ({len(a.row)} lines)")
    if a.preview:
        bg = Image.open(a.preview).convert("RGBA").resize((a.width, a.height))
        for u in a.under:
            bg.alpha_composite(Image.open(u).convert("RGBA"))
        bg.alpha_composite(img)
        p = os.path.splitext(a.out)[0] + "_preview.png"
        bg.convert("RGB").save(p)
        print(f"[text_overlay] wrote {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
