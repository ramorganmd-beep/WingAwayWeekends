"""Generate docs/flying-to-the-bahamas/index.html: the international-flight checklist for Bahamas guides.

The checklist items live in tools/guides/border.py (BS_BEFORE / BS_GOING / BS_HOME) so the page and the
box in each Bahamas guide stay identical. Re-run newsletter.py on the output afterwards.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from border import BS_BEFORE, BS_GOING, BS_HOME, BS_LINKS, BAHAMAS_CHECKED, li  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
def guides():
    s = (ROOT / 'docs/destinations.js').read_text(); s = s[s.index('['):s.rindex(']') + 1]
    return [d for d in json.loads(s) if d.get('region') == 'Bahamas' and d.get('guide') and not d.get('draft')]

FEES = [('Bahamas Customs processing fee', '$150 per private recreational aircraft, inbound only, as listed by Bahamas Customs (older sources say $50; confirm before you go)'),
        ('Bahamas departure tax', '$29 per person, pilots included'),
        ('Landing fees (government airports)', 'About $4 for aircraft up to 4,000 lb, by weight'),
        ('Parking', 'About $3.33 a day up to 6,000 lb, by weight; FBOs in Nassau and Freeport may add ramp fees'),
        ('CBP user-fee decal', '$38.04 for the year starting October 1, 2026 (annual)')]
GOOD = ['Bimini is about 50 nm from Palm Beach or Fort Lauderdale, and Grand Bahama about 60 nm.',
        'Flight following is not required, but Miami Center will keep you until they hand you to Nassau.',
        'Only Nassau and Freeport have runway lights and instrument approaches for night arrivals; plan daylight flights to the out islands.',
        'Avgas is sold at only some Bahamas airports. Check the official airport list before you go.',
        'Bringing a pet requires a Bahamas import permit, applied for in advance.',
        'Pilots flying under FAA BasicMed are accepted in the Bahamas.']

def build(out):
    src = (ROOT / 'docs/bimini/index.html').read_text()
    header = src[src.find('<header'):src.find('</header>') + 9].replace('<span class="header-note">Destination guide <span>318</span></span>', '')
    cards = ''.join(f'<li><a href="../{d["guide"]}"><strong>{d["name"]}</strong></a> · {d["airport"]} · {d["desc"]}</li>' for d in guides())
    fees = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in FEES)
    sec = lambda n, h, body: f'<section style="padding:22px 0 6px"><span class="eyebrow">{n}</span><h2 style="margin:6px 0 10px">{h}</h2>{body}</section>'
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#102d40">'
            '<meta name="description" content="A pilot’s checklist for flying your own plane to the Bahamas: passports, FCC radio licenses, the CBP decal, eAPIS, flight plans and the ADIZ, Bahamas customs and fees, and clearing U.S. Customs on the way home.">'
            '<title>Flying to the Bahamas | WingAway Weekends</title><link rel="canonical" href="https://wingawayweekends.com/flying-to-the-bahamas/">'
            '<link rel="icon" type="image/png" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="stylesheet" href="../style.css">'
            '<style>.bs ul{line-height:1.65;padding-left:20px}.bs table{border-collapse:collapse;width:100%;font-size:15px}.bs td{border-top:1px solid #dbe3e9;padding:8px 10px 8px 0;vertical-align:top}.bs td:first-child{font-weight:600;width:45%}@media(max-width:480px){header{flex-wrap:wrap;row-gap:8px}header .header-right{flex-wrap:wrap;row-gap:4px;justify-content:flex-end}}</style></head><body>'
            '<a class="skip" href="#main">Skip to content</a>' + header +
            '<main id="main"><div class="destination bs" style="max-width:820px;margin:0 auto;padding:0 16px">'
            '<div class="intro" style="padding-top:26px"><span class="eyebrow">International flight · Pilot checklist</span><h1>Flying to the Bahamas</h1>'
            '<p class="lede">Fly your own plane to the islands: the paperwork, step by step.</p>'
            '<p>The closest Bahamas islands are less than an hour from the Florida coast, and thousands of private pilots make the trip every year. It takes some paperwork on both sides: U.S. Customs and Border Protection (CBP) and the FCC before you go and on the way home, and Bahamas Customs and Immigration when you arrive. This checklist puts it in order.</p>'
            '<p style="font-size:14px;color:#526471">Special thanks to <a href="https://aerista.com/team/kristy-bolingbroke/" target="_blank" rel="noopener">Kristy Bolingbroke</a>, Aircraft Sales Director and Cirrus specialist at Aerista, for suggesting the addition of this Bahamas flying guide.</p>'
            f'<p style="font-size:14px;color:#8a3b12;font-weight:600">Checked {BAHAMAS_CHECKED} against the Bahamas Ministry of Tourism & Aviation, Bahamas Customs and CBP. Rules and fees change; confirm with the official sources before every trip.</p></div>'
            + sec('Step 1', 'Before you go', '<ul>' + li(BS_BEFORE) + '</ul>')
            + sec('Step 2', 'Flying into the Bahamas', '<ul>' + li(BS_GOING) + '</ul>')
            + sec('Step 3', 'Coming home to the U.S.', '<ul>' + li(BS_HOME) + '</ul>')
            + sec('Fees', 'What it costs', '<table>' + fees + '</table><p style="font-size:14px;color:#526471">Bahamas fees are as listed by Bahamas Customs and the Bahamas Ministry of Tourism & Aviation, which publish different customs amounts; AOPA has also criticized the fees on recreational flights. Bahamas tourism says there is no customs overtime charge for private, non-paid recreational flights.</p>')
            + sec('Good to know', 'Tips for your first crossing', '<ul>' + li(GOOD) + '<li>Planning for winter? Read <a href="../bahamas-in-winter/">flying to the Bahamas in winter</a>: cold fronts, crowds and where to start.</li></ul>')
            + sec('Where to go', 'Our Bahamas guides', '<ul>' + cards + '</ul><p>More islands are coming.</p>')
            + sec('Official sources', 'Check before every trip', '<p>' + BS_LINKS + ' · <a href="https://tempo.cdn.tambourine.com/windsong/media/2026-bmot-brochure-privatepilots-69c191801e440.pdf" target="_blank" rel="noopener">2026 Bahamas private pilot guide (PDF)</a></p>'
                  '<p class="note" style="font-size:14px;color:#526471">WingAway Weekends is a planning aid, not an official source. Use current official information for customs, immigration, airspace and preflight decisions. Flight planning and PIC responsibility stay with the pilot.</p>')
            + '</div></main>'
            '<footer><a class="brand" href="#main">WingAway Weekends</a><p class="feedback"><strong>Help us improve and grow.</strong> <a href="mailto:hello@wingawayweekends.com?subject=WingAway%20feedback%3A%20Flying%20to%20the%20Bahamas">Flown to the Bahamas? Send us a correction or a tip</a></p></footer>'
            '<script src="/contact.js" defer></script></body></html>')
    Path(out).parent.mkdir(parents=True, exist_ok=True); Path(out).write_text(html)

if __name__ == '__main__':
    build(sys.argv[1])
    import subprocess
    subprocess.run([sys.executable, str(ROOT / 'tools/guides/newsletter.py'), sys.argv[1]], check=True)
