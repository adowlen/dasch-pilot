import os, sys, warnings, json
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.expanduser("~/workspace/projects/dasch-pilot/code"))
import numpy as np, dasch_fetch
from daschlab import open_session
HERE = os.path.expanduser("~/workspace/git/dasch-pilot/runs/2026-12-26-stage52-top5")
dasch_fetch.ensure_api_key()
jobs = [
  ("gru_src_0018", 339.27510, -49.42197, "am", 23844, "faint_1944.467_correct"),
  ("lib_src_0133", 230.49824, -15.08225, "b", 63581, "faint_1938.643_retry"),
]
out = {}
for stem, ra, dec, series, platenum, label in jobs:
    sess = open_session(os.path.join(HERE, "sessions", stem), interactive=False)
    sess.select_target(ra_deg=ra, dec_deg=dec); sess.select_refcat("apass")
    lc = sess.lightcurve(0)
    ser = np.array([str(x).lower() for x in lc["series"]]); pl = np.array([int(x) for x in lc["platenum"]])
    exp = np.array([int(x) for x in lc["exp_local_id"]]); t = np.asarray(lc["time"].decimalyear, dtype=float)
    mag = np.asarray(lc["magcal_magdep"], dtype=float)
    i = int(np.where((ser==series)&(pl==platenum))[0][0])
    rel = sess.cutout(int(exp[i]))
    out[label] = {"stem": stem, "platenum": platenum, "year": float(t[i]), "lc_mag": float(mag[i]), "cutout": rel}
    print(label, rel, flush=True)
# tel better bracket: b row outside window with mag closest to b-series era baseline
sess = open_session(os.path.join(HERE, "sessions", "tel_src_0189"), interactive=False)
sess.select_target(ra_deg=303.06240, dec_deg=-54.98702); sess.select_refcat("apass")
lc = sess.lightcurve(0)
ser = np.array([str(x).lower() for x in lc["series"]]); pl = np.array([int(x) for x in lc["platenum"]])
exp = np.array([int(x) for x in lc["exp_local_id"]]); t = np.asarray(lc["time"].decimalyear, dtype=float)
mag = np.asarray(lc["magcal_magdep"], dtype=float)
lim = np.asarray(lc["limiting_mag_local"], dtype=float)
b = (ser=="b") & np.isfinite(mag) & (mag>5) & (t>=1900) & (t<1951)
m0 = float(np.median(mag[b]))
cand = np.where(b & ((t<1937.0)|(t>1947.0)) & (lim>=14.0))[0]
i = int(cand[np.argmin(np.abs(mag[cand]-m0))])
rel = sess.cutout(int(exp[i]))
out["tel_bracket_better"] = {"stem": "tel_src_0189", "platenum": int(pl[i]), "year": float(t[i]), "lc_mag": float(mag[i]), "b_baseline": m0, "cutout": rel}
print("tel_bracket_better", out["tel_bracket_better"], flush=True)
json.dump(out, open(os.path.join(HERE, "refetch.json"), "w"), indent=2)
