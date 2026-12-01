"""Generate docs/flying-to-the-us-from-canada/index.html: the checklist for Canadian pilots flying to the U.S. and home.

The checklist items live in tools/guides/border.py (CA2US_*) so the page and the box on U.S. guides stay identical.
Re-run newsletter.py on the output afterwards.
"""
import sys
from pathlib import Path
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from border import CA2US_BEFORE, CA2US_GOING, CA2US_HOME, CA2US_LINKS, CA2US_CHECKED, li  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
GOOD = ['Pick your U.S. customs airport before you go and check its CBP hours; many small airports have no customs service.',
        'Your first U.S. landing must be at that customs airport, even if your destination is close to the border.',
        'Times change with daylight saving time on both sides; give CBP and CBSA your ETA in local time and say which zone.',
        'Flying farther afield? Our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist is written for U.S.-based pilots; Canadian aircraft have extra steps, so check with Transport Canada and CBSA.']

def build(out):
    src = (ROOT / 'docs/flying-to-the-bahamas/index.html').read_text()
    header = src[src.find('<header'):src.find('</header>') + 9]
    sec = lambda n, h, body: f'<section style="padding:22px 0 6px"><span class="eyebrow">{n}</span><h2 style="margin:6px 0 10px">{h}</h2>{body}</section>'
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#102D40">'
            '<meta name="description" content="A checklist for Canadian pilots flying their own aircraft to the U.S. and home: licence and medical, ROC-A, the CBP decal, eAPIS, arriving at a U.S. customs airport, and reporting to CBSA on the way back.">'
            '<title>Flying to the U.S. from Canada | WingAway Weekends</title><link rel="canonical" href="https://wingawayweekends.com/flying-to-the-us-from-canada/">'
            '<link rel="icon" type="image/png" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="stylesheet" href="../style.css">'
            '<style>.bs ul{line-height:1.65;padding-left:20px}</style></head><body>'
            '<a class="skip" href="#main">Skip to content</a>' + header +
            '<main id="main"><div class="destination bs" style="max-width:820px;margin:0 auto;padding:0 16px">'
            '<div class="intro" style="padding-top:26px"><span class="eyebrow">Crossing the border · Pilot checklist</span><h1>Flying to the U.S. from Canada</h1>'
            '<p class="lede">Your Canadian airplane, a U.S. weekend: the paperwork, step by step.</p>'
            '<p>Flying a Canadian-registered, certified airplane to the U.S. needs no special permission, but it does take some paperwork each way: U.S. Customs and Border Protection (CBP) going south, and the Canada Border Services Agency (CBSA) coming home. This checklist puts it in order.</p>'
            f'<p style="font-size:14px;color:#8a3b12;font-weight:600">Checked {CA2US_CHECKED} against Transport Canada, CBSA and CBP. Rules change; confirm with the official sources before every trip.</p></div>'
            + sec('Step 1', 'Before you go', '<ul>' + li(CA2US_BEFORE) + '</ul>')
            + sec('Step 2', 'Flying into the U.S.', '<ul>' + li(CA2US_GOING) + '</ul>')
            + sec('Step 3', 'Coming home to Canada', '<ul>' + li(CA2US_HOME) + '</ul>')
            + sec('Good to know', 'Tips for your first crossing', '<ul>' + li(GOOD) + '</ul>')
            + sec('Official sources', 'Check before every trip', '<p>' + CA2US_LINKS + ' · <a href="https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/node/232" target="_blank" rel="noopener">ISED licensing exemptions</a></p>'
                  '<p class="note" style="font-size:14px;color:#526471">WingAway Weekends is a planning aid, not an official source. Use current official information for customs, immigration, airspace and preflight decisions. Flight planning and PIC responsibility stay with the pilot.</p>')
            + '</div></main>'
            '<footer><a class="brand" href="#main">WingAway Weekends</a><p class="feedback"><strong>Help us improve and grow.</strong> <a href="mailto:hello@wingawayweekends.com?subject=WingAway%20feedback%3A%20Flying%20to%20the%20U.S.%20from%20Canada">Flown south? Send us a correction or a tip</a></p></footer>'
            '<script src="/contact.js" defer></script></body></html>')
    Path(out).parent.mkdir(parents=True, exist_ok=True); Path(out).write_text(html)

if __name__ == '__main__':
    build(sys.argv[1])
