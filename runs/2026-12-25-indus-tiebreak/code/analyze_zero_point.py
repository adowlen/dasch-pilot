import csv, numpy as np
rows = list(csv.DictReader(open('runs/2026-12-24-indus-image-check/measurements.csv')))
def med(vals): return float(np.median(vals)) if vals else float('nan')
def stats(sel_rows, label):
    v = [float(r['mag_fainter_than_own_normal']) for r in sel_rows if r['is_limit'] == 'False']
    print(f'{label}: n={len(v)}, median offset {med(v):+.3f} mag, mean {np.mean(v) if v else float("nan"):+.3f}, frac >0.5 mag faint: {np.mean([x > 0.5 for x in v]) if v else 0:.2f}')
    return v
print('--- CONTROLS (steady comparisons), offset vs own normal, by series and era ---')
for series in ['a', 'am', 'b']:
    for era in ['before', 'fade window', 'after']:
        sel = [r for r in rows if r['role'] != 'target' and r['series'] == series and r['era'] == era]
        stats(sel, f'controls series {series} {era}')
print('--- TARGET (Indus) ---')
for series in ['a', 'am', 'b']:
    for era in ['before', 'fade window', 'after']:
        sel = [r for r in rows if r['role'] == 'target' and r['series'] == series and r['era'] == era]
        stats(sel, f'Indus series {series} {era}')
print('--- controls during-era distribution check: how many control measurements exceed +1.0 mag? ---')
for era in ['before', 'fade window', 'after']:
    sel = [r for r in rows if r['role'] != 'target' and r['era'] == era and r['is_limit'] == 'False']
    v = [float(r['mag_fainter_than_own_normal']) for r in sel]
    print(f'{era}: n={len(v)}, >1.0 mag: {(np.array(v) > 1.0).sum()}, >1.5 mag: {(np.array(v) > 1.5).sum()}, max {max(v):.2f}')
