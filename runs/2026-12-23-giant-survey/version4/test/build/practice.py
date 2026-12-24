"""Practice sets: python3 practice.py SEED... Saves key and each search's events; the known stars are never searched."""
import sys, json, time, numpy as np, pandas as pd, pickle, os
sys.path.insert(0, 'WORK/giants/v4test/sealed/final'); import make as K, ref, old_ref; sys.path.insert(0, 'WORK/giants/v4test'); import score
O = K.O; REC = {}
def rec(n, t=None):
    if t is not None: return ref.record(t)
    if n not in REC: REC[n] = ref.record(K.BASE[n])
    return REC[n]
def themodel():
    f = O + 'ref_model.pkl'
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    P = [ref.Prep(K.BASE[k], ref.vet([rec(n) for n in K.NEAR[k][:10]])) for k in K.ST[K.PLACED].ref_text]; M = ref.model(P); M0 = ref.model([ref.Prep(K.BASE[k]) for k in K.ST[K.PLACED].ref_text]); pickle.dump((M, M0), open(f, 'wb')); return M, M0
def evaluate(k, T, NB, Gs=(5, 10, 20)):
    M, M0 = themodel(); rows = []; ev = lambda e: [(x['start'], x['end']) for x in e]
    for q in k.itertuples():
        t = T[q.ref_text]; p = ref.Prep(t, ref.vet([rec(n, a) for n, a in NB[q.ref_text]])); E = {f'design{g}': ev(ref.search(p, q.amp, M, g)) for g in Gs}
        E['blindfold'] = ev(ref.search(ref.Prep(t), q.amp, M0, 10., 0)); E['v3'] = [x[:2] for x in old_ref.old(t, q.amp, True)]; E['v2'] = [x[:2] for x in old_ref.old(t, q.amp, False)]
        N_ = [(float(K.ST.normal[K.ST.ref_text == n].iloc[0]), K.BASE[n] if a is None else a) for n, a in NB[q.ref_text] if K.ST.normal[K.ST.ref_text == n].notna().all()]; F = old_ref.Field(N_) if N_ else None
        E['plain'] = [x[:2] for x in old_ref.neighbor_search(t, q.amp, F, K.LC)] if F else []
        w = json.loads(q.fades) if q.kind == 'planted' else None; rows.append(dict(ref_text=q.ref_text, kind=q.kind, group=q.group, note=q.note, normal=q.normal, n_neighbors=q.n_neighbors, fades=q.fades, usable=sum(x is not None for x in [rec(n, a) for n, a in NB[q.ref_text]]), **{v: score.hit(e, w) if w else bool(e) for v, e in E.items()}))
    return pd.DataFrame(rows)
if __name__ == '__main__':
    n = json.loads(sys.argv[1])
    for s in sys.argv[2:]:
        t0 = time.time(); k, T, NB = K.make(int(s), **n); t1 = time.time(); R = evaluate(k, T, NB); R.to_csv(O + f'practice_{s}.csv', index=False); v = [c for c in R if R[c].dtype == bool]; print(s, 'made', round(t1 - t0), 'searched', round(time.time() - t1)); print(R.groupby(['kind', 'group'])[v].sum().assign(n=R.groupby(['kind', 'group']).size()).to_string(), flush=True)
