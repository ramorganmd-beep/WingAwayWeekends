"""Fix template FBO wording on guides whose airport has no FBO.

Usage: python3 tools/guides/nofbo.py docs/<slug>/index.html ...   (or with no arguments: every guide in NO_FBO)
Idempotent. Run last in the guide build loop (after ground.py and passenger.py), because those steps add the
standard "call the FBO" lines. Add a slug to NO_FBO when a new guide's airport has no FBO.
"""
import sys
from pathlib import Path

NO_FBO = ['block-island', 'cedar-key', 'harris-ranch', 'mackinac', 'ocracoke', 'put-in-bay', 'staniel-cay', 'stowe',
          'hermann', 'hana', 'catalina-island', 'molokai', 'mountain-view-ar', 'ely']

SWAPS = [
    ('<h3>The FBO</h3>', '<h3>Airport contact</h3>'),
    ('>FBO details<', '>Airport details<'),
    ('<dd>Ask when you call the FBO ahead</dd>', '<dd>None: there is no FBO. Ask your hotel about a pickup</dd>'),
    ('Ask the FBO which companies deliver there, and about any delivery fee',
     'Ask rental companies whether they deliver to the airport, and about any fee'),
    ('so ask the FBO', 'so book ahead'),
    ('Crew cars and pilot perks change often: call the FBO before you go', 'There is no FBO here: call the airport contact above before you go'),
    ('Crew cars change often: call the FBO before you go', 'There is no FBO here: call the airport contact above before you go'),
    ('How to have a rental car waiting at the FBO', 'How to have a rental car waiting at the airport'),
]

paths = [Path(p) for p in sys.argv[1:]] or [Path(f'docs/{s}/index.html') for s in NO_FBO]
for path in paths:
    if path.parent.name not in NO_FBO:
        continue
    s = path.read_text()
    new = s
    for a, b in SWAPS:
        new = new.replace(a, b)
    if new != s:
        path.write_text(new)
        print('fixed', path)
