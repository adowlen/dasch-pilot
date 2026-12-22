#!/usr/bin/env python3
"""Build the symbiotic-star target list from the New Online Database of
Symbiotic Variables (NODSV; Merc, Galis & Wolf), https://sirrah.troja.mff.cuni.cz/~merc/nodsv/

Downloads the Galactic category pages (confirmed / likely / possible /
suspected), parses the object tables (name, RA deg, Dec deg, B/V mags,
per-star page slug), then fetches each star's NODSV object page to extract
identifiers - in particular the AAVSO VSX object id (OID), which keys the
working VSX cross-match route (vsx.aavso.org detail.top pages; the VSX
JSON API returns empty arrays from this environment and CDS/Vizier is
unreachable) - plus the NODSV "Outbursts: Yes/No" flag used as masking
layer A.

Outputs (in runs/2026-12-21-symbiotic-screen/):
    targets.csv         one row per object
    nodsv_pages/        cached category pages and star pages
Resumable: cached pages are reused.
"""

import csv
import os
import re
import sys
import time
import urllib.request

BASE = "https://sirrah.troja.mff.cuni.cz/~merc/nodsv/"
PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN = os.path.join(PROJECT, "runs", "2026-12-21-symbiotic-screen")
PAGES = os.path.join(RUN, "nodsv_pages")
os.makedirs(PAGES, exist_ok=True)

CATEGORIES = ["confirmed", "likely", "possible", "suspected"]
UA = {"User-Agent": "dasch-pilot research (public read)"}


def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return open(path, encoding="utf-8", errors="ignore").read()
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read().decode("utf-8", errors="ignore")
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)
    time.sleep(0.15)
    return data


def parse_category(cat):
    html = fetch(f"{BASE}galactic-{cat}.html", os.path.join(PAGES, f"galactic-{cat}.html"))
    # star page links in table order carry the object order
    slugs = re.findall(r'href="stars/([a-z0-9_\-]+)\.html"', html)
    seen = []
    for s in slugs:
        if s not in seen:
            seen.append(s)
    # parse the main table with pandas for name/coords/mags
    import io
    import pandas as pd

    tables = pd.read_html(io.StringIO(html))
    main = None
    for t in tables:
        cols = [str(c) for c in t.columns]
        if any("Star name" in c for c in cols):
            main = t
            break
    rows = []
    if main is not None:
        def colfind(sub):
            for c in main.columns:
                if sub in str(c):
                    return c
            return None
        c_name = colfind("Star name")
        c_ra = colfind("Right ascension")
        c_dec = colfind("Declination")
        c_b = None
        c_v = None
        for c in main.columns:
            cs = str(c)
            if cs.startswith("B (") or cs == "B":
                c_b = c
            if cs.startswith("V (") or cs == "V":
                c_v = c
        for _, r in main.iterrows():
            try:
                ra = float(r[c_ra]); dec = float(r[c_dec])
            except Exception:
                continue
            rows.append({
                "name": str(r[c_name]).strip(),
                "ra_deg": ra, "dec_deg": dec,
                "b_mag": r[c_b] if c_b is not None else None,
                "v_mag": r[c_v] if c_v is not None else None,
            })
    # align rows with slugs by order; fall back to slug-derived name
    out = []
    for i, row in enumerate(rows):
        row["category"] = cat
        row["slug"] = seen[i] if i < len(seen) else ""
        out.append(row)
    if len(rows) != len(seen):
        print(f"WARN {cat}: {len(rows)} table rows vs {len(slugs)} slugs", file=sys.stderr)
    return out


def star_page_fields(slug):
    if not slug:
        return {}
    html = fetch(f"{BASE}stars/{slug}.html", os.path.join(PAGES, f"star_{slug}.html"))
    txt = re.sub(r"<[^>]+>", " ", html)
    txt = re.sub(r"\s+", " ", txt)
    fields = {}
    m = re.search(r"VSX\s+(\d+)", txt)
    if m:
        fields["vsx_oid"] = int(m.group(1))
    m = re.search(r"Outbursts\s+(Yes|No)", txt)
    if m:
        fields["nodsv_outbursts"] = m.group(1)
    m = re.search(r"Identifiers\s+(.*?)\s+window\.dataLayer", txt)
    if m:
        fields["identifiers"] = m.group(1)[:400]
    m = re.search(r"SIMBAD\s+(V\* [^ ]+(?: [^ ]+)?|[^ ]+(?: [^ ]+)?)\s", txt)
    return fields


def main():
    cats = sys.argv[1:] or CATEGORIES
    all_rows = []
    for cat in cats:
        rows = parse_category(cat)
        print(f"{cat}: {len(rows)} objects")
        all_rows.extend(rows)
    for i, row in enumerate(all_rows):
        f = star_page_fields(row["slug"])
        row.update(f)
        if i % 50 == 0:
            print(f"star pages: {i}/{len(all_rows)}", flush=True)
    out_path = os.path.join(RUN, "targets.csv")
    with open(out_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["name", "category", "slug", "ra_deg", "dec_deg",
                                          "b_mag", "v_mag", "vsx_oid", "nodsv_outbursts",
                                          "identifiers"])
        w.writeheader()
        for r in all_rows:
            w.writerow({k: r.get(k) for k in w.fieldnames})
    print(f"wrote {out_path}: {len(all_rows)} targets")
    print("with VSX OID:", sum(1 for r in all_rows if r.get("vsx_oid")))
    print("NODSV outbursts=Yes:", sum(1 for r in all_rows if r.get("nodsv_outbursts") == "Yes"))


if __name__ == "__main__":
    main()
