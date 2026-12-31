"""
feature_sheet.py — Dark-field feature image for the article header (not a data figure).

Illustrative rendering: a sinusoidal texture with a 20 mm period draped over a gently curved
sheet. It shows a modulation confined to a surface, the idea of Section 4. It is not a
measurement and it does not depict the mountain used in Figure 5.

Dependencies: numpy, matplotlib (mpl_toolkits.mplot3d). Tested with matplotlib 3.10.9.
"""
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
x = np.linspace(-45, 45, 360)
y = np.linspace(-30, 30, 240)
X, Y = np.meshgrid(x, y)
Z = 7.0 * np.exp(-(X ** 2 + Y ** 2) / (2 * 28.0 ** 2))
tex = np.cos(2 * np.pi * X / 20.0)
colors = plt.cm.inferno(0.12 + 0.8 * (tex + 1) / 2)
fig = plt.figure(figsize=(7.2, 4.8), dpi=200, facecolor="black")
ax = fig.add_subplot(111, projection="3d", facecolor="black")
ax.plot_surface(X, Y, Z, facecolors=colors, rstride=2, cstride=2, linewidth=0,
                antialiased=True, shade=False)
ax.set_axis_off()
ax.view_init(elev=30, azim=-62)
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
fig.savefig(HERE / "feature.png", facecolor="black")
