import sys, json, time, pickle, numpy as np, pandas as pd
sys.path.insert(0, 'WORK/giants/v4test/sealed/build'); sys.path.insert(0, 'WORK/giants/v4test'); import make as K, ref, score
def evaluate(k, T, which=('v2', 'v3', 'near'), tag='', say=True):
    t0 = time.time(); F = {}; rows = []
    N = K.ST[~K.ST.ref_text.isin(k.ref_text) & (K.ST.nights_ok >= 150)]
    for f, g in N.groupby('field'): F[f] = ref.Field([(q.normal, K.BASE[q.ref_text]) for q in g.itertuples()])
    for q in k.itertuples():
        t = T[q.ref_text]; w = json.loads(q.fades) if q.kind == 'planted' else []; o = dict(ref_text=q.ref_text, kind=q.kind, group=q.group, note=q.note)
        for v in which:
            e = ref.neighbor_search(t, q.gaia_scatter, F[q.field], K.LC) if v == 'near' else ref.old(t, q.gaia_scatter, v == 'v3'); o[v] = score.hit([x[:2] for x in e], w) if w else len(e) > 0; o[v + '_e'] = json.dumps([[round(float(z), 2) for z in x] for x in e])
        rows.append(o)
    R = pd.DataFrame(rows); print(tag, 'seconds', round(time.time() - t0)); print(R.groupby(['kind', 'group'])[list(which)].agg(['sum', 'size']).to_string()); return R
if __name__ == '__main__':
    seed = int(sys.argv[1]); n = eval(sys.argv[2]); t0 = time.time(); k, T, _ = K.make(seed, *n); print('made', len(k), round(time.time() - t0)); R = evaluate(k, T); R.to_csv(K.O + f'practice_{seed}.csv', index=False); k.to_csv(K.O + f'practice_{seed}_key.csv', index=False); pickle.dump(T, open(K.O + f'practice_{seed}.pkl', 'wb'), 4)
