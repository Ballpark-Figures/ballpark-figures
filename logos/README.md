# Logos

The channel logos: the scripts that draw them, and the finished PNGs.

| File | What |
|---|---|
| `png/logo.png` | Ballpark Figures: the navy donut on light blue (the channel logo) |
| `png/logo_navy.png` | the same, colours swapped: light-blue donut on navy |
| `png/logo_navy_black_net.png` | the navy version with black mesh lines |
| `png/insignificant_logo*.png` | Insignificant Figures (the second channel): the donut seen from above, in the same three versions |
| `old_logo.png` | the RETIRED all-navy logo (not an earlier version of the current one) |
| `logo.py` | draws the Ballpark Figures logo (scenes `Logo`, `LogoNavy`, `LogoNavyBlackNet`) |
| `insignificant_logo.py` | draws the Insignificant Figures logo (same three scenes); imports `logo.py` |
| `logo_opengl.py` | an alternative OpenGL build of the donut with a translucent body (not the one in use) |

The geometry and colours live in `bpkfigures/logo_mark.py`, which also draws the small
corner logos used on thumbnails (`corner_logo`, `corner_insignificant`).

## Re-rendering the PNGs

From this folder, with any video's venv (it needs manim and bpkfigures):

    manim -s -qk logo.py Logo LogoNavy LogoNavyBlackNet
    manim -s -qk insignificant_logo.py Logo LogoNavy LogoNavyBlackNet

Each still lands in `media/images/<script>/` (gitignored); copy it into `png/` under the
names above. The PNGs in `png/` were rendered 2026-12-28 at 4K (3840x2160); `png/logo.png`
matched the June 2026 render pixel for pixel.
