"""Insignificant Figures logo — the Ballpark Figures donut, flattened (Cairo).

    manim -s -qk insignificant_logo.py Logo LogoNavy LogoNavyBlackNet

Logo is the original's colouring; LogoNavy swaps the light blue and the navy (navy
background, light-blue ring); LogoNavyBlackNet is LogoNavy with a black mesh. The PNGs live WITH THE CURRENT LOGO'S render, in media/images/logo/ (gitignored),
as insignificant_logo.png, insignificant_logo_navy.png and
insignificant_logo_navy_blacknet.png.

The original torus (logo.py) seen from directly above: a ring with the hole in the
middle, the yellow glaze as a wedge on the right, and the net crossing only the navy.
Every colour, opacity, stroke and dimension is IMPORTED from logo.py, so the two logos
cannot drift apart:

    ring       inner radius R_MAJOR - A_MINOR, outer R_MAJOR + A_MINOR  (1 : 3)
    navy       SKIN at BODY_OPACITY over BG, as the original's body
    wedge      YELLOW_PEN, the glaze's own angular span (u_lo..u_hi, 114 degrees)
    spokes     the original's 20 poloidal lines, every 18 degrees, navy part only
    circles    EVENLY spaced (the user's call, 2026-10-12), rims included, NET_RINGS
               of them — the flat counterpart of the original's 10 toroidal lines
"""
from manim import *

import logo as bpk

# Square canvas. The ring's outer edge sits at RING_FILL of the way from the centre to
# the edge, i.e. of YouTube's circular avatar crop. 0.75 filled the circle too much
# (the user, 2026-10-12). It and the geometry live in bpkfigures.logo_mark.
from bpkfigures.logo_mark import (INS_R_OUT as R_OUT, INS_RING_FILL as RING_FILL,
                                  insignificant_parts)
config.pixel_width = config.pixel_height = 2160

config.frame_width = config.frame_height = 2 * R_OUT / RING_FILL
# manim draws stroke widths relative to the FRAME, so zooming out thins the net against
# the ring. Scale it back so the lines keep the weight they had at the first render's
# 8-unit frame, which the user approved.
NET_WIDTH = bpk.NET_FRONT_WIDTH * config.frame_width / 8.0


class Logo(Scene):
    BACKGROUND, RING, NET = bpk.BG, bpk.SKIN, bpk.LIGHTYELLOW

    def construct(self):
        self.camera.background_color = self.BACKGROUND

        body, wedge, net = insignificant_parts(self.RING, self.NET, NET_WIDTH)
        self.add(body, wedge, net)


class LogoNavy(Logo):
    """The light blue and the navy swapped (the user's request, 2026-10-12)."""
    BACKGROUND, RING = bpk.SKIN, bpk.BG


class LogoNavyBlackNet(LogoNavy):
    """LogoNavy with BLACK mesh lines (the user's request, 2026-10-12)."""
    NET = BLACK
