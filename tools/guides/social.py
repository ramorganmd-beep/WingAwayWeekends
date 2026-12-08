"""Add a "Follow on Facebook" line to the footer of site pages.

Usage: python3 tools/guides/social.py docs/index.html docs/*/index.html

Idempotent: the line is wrapped in <!--wa-social--> markers and replaced on each run.
It goes right after the footer's feedback paragraph, or just before </footer> if there is none.
Pages under docs/cirrus/ and internal review pages are skipped.
"""
import re
import sys
from pathlib import Path

LINKS = [('Facebook', 'https://www.facebook.com/profile.php?id=61597303112837'),
         ('Instagram', 'https://www.instagram.com/wingawayweekends/')]
START, END = '<!--wa-social-->', '<!--/wa-social-->'
SKIP = ('docs/cirrus/', 'photo-options', 'hero-options', 'assets/brand', 'review')
IG_ICON = ('<svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" style="vertical-align:-2px;margin-right:5px">'
           '<rect x="2.5" y="2.5" width="19" height="19" rx="5.5"/><circle cx="12" cy="12" r="4.3"/><circle cx="17.6" cy="6.4" r="1" fill="currentColor" stroke="none"/></svg>')
FB_ICON = ('<svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" style="vertical-align:-2px;margin-right:5px">'
           '<path fill="currentColor" d="M24 12a12 12 0 1 0-13.9 11.9v-8.4h-3V12h3V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.2 2.7.2v3h-1.5'
           'c-1.5 0-2 .9-2 1.9V12h3.4l-.5 3.5h-2.9v8.4A12 12 0 0 0 24 12z"/></svg>')


def block():
    links = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener" style="color:inherit">{FB_ICON if n == "Facebook" else IG_ICON}{"Follow us on " if n == LINKS[0][0] else ""}{n}</a>'
                       for n, u in LINKS)
    return f'{START}<style>.footer-new .wa-social a{{color:#e6edf1!important}}</style><p class="wa-social" style="margin:8px 0 0">{links}</p>{END}'


FEEDBACK = re.compile(r'<p class="feedback"[^>]*>.*?</p>', re.S)
n = 0
for path in map(Path, sys.argv[1:]):
    if any(s in str(path) for s in SKIP):
        continue
    s = path.read_text()
    s = re.sub(re.escape(START) + r'.*?' + re.escape(END), '', s, flags=re.S)
    i = s.find('<footer')
    if i < 0:
        continue
    m = FEEDBACK.search(s, i)
    j = s.find('</footer>', i)
    if m and (j < 0 or m.end() < j):
        s = s[:m.end()] + block() + s[m.end():]
    elif j >= 0:
        s = s[:j] + block() + s[j:]
    else:
        continue
    path.write_text(s)
    n += 1
print(n, 'pages')
