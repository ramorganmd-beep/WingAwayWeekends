"""Add "entry" and "entryKind" customs flags to non-U.S. destinations in docs/destinations.js.

Run after adding Canada, Mexico or Bahamas guides:  python3 tools/guides/entry_flags.py
Uses border.FIRST_AOE (first Canadian airport of entry) and the "noaoe" flag. Safe to re-run."""
import re, sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import border

P = __file__.rsplit('/tools/', 1)[0] + '/docs/destinations.js'
t = open(P).read()
out = []
for b in t.split('},\n{'):
    r = re.search(r'"region": "([^"]+)"', b); g = re.search(r'"guide": "([^"]+)/"', b)
    if r and g and r.group(1) in ('Canada', 'Mexico', 'Bahamas') and '"entry"' not in b:
        slug, reg = g.group(1), r.group(1); noaoe = '"noaoe"' in b
        ap = re.search(r'"airport": "(\w+)"', b).group(1)
        if reg == 'Bahamas' and ap == 'MYLS':
            kind, txt = 'ask', 'Customs listed but unconfirmed: ask before you plan to clear here'
        elif noaoe:
            first = border.FIRST_AOE.get(slug) or ('Exuma International (MYEF) or Nassau (MYNN)' if reg == 'Bahamas' else None)
            assert first, slug
            kind, txt = 'first', 'Not an airport of entry: clear customs first at ' + first
        else:
            kind, txt = 'aoe', 'Airport of entry: customs available (confirm hours)'
        b = re.sub(r'( "guide": "[^"]+",\n)', lambda m: m.group(1) + ' "entry": %s,\n "entryKind": "%s",\n' % (json.dumps(txt, ensure_ascii=False), kind), b, count=1)
    out.append(b)
open(P, 'w').write('},\n{'.join(out))
