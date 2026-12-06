"""Channel logo (the donut) — Cairo (default renderer).

    manim -s -qk logo.py Logo      # 4K PNG
    manim -s -qh logo.py Logo      # 1080p
    manim -s -qk logo.py LogoNavy  # light-blue donut on navy (colours swapped)
    manim -s -qk logo.py LogoNavyBlackNet  # the same with black mesh lines

The body is flat-colored, so it is NOT built from a 3D Surface -- a translucent
Surface forces Cairo to composite each polygon separately, which always leaves
the tessellation visible as a seam mesh (and no opacity/stroke trick removes
it). Instead the body, the near glaze, and the far glaze are each a single flat
filled shape traced from the torus silhouette. One fill over one fill composites
cleanly: the near navy over the far yellow gives a clean olive with no mesh, and
the opaque near yellow is never disturbed.

Silhouette: a torus point is on the outline where normal . VIEW = 0, i.e.
tan(v) = -sin(u) tan(PHI); the two v-branches trace the outer rim and hole rim.

Net lines are ordinary strokes (no fill compositing), drawn near-bright and
far-dim, the far set read through the translucent body.
"""
from manim import *
import numpy as np

# The geometry and colours are bpkfigures.logo_mark's, shared with the 2D corner logo
# on thumbnails (corner_logo), so the two never drift apart.
from bpkfigures.logo_mark import (to_hex, LIGHT_BLUE_BG, NAVY, PHI, logo_parts, R_MAJOR,
                                  A_MINOR, U_LO as u_lo, U_HI as u_hi, BODY_OPACITY,
                                  YELLOW_PEN, LIGHTYELLOW, NET_FRONT_WIDTH,
                                  NET_FRONT_OPACITY, NET_BACK_WIDTH, NET_BACK_OPACITY)

def lighten(rgb, amount=0.08):
    return to_hex(rgb), to_hex(tuple(v + (255 - v) * amount for v in rgb))

def darken(rgb, amount=0.08):
    return to_hex(rgb), to_hex(tuple(v * (1 - amount) for v in rgb))

BG = LIGHT_BLUE_BG
SKIN = NAVY


class Logo(ThreeDScene):
    """Navy donut on light blue: the channel logo."""
    BACKGROUND, BODY, NET = BG, SKIN, LIGHTYELLOW

    def construct(self):
        self.camera.background_color = self.BACKGROUND
        self.camera.should_apply_shading = False
        self.set_camera_orientation(phi=PHI, theta=90*DEGREES)
        outer, back_glaze, net_all, body, front_glaze, net_front = logo_parts(self.BODY, net=self.NET)

        # mask: background color everywhere OUTSIDE the body outline, so any
        # far-glaze overhang past the silhouette is covered exactly at the edge
        big = [12*np.array([np.cos(t), np.sin(t), 0.0]) for t in np.linspace(0, TAU, 80)]
        mask = VMobject(fill_color=self.BACKGROUND, fill_opacity=1.0, stroke_width=0)
        mask.start_new_path(big[0]);   mask.add_points_as_corners(big[1:] + [big[0]])
        mask.start_new_path(outer[0]); mask.add_points_as_corners(outer[1:][::-1] + [outer[0]])

        # far yellow -> mask overhang -> full net (dimmed by body) -> body -> near yellow -> near net
        self.add(back_glaze, mask, net_all, body, front_glaze, net_front)
        self.wait(0.1)


class LogoNavy(Logo):
    """Light-blue donut on navy: the two colours swapped (the user, 2026-12-06)."""
    BACKGROUND, BODY = SKIN, BG


class LogoNavyBlackNet(LogoNavy):
    """LogoNavy with BLACK mesh lines (the user, 2026-12-06; as insignificant_logo.py's)."""
    NET = BLACK
