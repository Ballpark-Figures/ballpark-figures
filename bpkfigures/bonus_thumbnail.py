"""A bonus video's thumbnail: a frame of the user from the bonus footage, full frame,
with the main video's thumbnail small in the top-right corner and the Insignificant
Figures logo in the top-left (the user, 2026-12-06).

In a bonus tree's `scenes/99thumbnails.py`:

    from bpkfigures.bonus_thumbnail import bonus_thumbnail

    @thumbnail
    def from_express_wedge(self):
        self.add(bonus_thumbnail(FOOTAGE / "L_express_wedge.mov", 59.2, MAIN_THUMB))

  * the frame is pulled from the clip at full resolution by ffmpeg into
    `<clip's folder>/../media/thumb_frames/` (gitignored, like the clips), once;
  * MAIN_THUMB is the main video's thumbnail PNG WITHOUT its corner logo (a `@thumbnail`
    of its own in the main `99thumbnails.py`), rendered first: `render 99<letter>` in
    `animations/scenes/`. A missing file raises, naming it.
  * pick the frame from a contact sheet (`contact_sheet` below).
"""
import subprocess
from pathlib import Path

import numpy as np
from manim import Group, ImageMobject, config, UR

from bpkfigures.logo_mark import corner_insignificant, CORNER_BUFF

INSET_WIDTH = 1 / 3          # the main thumbnail's width / the frame's (the user)


def video_frame(video, seconds):
    """A PNG of `video` at `seconds`, full resolution, made once and reused."""
    video = Path(video)
    out = video.parent.parent / "media" / "thumb_frames" / f"{video.stem}_{seconds:.2f}.png"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{seconds}", "-i", str(video),
                        "-frames:v", "1", str(out)], check=True)
    return out


def bonus_thumbnail(video, seconds, main_thumb, inset_width=INSET_WIDTH, buff=CORNER_BUFF,
                    logo_scheme="navy"):
    """Group(the frame filling the frame, the main thumbnail top right, the logo top left).
    `buff`: the inset's and the logo's gap from the frame's edges."""
    main_thumb = Path(main_thumb)
    if not main_thumb.exists():
        raise FileNotFoundError(f"{main_thumb} is missing: render the main video's "
                                "no-logo thumbnail first")
    fw, fh = config.frame_width, config.frame_height
    photo = ImageMobject(str(video_frame(video, seconds)))
    photo.scale_to_fit_width(fw)
    if photo.height < fh:                       # a taller frame than 16:9 still covers
        photo.scale_to_fit_height(fh)
    photo.move_to([0, 0, 0])
    inset = ImageMobject(str(main_thumb)).scale_to_fit_width(fw * inset_width)
    inset.move_to(np.array([fw / 2 - buff, fh / 2 - buff, 0.0]), aligned_edge=UR)
    return Group(photo, inset, corner_insignificant(logo_scheme, buff=buff))


def contact_sheet(clips, out, per_clip=3, cols=6, width=480):
    """A grid of `per_clip` frames from each clip (at 1/4, 1/2, 3/4 of its length,
    for 3), each labelled `#k clip seconds`, saved to `out`; returns [(k, clip, s)]."""
    from PIL import Image, ImageDraw, ImageFont
    rows, ims = [], []
    for clip in clips:
        clip = Path(clip)
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                  "format=duration", "-of", "csv=p=0", str(clip)],
                                 capture_output=True, text=True, check=True).stdout)
        for q in range(1, per_clip + 1):
            t = round(d * q / (per_clip + 1), 1)
            ims.append(Image.open(video_frame(clip, t)).convert("RGB"))
            rows.append((len(rows), clip.stem, t))
    ims = [im.resize((width, round(im.height * width / im.width))) for im in ims]
    w, h, pad = width, ims[0].height, 4
    n = len(ims)
    sheet = Image.new("RGB", (cols * (w + pad), -(-n // cols) * (h + pad)), "black")
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 22)
    draw = ImageDraw.Draw(sheet)
    for im, (k, stem, t) in zip(ims, rows):
        x, y = (k % cols) * (w + pad), (k // cols) * (h + pad)
        sheet.paste(im, (x, y))
        label = f"#{k}  {stem}  {t}s"
        draw.rectangle([x + 4, y + 4, x + 12 + draw.textlength(label, font=font), y + 32],
                       fill="black")
        draw.text((x + 8, y + 6), label, font=font, fill="white")
    sheet.save(out)
    return rows
