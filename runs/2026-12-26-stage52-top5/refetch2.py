import os, sys, warnings, json
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.expanduser("~/workspace/projects/dasch-pilot/code"))
import numpy as np, dasch_fetch
from daschlab import open_session
HERE = os.path.expanduser("~/workspace/git/dasch-pilot/runs/2026-12-26-stage52-top5")
dasch_fetch.ensure_api_key()
sess = open_session(os.path.join(HERE, "sessions", "lib_src_0133"), interactive=False)
sess.select_target(ra_deg=230.49824, dec_deg=-15.08225); sess.select_refcat("apass")
lc = sess.lightcurve(0)
ser = np.array([str(x).lower() for x in lc["series"]]); pl = np.array([int(x) for x in lc["platenum"]])
exp = np.array([int(x) for x in lc["exp_local_id"]]); t = np.asarray(lc["time"].decimalyear, dtype=float)
mag = np.asarray(lc["magcal_magdep"], dtype=float); lim = np.asarray(lc["limiting_mag_local"], dtype=float)
idx = np.where((ser=="b") & (np.abs(t-1940.274)<0.004) & np.isfinite(mag) & (mag>5))[0]
i = int(idx[np.argmax(lim[idx])])
rel = sess.cutout(int(exp[i]))
print("lib_substitute_1940.274", int(pl[i]), float(t[i]), float(mag[i]), rel, flush=True)
json.dump({"platenum": int(pl[i]), "year": float(t[i]), "lc_mag": float(mag[i]), "cutout": rel},
          open(os.path.join(HERE, "refetch2.json"), "w"), indent=2)
