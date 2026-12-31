"""
F05 — Mountain autostereogram, depth-map reveal, and an independent numerical check.

Outputs (written next to this script):
    F05_mountain-autostereogram.png   Figure 5 (reader experiment, no axes)
    F05b_depth-map-reveal.png         Figure 5b (companion reveal, shown after the attempt)
    F05_reconstruction-check.png      Supplementary: separation recovered from the dots alone

Geometry (relaxed, parallel viewing):
    D  = 65 mm    eye separation
    L  = 400 mm   viewing distance
    Screen separation s and virtual depth z behind the screen:
        s = D z / (L + z)     equivalently     z = s L / (D - s)
    Depth map h(x, y) in mm, positive AWAY from the observer. A mountain has h < 0.
    Virtual depth z = Z_B + h, with Z_B the flat background depth.

Units: the image is generated at 1:1 physical scale when displayed at its stated
size. The reader must scale the image so the fixation dots are 20 mm apart.

Dependencies: numpy, matplotlib only. Tested with numpy 2.2.6, matplotlib 3.10.9.
Seed: fixed (SEED below). Repeated runs give identical output.
"""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 2026
HERE = Path(__file__).resolve().parent

# --- physical parameters (mm) -------------------------------------------------
D = 65.0          # eye separation
L = 400.0         # viewing distance
S_BG = 20.0       # background repetition distance on the screen
Z_B = S_BG * L / (D - S_BG)   # flat background depth behind screen, = 177.8 mm

PX_PER_MM = 10    # generation resolution (about 254 px per inch)
W_MM, H_MM = 160.0, 100.0     # pattern size
HEAD_MM = 10.0                # header band holding the fixation dots
FIX_SEP_MM = 20.0             # fixation dot separation (physical size reference)

W = int(round(W_MM * PX_PER_MM))
H = int(round(H_MM * PX_PER_MM))
HEAD = int(round(HEAD_MM * PX_PER_MM))


def depth_map(xmm, ymm):
    """Relief h(x, y) in mm. Negative = toward the viewer (mountain)."""
    h = np.zeros_like(xmm)
    h += -40.0 * np.exp(-((xmm - 80.0) ** 2 / (2 * 18.0 ** 2)
                          + (ymm - 48.0) ** 2 / (2 * 16.0 ** 2)))     # main peak
    h += -18.0 * np.exp(-((xmm - 42.0) ** 2 / (2 * 14.0 ** 2)
                          + (ymm - 66.0) ** 2 / (2 * 12.0 ** 2)))     # shoulder
    h += -12.0 * np.exp(-((xmm - 128.0) ** 2 / (2 * 15.0 ** 2)
                          + (ymm - 34.0) ** 2 / (2 * 20.0 ** 2)))     # ridge
    return h


def separation_mm(h):
    """Screen separation for a given relief, from s = D z / (L + z)."""
    z = Z_B + h
    return D * z / (L + z)


def make_grid():
    """Pixel-centre coordinates in mm for the pattern region."""
    xs = (np.arange(W) + 0.5) / PX_PER_MM
    ys = (np.arange(H) + 0.5) / PX_PER_MM
    return np.meshgrid(xs, ys)


def autostereogram(sep_px, rng):
    """
    Single-image random-dot stereogram by linking symmetric pixel pairs.
    For pixel x with separation s, pixels l = x - s//2 and r = l + s are forced
    to share a dot value. Linked pixels are merged with union-find along each row,
    and each connected set receives one random binary value. Rows are independent.
    """
    n_rows, n_cols = sep_px.shape
    out = np.zeros((n_rows, n_cols), dtype=np.float64)
    ids = np.arange(n_cols)
    for y in range(n_rows):
        parent = ids.copy()

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        row_s = np.rint(sep_px[y]).astype(int)
        for x in range(n_cols):
            s = row_s[x]
            l = x - s // 2
            r = l + s
            if 0 <= l and r < n_cols:
                ra, rb = find(l), find(r)
                if ra != rb:
                    parent[ra] = rb
        roots = np.array([find(i) for i in range(n_cols)])
        values = rng.integers(0, 2, size=n_cols).astype(np.float64)
        out[y] = values[roots]
    return out


def box_mean(a, ky, kx):
    """Centred box mean with edge padding (numpy only)."""
    p = np.pad(a, ((ky // 2, ky - 1 - ky // 2), (kx // 2, kx - 1 - kx // 2)), mode="edge")
    c = np.cumsum(np.cumsum(p, axis=0), axis=1)
    c = np.pad(c, ((1, 0), (1, 0)))
    s = c[ky:, kx:] - c[:-ky, kx:] - c[ky:, :-kx] + c[:-ky, :-kx]
    return s / (ky * kx)


def reconstruct_lag(img, lag_min_px, lag_max_px, win_y=15, win_x=61):
    """
    Independent check, using only the dot image: for each pixel find the lag d in
    [lag_min, lag_max] maximising local normalised cross-correlation of img(x) with
    img(x + d). Zero lag and the double-repeat lag (about 40 mm) lie outside the range.
    """
    n_cols = img.shape[1]
    a = img - 0.5
    best_ncc = np.full(img.shape, -np.inf)
    best_lag = np.full(img.shape, np.nan)
    for d in range(lag_min_px, lag_max_px + 1):
        b = np.zeros_like(a)
        b[:, : n_cols - d] = a[:, d:]
        num = box_mean(a * b, win_y, win_x)
        va = box_mean(a * a, win_y, win_x)
        vb = box_mean(b * b, win_y, win_x)
        ncc = num / np.sqrt(va * vb + 1e-9)
        ncc[:, n_cols - d - win_x // 2:] = -np.inf   # windows touching the right edge
        better = ncc > best_ncc
        best_ncc[better] = ncc[better]
        best_lag[better] = d
    return best_lag, best_ncc


def main():
    xmm, ymm = make_grid()
    h = depth_map(xmm, ymm)
    s_mm = separation_mm(h)
    sep_px = s_mm * PX_PER_MM

    rng = np.random.default_rng(SEED)
    pattern = autostereogram(sep_px, rng)

    # Full image: header band with two fixation dots, then the stereogram.
    img = np.ones((HEAD + H, W))
    img[HEAD:, :] = pattern
    yy, xx = np.mgrid[0:HEAD, 0:W]
    cy = HEAD / 2
    r_dot = 1.6 * PX_PER_MM
    for cx in (W / 2 - FIX_SEP_MM / 2 * PX_PER_MM, W / 2 + FIX_SEP_MM / 2 * PX_PER_MM):
        mask = (xx - cx) ** 2 + (yy - cy) ** 2 <= r_dot ** 2
        img[:HEAD][mask] = 0.0
    plt.imsave(HERE / "F05_mountain-autostereogram.png", img, cmap="gray", vmin=0, vmax=1)

    # Figure 5b: depth-map reveal.
    fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=200)
    im = ax.imshow(h, cmap="magma_r", extent=[0, W_MM, H_MM, 0])
    cs = ax.contour(xmm[0], ymm[:, 0], h, levels=[-35, -25, -15, -5], colors="white",
                    linewidths=0.6, alpha=0.7)
    ax.clabel(cs, fmt="%d mm", fontsize=7)
    cb = fig.colorbar(im, ax=ax, shrink=0.85)
    cb.set_label("relief h (mm), negative toward viewer", fontsize=8)
    ax.set_xlabel("x (mm)", fontsize=9)
    ax.set_ylabel("y (mm)", fontsize=9)
    ax.set_title("Depth map used to generate Figure 5", fontsize=10)
    ax.tick_params(labelsize=8)
    fig.tight_layout()
    fig.savefig(HERE / "F05b_depth-map-reveal.png")
    plt.close(fig)

    # Independent numerical reconstruction from the dots alone.
    lag_min = int(round(13.0 * PX_PER_MM))
    lag_max = int(round(22.0 * PX_PER_MM))
    best_lag, best_ncc = reconstruct_lag(pattern, lag_min, lag_max)
    rec_s_mm = best_lag / PX_PER_MM

    m = np.zeros(h.shape, dtype=bool)
    m[:, 60:-60] = True
    m &= np.isfinite(rec_s_mm)
    m &= best_ncc > 0.5
    err = rec_s_mm - s_mm
    report = {
        "peak_relief_mm": float(h.min()),
        "background_separation_mm": float(s_mm[-1, -1]),
        "peak_separation_mm": float(s_mm.min()),
        "separation_range_mm": float(s_mm.max() - s_mm.min()),
        "valid_fraction": float(m.mean()),
        "median_abs_error_mm": float(np.median(np.abs(err[m]))),
        "p90_abs_error_mm": float(np.percentile(np.abs(err[m]), 90)),
        "peak_recovered_separation_mm": float(np.nanmin(np.where(m, rec_s_mm, np.nan))),
    }
    for k, v in report.items():
        print(f"{k:32s} {v:.3f}")

    fig, axes = plt.subplots(1, 2, figsize=(9, 4), dpi=200)
    vmin, vmax = float(s_mm.min()), float(s_mm.max())
    im0 = axes[0].imshow(np.where(m, rec_s_mm, np.nan), cmap="viridis", vmin=vmin, vmax=vmax,
                         extent=[0, W_MM, H_MM, 0])
    axes[0].set_title("Separation recovered from dots (mm)", fontsize=9)
    fig.colorbar(im0, ax=axes[0], shrink=0.8)
    im1 = axes[1].imshow(np.where(m, s_mm, np.nan), cmap="viridis", vmin=vmin, vmax=vmax,
                         extent=[0, W_MM, H_MM, 0])
    axes[1].set_title("Separation used to generate (mm)", fontsize=9)
    fig.colorbar(im1, ax=axes[1], shrink=0.8)
    for a in axes:
        a.tick_params(labelsize=7)
        a.set_xlabel("x (mm)", fontsize=8)
        a.set_ylabel("y (mm)", fontsize=8)
    fig.tight_layout()
    fig.savefig(HERE / "F05_reconstruction-check.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
