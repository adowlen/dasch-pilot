import os, warnings
warnings.filterwarnings("ignore")
import numpy as np
from astropy.io import fits
from astropy.table import Table
from astropy.wcs import WCS
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.expanduser("~/workspace/git/dasch-pilot/runs/2026-12-26-stage52-top5")
stem = "gru_src_0018"
rc = Table.read(os.path.join(HERE, "sessions", stem, "refcat.ecsv"), format="ascii.ecsv")
ra0, dec0 = float(rc[0]["pos"].ra.deg), float(rc[0]["pos"].dec.deg)
for rel in ["cutouts/03208_am21721m0s0.fits", "cutouts/03872_am23844m0s0.fits", "cutouts/03143_am21061m2s0.fits"]:
    p = os.path.join(HERE, "sessions", stem, rel)
    data = fits.getdata(p).astype(float); wcs = WCS(fits.getheader(p))
    border = float(np.nanmedian(data)); mad = float(np.nanmedian(np.abs(data-border))); noise = 1.4826*mad
    px, py = [float(v) for v in wcs.world_to_pixel_values(ra0, dec0)]
    xi, yi = int(round(px)), int(round(py)); half = 70
    img = data[yi-half:yi+half, xi-half:xi+half]
    fig, ax = plt.subplots(figsize=(6,6))
    ax.imshow(np.clip(img, border+noise, border+25*noise), cmap="gray_r", origin="lower", vmin=border+noise, vmax=border+25*noise)
    for j in range(len(rc)):
        sx, sy = [float(v) for v in wcs.world_to_pixel_values(float(rc[j]["pos"].ra.deg), float(rc[j]["pos"].dec.deg))]
        sx -= (xi-half); sy -= (yi-half)
        if 0 <= sx < 2*half and 0 <= sy < 2*half and float(rc[j]["stdmag"]) <= 15.0:
            c = "red" if j == 0 else "blue"
            ax.plot(sx, sy, marker="+", color=c, ms=12, mew=1.2)
            ax.annotate(f"{rc[j]['stdmag']:.1f}", (sx+2, sy+2), color=c, fontsize=7)
    ax.set_xticks([]); ax.set_yticks([])
    out = os.path.join(HERE, "png", f"gru_annot_{os.path.basename(rel)}.png")
    fig.tight_layout(); fig.savefig(out, dpi=90); plt.close(fig)
    print(out)
