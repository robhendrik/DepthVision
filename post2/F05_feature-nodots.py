"""
F05_feature-nodots — Teaser version of Figure 5 without fixation dots (feature image).

Same autostereogram as F05_mountain-autostereogram.py (identical seed and generator), with the
fixation header removed. Use it as the feature image, so readers can see the picture without
scrolling. The fixation dots stay in Figure 5, which carries the viewing instructions.
Note: without the dots this image has no physical scale reference, so the teaser is not a
viewing test. Readers who want to fuse it should use the instructions with Figure 5.

Dependencies: numpy, matplotlib. Imports F05 from this folder.
"""
from pathlib import Path
import importlib.util
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("f05", HERE / "F05_mountain-autostereogram.py")
f05 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(f05)

xmm, ymm = f05.make_grid()
h = f05.depth_map(xmm, ymm)
sep_px = f05.separation_mm(h) * f05.PX_PER_MM
pattern = f05.autostereogram(sep_px, np.random.default_rng(f05.SEED))
plt.imsave(HERE / "feature_mountain_nodots.png", pattern, cmap="gray", vmin=0, vmax=1)

# Same pattern as the Figure 5 pattern region (checked against F05's own generator call).
fig5 = plt.imread(HERE / "F05_mountain-autostereogram.png")[f05.HEAD:, :, 0]
print("pattern identical to Figure 5 body:", bool(np.array_equal(fig5 > 0.5, pattern > 0.5)))
print("size (px):", pattern.shape)
