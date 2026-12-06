"""Build docs/seaplane-bases.js from the FAA NASR 28-day subscription CSVs (public domain).

Usage: python3 tools/airports/build_seaplane_bases.py NASR_DIR docs/seaplane-bases.js
NASR_DIR holds APT_BASE.csv and APT_RWY.csv (from the APT CSV zip on faa.gov).
Keeps open seaplane bases (site type "C") in the 50 states and territories, plus open land
airports (site type "A") that also have a water runway (e.g. 08W/26W), listed with their water lanes only.
Fields: [FAA ID, name, city, state, lat, lon, use ("PU" or "PR"), water lanes]
"""
import csv, datetime, json, re, sys
src, out = sys.argv[1].rstrip('/'), sys.argv[2]
lanes = {}
for r in csv.DictReader(open(f'{src}/APT_RWY.csv', encoding='latin-1')):
    water = re.fullmatch(r'\d{1,2}[LRC]?W/\d{1,2}[LRC]?W', r['RWY_ID'])
    if (r['SITE_TYPE_CODE'] == 'C' or water) and r['RWY_LEN']:
        dim = f"{int(float(r['RWY_LEN']))}×{int(float(r['RWY_WIDTH']))} ft" if r['RWY_WIDTH'] else f"{int(float(r['RWY_LEN']))} ft"
        lanes.setdefault(r['SITE_NO'], []).append(f"{r['RWY_ID']} {dim}")
rows, eff = [], ''
for r in csv.DictReader(open(f'{src}/APT_BASE.csv', encoding='latin-1')):
    if r['ARPT_STATUS'] != 'O' or r['COUNTRY_CODE'] not in ('US', ''):
        continue
    if r['SITE_TYPE_CODE'] != 'C' and not (r['SITE_TYPE_CODE'] == 'A' and r['SITE_NO'] in lanes):
        continue  # seaplane bases, plus land airports that also have a water runway
    eff = r['EFF_DATE']
    name = r['ARPT_NAME'].title()
    if r['SITE_TYPE_CODE'] == 'A':
        name += ' (water runway)'
    name = re.sub(r'\bSpb\b', 'SPB', name)
    name = re.sub(r'(?<!&) (Seaplane Base|SPB)$', '', name).strip()
    rows.append([r['ARPT_ID'], name, r['CITY'].title(), r['STATE_CODE'], round(float(r['LAT_DECIMAL']), 4),
                 round(float(r['LONG_DECIMAL']), 4), r['FACILITY_USE_CODE'], '; '.join(lanes.get(r['SITE_NO'], []))])
rows.sort(key=lambda x: (x[3], x[0]))
d = datetime.datetime.strptime(eff, '%Y/%m/%d') if '/' in eff else None
when = f'{d:%B %-d, %Y}' if d else eff
hdr = ('// Seaplane bases in the United States (50 states and territories) for WingAway Weekends.\n'
       '// Fields: [FAA ID, name, city, state, lat, lon, use ("PU" public-use, "PR" private-use: prior permission required), water lanes]\n'
       f'// Source: FAA NASR 28-day subscription, APT_BASE/APT_RWY (seaplane bases, plus land airports with a water runway; status open), effective {when}. Public domain.\n'
       '// Built by tools/airports/build_seaplane_bases.py.\n'
       '// Water landing rules vary by state and body of water; always confirm with the base operator and local authorities.\n')
open(out, 'w').write(hdr + 'window.WINGAWAY_SEAPLANE_BASES=' + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(rows), 'bases;', sum(r[6] == 'PU' for r in rows), 'public-use;', when)
