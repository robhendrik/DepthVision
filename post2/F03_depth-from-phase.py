"""
F03 — Depth as a phase difference (Figure 3).

Top panel: exact central-projection geometry. Eyes at x = -D/2 and +D/2, distance 0.
Reference plane at distance L. A sinusoidally textured surface sits at distance L + z0.
Each eye's ray through a surface point is projected onto the reference plane.

Bottom panel: the two projected intensity patterns on the reference plane, as functions of
the projected coordinate u. Their relative shift Dx and relative phase Dphi = K0 Dx follow
directly from the projection. The small-disparity approximation Dx ~ 2 z0 tan(theta) is
printed for comparison. At z0 = 30 mm the approximation is about 7.5 % high, so it is labelled.

Units: mm. Dependencies: numpy, matplotlib.
"""
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
D, L = 65.0, 400.0
Z0 = 30.0                        # surface displacement behind the reference plane (mm)
TAN_T = D / (2 * L)
P = 20.0                          # texture period on the surface (mm)
K0 = 2 * np.pi / P

EYES = {"left": -D / 2, "right": +D / 2}
COLS = {"left": "#1f5fbf", "right": "#e07b1a"}

def project(xE, xp, z_surface):
    """Intersection with the reference plane of the ray from eye (xE, 0) to (xp, z_surface)."""
    return xE + (xp - xE) * L / z_surface

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 7.2), dpi=200,
                               gridspec_kw={"height_ratios": [1.1, 1]})

# --- top: geometry ---
xs_surf = np.linspace(-45, 45, 400)
ax1.plot(xs_surf, np.full_like(xs_surf, L + Z0), color="0.25", lw=1.5)
ax1.plot([-60, 60], [L, L], "--", color="0.6", lw=1)
ax1.text(52, L - 14, "reference plane", fontsize=7, color="0.4", ha="right")
ax1.text(52, L + Z0 + 6, "textured surface", fontsize=7, color="0.25", ha="right")
xp = 10.0
for name, xE in EYES.items():
    ax1.plot([xE], [0], "o", color=COLS[name], ms=6)
    ax1.text(xE, -22, f"{name} eye", fontsize=7, ha="center", color=COLS[name])
    u = project(xE, xp, L + Z0)
    ax1.plot([xE, xp], [0, L + Z0], color=COLS[name], lw=1, alpha=0.8)
    ax1.plot([u], [L], "s", color=COLS[name], ms=4)
ax1.plot([xp], [L + Z0], "ko", ms=4)
ax1.annotate("", xy=(project(EYES["right"], xp, L + Z0), L - 40),
             xytext=(project(EYES["left"], xp, L + Z0), L - 40),
             arrowprops=dict(arrowstyle="<->", lw=0.8))
ax1.text(0, L - 56, r"$\Delta x$", fontsize=9, ha="center")
ax1.set_xlim(-60, 60)
ax1.set_ylim(-35, L + Z0 + 15)
ax1.set_xlabel("x (mm)", fontsize=8)
ax1.set_ylabel("distance from eyes (mm)", fontsize=8)
ax1.tick_params(labelsize=7)
ax1.set_title("Projection of one surface point onto the reference plane", fontsize=8)

# --- bottom: projected patterns on the reference plane ---
u = np.linspace(-60, 60, 2000)
for name, xE in EYES.items():
    xs_p = xE + (u - xE) * (L + Z0) / L      # surface coordinate seen at u by this eye
    I = np.cos(K0 * xs_p)
    ax2.plot(u, I, color=COLS[name], lw=1.3, label=f"{name} eye")

u_L = project(EYES["left"], xp, L + Z0)
u_R = project(EYES["right"], xp, L + Z0)
dx_exact = u_R - u_L
dx_approx = 2 * Z0 * TAN_T
dphi = K0 * dx_exact
ax2.set_xlim(-30, 30)
ax2.set_ylim(-1.3, 1.3)
ax2.set_xlabel("position on reference plane (mm)", fontsize=8)
ax2.set_ylabel("projected intensity", fontsize=8)
ax2.legend(fontsize=7, frameon=False, loc="upper right")
ax2.tick_params(labelsize=7)
ax2.set_title(f"Relative shift {dx_exact:.2f} mm (approx. {dx_approx:.2f} mm), "
              f"phase difference {dphi:.2f} rad", fontsize=8)
fig.tight_layout()
fig.savefig(HERE / "F03_depth-from-phase.png")

print(f"exact shift Dx = {dx_exact:.3f} mm, approximation 2 z0 tan(theta) = {dx_approx:.3f} mm")
print(f"relative error of approximation = {(dx_approx - dx_exact) / dx_exact * 100:.1f} %")
print(f"phase difference K0*Dx = {dphi:.3f} rad, from the period {P} mm")
