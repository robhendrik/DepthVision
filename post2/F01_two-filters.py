"""
F01 — Two eyes, two fixed-focus spatial-frequency filters (Figure 1).

Derivation (paraxial, 2D slice in (x, z), object extent taken as infinite)
---------------------------------------------------------------------------
An eye is a pupil of half-width a at lateral position xE, focused on a reference plane at
distance L. Object depth z is measured from the reference plane, positive away from the
observer. A ray from pupil point p to object point (x, z) reaches the reference plane at

    u = p + (x - p) L / (L + z).

Take an object component exp(i (Kx x + Kz z)). Its image, relative to the ideal image
exp(i Kx u), carries the phase

    relative to exp(i Kx u), the phase is  z [ Kz - Kx (p - u) / L ].

Integrating over depth (infinite extent) gives a delta function in this phase, so the eye
transmits the frequencies that satisfy

    Kz = Kx (p - u) / L,   for some pupil point p in [xE - a, xE + a].

With u = 0 this is a wedge (lobe) in the (Kx, Kz) plane:

    | Kz - Kx xE / L |  <=  |Kx| a / L.

Consequences
  * Centre line: Kz = Kx xE / L. For the left eye, xE = -D/2, this is Kz = -Kx tan(theta),
    with tan(theta) = D / (2L). This is the line drawn in the figure.
  * Half-width is |Kx| a / L. It is proportional to |Kx|, so the lobe pinches to zero at Kx = 0.
    That is the missing cone: a purely axial modulation is not transmitted.
  * The two lobes overlap only if tan(theta) <= a / L, i.e. D <= 2a. For D > 2a (eyes farther
    apart than the pupil is wide) they meet only at the origin. This makes the non-overlap
    claim exact in this limit, not an idealization.
  * A finite object extent broadens each lobe in Kz by about 1/(object depth range). That
    fills the origin region. It is handled in Figure 2, not here.

Figure scale
  Physical values: a = 2 mm, L = 400 mm, so a / L = 0.005. At this scale the lobes are
  invisible against the axes, so the plot uses HALF_FACTOR times the physical half-width.
  The caption states the factor. Lines are drawn at the true centre position, which does
  not depend on the factor.

Dependencies: numpy, matplotlib. Tested with numpy 2.2.6, matplotlib 3.10.9.
"""
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
D, L, A = 65.0, 400.0, 2.0          # eye separation, viewing distance, pupil half-width (mm)
TAN_T = D / (2 * L)
R_PHYS = A / L                      # physical half-width slope, = 0.005
HALF_FACTOR = 8.0                   # plot exaggeration, stated in the caption
R_PLOT = R_PHYS * HALF_FACTOR       # = 0.04, still below tan(theta) = 0.081, so lobes stay apart
BLUE, ORANGE = "#1f5fbf", "#e07b1a"


def lobe_bounds(kx, xE_sign, r):
    centre = -xE_sign * kx * TAN_T       # Kz = Kx xE / L, with xE = -D/2 for left
    half = r * np.abs(kx)
    return centre - half, centre + half


kx = np.linspace(-1.1, 1.1, 1200)
fig, ax = plt.subplots(figsize=(6.4, 4.8), dpi=200)
for sign, col, lab in [(+1, BLUE, "Left eye"), (-1, ORANGE, "Right eye")]:
    lo, hi = lobe_bounds(kx, sign, R_PLOT)
    ax.fill_between(kx, lo, hi, color=col, alpha=0.35, lw=0)
    ax.plot(kx, -sign * kx * TAN_T, color=col, lw=1.2, ls="--", label=lab)

# One sinusoidal modulation seen by the left eye, with its conjugate.
kx0 = 0.6
kz0 = -kx0 * TAN_T
ax.plot([kx0, -kx0], [kz0, -kz0], "ko", ms=5)
ax.annotate("modulation and its conjugate", xy=(kx0, kz0), xytext=(0.2, -0.09),
            fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
ax.plot([0], [0], marker="o", mfc="white", mec="k", ms=6, zorder=5)
ax.annotate("lobes pinch to zero\nat $K_x$ = 0", xy=(0, 0), xytext=(-0.95, 0.075),
            fontsize=7, arrowprops=dict(arrowstyle="-", lw=0.6))
ax.axhline(0, color="0.7", lw=0.6)
ax.axvline(0, color="0.7", lw=0.6)
ax.set_xlim(-1.1, 1.1)
ax.set_ylim(-0.12, 0.12)
ax.set_xlabel(r"lateral spatial frequency $K_x$ (units of $K_0$)", fontsize=9)
ax.set_ylabel(r"axial spatial frequency $K_z$ (units of $K_0$)", fontsize=9)
ax.legend(fontsize=8, loc="upper right", frameon=False)
ax.tick_params(labelsize=8)
fig.tight_layout()
fig.savefig(HERE / "F01_two-filters.png")

# --- numerical checks ---------------------------------------------------------
print(f"tan(theta) = {TAN_T:.5f}, a/L = {R_PHYS:.4f}, plotted half-width factor = {HALF_FACTOR}")
print(f"non-overlap condition tan(theta) > a/L: {TAN_T > R_PHYS}  (D > 2a: {D > 2 * A})")

g = np.linspace(-1.1, 1.1, 2201)
gz = np.linspace(-0.12, 0.12, 1201)
KX, KZ = np.meshgrid(g, gz)
for label, r in [("physical", R_PHYS), ("plotted", R_PLOT)]:
    lo_l, hi_l = lobe_bounds(KX, +1, r)
    lo_r, hi_r = lobe_bounds(KX, -1, r)
    both = (KZ >= lo_l) & (KZ <= hi_l) & (KZ >= lo_r) & (KZ <= hi_r)
    off_origin = both & (np.abs(KX) > 1e-9)
    print(f"{label:9s} half-width: overlap cells away from Kx=0: {int(off_origin.sum())}")

inside_at_zero = np.any((np.abs(KX) < 1e-3) & (np.abs(KZ) > 1e-3) &
                        ((KZ >= lobe_bounds(KX, +1, R_PLOT)[0]) & (KZ <= lobe_bounds(KX, +1, R_PLOT)[1])))
print("left-eye transmission at Kx = 0 for Kz != 0:", bool(inside_at_zero))
