"""Build docs/seaplane-bases-ca.js: Canadian water aerodromes for the homepage floatplane filter.

Usage: python3 tools/airports/build_seaplane_bases_ca.py OURAIRPORTS_DIR docs/seaplane-bases-ca.js

OURAIRPORTS_DIR holds airports.csv and runways.csv from https://ourairports.com/data/ (public domain).
Only open seaplane bases (type "seaplane_base") with a Transport Canada-style location
identifier (C + 3 letters or digits) are kept; OurAirports' own "CA-nnnn" placeholders
are left out because they are usually unregistered or private.

Fields match docs/seaplane-bases.js: [ID, name, city, province, lat, lon, use, water lanes].
use is "CA" for every row: OurAirports does not record public or private use, so the
homepage tells pilots to check the Canada Flight Supplement / Water Aerodrome Supplement.
"""
import csv
import datetime
import json
import re
import sys

src, out = sys.argv[1], sys.argv[2]
air = [r for r in csv.DictReader(open(f'{src}/airports.csv', encoding='utf-8'))
       if r['type'] == 'seaplane_base' and r['iso_country'] == 'CA' and re.fullmatch(r'C[A-Z0-9]{3}', r['ident'])]
ids = {r['ident'] for r in air}
lanes = {}
for w in csv.DictReader(open(f'{src}/runways.csv', encoding='utf-8')):
    if w['airport_ident'] in ids and w['closed'] != '1' and w['surface'].lower().startswith('water'):
        ends = '/'.join(e for e in (w['le_ident'], w['he_ident']) if e)
        size = f"{int(float(w['length_ft'])):,}×{int(float(w['width_ft'])):,} ft" if w['length_ft'] and w['width_ft'] else ''
        lanes.setdefault(w['airport_ident'], []).append(' '.join(x for x in (ends, size) if x))

rows = []
for r in air:
    name = re.sub(r'\s*(Water Aerodrome|Seaplane Base|Water Airport)$', '', r['name']).strip()
    rows.append([r['ident'], name, r['municipality'], r['iso_region'].split('-')[-1],
                 round(float(r['latitude_deg']), 4), round(float(r['longitude_deg']), 4), 'CA',
                 '; '.join(lanes.get(r['ident'], []))])
rows.sort(key=lambda x: (x[3], x[0]))
when = f'{datetime.date.today():%B %-d, %Y}'
hdr = ('// Canadian water aerodromes for WingAway Weekends.\n'
       '// Fields: [ID, name, city, province, lat, lon, use ("CA": Canadian water aerodrome; use not recorded, check the CFS/WAS), water lanes]\n'
       f'// Source: OurAirports (ourairports.com/data, public domain), seaplane bases with a Transport Canada identifier, downloaded {when}.\n'
       '// Built by tools/airports/build_seaplane_bases_ca.py.\n'
       '// Community-maintained data. Many Canadian water aerodromes need prior permission; always check the\n'
       '// Canada Flight Supplement or Water Aerodrome Supplement, the operator and local rules before landing.\n')
open(out, 'w', encoding='utf-8').write(hdr + 'window.WINGAWAY_SEAPLANE_BASES_CA=' + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(rows), 'Canadian water aerodromes;', when)
