import numpy as np, csv, ast
rows = list(csv.DictReader(open('runs/2026-12-25-indus-xp/data/xp_sampled.csv')))
flux = np.array(ast.literal_eval(rows[0]['flux']))
err = np.array(ast.literal_eval(rows[0]['flux_error']))
wl = np.arange(336, 336 + 2 * len(flux), 2)
print('n =', len(flux), 'wl', wl.min(), '..', wl.max(), 'nm; peak flux at', wl[np.argmax(flux)], 'nm')
def win(a, b):
    sel = (wl >= a) & (wl <= b)
    return float(np.median(flux[sel]))
def depth(band, cont_lo, cont_hi, label):
    c = 0.5 * (win(*cont_lo) + win(*cont_hi))
    d = 1 - win(*band) / c
    print(f'{label}: band {band} depth {d:+.3f} (band flux {win(*band):.3g}, continuum {c:.3g})')
    return d
# normalize view: print flux at anchor wavelengths relative to 750 nm
f750 = win(740, 760)
for a, b, lab in [(360,380,'360-380 (near Ca H&K blue end)'), (425,435,'G band 430'), (515,525,'Mg b / C2 516'), (560,570,'C2 563 window'), (585,595,'Na D 589'), (650,662,'H-alpha 656'), (700,712,'TiO 705'), (755,765,'TiO/CN 760'), (815,830,'TiO 820'), (845,870,'Ca II triplet 849-866'), (880,895,'TiO 886'), (980,1000,'980-1000 red tail')]:
    print(f'{lab}: relative flux {win(a,b)/f750:.3f}')
depth((700, 712), (680, 695), (720, 735), 'TiO 705 nm')
depth((845, 870), (835, 845), (875, 890), 'Ca II triplet')
depth((650, 662), (635, 648), (665, 678), 'H-alpha')
depth((512, 522), (495, 508), (530, 545), 'C2/Mg 516 nm')
depth((560, 570), (545, 558), (575, 588), 'C2 563 nm')
