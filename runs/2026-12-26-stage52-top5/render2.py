import os, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np
from astropy.io import fits
from astropy.table import Table
from astropy.wcs import WCS
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.expanduser("~/workspace/git/dasch-pilot/runs/2026-12-26-stage52-top5")
NEW = {"gru_src_0018": [("faint_1944.467", "cutouts/03872_am23844m0s0.fits")],
       "lib_src_0133": [("faint_1940.274_sub", "cutouts/05508_b65222m0s0.fits")],
       "tel_src_0189": [("bracket_1907.499", "cutouts/00801_b37704m0s0.fits")]}
for stem, plates in NEW.items():
    rc = Table.read(os.path.join(HERE, "sessions", stem, "refcat.ecsv"), format="ascii.ecsv")
    tra, tdec = float(rc[0]["pos"].ra.deg), float(rc[0]["pos"].dec.deg)
    for label, rel in plates:
        p = os.path.join(HERE, "sessions", stem, rel)
        data = fits.getdata(p).astype(float); wcs = WCS(fits.getheader(p))
        border = float(np.nanmedian(data)); mad = float(np.nanmedian(np.abs(data-border))); noise = 1.4826*mad
        px, py = [float(v) for v in wcs.world_to_pixel_values(tra, tdec)]
        for name, half in [("full", None), ("zoom", 60)]:
            if half is None: img = data; cx, cy = px, py
            else:
                xi, yi = int(round(px)), int(round(py))
                img = data[yi-half:yi+half, xi-half:xi+half]; cx, cy = px-(xi-half), py-(yi-half)
            fig, ax = plt.subplots(figsize=(5,5))
            ax.imshow(np.clip(img, border+noise, border+25*noise), cmap="gray_r", origin="lower", vmin=border+noise, vmax=border+25*noise)
            ax.plot(cx, cy, marker="+", color="red", ms=18, mew=1.5)
            ax.add_patch(plt.Circle((cx, cy), 10, color="red", fill=False, lw=1))
            ax.set_xticks([]); ax.set_yticks([])
            fig.tight_layout()
            fig.savefig(os.path.join(HERE, "png", f"{stem}_{label}_{os.path.basename(rel)[:12]}.png".replace(".fits","") + f"_{name}.png"), dpi=90)
            plt.close(fig)
    print(stem, "done")
