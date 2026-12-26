"""Fetch the ASAS-3 (ACVS) light curve for the Indus star from the varchive
HATS collections (public parquet over HTTP, read with LSDB)."""
import json, os
from upath import UPath
import lsdb

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(H, 'data'); os.makedirs(DATA, exist_ok=True)
VID = 10000000104791
RA, DEC = 330.18625, -54.38671

root = UPath('https://data.varchive.app')
ptr = json.loads((root / 'catalogs/latest.json').read_text())
path = root / ptr['collections']['curves_static']['path']
cat = lsdb.read_hats(path)
print('columns:', list(cat.columns))
sub = cat.cone_search(RA, DEC, radius_arcsec=120)
df = sub.compute()
print('rows in cone:', len(df))
print(df.head(3).to_string()[:800])
mine = df[df.index == VID] if df.index.name else df
for c in df.columns:
    if 'id' in c.lower(): print('id col', c, df[c].unique()[:5])
df.to_parquet(os.path.join(DATA, 'varchive_cone.parquet'))
print('saved cone parquet')
