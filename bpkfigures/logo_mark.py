"""The channel logo (the donut) as flat 2D shapes, for use in any scene, and the one
place its geometry and colours live (the umbrella's `logos/logo.py` renders the logo
PNGs from it, into `logos/png/`).

    from bpkfigures.logo_mark import corner_logo
    self.add(corner_logo("navy"))       # top-left corner of a thumbnail
    self.add(corner_insignificant())    # the Insignificant Figures logo, likewise

Schemes (the donut on a background):
    "light"  navy donut on light blue: the channel logo (logo.py `Logo`)
    "navy"   light-blue donut on navy: the two colours swapped (logo.py `LogoNavy`)
`net`: the mesh lines' colour, LIGHTYELLOW by default; e.g. corner_logo("navy", net=BLACK)
(logo.py `LogoNavyBlackNet`, as insignificant_logo.py's).

The donut is drawn WITHOUT a background, so it sits on whatever is behind it (the
hole shows the frame); pick the scheme whose background matches the corner. The body
is translucent (BODY_OPACITY) over the background colour, as in the logo.

Geometry: a torus seen from elevation PHI; the body, near glaze and far glaze are
each one flat filled shape traced from the silhouette (see logo.py's docstring for
why). Points are projected as manim's 3D camera does at phi=PHI, theta=90 degrees:
screen x = -x, screen y = z sin(PHI) - y cos(PHI).
"""
import numpy as np
from manim import (VGroup, VMobject, Annulus, AnnularSector, Arc, Line, Circle, config,
                   DEGREES, TAU, PI, UL)

def to_hex(c):
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in c)


LIGHT_BLUE_BG = to_hex((2, 164, 211))   # the logo's light blue (style.CYAN_BG)
NAVY = to_hex((18, 26, 51))             # the logo's navy
YELLOW_PEN = "#D0D000"                  # the glaze
LIGHTYELLOW = "#E6E6B3"                 # the net

SCHEMES = {                             # scheme: (background, body)
    "light": (LIGHT_BLUE_BG, NAVY),
    "navy": (NAVY, LIGHT_BLUE_BG),
}

R_MAJOR, A_MINOR = 2.0, 1.0
PHI = 40 * DEGREES
VIEW = np.array([0.0, np.sin(PHI), np.cos(PHI)])
U_LO, U_HI = 123 * DEGREES, 237 * DEGREES

BODY_OPACITY = 0.8
NET_FRONT_WIDTH, NET_FRONT_OPACITY = 3.0, 0.95
NET_BACK_WIDTH, NET_BACK_OPACITY = 2.0, 0.90    # further dimmed by the body over them
FAR_GLAZE_INSET = 0.03       # 2D only: the far glaze kept inside the silhouette, in place
                             # of logo.py's background-coloured mask (no background here)

CORNER_HEIGHT = 1.5          # corner_logo's default height (frame units; the frame is 9)
CORNER_BUFF = 0.35           # its gap from the frame's top and left edges


def torus_pt(u, v, a=A_MINOR):
    return np.array([(R_MAJOR + a * np.cos(v)) * np.cos(u),
                     (R_MAJOR + a * np.cos(v)) * np.sin(u),
                     a * np.sin(v)])


def normal(u, v):
    return np.array([np.cos(v) * np.cos(u), np.cos(v) * np.sin(u), np.sin(v)])


def v_sil(u):
    return np.arctan2(-np.sin(u) * np.sin(PHI), np.cos(PHI))


def is_front(u, v):
    return np.dot(normal(u, v), VIEW) > 0.0


def off_glaze(u):
    return not (U_LO < (u % TAU) < U_HI)


def closed(pts):
    m = VMobject()
    m.start_new_path(pts[0])
    m.add_points_as_corners(list(pts[1:]) + [pts[0]])
    return m


def glaze_region(front=True, m=0.0):
    """Flat outline of the glaze wedge on the near (front) or far shell; m insets the
    silhouette edges so the far shell stays inside the body."""
    us = np.linspace(U_LO, U_HI, 120)
    s = 0 if front else np.pi
    outer = [torus_pt(u, v_sil(u) + s + m) for u in us]
    inner = [torus_pt(u, v_sil(u) + np.pi + s - m) for u in us]
    cap_hi = [torus_pt(U_HI, v) for v in np.linspace(v_sil(U_HI) + s + m, v_sil(U_HI) + np.pi + s - m, 40)]
    cap_lo = [torus_pt(U_LO, v) for v in np.linspace(v_sil(U_LO) + np.pi + s - m, v_sil(U_LO) + s + m, 40)]
    return closed(outer + cap_hi + inner[::-1] + cap_lo)


def logo_parts(skin, far_inset=0.0, net=LIGHTYELLOW):
    """The logo's shapes in 3D torus coordinates (for a 3D camera at PHI):
    (outer rim points, back_glaze, net_all, body, front_glaze, net_front)."""
    n = 240
    us = np.linspace(0, TAU, n)
    outer = [torus_pt(u, v_sil(u)) for u in us]
    inner = [torus_pt(u, v_sil(u) + np.pi) for u in us]
    body = VMobject(fill_color=skin, fill_opacity=BODY_OPACITY, stroke_width=0)
    body.start_new_path(outer[0])
    body.add_points_as_corners(outer[1:] + [outer[0]])
    body.start_new_path(inner[0])
    body.add_points_as_corners(inner[1:][::-1] + [inner[0]])

    front_glaze = glaze_region(True).set_fill(YELLOW_PEN, opacity=1.0).set_stroke(width=0)
    back_glaze = glaze_region(False, far_inset).set_fill(YELLOW_PEN, opacity=1.0).set_stroke(width=0)

    # 20x10 net: the full curves behind the body (dim, see-through, unbroken), the
    # near-facing arcs on top at full brightness; none of it crosses the glaze
    net_all, net_front, samp = VGroup(), VGroup(), 220

    def add_runs(target, samples):
        run = []
        for p, vis in samples:
            if vis:
                run.append(p)
            elif len(run) >= 2:
                target.add(VMobject().set_points_as_corners(run))
                run = []
            else:
                run = []
        if len(run) >= 2:
            target.add(VMobject().set_points_as_corners(run))

    for k in range(10):                                    # toroidal (constant v)
        v0 = TAU * k / 10
        uu = np.linspace(U_HI, U_LO + TAU, samp)
        net_all.add(VMobject().set_points_as_corners([torus_pt(u, v0, a=1.004) for u in uu]))
        add_runs(net_front, [(torus_pt(u, v0, a=1.004), is_front(u % TAU, v0)) for u in uu])
    for k in range(20):                                    # poloidal (constant u)
        u0 = TAU * k / 20
        if not off_glaze(u0):
            continue
        vv = np.linspace(0, TAU, samp)
        net_all.add(VMobject().set_points_as_corners([torus_pt(u0, v, a=1.004) for v in vv]))
        add_runs(net_front, [(torus_pt(u0, v, a=1.004), is_front(u0, v)) for v in vv])
    net_all.set_stroke(color=net, width=NET_BACK_WIDTH, opacity=NET_BACK_OPACITY)
    net_front.set_stroke(color=net, width=NET_FRONT_WIDTH, opacity=NET_FRONT_OPACITY)
    return outer, back_glaze, net_all, body, front_glaze, net_front


def _scale_to_height(mark, height):
    """Scale `mark` to `height`, each piece's stroke scaled by the same factor. Not
    manim's scale(scale_stroke=True): in manim 0.20.x that gives EVERY piece the first
    piece's stroke (so the outline-less body and glaze got a white outline, wordle and
    hangman's venvs, found 2026-12-09); 0.21 scales each piece's own."""
    factor = height / mark.height
    widths = [(m, m.get_stroke_width()) for m in mark.family_members_with_points()]
    mark.scale(factor)
    for m, w in widths:
        m.set_stroke(width=w * factor, family=False)
    return mark


def _project(p):
    return np.array([-p[0], p[2] * np.sin(PHI) - p[1] * np.cos(PHI), 0.0])


def default_net(scheme):
    """The net's colour when none is given: BLACK on "navy" (the light-blue donut; the
    user, 2026-12-07), LIGHTYELLOW on "light" (the original logo's)."""
    return "#000000" if scheme == "navy" else LIGHTYELLOW


def logo_mark(scheme="light", height=None, net=None):
    """The donut, flat, centred on the origin, no background; `height` in frame units
    (None: the torus's own size, 6 wide). Strokes scale with it. `net` None: the
    scheme's default_net."""
    _, skin = SCHEMES[scheme]
    if net is None:
        net = default_net(scheme)
    _, back_glaze, net_all, body, front_glaze, net_front = logo_parts(skin, FAR_GLAZE_INSET, net)
    mark = VGroup(back_glaze, net_all, body, front_glaze, net_front)
    mark.apply_function(_project)
    mark.move_to([0, 0, 0])
    if height is not None:
        _scale_to_height(mark, height)
    return mark


def corner_logo(scheme="light", height=CORNER_HEIGHT, buff=CORNER_BUFF, net=None):
    """logo_mark in the frame's top-left corner, `buff` from its top and left edges,
    drawn over everything (z_index 100)."""
    mark = logo_mark(scheme, height, net)
    corner = np.array([-config.frame_x_radius, config.frame_y_radius, 0.0])
    mark.move_to(corner + np.array([buff, -buff, 0.0]), aligned_edge=UL)
    mark.set_z_index(100)
    return mark


# ── Insignificant Figures: the donut seen from directly above (insignificant_logo.py) ──
# a ring with the hole in the middle, the glaze a wedge on the right, the net crossing
# only the ring. Ring 1 : 3 (R_MAJOR -+ A_MINOR); the glaze's own angular span.
INS_R_IN, INS_R_OUT = R_MAJOR - A_MINOR, R_MAJOR + A_MINOR
INS_HALF = (U_HI - U_LO) / 2      # the glaze's half-width, centred on the right
INS_NET_RINGS = 6                 # circles, rims included -> 4 inside
INS_SPOKES = 20
INS_RING_FILL = 0.6               # the ring's outer edge / the avatar's radius
INS_NET_WIDTH = 6.0               # the net's stroke at the ring's own size in a 16-wide
                                  # frame: insignificant_logo.py's weight (3.75 in its
                                  # 10-wide frame) kept relative to the ring


def insignificant_parts(ring, net, net_width):
    """(body, wedge, net) of the Insignificant Figures logo, centred on the origin,
    outer radius INS_R_OUT."""
    body = Annulus(inner_radius=INS_R_IN, outer_radius=INS_R_OUT,
                   fill_color=ring, fill_opacity=BODY_OPACITY, stroke_width=0)
    wedge = AnnularSector(inner_radius=INS_R_IN, outer_radius=INS_R_OUT,
                          start_angle=-INS_HALF, angle=2 * INS_HALF,
                          fill_color=YELLOW_PEN, fill_opacity=1.0, stroke_width=0)
    lines = VGroup()
    for k in range(INS_SPOKES):
        a = TAU * k / INS_SPOKES
        if abs((a + PI) % TAU - PI) <= INS_HALF:          # inside the wedge
            continue
        d = np.array([np.cos(a), np.sin(a), 0.0])
        lines.add(Line(INS_R_IN * d, INS_R_OUT * d))
    for i in range(INS_NET_RINGS):
        r = INS_R_IN + (INS_R_OUT - INS_R_IN) * i / (INS_NET_RINGS - 1)
        lines.add(Arc(radius=r, start_angle=INS_HALF, angle=TAU - 2 * INS_HALF))
    lines.set_stroke(color=net, width=net_width, opacity=NET_FRONT_OPACITY)
    return body, wedge, lines


def insignificant_mark(scheme="navy", height=None, net=None):
    """The Insignificant Figures logo as its round avatar: the ring on a disc of the
    scheme's background colour (radius INS_R_OUT / INS_RING_FILL), so it reads on a
    photo. scheme "navy" (light-blue ring on navy) or "light"; net default black on
    "navy" (insignificant_logo.py LogoNavyBlackNet), LIGHTYELLOW on "light"."""
    bg, ring = SCHEMES[scheme]
    if net is None:
        net = default_net(scheme)
    disc = Circle(radius=INS_R_OUT / INS_RING_FILL, fill_color=bg, fill_opacity=1,
                  stroke_width=0)
    mark = VGroup(disc, *insignificant_parts(ring, net, INS_NET_WIDTH))
    if height is not None:
        _scale_to_height(mark, height)
    return mark


def corner_insignificant(scheme="navy", height=CORNER_HEIGHT * 1.3, buff=CORNER_BUFF,
                         net=None):
    """insignificant_mark in the frame's top-left corner, as corner_logo."""
    mark = insignificant_mark(scheme, height, net)
    corner = np.array([-config.frame_x_radius, config.frame_y_radius, 0.0])
    mark.move_to(corner + np.array([buff, -buff, 0.0]), aligned_edge=UL)
    mark.set_z_index(100)
    return mark
