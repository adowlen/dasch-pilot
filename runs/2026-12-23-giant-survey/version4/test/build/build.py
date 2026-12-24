"""Step 4. Builds a test set, once, from a fresh secret seed.
  python3 build.py trial               throwaway: sealed/trial_set and sealed/trial (may be repeated)
  python3 build.py real --lock FILE    the real set: v4test/set (goes to the search side) and v4test/sealed/real (stays here). Needs the published threshold lock file; refuses to run twice.
The seed is made here, written only to the sealed folder, and never printed. Nothing about individual stars is printed."""
import sys, os, json, gzip, hashlib, secrets, shutil, numpy as np, pandas as pd
D = 'WORK/giants/v4test'; F = D + '/sealed/final'; sys.path.insert(0, F); WHEN = 946684800      # every file is dated 2000-01-01
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
KNOWN = [('RX Pup', [(1904.5, 1909.5)]), ('HZ Her', [(1937.5, 1945.5), (1949.5, 1957.5)]), ('V1223 Sgr', [(1937., 1952.)])]
BOOL = ['meteor', 'pass_std', 'c14', 'c15', 'wrong_date', 'ok']
def pack(t): return gzip.compress(t.to_csv(index=False).encode(), 6, mtime=0)
def known(r):
    """published windows as planted rows (HZ Her: one star, two rows). Their neighbors: those already downloaded that meet design item 1's distance and brightness rule"""
    W = 'WORK/giants/tables/'; I = pd.read_csv(D + '/known_ids.csv', dtype={'ref_number': str}); K, T, N = [], {}, {}
    for s, w in KNOWN:
        c = 'T4_' + s.replace(' ', '_'); m = float(I[I.code == c].stdmag.iloc[0]); n = I[(I.star == s) & (I.sep > 60) & (I.sep <= 2520) & ((I.stdmag - m).abs() <= 1)]; n = n.assign(q=np.hypot(n.sep / 1800, (n.stdmag - m) / .5)).sort_values('q'); T[c] = pd.read_csv(W + c + '.csv.gz', dtype={'series': str}); N[c] = [(x.code, pd.read_csv(W + x.code + '.csv.gz', dtype={'series': str}), x.stdmag, x.sep) for x in n.itertuples()]; amp = float(np.clip(np.exp(r.normal(np.log(.012), .5)), .003, .05))
        for i in range(len(w)): K.append(dict(ref_text=c, kind='planted', group='known', note=s + ', published window', fades=json.dumps([dict(start=a, end=b, depth=None, testable=True, target=j == i) for j, (a, b) in enumerate(w)]), amp=amp, stdmag=m, n_neighbors=len(N[c])))
    return K, T, N
def build(real, lock=None):
    try: _build(real, lock)
    except Exception as e:      # nothing half-built is left behind; no star is named
        for x in ((D + '/set', D + '/sealed/real') if real else (D + '/sealed/trial_set', D + '/sealed/trial')): shutil.rmtree(x, ignore_errors=True)
        sys.exit(f'build failed and was removed: {type(e).__name__}')
def _build(real, lock):
    pub, priv = (D + '/set', D + '/sealed/real') if real else (D + '/sealed/trial_set', D + '/sealed/trial')
    if real:
        if not lock or not os.path.isfile(lock): sys.exit('the threshold lock file must exist first: --lock FILE')
        if os.path.exists(pub) or os.path.exists(priv): sys.exit('a real set already exists: it is built once')
    else: shutil.rmtree(pub, ignore_errors=True); shutil.rmtree(priv, ignore_errors=True)
    os.makedirs(priv, mode=0o700); seed = secrets.token_hex(32); fd = os.open(priv + '/seed.txt', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600); os.write(fd, seed.encode()); os.close(fd)
    import make as M, base as BA
    a, b, c = np.random.SeedSequence(int(seed, 16)).spawn(3); K, T, NB = M.make(a, **json.load(open(F + '/sizes.json'))); r = np.random.default_rng(b); kk, kt, kn = known(r); K = pd.concat([K, pd.DataFrame(kk)], ignore_index=True); T.update(kt); pos = M.ST.set_index('ref_text')
    names = np.array(sorted(T)); code = dict(zip(names[r.permutation(len(names))], [f'X{i:03d}' for i in range(1, len(names) + 1)])); K['code'] = K.ref_text.map(code); types = {k: str(v) for k, v in next(iter(M.BASE.values())).dtypes.items()}
    links = []
    for n in names:
        if n in kn: links += [(code[n], x[0], x[1], i + 1, x[2], x[3]) for i, x in enumerate(kn[n])]
        else: q = pos.loc[n]; links += [(code[n], m, t, i + 1, pos.stdmag[m], float(BA.sep(pos.ra_deg[m], pos.dec_deg[m], q.ra_deg, q.dec_deg))) for i, (m, t) in enumerate(NB[n])]
    p = np.random.default_rng(c).permutation(len(links)); own = {n for _, n, *_ in links}; assert not own & set(names), 'a test star serves as a neighbor'
    for d in ('/tables', '/neighbor_tables'): os.makedirs(pub + d)
    def same(t): return t.astype({k: v for k, v in types.items() if k != 'series'})[list(types)]
    z = {code[n]: pack(same(T[n])) for n in names}; big = max(map(len, z.values()))
    for k in sorted(z): open(f'{pub}/tables/{k}.csv.gz', 'wb').write(z[k] + b'\0' * (big - len(z[k])))      # zero bytes after a gzip file are ignored by readers; every table has the same size
    rows, done = [], {}
    for (s, n, t, rank, mag, sp), i in zip(links, p):
        if t is None:
            if n not in done: done[n] = pack(same(M.BASE[n]))
            y = done[n]
        else: y = pack(same(t))
        rows.append((s, f'N{i + 1:05d}', rank, round(float(mag), 2), round(sp, 1), y))
    top = max(len(x[5]) for x in rows); rows.sort(key=lambda x: x[1])
    for x in rows: open(f'{pub}/neighbor_tables/{x[1]}.csv.gz', 'wb').write(x[5] + b'\0' * (top - len(x[5])))
    pd.DataFrame([x[:5] for x in rows], columns=['code', 'neighbor', 'rank', 'stdmag', 'sep_arcsec']).sort_values(['code', 'rank']).to_csv(pub + '/neighbors.csv', index=False)
    K = K.sort_values(['code', 'fades']).reset_index(drop=True); s = K.drop_duplicates('code')[['code', 'stdmag', 'amp']]; s.assign(stdmag=s.stdmag.astype(float).round(2), amp=s.amp.astype(float).round(4)).to_csv(pub + '/stars.csv', index=False)
    K[['code', 'kind', 'group', 'note', 'fades', 'amp', 'stdmag', 'normal', 'n_neighbors', 'ref_text', 'src', 'field']].to_csv(priv + '/key.csv', index=False)
    for f in ('score.py', 'pass_mark.json'): shutil.copyfile(f'{D}/{f}', f'{pub}/{f}')
    n = K.drop_duplicates('code').n_neighbors.astype(int).value_counts().sort_index().to_dict(); H = {'key.csv': sha(priv + '/key.csv')}
    for d, _, fs in os.walk(pub):
        for f in fs: g = os.path.join(d, f); H[os.path.relpath(g, pub)] = sha(g)
    json.dump(dict(files=dict(sorted(H.items())), rows=K.kind.value_counts().to_dict(), stars=len(names), stars_by_number_of_neighbors={str(k): int(v) for k, v in n.items()}, lock_sha256=sha(lock) if real else None, build_scripts={f: sha(f'{F}/{f}') for f in ('base.py', 'make.py', 'build.py', 'sizes.json')}, base_tables=sha(M.O + 'base.pkl')), open(pub + '/hashes.json', 'w'), indent=1)
    for d, _, fs in os.walk(pub, topdown=False):
        for f in fs: os.utime(os.path.join(d, f), (WHEN, WHEN))
        os.utime(d, (WHEN, WHEN))
    print('built', pub, K.kind.value_counts().to_dict(), 'stars', len(names), 'neighbor tables', len(rows), 'stars by number of neighbors', n); print('hashes.json sha256', sha(pub + '/hashes.json'))
if __name__ == '__main__':
    if sys.argv[1:] == ['trial']: build(False)
    elif sys.argv[1:2] == ['real'] and sys.argv[2:3] == ['--lock'] and len(sys.argv) == 4: build(True, sys.argv[3])
    else: sys.exit(__doc__)
