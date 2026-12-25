"""Upper limits by sample from the survey's own catch rates. Shown for 0 and for 1 surviving fade, without saying which sample the one reported fade is in."""
import numpy as np, pandas as pd
from scipy.stats import chi2
d = pd.read_csv('survey_catch.csv.gz'); k = pd.read_csv('WORK/giants/samples_key.csv'); s = pd.read_csv('runs/survey/stars.csv'); d['c'] = d.hit * (d.periodic == 0); have = set(k.set[k.tier == 'A'])
who = {'dusty, all': k.tier == 'D', 'dusty with a Tier A partner': (k.tier == 'D') & k.set.isin(have), 'plain, Tier A': k.tier == 'A', 'plain, Tier B': k.tier == 'B', 'plain, all': k.tier != 'D'}; up = lambda n: chi2.ppf(.95, 2 * n + 2) / 2; o = []
for name, i in who.items():
    x = d[d.code.isin(k.code[i])]; n = int(i.sum()); q = s[s.code.isin(k.code[i])]; r = dict(sample=name, stars=n, nb_0_4=int((q.serving <= 4).sum()), nb_5_7=int(q.serving.between(5, 7).sum()), nb_8_10=int((q.serving >= 8).sum()))
    for D in (1., 2., 3.): r[f'catch_{D:.0f}mag'] = x.c[x.depth == D].mean()
    C = n * x.c[(x.depth == 1)].mean(); C3 = n * x.c[(x.depth == 1) & (x.years <= 3)].mean(); r.update(limit95_if_0=up(0) / C, limit95_if_1=up(1) / C, limit95_if_0_fades_1_to_3yr=up(0) / C3); o.append(r)
o = pd.DataFrame(o); o.round(5).to_csv('survey_limits.csv', index=False); print(o.round(4).to_string(index=False))
v = d.merge(s[['code', 'scatter']], on='code'); print(v[v.depth == 1].pivot_table(index='scatter', columns='years', values='c').round(2).to_string()); print(k.tier.value_counts().to_dict(), s.scatter.value_counts().to_dict())
x = d[d.testable == 1]; print('caught when enough plates:', x.groupby('depth').c.mean().round(2).to_dict())
