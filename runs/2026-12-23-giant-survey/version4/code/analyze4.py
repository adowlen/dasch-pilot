"""Version 4 of the fade search: the one entry point (version4 design.md, items 7 to 13).
  analyze4.py dev                    the frozen development run, once, with no step by hand: false alarms on unaltered stand-ins, G from them by the rule, the least depths for variable stars at that G, then catch rates.
                                     A second start needs --reason "text". dev --trial N: a quick look at N stars, at most 200, written to trials/ and never usable for the lock. Every start and trial is kept in dev_starts.jsonl and goes
                                     into the run's record and the lock
  analyze4.py lock                   works out G and the depths again from the frozen run's files and writes lock.json, with the pass mark of amendment A2, and lock_colorless.csv, the stand-ins' plates without a color;
                                     [--planted 200 --clean 100 --traps 40] the test as planned; [--pass-mark FILE] checks that a pass_mark.json can be read and says the same, before anything is locked
  analyze4.py run test               the test, once (a start that left no result file may be repeated once, with --reason), from the set folder named in config.json: stars.csv (code, stdmag, amp), neighbors.csv (code, neighbor), tables/ and neighbor_tables/ (NAME.csv.gz, measure.py's format), hashes.json,
                                     which must name every other file, pass_mark.json, which must say what the lock says, and score.py. A star without a scatter (amp) is judged in the lowest group. Makes no requests, needs no positions, and can open nothing outside the set, this folder, rule_data, the model, the lock and its own output (guard.py)
  analyze4.py neighbors survey       what the survey's stars still need from DASCH, and how many requests that is. Makes none (fetch4.py spends them). --plan: the cheapest shared set, and the expected total for 6, 8 and 10 neighbors a star
  analyze4.py run survey             the survey, once, after a passing verdict
Both runs write runs/SET/events.csv (code, start, end), set_aside.csv, events_full.csv and stars.csv, and a line in runs/run_log.jsonl."""
import os, sys
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import argparse, glob, gzip, json, math, multiprocessing as mp, pickle, platform, time, zlib
import numpy as np, pandas as pd
import circles as Z, colors4, conf, depths4 as D4, fade, fade3, fade4, guard, measure as M, neighbors4 as N, standins as SI
from depths4 import standin
from conf import BUILD, C, DEV, LOCK, MODEL, NB, RUNS, STAND, TRIALS, stop
LADDER, PER, LEAST = (3, 5, 7, 10, 14, 20), 1600, 4000                      # design item 8
DEPTHS, YEARS, TIMES, SPAN = (.7, 1., 2., 3.), (.5, 1., 3., 8., 15.), (2, 4, 8), (1900., 1985.)     # planted fades: one per star, or 2, 4 or 8 lasting 0.5 to 3 years
VARY, VARY_YEARS = 600, (3., 8., 15.)                                       # catch rates for variable stars: stand-ins used, and lengths (shorter fades than 2 years don't count for them)
RICH, SEED = 1500, 20261224                                                 # catch rates: every star with at most 7 neighbors, and this many of the others, drawn at random
GROUPS = ('0-4', '5-7', '8-10'); group = lambda n: GROUPS[0 if n <= 4 else 1 if n <= 7 else 2]
KEEP = ['start', 'end', 'depth', 'nights', 'base', 'scatter', 'quarter', 'missing_nights', 'needs_missing', 'level', 'missed', 'expected']      # the last three are blank for events that don't need their missing nights
TABLE_CODE = ('config.json', 'conf.py', 'fade.c', 'fade.py', 'fade3.c', 'fade3.py', 'measure.py', 'neighbors4.py', 'standins.py'); MODEL_CODE = TABLE_CODE + ('fade4.c', 'fade4.py', 'missmodel.py')
put = lambda d, f: (d.to_csv(f + '.tmp', index=False, compression='gzip' if f.endswith('.gz') else None), os.replace(f + '.tmp', f))
def pool(): return mp.get_context('fork').Pool(2)

# ---------- one star ----------
def judge(S, m, G, keep=None, z=None, mind=fade.MIND):
    """events of one star at level G, and whether they are set aside as one pulsator (item 7)"""
    e = S.find(S.nights(m, keep) if z is None else z, G, mind); return e, bool(fade.periodic(e))
def hit(e, target, windows):
    """the test's rule (item 9): 90 days shared with the target fade, and half the event inside the star's planted fades, each widened by half a year"""
    over = lambda a, b: max(min(e['end'], b) - max(e['start'], a), 0); return over(*target) >= 90 / fade.YR and sum(over(a - .5, b + .5) for a, b in windows) >= .5 * (e['end'] - e['start'])
def draw(r, n):
    """n fades of 0.5 to 3 years at random, at least a year apart"""
    for _ in range(100000):
        L = np.exp(r.uniform(np.log(.5), np.log(3.), n)); a = np.sort(r.uniform(1893, 1986 - L.max(), n))
        if all(a[k + 1] - a[k] - L[k] >= 1 for k in range(n - 1)): return [(x, x + l) for x, l in zip(a, L)]
    raise RuntimeError('no room for the fades')
def enough(S, m, keep, w):
    """nights enough to test a planted fade, seen or missed, judged without neighbors: 5 nights on 2 cameras inside"""
    z = fade3.Star.level(S, m, keep)
    if z is None: return False
    k = (z[0] | z[1]) & (S.year >= w[0]) & (S.year <= w[1]); return len(set(S.night[k])) >= 5 and len(set(S.cam[k])) >= 2

# ---------- development ----------
def alarms(n):
    S = standin(n); z = S.nights(S.mag); ev = []
    if z is None: return ev, (n, 0, 0, 0, 0, 0., 0)
    for G in LADDER: e, p = judge(S, S.mag, G, z=z); ev += [(n, G, int(p), *[x[k] for k in KEEP]) for x in e]
    return ev, (n, len(z['jd']), int(z['miss'].sum()), int(S.vet.sum()), len(z['tcam']), float(z['tmiss'].sum()), 1)
def alarms_long(a):
    """the same stars by the rule for variable stars, at least 2 years, at the chosen G"""
    n, G = a; S = standin(n); z = S.nights(S.mag); e, p = judge(S, S.mag, G, z=z, mind=2 * fade.YR) if z is not None else ([], False); return [(n, G, int(p), *[x[k] for k in KEEP]) for x in e]
def planted(a):
    """fades in an unaltered stand-in, judged as a star of the lowest scatter group; least: that group's least depth"""
    n, least = a; S = standin(n); one, many = [], []; r = np.random.default_rng([SEED, zlib.crc32(n.encode())])
    jobs = [(D, [(a, a + L)]) for D in DEPTHS for L in YEARS for a in [r.uniform(SPAN[0], SPAN[1] - L)]] + [(D, draw(r, k)) for D in DEPTHS for k in TIMES]
    for D, w in jobs:
        m, keep = fade4.plant(S, D, w); z = S.nights(m, keep); ok = [enough(S, m, keep, x) for x in w]
        for G in LADDER:
            e, p = judge(S, m, G, z=z) if z is not None else ([], False); e = [x for x in e if x['depth'] >= least - 1e-9]; h = [any(hit(x, y, w) for x in e) for y in w]
            if len(w) == 1: one.append((n, G, D, round(w[0][1] - w[0][0], 1), round(w[0][0], 3), int(ok[0]), int(h[0]), int(p), int(any(hit(x, w[0], w) and x['needs_missing'] for x in e))))
            else: many.append((n, G, D, len(w), sum(ok), sum(h), sum(a and b for a, b in zip(h, ok)), int(p)))
    return one, many
def planted_variable(a):
    """single fades in made-up pulsators on a stand-in's plates, for the two groups of larger scatter, by their own rules at the chosen G. who: the survey's (sample, scatter) values to draw from"""
    n, G, least, who = a; S = standin(n); g_ = D4.ground(S); r = np.random.default_rng([SEED, 2, zlib.crc32(n.encode())]); out = []; ratio = D4.ratios()['measured']
    if g_ is None: return out
    for g in (1, 2):
        for D in DEPTHS:
            for L in VARY_YEARS:
                label, amp = who[g][r.integers(len(who[g]))]; q = D4.mix(amp, label, 'main'); kind = r.choice(list(q), p=list(q.values())); a = r.uniform(SPAN[0], SPAN[1] - L); w = (a, a + L); y = fade.pulsator(kind, S.jd, amp * ratio[D4.GROUPS4[g]] / 2, r) + D * ((S.year >= w[0]) & (S.year <= w[1]))
                m = fade4.remake(S, y, *g_, r); keep = fade4.counted(S, m); e, p = judge(S, m, G, keep, mind=2 * fade.YR); out.append((n, D4.GROUPS4[g], kind, D, L, int(enough(S, m, keep, w)), int(any(x['depth'] >= least[g] - 1e-9 and hit(x, w, [w]) for x in e)), int(p)))
    return out
def alarm_table(E, S):
    """false alarms at each level: stars with a counted event (not set aside), and those with one that needs its missing nights, which is what the rule of item 8 uses"""
    out = []; s = S[S.searched == 1]; c = E[E.set_aside == 0]
    for by in ('chosen', 'serving'):
        for g in ('all',) + GROUPS:
            if g == 'all' and by == 'serving': continue
            n = s.name[(g == 'all') | (s[by].map(group) == g)]
            for G in LADDER: x = c[(c.G == G) & c.name.isin(n)]; k = x.name[x.needs_missing == 1].nunique(); out.append(dict(neighbors_counted=by, neighbors=g, G=G, stars=len(n), stars_with_missing_based_event=k, one_in=round(len(n) / k) if k else '', stars_with_any_event=x.name.nunique(), stars_set_aside=E[(E.G == G) & (E.set_aside == 1) & E.name.isin(n)].name.nunique()))
    return pd.DataFrame(out)
def choose_G(E, S):
    """item 8: the smallest level at which no more than 1 searched stand-in in 1,600 gives an event that needs its missing nights. None if there is none."""
    n = int((S.searched == 1).sum()); c = E[(E.set_aside == 0) & (E.needs_missing == 1)]
    for G in LADDER:
        if c.name[c.G == G].nunique() * PER <= n: return G
    return None
def catch_tables(A, B):
    A = A.assign(caught=(A.hit == 1) & (A.set_aside == 0)); B = B.assign(any_caught=(B.hits > 0) & (B.set_aside == 0), counted=np.where(B.set_aside == 0, B.hits, 0), counted_testable=np.where(B.set_aside == 0, B.hits_testable, 0)); one, many = [], []
    for by in ('chosen', 'serving'):
        for g in ('all',) + GROUPS:
            if g == 'all' and by == 'serving': continue
            a, b = (x[(g == 'all') | (x[by].map(group) == g)] for x in (A, B))
            if len(a): t = a.groupby(['G', 'depth', 'years']); o = t.agg(stars=('name', 'nunique'), found=('caught', 'mean'), testable=('testable', 'sum')); o['found_of_testable'] = a[a.testable == 1].groupby(['G', 'depth', 'years']).caught.mean(); one.append(o.reset_index().assign(neighbors_counted=by, neighbors=g))
            if len(b): t = b.groupby(['G', 'depth', 'fades']); o = t.agg(stars=('name', 'nunique'), stars_with_a_fade_found=('any_caught', 'mean'), set_aside=('set_aside', 'mean'), planted_testable=('testable', 'sum'), f=('counted_testable', 'sum')); o['share_of_testable_fades_found'] = o.pop('f') / o.planted_testable.where(o.planted_testable > 0); many.append(o.reset_index().assign(neighbors_counted=by, neighbors=g))
    return tuple(pd.concat(x)[['neighbors_counted', 'neighbors', *[c for c in x[0] if not c.startswith('neighbors')]]].round(4) for x in (one, many))
def catch_variable(V_): V_ = V_.assign(caught=(V_.hit == 1) & (V_.set_aside == 0)); t = V_.groupby(['scatter', 'depth', 'years']); o = t.agg(stars=('name', 'nunique'), found=('caught', 'mean'), testable=('testable', 'sum')); o['found_of_testable'] = V_[V_.testable == 1].groupby(['scatter', 'depth', 'years']).caught.mean(); return o.round(4).reset_index()
def with_events(E, L):
    """stand-ins that gave any event at any level or by the 2-year rule, set aside or not: the tester leaves these out as clean stars"""
    x = pd.concat([E.assign(rule='G ' + E.G.astype(str)), L.assign(rule='2 years')]); return x.groupby('name').agg(rules=('rule', lambda v: ', '.join(sorted(set(v)))), events=('start', 'nunique'), deepest=('depth', 'max'), needs_missing=('needs_missing', 'max'), set_aside=('set_aside', 'max')).reset_index()
def fresh():
    """the stand-in tables and the miss model must come from the code and data as they are now"""
    now = conf.code_hashes(); made = json.load(open(STAND + '/made.json')); j = json.load(open(MODEL)); data = conf.rule_data_hashes()
    for what, h, files, d in (('stand-in tables', made['code_sha256'], TABLE_CODE, made['rule_data_sha256']), ('miss model', j['code_sha256'], MODEL_CODE, j['rule_data_sha256'])):
        bad = [f for f in files if h.get(f) != now[f]] + [k for k in data if d.get(k) != data[k]]
        if bad: stop(f'the {what} were made before a change in {", ".join(bad)}; make them again')
    s = conf.many([f'{STAND}/{f}' for f in os.listdir(STAND)])
    if j['stand_sha256'] != s: stop('the stand-in tables changed since the miss model was made')
    return s, data
STARTS, MOST_TRIAL = conf.V + '/dev_starts.jsonl', 200
def starts(): return [json.loads(x) for x in open(STARTS)] if os.path.exists(STARTS) else []
def code_id(h): return conf.digest(h)
def dev(a):
    trial = a.trial is not None; before = [x for x in starts() if x['kind'] == 'frozen']
    if trial and not 1 <= a.trial <= MOST_TRIAL: stop(f'a trial takes 1 to {MOST_TRIAL} stars')
    if not trial and (before or os.path.exists(DEV)) and not (a.reason or '').strip(): stop(f'the frozen development run is made once, and was started {len(before)} times; another start needs --reason "text", which goes into the lock')
    out = f"{TRIALS}/dev_{time.strftime('%H%M%S')}" if trial else DEV
    code, so = conf.code_hashes(), conf.so_hashes(); s_sha, data = fresh(); D4.load(); t0 = time.time(); start = conf.now(); open(STARTS, 'a').write(json.dumps(dict(started_utc=start, kind='trial' if trial else 'frozen', N=a.trial if trial else None, code_sha256=code_id(code), reason=a.reason)) + '\n')
    if not trial and os.path.exists(DEV): os.rename(DEV, f'{DEV}_before_{start.replace(":", "")}')      # an earlier run is kept, never written over
    os.makedirs(out, exist_ok=True); say = lambda what: print(what, round(time.time() - t0), 's', flush=True)
    T = pd.read_csv(STAND + '/targets.csv'); r = np.random.default_rng(SEED); s = D4.survey()
    if trial: T = T.iloc[np.sort(r.permutation(len(T))[:a.trial])]; print('TRIAL on', len(T), 'stars: not for the lock, and G is not to be chosen from it')
    # 1. false alarms, and G from them
    with pool() as P: R = P.map(alarms, list(T.name), chunksize=20)
    who = T[['name', 'field', 'stdmag', 'median', 'chosen', 'serving']]; EV = ['name', 'G', 'set_aside', *KEEP]; E = pd.DataFrame([x for q in R for x in q[0]], columns=EV).merge(who, on='name'); S = who.merge(pd.DataFrame([q[1] for q in R], columns=['name', 'nights', 'missing_nights', 'vetted_rows', 'camera_nights', 'missed', 'searched']), on='name')
    G = 10 if trial else choose_G(E, S); say(f"false alarms done; G {'10, a stand-in value for the trial' if trial else G}"); T_ = {'events.csv': E, 'stars.csv': S, 'false_alarms.csv': alarm_table(E, S)}; depths = None
    # 2. the least depths at that G
    if G is not None:
        with pool() as P: L = pd.DataFrame([x for q in P.map(alarms_long, [(n, G) for n in T.name], chunksize=20) for x in q], columns=EV).merge(who, on='name')
        J = D4.jobs(s, T, G, *((D4.CURVES, D4.LSP_CURVES) if not trial else (3 * a.trial // 10, 12 * a.trial // 10)))
        with pool() as P: Q = pd.DataFrame([x for q in P.imap_unordered(D4.simulate, J, chunksize=10) for x in q], columns=D4.SIM).sort_values(['ratio', 'code', 'kind'])
        depths, X = D4.choose(Q, s); U = D4.unaltered(E[E.G == G], L, S, s, depths['main']); T_.update({'events_2years.csv': L, 'simulated.csv.gz': Q, 'expected_simulated.csv': X.round(5), 'expected_unaltered.csv': U.round(5)}); say(f"made-up pulsators done; least depths {depths['main']}")
    # 3. catch rates
    least = depths['main'] if depths else [D4.FLOOR] * 3; poor = list(T.name[T.chosen <= 7]); rich = np.array(T.name[T.chosen > 7]); pick = poor + list(r.permutation(rich)[:len(rich) if trial else RICH])
    with pool() as P: R = P.map(planted, [(n, least[0]) for n in pick], chunksize=5)
    A = pd.DataFrame([x for q in R for x in q[0]], columns=['name', 'G', 'depth', 'years', 'start', 'testable', 'hit', 'set_aside', 'hit_needs_missing']).merge(who, on='name'); B = pd.DataFrame([x for q in R for x in q[1]], columns=['name', 'G', 'depth', 'fades', 'testable', 'hits', 'hits_testable', 'set_aside']).merge(who, on='name'); one, many = catch_tables(A, B); T_.update({'single.csv.gz': A, 'repeated.csv.gz': B, 'catch_single.csv': one, 'catch_repeated.csv': many})
    if G is not None:
        some = r.permutation(np.array(D4.in_range(T, s).name))[:VARY]; draws = {g: list(s[s.group == g][['label', 'amp']].itertuples(index=False, name=None)) for g in (1, 2)}
        with pool() as P: V_ = pd.DataFrame([x for q in P.map(planted_variable, [(n, G, least, draws) for n in some], chunksize=5) for x in q], columns=['name', 'scatter', 'kind', 'depth', 'years', 'testable', 'hit', 'set_aside'])
        T_.update({'variable.csv.gz': V_, 'catch_variable.csv': catch_variable(V_), 'standins_with_events.csv': (W := with_events(E, L).merge(T[['name', 'ra', 'dec', 'stdmag']], on='name'))})
    say('planted fades done')
    for f, d in T_.items(): put(d, f'{out}/{f}')
    if (code, so) != (conf.code_hashes(), conf.so_hashes()): stop('the code changed while the run was going; it does not count')
    p = dict(kind='TRIAL, not for the lock' if trial else 'frozen development run', started_utc=start, reason=a.reason, starts_and_trials=starts(), ended_utc=conf.now(), seconds=round(time.time() - t0), stars=len(S), searched=int(S.searched.sum()), stars_planted=len(pick), planted_rich=len(pick) - len(poor), ladder=LADDER, allowed='1 star in %d' % PER, G_by_rule=None if trial else G, G_used=G, least_depths=depths, curves=None if G is None else {k: {a: int(b) for a, b in x.groupby('kind').n.sum().items()} for k, x in Q.groupby('ratio')}, seed=SEED, model_sha256=conf.fsha(MODEL), stand_sha256=s_sha, rule_data_sha256=data, survey_catalog_sha256=D4.inputs(), code_sha256=code, so_sha256=so, compiler=conf.compiler(), flags=conf.FLAGS, python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__, chosen_neighbors=S.chosen.value_counts().sort_index().to_dict(), serving_neighbors=S.serving.value_counts().sort_index().to_dict(), outputs_sha256={f: conf.fsha(f'{out}/{f}') for f in T_})
    conf.write(out + '/provenance.json', json.dumps(p, indent=1)); print(p['kind'], '->', out, '|', p['seconds'], 's')
    if trial: return
    F = T_['false_alarms.csv']; print(F[F.neighbors == 'all'].to_string(index=False)); print('G by the rule:', G)
    if G is None: print('No level meets the rule: by design item 8 version 4 fails before its test'); return
    print('least depths', dict(zip(D4.GROUPS4, depths['main'])), '| expected false fades, from simulation:'); print(X[X.mix == 'main'].round(3).to_string(index=False)); print('and, separately, from unaltered stand-ins:'); print(U.round(3).to_string(index=False)); print(f'{len(W)} stand-ins gave an event by some rule and should not serve as clean test stars (standins_with_events.csv):'); print(', '.join(W.name))

# ---------- lock ----------
def pass_mark(planted, clean, traps):
    """item 10 as amended (A2): 165 of 200 planted found, at most 2 of 100 clean and 8 of 40 trap stars reported; the same shares if a kind has another number of stars"""
    return dict(planted=planted, clean=clean, traps=traps, found_at_least=math.ceil(.825 * planted - 1e-9), clean_at_most=math.floor(.02 * clean + 1e-9), traps_at_most=math.floor(.2 * traps + 1e-9))
def lock(a):
    if os.path.exists(LOCK): stop('a lock exists; it is not changed')
    f = DEV + '/provenance.json'
    if not os.path.exists(f): stop('there is no frozen development run')
    p = json.load(open(f))
    if p['kind'] != 'frozen development run': stop('that run was a trial')
    for k, now in (('code_sha256', conf.code_hashes()), ('so_sha256', conf.so_hashes()), ('rule_data_sha256', conf.rule_data_hashes()), ('model_sha256', conf.fsha(MODEL)), ('compiler', conf.compiler()), ('flags', conf.FLAGS), ('python', platform.python_version()), ('numpy', np.__version__), ('pandas', pd.__version__)):
        if p[k] != now: stop(f'{k} differs from the frozen run' + (': ' + ', '.join(sorted(x for x in set(p[k]) | set(now) if p[k].get(x) != now.get(x))) if isinstance(now, dict) else ''))
    past = p['starts_and_trials']; log_ = starts()
    if not past or log_[:len(past)] != past or any(x['kind'] == 'frozen' for x in log_[len(past):]): stop('dev_starts.jsonl does not continue the frozen run\'s own record of starts and trials')
    for k, h in p['outputs_sha256'].items():
        if conf.fsha(f'{DEV}/{k}') != h: stop(f'{k} was changed after the frozen run')
    if p['survey_catalog_sha256'] != D4.inputs(): stop('the survey\'s catalog values or ratio.json changed since the frozen run')
    E, S = pd.read_csv(DEV + '/events.csv'), pd.read_csv(DEV + '/stars.csv'); n = int(S.searched.sum()); G = choose_G(E, S)
    if n < LEAST: stop(f'only {n} stand-ins were searched; item 8 asks for {LEAST}')
    if G is None: stop('no level of the ladder meets the rule. By design item 8 version 4 fails before its test')
    if G != p['G_used']: stop('G worked out again differs from the frozen run\'s')
    few = [k for k, v in p['curves']['measured'].items() if v < (D4.LEAST_LSP if k == 'long secondary' else D4.LEAST_CURVES)]
    if few: stop('too few made-up curves of type ' + ', '.join(few))
    D = D4.choose(pd.read_csv(DEV + '/simulated.csv.gz'), D4.survey())[0]
    if D != p['least_depths']: stop('the depths worked out again differ from the frozen run\'s')
    if a.pass_mark: same_mark(json.load(open(a.pass_mark)), pass_mark(a.planted, a.clean, a.traps))
    save_lock(dict(G=G, least_depth=dict(zip(D4.GROUPS4, D['main'])), least_years=dict(zip(D4.GROUPS4, (.4928, 2., 2.))), stand_ins=n, stars_at_G=int(E.name[(E.G == G) & (E.set_aside == 0) & (E.needs_missing == 1)].nunique()), pass_mark=pass_mark(a.planted, a.clean, a.traps), colorless_plates=colorless(), cameras=cameras(), starts_and_trials=log_, survey_catalog_sha256=p['survey_catalog_sha256'], dev_run_sha256=conf.fsha(f)))
def colorless():
    """the stand-ins' solved plates that have no color value: listed in lock_colorless.csv, counted in the lock. The test set doesn't exist yet; its count goes into the run log."""
    I = set(pd.read_csv(STAND + '/index.csv').name); L, null = colors4.missing({n: f for n, f in SI.files().items() if n in I}); x = pd.Series([p for v in L.values() for p in v], dtype=object).value_counts()
    put(pd.DataFrame([(*p, k, p in null) for p, k in x.items()], columns=['series', 'plate', 'on_stand_ins', 'listed_by_DASCH_without_value']), conf.V + '/lock_colorless.csv'); print(len(x), 'solved plates of the stand-ins have no color value -> lock_colorless.csv'); return len(x)
def _cameras(n): return set(pickle.load(open(f'{STAND}/{n}.pkl', 'rb'))['usable'].series)
def cameras():
    """every camera name in the stand-in tables and in DASCH's plate list"""
    with pool() as P: x = set().union(*P.map(_cameras, list(pd.read_csv(STAND + '/index.csv').name), chunksize=100))
    return sorted(x | set(pd.read_csv(C['colors'], dtype={'series': str}, usecols=['series'], keep_default_na=False).series))
def save_lock(j):
    j = dict(locked_utc=conf.now(), **j, model_sha256=conf.fsha(MODEL), code_sha256=conf.code_hashes(), so_sha256=conf.so_hashes(), rule_data_sha256=conf.rule_data_hashes(), compiler=conf.compiler(), flags=conf.FLAGS, python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__); j['sha256'] = conf.digest(j); conf.write(LOCK, json.dumps(j, indent=1), True); print('locked: G', j['G'], 'least depths', j['least_depth'], 'pass mark', j['pass_mark'], j['sha256'])
def locked(survey=True):
    """the lock, if everything it holds is as it was. The survey's catalog files are left alone in the test"""
    if not os.path.exists(LOCK): stop('there is no lock; nothing is searched without one')
    j = json.load(open(LOCK))
    if j.get('sha256') != conf.digest(j): stop('lock.json was changed after it was made')
    for k, now in (('code_sha256', conf.code_hashes()), ('so_sha256', conf.so_hashes()), ('rule_data_sha256', conf.rule_data_hashes())):
        bad = sorted(x for x in set(j[k]) | set(now) if j[k].get(x) != now.get(x))
        if bad: stop('changed since the lock: ' + ', '.join(bad))
    if conf.fsha(MODEL) != j['model_sha256']: stop('the miss model changed since the lock')
    if survey and D4.inputs() != j['survey_catalog_sha256']: stop('the survey\'s catalog values or ratio.json changed since the lock')
    for k, now in (('compiler', conf.compiler()), ('flags', conf.FLAGS), ('python', platform.python_version()), ('numpy', np.__version__), ('pandas', pd.__version__)):
        if j[k] != now: stop(f'{k} is {now}; the lock has {j[k]}')
    return j

# ---------- the stars of a set, and their neighbors ----------
class Test:
    """the test set as delivered. Refuses if a file is not named in hashes.json or differs from it, if the key is there, or if the pass mark is not the lock's"""
    def __init__(s, mark):
        s.dir = os.path.realpath(C['test_set']); s.notes = []
        if not os.path.isdir(s.dir): stop('there is no test set at ' + C['test_set'])
        files = sorted(os.path.relpath(os.path.join(d, f), s.dir) for d, _, fs in os.walk(s.dir) for f in fs); key = [f for f in files if os.path.basename(f).lower().split('.')[0] == 'key']
        if key: stop(f'the key ({key[0]}) lies in the test set; it must not be there')
        lack = {'hashes.json', 'pass_mark.json', 'stars.csv', 'neighbors.csv', 'score.py'} - set(files)
        if lack: stop('the test set lacks ' + ', '.join(sorted(lack)))
        s.sha = {f: conf.fsha(f'{s.dir}/{f}') for f in files}; h = {}
        def dig(j, path=()):
            """file names and hashes in any nesting: a file may go by its whole path or by the last parts of it that lead to it from the set folder"""
            if isinstance(j, dict): [dig(v, (*path, *k.split('/'))) for k, v in j.items()]
            elif isinstance(j, str) and len(j) == 64: [h.setdefault('/'.join(path[i:]), set()).add(j.lower()) for i in range(len(path))]
        dig(json.load(open(s.dir + '/hashes.json'))); bad, un = [k for k, v in s.sha.items() if k in h and v not in h[k]], [k for k in s.sha if k not in h and k != 'hashes.json']
        if bad: stop(f'{len(bad)} files of the test set differ from hashes.json, first {bad[0]}')
        if un: stop(f'{len(un)} files of the test set are not named in hashes.json, first {un[0]}')
        same_mark(json.load(open(s.dir + '/pass_mark.json')), mark)
        def column(t, f, *names):
            low = {c.lower(): c for c in t}; q = [low[n] for n in names if n in low]
            if not q: stop(f'{f} has no column {" or ".join(names)}')
            return t[q[0]]
        t = pd.read_csv(s.dir + '/stars.csv', dtype=str); code = column(t, 'stars.csv', 'code', 'star'); amp = pd.to_numeric(column(t, 'stars.csv', 'amp', 'scatter', 'gaia_scatter'), errors='coerce'); s.stars = pd.DataFrame(dict(code=code, amp=amp))
        if code.duplicated().any() or code.isna().any(): stop('stars.csv lists a star twice, or one without a code')
        n = pd.read_csv(s.dir + '/neighbors.csv', dtype=str); a, b = column(n, 'neighbors.csv', 'code', 'star', 'target'), column(n, 'neighbors.csv', 'neighbor', 'neighbor_code', 'nb'); s.neighbors = {c: [] for c in code}
        for c, x in zip(a, b):
            if c not in s.neighbors: stop(f'neighbors.csv names {c}, which is not in stars.csv')
            if isinstance(x, str) and x not in s.neighbors[c]: s.neighbors[c].append(x)
        no = [c for c in code if not s.table(c)]; lost = sorted({x for v in s.neighbors.values() for x in v if not s.table(x, 'neighbor_tables')})
        if no: stop(f'{len(no)} stars have no table, first {no[0]}')
        if lost: s.notes.append(f'{len(lost)} neighbors have no table: {" ".join(lost[:20])}')
        s.all = [f'{s.dir}/{f}' for f in files if f.split('/')[0] in ('tables', 'neighbor_tables')]
    def table(s, name, folder='tables'): f = f'{s.dir}/{folder}/{name}.csv.gz'; return f if os.path.exists(f) else None
def same_mark(j, mark):
    """The set's pass_mark.json against the lock's. Its numbers are read by the names they stand under: 'clean', 'trap', and 'plant' or 'found' for the planted stars. Each kind must give the lock's mark, and nothing but that mark, the
    number of stars of the kind, or the one as a share of the other."""
    got = {'planted': [], 'clean': [], 'traps': []}
    def dig(x, path=''):
        if isinstance(x, dict): [dig(v, path + '/' + str(k).lower()) for k, v in x.items()]
        elif isinstance(x, (int, float)) and not isinstance(x, bool): k = 'clean' if 'clean' in path else 'traps' if 'trap' in path else 'planted' if 'plant' in path or 'found' in path else None; k and got[k].append(x)
    dig(j)
    for k, m in (('planted', 'found_at_least'), ('clean', 'clean_at_most'), ('traps', 'traps_at_most')):
        if mark[m] not in got[k] or any(min(abs(x - y) for y in (mark[m], mark[k], mark[m] / max(mark[k], 1))) > 1e-9 for x in got[k]): stop(f'pass_mark.json differs from the lock: for {k} it says {got[k]}, the lock {mark[m]} of {mark[k]}')
def inspect(f):
    """one table of the test set before the search: camera names that aren't known, and what else would keep it from being used"""
    try: t = read_table(f, True); c = set(t.series.astype(str)); c <= KNOWN and N.pid(t.series.values, t.plate.values); return sorted(c - KNOWN), ''
    except ValueError as e: return [], str(e)
def recolored(code):
    """how many rows of a survey table carry another color term than the locked plate table gives, and what else is wrong with it"""
    try: t = read_table(f"{C['tables']}/{code}.csv.gz")
    except ValueError as e: return 0, str(e)
    w = np.array([COLOR.get(k, np.nan) for k in zip(t.series, t.plate.astype(int))], float); return int((~np.isclose(t.color_term.values.astype(float), w, rtol=0, atol=1e-9, equal_nan=True)).sum()), ''
def targets(): return C['survey_stars'], D4.survey()[['code', 'ra', 'dec', 'stdmag', 'amp']]
def shelf():
    """the catalog circles at hand"""
    c = [tuple(float(v) for v in os.path.basename(f)[:-7].split('_')) for f in sorted(glob.glob(NB + '/circles/*.csv.gz'))]; return Z.Pool(c, lambda ra, dec: pd.read_csv(circle_file(ra, dec)))
circle_file = lambda ra, dec: f'{NB}/circles/{ra:.4f}_{dec:.4f}.csv.gz'
CURVES = None
def curve(ref_text, ref_number):
    """a neighbor's light curve on disk: fetched for this search, or a finished stand-in's. None if there is none."""
    global CURVES
    if CURVES is None: CURVES = SI.files()
    f = f'{NB}/lc/{int(ref_number)}.csv.gz'; return f if os.path.exists(f) else CURVES.get(ref_text)
def lost():
    """curves DASCH could not give, listed by fetch4.py (review R12)"""
    f = NB + '/failed.csv'; return set(pd.read_csv(f).ref_number.astype(int)) if os.path.exists(f) else set()
def settle(T):
    """neighbor lists of the stars that have one, and the circles and light curves to ask for next"""
    L, circles = Z.round_(T, shelf()); need = {}; gone = lost()
    for r in L.values():
        for x in r.itertuples():
            if curve(x.ref_text, x.ref_number) is None and int(x.ref_number) not in gone: need[int(x.ref_number)] = (x.ref_text, int(x.ref_number), int(x.gsc_bin_index))
    return L, circles, list(need.values())
def neighbors(a):
    f, T = targets(); L, nc, nl = settle(T); d = f'{NB}/{a.set}'; os.makedirs(d, exist_ok=True); put(pd.DataFrame(nc, columns=['ra', 'dec']), d + '/need_circles.csv'); put(pd.DataFrame(nl, columns=['ref_text', 'ref_number', 'gsc_bin_index']), d + '/need_curves.csv')
    for c, r in L.items(): os.makedirs(NB + '/lists', exist_ok=True); put(r, f'{NB}/lists/{c}.csv')
    j = dict(set=a.set, stars=len(T), stars_settled=len(L), neighbors_of_settled=pd.Series([len(r) for r in L.values()], dtype=int).value_counts().sort_index().to_dict(), circles_at_hand=len(shelf().c), requests_now=dict(catalog_circles=len(nc), light_curves=len(nl)), requests_made=0)
    if a.plan:
        E = Z.everything(T); put(pd.DataFrame(E, columns=['ra', 'dec']), d + '/plan_all_circles.csv'); R, groups, outside = Z.project(T, pd.read_csv(STAND + '/catalog.csv.gz')); t = pd.DataFrame([dict(neighbors=w, circles=round(np.mean([x[0] for x in v])), light_curves=round(np.mean([x[1] for x in v])), total=round(np.mean([x[0] + x[1] for x in v])), totals_of_tries=' '.join(str(x[0] + x[1]) for x in v), if_all_circles_needed=len(E) + w * len(T), neighbors_a_star=round(np.mean([x[2] for x in v]) / len(T), 1)) for w, v in R.items()]); put(t, d + '/plan.csv')
        j['plan'] = dict(note='expected totals from nothing, on made-up skies as dense as finished fields; if_all_circles_needed: the circles that cover every star\'s whole area (plan_all_circles.csv) and no neighbor shared', groups_of_nearby_targets=groups, share_of_stars_nearer_the_Milky_Way_than_any_finished_field=round(outside, 3), by_neighbors=t.to_dict('records'))
    conf.write(d + '/summary.json', json.dumps(j, indent=1)); print(json.dumps(j))

# ---------- the search ----------
def read_table(f, given=False):
    """given: a table of the test set, whose own flags are used as they are; whether they follow from its columns is only noted"""
    t = pd.read_csv(f, dtype={'series': str}); b = lambda c: t[c].astype(bool); lack = {*SI.SEE[:-1], 'ok', 'c14', 'c15', 'meteor', 'wrong_date'} - set(t)
    if lack: raise ValueError(f'{os.path.basename(f)} lacks {", ".join(sorted(lack))}')      # not stop(): that would hang a pool
    odd = int((t.color_term.between(-.6, .6) != b('c15')).sum()) + (int(((b('pass_std') & b('c14') & b('c15') & ~b('wrong_date')) != b('ok')).sum()) if 'pass_std' in t else 0)
    if odd and not given: raise ValueError(f'{os.path.basename(f)} was not made by measure.py\'s row rules')
    t.attrs['odd'] = odd; return t
def neighbor(ref_text, ref_number, ra, dec):
    f = curve(ref_text, ref_number)
    if f is None: return None, None
    x = SI.raw(f); return f, (N.record(M.table(x, ra, dec, COLOR, RULES)) if len(x) >= 20 else None)
_given = {}
def given_neighbor(name):
    """a neighbor of the test set: its file and its record. Several stars may share one"""
    if name not in _given: f = SET.table(name, 'neighbor_tables'); len(_given) > 2000 and _given.clear(); t = read_table(f, True) if f else (); _given[name] = f, (N.record(t) if len(t) >= 20 else None)
    return _given[name]
def look(a):
    code, amp = a; amp, blank = (0., True) if np.isnan(amp) else (amp, False); g = D4.group(amp)      # no scatter: the lowest group
    if SET: t = read_table(SET.table(code), True); R = [given_neighbor(x) for x in SET.neighbors[code]]
    else: t = read_table(f"{C['tables']}/{code}.csv.gz"); R = [neighbor(x.ref_text, x.ref_number, x.ra_deg, x.dec_deg) for x in pd.read_csv(f'{NB}/lists/{code}.csv').itertuples()]
    S = fade4.Star(fade3.usable(t), [x[1] for x in R]); z = S.nights(S.mag); e, p = judge(S, S.mag, G, z=z, mind=D4.shortest(amp)) if z is not None else ([], False)
    return code, [(code, int(x['depth'] >= LEASTD[g] - 1e-9), *[x[k] for k in KEEP]) for x in e], p, (code, len(R), sum(x[1] is not None for x in R), sum(x[0] is None for x in R), 0 if z is None else len(z['jd']), 0 if z is None else int(z['miss'].sum()), int(z is not None), None if blank else amp, D4.GROUPS4[g] + (' (no scatter given)' if blank else ''), LEASTD[g], len(t[t.c14.astype(bool) & t.color_term.isna()].drop_duplicates(['series', 'plate'])), t.attrs['odd']), [x[0] for x in R if x[0]], dict(guard.SEEN)
def log(**k): os.makedirs(RUNS, exist_ok=True); open(RUNS + '/run_log.jsonl', 'a').write(json.dumps(dict(utc=conf.now(), **k)) + '\n')
def history(): f = RUNS + '/run_log.jsonl'; return [json.loads(x) for x in open(f)] if os.path.exists(f) else []
SET = None
def run(a):
    global COLOR, RULES, SET, G, LEASTD, KNOWN
    test = a.set == 'test'
    if test:
        if os.path.islink(C['test_set']): stop('the test set must be a real folder')
        guard.on([conf.H, C['colors'], C['wrong_dates'], C['blind_plates'], C['census_glob'].split('/*')[0], MODEL, LOCK, BUILD, C['test_set']], [RUNS])
    j = locked(not test); out = f'{RUNS}/{a.set}'; H = history(); mine = [h for h in H if h['set'] == a.set]; tries = sum(h['state'] == 'started' for h in mine)
    if not test:
        v = C['verdict']
        if not os.path.exists(v): stop('there is no verdict on the test; survey stars stay sealed')
        if json.load(open(v)).get('passed') is not True: stop('version 4 did not pass its test; survey stars stay sealed')
        if not any(h['set'] == 'test' and h['state'] == 'done' and h['lock_sha256'] == j['sha256'] for h in H): stop('the test was not run under this lock; survey stars stay sealed')
    # once: any result file, or a record of one, closes the set; a start that left none may be repeated once, with a reason
    if (os.path.isdir(out) and os.listdir(out)) or any(h['state'] in ('events written', 'done') for h in mine): stop(f'the {a.set} set has been searched; it is done once')
    if tries > 1: stop(f'the {a.set} set was started twice; there is no third try')
    if tries and not (a.reason or '').strip(): stop(f'the {a.set} set was started before and left no result; the one repeat allowed needs --reason "text"')
    base = dict(set=a.set, lock_sha256=j['sha256'], G=j['G'], least_depth=j['least_depth'], model_sha256=j['model_sha256'])
    try:      # everything that can be checked is checked before the search counts as started
        if test:
            SET = Test(j['pass_mark']); T = SET.stars; KNOWN = set(j['cameras'])
            with pool() as P: Q = P.map(inspect, SET.all, chunksize=10)
            new = sorted({c for q in Q for c in q[0]}); odd = [f'{os.path.basename(f)}: {q[1]}' for f, q in zip(SET.all, Q) if q[1]]
            if new: stop('camera names in the test set that neither the stand-ins nor DASCH\'s plate list know: ' + ', '.join(new))
            if odd: stop(f'{len(odd)} tables of the test set cannot be used, first {odd[0]}')
            given = dict(set_sha256=SET.sha, notes=SET.notes, requests=0)
        else:
            f, T = targets(); no = [c for c in T.code if not os.path.exists(f"{C['tables']}/{c}.csv.gz")]
            if no: stop(f'{len(no)} stars have no table, first {no[0]}')
            COLOR, RULES = M.colors(), M.rules()
            with pool() as P: Q = P.map(recolored, list(T.code), chunksize=20)
            odd = [q[1] for q in Q if q[1]]
            if odd: stop(f'{len(odd)} survey tables cannot be used, first {odd[0]}')
            if any(q[0] for q in Q): stop(f'{sum(q[0] > 0 for q in Q)} survey tables, {sum(q[0] for q in Q)} rows, carry other color terms than the locked color table; make them again with measure.py')
            L, nc, nl = settle(T)
            if nc or nl: stop(f'neighbors are missing: {len(nc)} catalog circles and {len(nl)} light curves; see analyze4.py neighbors survey')
            os.makedirs(NB + '/lists', exist_ok=True)
            for c, r in L.items(): put(r, f'{NB}/lists/{c}.csv')
            given = dict(star_list_sha256=conf.fsha(f), tables_sha256=conf.many([f"{C['tables']}/{c}.csv.gz" for c in T.code]), requests=sum(1 for _ in open(NB + '/requests.jsonl')) if os.path.exists(NB + '/requests.jsonl') else 0)
    except (SystemExit, guard.Refused) as e: log(state='refused before the search', why=str(e), **base); raise
    G = j['G']; LEASTD = [j['least_depth'][g] for g in D4.GROUPS4]; fade4.use_model(json.load(open(MODEL))); start = conf.now(); blank = int(T.amp.isna().sum()); base.update(stars=len(T), stars_without_scatter_judged_in_lowest_group=blank); log(state='started', try_number=tries + 1, reason=a.reason, **base, **given)
    with pool() as P: R = P.map(look, list(zip(T.code, T.amp)), chunksize=5)
    E = pd.DataFrame([x for r in R for x in r[1]], columns=['code', 'counted', *KEEP]).round(4); aside = {r[0] for r in R if r[2]}; good = ~E.code.isin(aside) & (E.counted == 1)
    if conf.code_hashes() != j['code_sha256']: log(state='void: code changed during the run', **base); stop('the code changed during the run; nothing written')
    if guard.REFUSED: log(state='void: a file outside the set was asked for', refused=guard.REFUSED, **base); stop('the program asked for a file outside the set; nothing written')
    os.makedirs(out, exist_ok=True); put(E.loc[good, ['code', 'start', 'end']], out + '/events.csv'); log(state='events written', events_sha256=conf.fsha(out + '/events.csv'), **base)      # first, whole, and closing the set
    used = sorted({x for r in R for x in r[4]}); S = pd.DataFrame([r[3] for r in R], columns=['code', 'chosen', 'serving', 'curve_unavailable', 'nights', 'missing_nights', 'searched', 'amp', 'scatter', 'least_depth', 'plates_without_color', 'odd_flags'])
    put(E[E.code.isin(aside)], out + '/set_aside.csv'); put(E[~E.code.isin(aside)], out + '/events_full.csv'); put(S, out + '/stars.csv'); put(pd.DataFrame([(x, conf.fsha(x)) for x in used], columns=['file', 'sha256']), out + '/neighbor_curves.csv'); more = {}
    if test: o = dict(guard.SEEN); [o.update({k: v for k, v in r[5].items() if o.get(k) != 'written'}) for r in R]; more = dict(files_opened={w: sorted(k for k, v in o.items() if v == w) for w in ('read', 'written', 'library')})
    log(state='done', started_utc=start, code_sha256=j['code_sha256'], outputs_sha256={x: conf.fsha(f'{out}/{x}') for x in sorted(os.listdir(out))}, searched=int(S.searched.sum()), events=int(good.sum()), below_least_depth=int((~E.code.isin(aside) & (E.counted == 0)).sum()), stars_set_aside=len(aside), plates_without_color=int(S.plates_without_color.sum()), rows_with_odd_flags=int(S.odd_flags.sum()), **base, **given, **more)
    print(f'done: {out}/events.csv'); blank and print(f'{blank} stars have no Gaia scatter and were judged in the lowest group ({D4.GROUPS4[0]})')

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q = p.add_subparsers(dest='cmd', required=True); x = q.add_parser('dev'); x.add_argument('--trial', type=int); x.add_argument('--reason'); x = q.add_parser('lock')
    for k, v in (('--planted', 200), ('--clean', 100), ('--traps', 40)): x.add_argument(k, type=int, default=v)
    x.add_argument('--pass-mark'); x = q.add_parser('neighbors'); x.add_argument('set', choices=['survey']); x.add_argument('--plan', action='store_true'); x = q.add_parser('run'); x.add_argument('set', choices=['test', 'survey']); x.add_argument('--reason'); a = p.parse_args(); dict(dev=dev, lock=lock, neighbors=neighbors, run=run)[a.cmd](a)
