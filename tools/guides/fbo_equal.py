"""Idempotent post-process: on guides where more than one FBO serves the airport, say so up front.

The aviation section features one FBO card; the others appear only in notes. Without a word of explanation that reads as a
recommendation. This re-titles the block "The FBOs" and adds a neutral line before the first card. Guides built with
several equal FBO cards (simple_guide 'fbos') already say it and are skipped. Usage: python3 fbo_equal.py docs/<slug>/index.html
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from guide_helpers import fbo  # noqa: E402

EXTRA = json.load(open(Path(__file__).with_name('fbos_extra.json')))
XMARK = re.compile(r'<!--wa-fboextra-->.*?<!--/wa-fboextra-->', re.S)
DEST = Path(__file__).parents[2] / 'docs' / 'destinations.js'
_dest = None


def airport(slug):
    global _dest
    if _dest is None:
        t = DEST.read_text()
        _dest = {d['guide'].strip('/'): d['airport'] for d in json.loads(t[t.index('['):t.rindex(']') + 1]) if d.get('guide')}
    return _dest.get(slug, '').split()[0]

MARK = re.compile(r'<!--wa-fboeq-->.*?<!--/wa-fboeq-->', re.S)
NOTE = ('<!--wa-fboeq--><p class="note">More than one FBO serves this airport. The one shown first is not a recommendation: '
        'we do not rank FBOs and have no arrangement with any of them. Call each about fuel, fees and parking.</p><!--/wa-fboeq-->')
MULTI = re.compile(r'other FBO|several FBOs|another FBO|second FBO|second operator|FBOs? (?:also|are|here)|two FBO|both FBO|competing FBO|'
                   r'Other FBOs|is also on the field|is another FBO|also sells|also has|also on the field|Directories list two|'
                   r'(?:Signature|Atlantic|Million Air|Sheltair|Wilson Air|Jet Center|Jet Aviation)[^.]{0,60}(?:is|are) (?:a |an |the )?(?:second|other|another)', re.I)
SKIP = {'drummond-island', 'north-shore', 'hunt-country'}  # seaplane bases or two-airport guides, not several FBOs at one airport
ONLY = re.compile(r'only FBO|sole FBO|one FBO', re.I)


CARD = re.compile(r'<div class="fbo"><div>.*?</div>(?:<a [^>]*>[^<]*</a>)*</div>', re.S)


def process(p):
    if p.parent.name in SKIP:
        return False
    orig = p.read_text()
    had_note = '<!--wa-fboeq-->' in orig
    s = XMARK.sub('', MARK.sub('', orig))
    if had_note:
        s = s.replace('<h3>The FBOs</h3>', '<h3>The FBO</h3>', 1)
    i = s.find('<div class="arrival-main">')
    if i < 0:
        return False
    j = s.find('</section>', i)
    seg = s[i:j]
    if '<h3>The FBOs</h3>' in seg:  # built with several equal cards already
        return False
    notes = ' '.join(re.findall(r'<p class="note">(.*?)</p>', re.sub(r'<!--wa-ground-->.*?<!--/wa-ground-->', '', seg, flags=re.S), flags=re.S))
    extra = EXTRA.get(p.parent.name)
    if not extra and (ONLY.search(notes) or not MULTI.search(notes)):
        if s != orig:
            p.write_text(s)
        return False
    m = re.search(r'<h3>The FBO</h3>', seg)
    if not m:
        return False
    seg = seg[:m.start()] + '<h3>The FBOs</h3>' + NOTE + seg[m.end():]
    if extra:
        c = CARD.search(seg)
        if c:
            code = airport(p.parent.name)
            href = f'https://www.airnav.com/airport/{code}'
            cards = ''.join(fbo(r[0], r[2] if len(r) > 2 else f'Listed on AirNav for {code}; confirm details', r[1], (r[3] if len(r) > 3 else href)) for r in extra)
            seg = seg[:c.end()] + '<!--wa-fboextra-->' + cards + '<!--/wa-fboextra-->' + seg[c.end():]
    s = s[:i] + seg + s[j:]
    if s != orig:
        p.write_text(s)
    return s != orig


if __name__ == '__main__':
    n = sum(process(Path(a)) for a in sys.argv[1:])
    print('fbo_equal: changed', n, 'of', len(sys.argv) - 1)
