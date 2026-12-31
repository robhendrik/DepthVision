"""
F02 — From a volume to a surface: how limited axial extent spreads the object spectrum
and changes what each eye receives (Figure 2).

Layout (rows: extended, partially confined, thin surface; columns as in the sketch):
    object (x, z) | Fourier plane (Kx, Kz) | left-eye image | right-eye image

Model
    Units: K0 = 1 (lateral period 2*pi). Axial envelope has standard deviation sigma_z.
    Object: O(x, z) = cos(K0 x + Kz0 z) * G(z), with Kz0 = -tan(theta) carrier for the two
            volume cases, and no carrier for the thin surface (sheet at z = 0).
    Object spectrum at Kx = K0 (intensity):  S(Kz) ~ exp(-sigma_z^2 (Kz - Kz0)^2).
    Eye passbands: Gaussian windows W_L, W_R of half-width 0.2 centred on -tan(theta) and
            +tan(theta). In the Fourier panel the passbands are drawn as the idealized lines
            Kz = -Kx tan(theta) and +Kx tan(theta), as in Figure 1.
    Eye image: contrast_E = share_E = integral(S W_E) / sum over the two eyes. This is the
            relative share of the object's axial power each eye accepts. It is a passband
            model, not a ray-traced image, and it is normalized so the two eyes sum to 1.

Viewing angle: tan(theta) = 0.35 (theta about 19 degrees) instead of the physical
tan(theta) = 0.081, so that the tilt is visible. Only the figure uses this value.

Dependencies: numpy, matplotlib. Tested with numpy 2.2.6 and matplotlib 3.10.9.
"""
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
TAN_T = 0.35               # exaggerated for legibility (see docstring)
KZ0 = -TAN_T              # left-eye carrier
W_EYE = 0.2               # passband half-width in Kz (illustrative)
BLUE, ORANGE, GREEN = "#1f5fbf", "#e07b1a", "#1a9e6e"

CASES = [
    # name, carrier (True/False), sigma_z (envelope), spectrum-sigma (for plotting)
    ("Extended modulation", True, 40.0),
    ("Partially confined", True, 2.5),
    ("Thin surface", False, 0.4),
]

x = np.linspace(0, 4 * np.pi, 600)
z = np.linspace(-10, 10, 500)
X, Z = np.meshgrid(x, z)
kz_full = np.linspace(-6, 6, 24001)
kz = np.linspace(-1.2, 1.2, 1201)
u = np.linspace(0, 6 * np.pi, 800)


def object_field(carrier, sig):
    phase = X + (KZ0 * Z if carrier else 0.0)
    if sig > 20:
        env = np.ones_like(Z)
    else:
        env = np.exp(-Z ** 2 / (2 * sig ** 2))
    return np.cos(phase) * env


def spectrum(carrier, sig, k):
    centre = KZ0 if carrier else 0.0
    p = np.exp(-(sig ** 2) * (k - centre) ** 2)
    return p


def window(k, centre):
    return np.exp(-0.5 * ((k - centre) / W_EYE) ** 2)


fig, axes = plt.subplots(3, 4, figsize=(9.2, 8.2), dpi=200,
                         gridspec_kw={"width_ratios": [1.25, 1.15, 0.8, 0.8]})
headers = ["Object (x, z)", "Fourier plane (Kx, Kz)", "Left eye", "Right eye"]
shares = []
for r, (name, carrier, sig) in enumerate(CASES):
    # Object (x, z)
    ax = axes[r, 0]
    ax.imshow(object_field(carrier, sig), cmap="gray", extent=[0, 4 * np.pi, -10, 10],
              origin="lower", aspect="auto", vmin=-1, vmax=1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_ylabel(name, fontsize=8)
    if r == 0:
        ax.set_title(headers[0], fontsize=8)

    # Fourier plane
    ax = axes[r, 1]
    # Object spectrum at Kx = +K0 is centred on Kz0; its conjugate at Kx = -K0 is centred on -Kz0.
    # Both lie on the same eye line, as in Figure 1.
    s_pos = spectrum(carrier, sig, kz)
    s_neg = spectrum(carrier, sig, kz) if not carrier else np.exp(-(sig ** 2) * (kz + KZ0) ** 2)
    s_pos, s_neg = s_pos / s_pos.max(), s_neg / s_neg.max()
    for kx0, sv in ((1.0, s_pos), (-1.0, s_neg)):
        ax.imshow(sv[:, None], extent=[kx0 - 0.07, kx0 + 0.07, -1.2, 1.2], origin="lower",
                  aspect="auto", cmap=matplotlib.colors.LinearSegmentedColormap.from_list(
                      "g", [(0, 0, 0, 0), (0.1, 0.62, 0.43, 1)]), vmin=0, vmax=1)
    kx = np.linspace(-1.3, 1.3, 300)
    ax.plot(kx, -kx * TAN_T, color=BLUE, lw=1.4)
    ax.plot(kx, kx * TAN_T, color=ORANGE, lw=1.4)
    ax.axhline(0, color="0.75", lw=0.6)
    ax.axvline(0, color="0.75", lw=0.6)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.2, 1.2)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    ax.tick_params(labelsize=6)
    ax.set_xlabel(r"$K_x$ ($K_0$)", fontsize=6)
    ax.set_ylabel(r"$K_z$ ($K_0$)", fontsize=6)
    if r == 0:
        ax.set_title(headers[1], fontsize=8)

    # Eye images: contrast = share of axial power accepted by each eye
    sp = spectrum(carrier, sig, kz_full)
    pL = np.trapezoid(sp * window(kz_full, KZ0), kz_full)
    pR = np.trapezoid(sp * window(kz_full, +TAN_T), kz_full)
    total = pL + pR
    cL, cR = pL / total, pR / total
    shares.append((name, cL, cR))
    for col, c in ((2, cL), (3, cR)):
        ax = axes[r, col]
        img = 0.5 + 0.5 * c * np.cos(u)[None, :] * np.ones((40, 1))
        ax.imshow(img, cmap="gray", vmin=0, vmax=1, aspect="auto",
                  extent=[0, 6 * np.pi, 0, 1])
        ax.set_xticks([])
        ax.set_yticks([])
        if r == 0:
            ax.set_title(headers[2 + (col - 2)], fontsize=8)
        ax.text(0.02, 0.04, f"{c:.2f}", color="yellow", fontsize=7, transform=ax.transAxes)

fig.tight_layout(h_pad=1.2, w_pad=0.6)
fig.savefig(HERE / "F02_volume-to-surface.png")

print("case                  left_share  right_share")
for name, cl, cr in shares:
    print(f"{name:21s} {cl:10.3f}  {cr:11.3f}")
