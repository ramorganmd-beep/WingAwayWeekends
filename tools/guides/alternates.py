"""Insert an 'Other airports' card (from the "alts" field in docs/destinations.js) into a guide.

Usage: python3 tools/guides/alternates.py docs/<slug>/index.html ...
Idempotent: replaces an existing <!--wa-alts--> block. Run after ground.py, before faq.py.
"""
import json
import re
import sys
from pathlib import Path

MARK = re.compile(r'<!--wa-alts-->.*?<!--/wa-alts-->', re.S)
ROOT = Path(__file__).resolve().parents[2]
STYLE = ('<style>.wa-alts{background:#fbf6ec;border:1px solid #eadcc0;border-radius:3px;padding:20px 22px;margin:18px 0}'
         '.wa-alts h3{margin:0 0 6px}.wa-alts p{margin:6px 0;font-size:15px}.wa-alts .alt{border-top:1px solid #eadcc0;padding:12px 0 2px;margin-top:10px}'
         '.wa-alts .alt h4{margin:0 0 4px;font-size:17px}.wa-alts .alt small{color:#526471}.wa-alts .alt a.btn{display:inline-block;margin:4px 12px 8px 0;font-weight:600}'
         '</style>')


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def load():
    s = (ROOT / 'docs' / 'destinations.js').read_text()
    return json.loads(s[s.index('['):s.rindex(']') + 1])


def block(d):
    cards = ''
    for a in d['alts']:
        cards += (f'<div class="alt"><h4>{esc(a["name"])} ({a["code"]})</h4>'
                  f'<p><small>{esc(a["dist"])} · longest runway {a["rwy"]:,} ft</small></p>'
                  f'<p>{esc(a["note"])}</p><p><b>FBO:</b> {esc(a["fbo"])}</p>'
                  f'<a class="btn" href="../wx/?to={a["code"]}">Check the weather into {a["code"]} &rarr;</a>'
                  f'<a class="btn" href="https://www.airnav.com/airport/{a["code"]}" target="_blank" rel="noopener">AirNav</a></div>')
    main = d['airport']
    intro = (f'This guide uses <b>{main}</b> ({esc(d.get("mainDist", "the main airport"))}). '
             'Distances, runway lengths and FBOs are from AirNav; confirm hours, fees and cars with the FBO before you go.')
    return ('<!--wa-alts-->' + STYLE + f'<div class="wa-alts" id="other-airports"><h3>Other airports for {esc(d["name"])}</h3><p>{intro}</p>'
            + cards + '</div><!--/wa-alts-->')


def main(paths):
    by = {d['guide'].strip('/'): d for d in load() if d.get('guide')}
    n = 0
    for p in map(Path, paths):
        s = MARK.sub('', p.read_text())
        d = by.get(p.parent.name)
        if not d or not d.get('alts'):
            p.write_text(s)
            continue
        at = s.find('<!--/wa-ground-->')
        if at < 0:
            print('alternates: no ground block in', p)
            continue
        at += len('<!--/wa-ground-->')
        p.write_text(s[:at] + block(d) + s[at:])
        n += 1
    print(f'alternates: {n} guides')


if __name__ == '__main__':
    main(sys.argv[1:])
