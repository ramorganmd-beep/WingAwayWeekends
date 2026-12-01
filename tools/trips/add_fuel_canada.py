"""Add likely Canadian fuel stops to docs/trips/fuel-airports.js (idempotent).

Usage: python3 tools/trips/add_fuel_canada.py /path/to/ourairports
Canada's fuel listings (the Canada Flight Supplement) are not open data, so these are candidates only:
open Canadian medium and large airports (OurAirports, public domain) with a paved runway of 3,000 ft or more.
Fields: [code, name, city, province, lat, lon, 0 (fuel unknown), longest paved runway ft, 1 (unverified)].
The trip planner shows them with "confirm fuel in the CFS" and prefers verified fuel when both work.
"""
import csv, json, re, sys
from pathlib import Path
src = Path(sys.argv[1]); out = Path(__file__).resolve().parents[2] / 'docs/trips/fuel-airports.js'
ap = {r['id']: r for r in csv.DictReader(open(src / 'airports.csv', encoding='utf-8'))
      if r['iso_country'] == 'CA' and r['type'] in ('medium_airport', 'large_airport') and re.fullmatch(r'C[A-Z0-9]{3}', r['ident'])}
rw = {}
for r in csv.DictReader(open(src / 'runways.csv', encoding='utf-8')):
    if r['airport_ref'] in ap and r['closed'] != '1' and r['length_ft'] and any(k in r['surface'].upper() for k in ('ASP', 'CON', 'PEM', 'PAV', 'BIT')):
        rw[r['airport_ref']] = max(rw.get(r['airport_ref'], 0), int(float(r['length_ft'])))
ca = []
for k, n in rw.items():
    if n < 3000: continue
    r = ap[k]
    name = re.sub(r'\s*\bAirport\b\s*$', '', r['name'].strip())
    ca.append([r['ident'], name, r['municipality'].strip(), r['iso_region'].split('-')[-1], round(float(r['latitude_deg']), 4), round(float(r['longitude_deg']), 4), 0, n, 1])
ca.sort()
js = out.read_text(); key = 'window.WINGAWAY_FUEL='
i = js.index(key) + len(key); j = js.rindex(';')
rows = [x for x in json.loads(js[i:j]) if len(x) < 9]
hdr = js[:i - len(key)]
if 'Canadian candidates' not in hdr:
    hdr += '// Plus Canadian candidates (fuel unknown, field 9 = 1): open medium/large airports with a paved runway of 3,000 ft or more, from OurAirports. Confirm fuel in the Canada Flight Supplement.\n'
out.write_text(hdr + key + json.dumps(rows + ca, ensure_ascii=False, separators=(',', ':')) + js[j:])
print(len(rows), 'U.S. fuel airports kept,', len(ca), 'Canadian candidates added')
