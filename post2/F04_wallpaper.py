"""
F04 — Periodic wallpaper for the correspondence-ambiguity experiment (Figure 4).

Design
  The pattern is a perfectly periodic motif, not random dots. A 20 mm x 20 mm tile holds a
  white disk and a white diamond, placed so that the tile repeats exactly every 20 mm
  horizontally. Vertical repetition is also 20 mm. Within a single tile the motif is
  unambiguous, so the picture reads as wallpaper rather than noise. Above the pattern are
  two fixation dots 20 mm apart, the physical size reference used throughout the article.

  Checked below: the horizontal repetition period is 20 mm, and no shorter horizontal
  period exists in the range 1-19 mm.

Depth of the two fusion modes (exact relation z = s L / (D - s), z > 0 behind the screen)
  Relaxed (parallel) viewing:  s = +20 mm  ->  z = +178 mm, behind the screen.
  Crossed (converging) viewing: s = -20 mm  ->  z = -94 mm, in front of the screen.
  The same pattern fused the other way round appears closer to the viewer. The figure and
  the text must say which is intended.

Dependencies: numpy, matplotlib. Tested with numpy 2.2.6, matplotlib 3.10.9.
"""
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
D, L = 65.0, 400.0
PX_PER_MM = 10
W_MM, H_MM, HEAD_MM = 160.0, 100.0, 10.0
P_MM = 20.0
W = int(W_MM * PX_PER_MM)
H = int(H_MM * PX_PER_MM)
HEAD = int(HEAD_MM * PX_PER_MM)
PX_TILE = int(P_MM * PX_PER_MM)

# Tile: disk at (5, 5) mm, diamond at (15, 15) mm, both 4 mm in size.
yy_t, xx_t = np.mgrid[0:PX_TILE, 0:PX_TILE] / PX_PER_MM
tile = np.zeros((PX_TILE, PX_TILE))
disk = (xx_t - 5) ** 2 + (yy_t - 5) ** 2 <= 4.0 ** 2
diamond = np.abs(xx_t - 15) + np.abs(yy_t - 15) <= 4.0
tile[disk | diamond] = 1.0

reps_y = H // PX_TILE + 1
reps_x = W // PX_TILE + 1
pattern = np.tile(tile, (reps_y, reps_x))[:H, :W]

img = np.ones((HEAD + H, W))
img[HEAD:, :] = pattern
yy, xx = np.mgrid[0:HEAD, 0:W]
cy = HEAD / 2
r_dot = 1.6 * PX_PER_MM
for cx in (W / 2 - P_MM / 2 * PX_PER_MM, W / 2 + P_MM / 2 * PX_PER_MM):
    mask = (xx - cx) ** 2 + (yy - cy) ** 2 <= r_dot ** 2
    img[:HEAD][mask] = 0.0
plt.imsave(HERE / "F04_wallpaper.png", img, cmap="gray", vmin=0, vmax=1)

# --- checks -------------------------------------------------------------------
def horizontal_period_mm(row):
    """Smallest shift (in px) under which the row repeats exactly."""
    for s in range(1, row.size // 2):
        if np.array_equal(row[: row.size - s], row[s:]):
            return s / PX_PER_MM
    return None

row = pattern[PX_TILE // 4, :]          # 5 mm into the tile, through the disk centers
per = horizontal_period_mm(row)
print(f"horizontal period of motif row: {per} mm (expected {P_MM} mm)")
print(f"row contains motif (non-empty): {bool(row.any())}")
print(f"fraction of white pixels: {pattern.mean():.3f}")

def z_exact(s):
    return s * L / (D - s)

print(f"relaxed (s = +20 mm): z = {z_exact(20.0):.1f} mm behind the screen")
print(f"crossed (s = -20 mm): z = {z_exact(-20.0):.1f} mm (negative = in front of the screen)")
print(f"second correspondence, relaxed (s = +40 mm): z = {z_exact(40.0):.1f} mm")
