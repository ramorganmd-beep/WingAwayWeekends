"""Add Canadian aerodromes to docs/airports-us.js (same array, same fields) so Canadian pilots can set a home airport.

Usage: python3 tools/airports/add_canada.py path/to/ourairports/airports.csv docs/airports-us.js
Source: OurAirports airports.csv (public domain). Keeps open Canadian land airports and seaplane bases with a
Transport Canada location identifier (C + 3 characters). The "state" field holds the province or territory (ON, QC...).
For CY/CZ codes the 3-letter form (e.g. YTZ for CYTZ) is stored as the alternate ID unless a U.S. code already uses it.
Idempotent: removes earlier Canadian rows first.
"""
import csv, json, re, sys
PROV = {'AB', 'BC', 'MB', 'NB', 'NL', 'NS', 'NT', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT'}
src, out = sys.argv[1], sys.argv[2]
js = open(out, encoding='utf-8').read()
key = 'window.WINGAWAY_AIRPORTS='
i = js.index(key) + len(key); j = js.rindex(';')
rows = [r for r in json.loads(js[i:j]) if r[4] not in PROV]
used = {r[0] for r in rows} | {r[1] for r in rows if r[1]} | {r[0][1:] for r in rows if re.fullmatch(r'K[A-Z0-9]{3}', r[0])}
ca = []
for r in csv.DictReader(open(src, encoding='utf-8')):
    if r['iso_country'] != 'CA' or r['type'] not in ('small_airport', 'medium_airport', 'large_airport', 'seaplane_base'):
        continue
    code = r['ident'].strip()
    if not re.fullmatch(r'C[A-Z0-9]{3}', code):
        continue
    prov = r['iso_region'].split('-')[-1]
    if prov not in PROV:
        continue
    alt = code[1:] if re.fullmatch(r'C[YZ][A-Z]{2}', code) and code[1:] not in used else ''
    name = re.sub(r'\s*\bAirport\b\s*(?=-|$)', ' ', r['name'].strip()).replace('  ', ' ').strip()
    if ' ' not in name.split(' - ')[0]:
        name = r['name'].strip()
    ca.append([code, alt, name, r['municipality'].strip(), prov, round(float(r['latitude_deg']), 4), round(float(r['longitude_deg']), 4)])
ca.sort(key=lambda x: x[0])
allr = rows + ca
hdr = js[:i - len(key)]
if 'Canadian aerodromes' not in hdr:
    hdr += '// Plus Canadian aerodromes (land and seaplane, Transport Canada C-identifiers) from OurAirports, with the province in the state field.\n'
open(out, 'w', encoding='utf-8').write(hdr + key + json.dumps(allr, ensure_ascii=False, separators=(',', ':')) + js[j:])
print(len(rows), 'U.S. rows kept,', len(ca), 'Canadian rows added,', sum(1 for x in ca if x[1]), 'with 3-letter IDs')
