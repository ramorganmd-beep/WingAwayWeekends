"""Idempotent post-process: on guides where more than one FBO serves the airport, say so up front.

The aviation section features one FBO card; the others appear only in notes. Without a word of explanation that reads as a
recommendation. This re-titles the block "The FBOs" and adds a neutral line before the first card. Guides built with
several equal FBO cards (simple_guide 'fbos') already say it and are skipped. Usage: python3 fbo_equal.py docs/<slug>/index.html
"""
import re, sys
from pathlib import Path

MARK = re.compile(r'<!--wa-fboeq-->.*?<!--/wa-fboeq-->', re.S)
NOTE = ('<!--wa-fboeq--><p class="note">More than one FBO serves this airport. The one shown first is not a recommendation: '
        'we do not rank FBOs and have no arrangement with any of them. Call each about fuel, fees and parking.</p><!--/wa-fboeq-->')
MULTI = re.compile(r'other FBO|several FBOs|another FBO|second FBO|second operator|FBOs? (?:also|are|here)|two FBO|both FBO|competing FBO|'
                   r'Other FBOs|is also on the field|is another FBO|also sells|also has|also on the field|Directories list two|'
                   r'(?:Signature|Atlantic|Million Air|Sheltair|Wilson Air|Jet Center|Jet Aviation)[^.]{0,60}(?:is|are) (?:a |an |the )?(?:second|other|another)', re.I)
SKIP = {'drummond-island', 'north-shore', 'hunt-country'}  # seaplane bases or two-airport guides, not several FBOs at one airport
ONLY = re.compile(r'only FBO|sole FBO|one FBO', re.I)


def process(p):
    if p.parent.name in SKIP:
        return False
    s = MARK.sub('', p.read_text())
    i = s.find('<div class="arrival-main">')
    if i < 0:
        return False
    j = s.find('</section>', i)
    seg = s[i:j]
    if '<h3>The FBOs</h3>' in seg:
        return False
    notes = ' '.join(re.findall(r'<p class="note">(.*?)</p>', re.sub(r'<!--wa-ground-->.*?<!--/wa-ground-->', '', seg, flags=re.S), flags=re.S))
    if ONLY.search(notes) or not MULTI.search(notes):
        return False
    m = re.search(r'<h3>The FBO</h3>', seg)
    if not m:
        return False
    new = seg[:m.start()] + '<h3>The FBOs</h3>' + NOTE + seg[m.end():]
    p.write_text(s[:i] + new + s[j:])
    return True


if __name__ == '__main__':
    n = sum(process(Path(a)) for a in sys.argv[1:])
    print('fbo_equal: changed', n, 'of', len(sys.argv) - 1)
