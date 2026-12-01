"""Add a "Flying to Canada" section to guides in the Canada region.

Usage: python3 tools/guides/border.py docs/<slug>/index.html [...]
Idempotent (replaces the block between wa-border markers). Inserted right after the flight section.
The guide supplies the U.S. customs airports for the return via RETURN below.
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
START, END = '<!--wa-border-->', '<!--/wa-border-->'
BLOCK = re.compile(re.escape(START) + '.*?' + re.escape(END), re.S)
RETURN = {'niagara-on-the-lake': 'Niagara Falls International (KIAG) or Buffalo (KBUF)',
          'quebec-city': 'Plattsburgh (KPBG) or Burlington (KBTV)',
          'victoria-bc': 'Friday Harbor (KFHR) or Bellingham (KBLI)'}
def dests():
    s = (ROOT / 'docs/destinations.js').read_text(); s = s[s.index('['):s.rindex(']') + 1]
    return {d['guide'].strip('/'): d for d in json.loads(s) if d.get('guide')}
HOMEJS = ('<script>window.addEventListener("load",function(){try{var q=new URLSearchParams(location.search).get("from"),h="";try{h=localStorage.getItem("wingaway-home")||""}catch(e){}'
          'h=(q||h).trim().toUpperCase();if(!h)return;var A=window.WINGAWAY_AIRPORTS||[],a=null;for(var i=0;i<A.length;i++){var x=A[i];if(x[0]===h||x[1]===h||x[0]==="K"+h){a=x;break}}'
          'if(!a||!/^(AB|BC|MB|NB|NL|NS|NT|NU|ON|PE|QC|SK|YT)$/.test(a[4]))return;var b=document.getElementById("border");if(!b)return;'
          'b.querySelectorAll(".wa-bx-ca").forEach(function(e){e.hidden=false});var u=b.querySelector(".wa-bx-us");if(u){var t=document.createElement("details");t.innerHTML="<summary style=\\"cursor:pointer;font-weight:700;margin-top:8px\\">Show the checklist for U.S. pilots</summary>";u.parentNode.insertBefore(t,u);t.appendChild(u)}}catch(e){}})</script>')
def li(items): return ''.join(f'<li>{x}</li>' for x in items)
def block(slug, d):
    ret = RETURN.get(slug, 'a U.S. airport with customs')
    before = ['<b>Passports</b> for everyone aboard, plus your pilot certificate and medical.',
              '<b>Radio paperwork:</b> an FCC Restricted Radiotelephone Operator Permit for the pilot and an aircraft radio station license for international flight. '
              'To apply, get an FCC Registration Number (FRN) in <a href="https://apps.fcc.gov/cores/userLogin.do" target="_blank" rel="noopener">FCC CORES</a>, then file online. Allow time before the trip, and carry both on board.',
              '<b>Insurance:</b> proof of liability insurance that meets Canadian requirements, carried on board.',
              '<b>CBP user-fee decal</b> on the aircraft for the return to the U.S.',
              '<b>Flight plan:</b> file one for the border crossing and keep your transponder on with an assigned code.']
    going = ['File <b>eAPIS</b> at least 60 minutes before leaving the U.S.',
             f'Call <b>CANPASS at 1-888-226-7277</b> 2 to 48 hours before you arrive, and land at {d["airport"]} within your stated arrival window.',
             'After landing, follow the CBSA instructions you were given; stay with the aircraft until you are cleared.']
    home = ['File <b>eAPIS</b> again at least 60 minutes before leaving Canada.',
            f'Land first at a U.S. airport with customs, such as {ret}. Confirm CBP hours and any advance-notice call before you go.',
            'Fuel in Canada is sold by the liter in Canadian dollars, plus taxes.']
    return (START + '<section id="border" style="padding-top:0"><div style="background:#fbf6ec;border:1px solid #eadcc0;border-radius:3px;padding:20px 22px">'
            '<span class="eyebrow">Crossing the border</span><h2 style="margin:6px 0 8px">Flying to Canada</h2>'
            '<div class="wa-bx-ca" hidden><p style="margin:0">Flying from your home field in Canada? This is a domestic flight: no customs, eAPIS or CANPASS needed. The checklist below is for pilots coming from the U.S.</p></div><div class="wa-bx-us">'
            f'<p style="margin:0 0 10px">{d["airport"]} is a Canadian airport of entry. A trip to Canada takes a little paperwork each way; here is the checklist.</p>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Before you go</summary><ul style="line-height:1.6">' + li(before) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Flying into Canada</summary><ul style="line-height:1.6">' + li(going) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Coming home to the U.S.</summary><ul style="line-height:1.6">' + li(home) + '</ul></details>'
            '<p style="margin:12px 0 0;font-size:14px;color:#526471">Rules change; check the current requirements before every trip: '
            '<a href="https://www.aopa.org/go-fly/destinations/international-travel/canada" target="_blank" rel="noopener">AOPA’s Canada guide</a> · '
            '<a href="https://www.cbsa-asfc.gc.ca/prog/canpass/menu-eng.html" target="_blank" rel="noopener">CBSA CANPASS</a> · '
            '<a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a></p></div></div></section>' + HOMEJS + END)

# ---- The Bahamas (verified Nov 30, 2026 against the Bahamas Ministry of Tourism & Aviation 2026 private pilot guide,
# bahamas.com pilot FAQs, Bahamas Customs and CBP; see docs/flying-to-the-bahamas/) ----
BAHAMAS_CHECKED = 'November 30, 2026'
BS_BEFORE = ['<b>Passports</b> for everyone aboard, plus your pilot certificate and medical (the Bahamas accepts FAA BasicMed).',
             '<b>Radio paperwork:</b> an FCC Restricted Radiotelephone Operator Permit for the pilot and an FCC aircraft radio station license for international flight. Get an FCC Registration Number in <a href="https://apps.fcc.gov/cores/userLogin.do" target="_blank" rel="noopener">FCC CORES</a>, then file online; allow time, and carry both on board.',
             '<b>CBP user-fee decal</b> on the aircraft for the return to the U.S., bought online through CBP’s DTOPS system (listed at $38.04 for the year starting October 1, 2026).',
             '<b>eAPIS account:</b> enroll in <a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a> ahead of time.',
             '<b>Equipment:</b> a Mode C (altitude-reporting) transponder and a U.S. Coast Guard-approved life jacket for each person aboard. A life raft is not required but is recommended.',
             '<b>Insurance:</b> ask your insurer to confirm, in writing, that your policy covers flights to the Bahamas.',
             '<b>Fuel plan:</b> many Bahamas airports have no fuel. Plan the round trip, or a fuel stop at an airport that sells it.']
BS_GOING = ['File a <b>flight plan</b> (DVFR or IFR) and activate it before you leave Florida.',
            'File your <b>outbound eAPIS</b> manifest at least 60 minutes before departure. You can file the return one at the same time.',
            'Make your first landing at a <b>Bahamas airport of entry</b>, during customs hours (typically 9 a.m. to 5 p.m.; check with the airport).',
            'Close your flight plan with Nassau Radio (124.2 or 128.0), or by phone after landing.',
            'Clear <b>Bahamas Customs and Immigration</b>: the inward declaration and cruising permit (form C7A, also done online through Bahamas Customs <a href="https://www.bahamascustoms.gov.bs/imports-and-exports/about-click2clear/" target="_blank" rel="noopener">Click2Clear</a>) and an immigration card for each person. The customs processing fee is $50 per aircraft.',
            'Keep your stamped cruising permit with you. You don’t need a flight plan between islands, except in Nassau’s airspace.']
BS_HOME = ['Depart from a Bahamas airport of entry. File form C7 (outward), and pay the $29 departure tax for each person, pilots included.',
           'File your <b>return eAPIS</b> at least 60 minutes before departure, and <b>call U.S. Customs</b> at your arrival airport with your ETA. A flight plan remark is not enough.',
           'File an international flight plan. If you’re flying VFR, get a discrete transponder code from Miami Radio (126.7) <b>before</b> you enter the ADIZ.',
           'Land first at a U.S. airport with customs, such as Fort Lauderdale Executive (KFXE), Palm Beach (KPBI) or Fort Pierce (KFPR). Confirm CBP hours before you go.',
           'Unload all baggage and go directly to CBP with everyone aboard.']
BS_LINKS = ('<a href="https://www.bahamas.com/getting-here/private-aviation/pilot-faqs" target="_blank" rel="noopener">Bahamas pilot FAQs</a> · '
            '<a href="https://www.bahamascustoms.gov.bs/" target="_blank" rel="noopener">Bahamas Customs</a> · '
            '<a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a> · '
            '<a href="https://www.aopa.org/travel/international-travel/bahamas" target="_blank" rel="noopener">AOPA Bahamas guide</a>')
def bahamas_block(d):
    return (START + '<section id="border" style="padding-top:0"><div style="background:#eef6f8;border:1px solid #c9e0e6;border-radius:3px;padding:20px 22px">'
            '<span class="eyebrow">International flight</span><h2 style="margin:6px 0 8px">Flying to the Bahamas</h2>'
            + (f'<p style="margin:0 0 10px">{d["airport"]} is a Bahamas airport of entry. Flying there takes some paperwork each way. Here is the checklist; our <a href="../flying-to-the-bahamas/">full Bahamas guide</a> has the details.</p>' if not d.get('noaoe') else
               f'<p style="margin:0 0 10px"><b>{d["airport"]} is not an airport of entry:</b> clear Bahamas customs first at an airport of entry, such as Exuma International (MYEF) or Nassau (MYNN), then fly on. Here is the checklist; our <a href="../flying-to-the-bahamas/">full Bahamas guide</a> has the details.</p>') +
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Before you go</summary><ul style="line-height:1.6">' + li(BS_BEFORE) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Flying into the Bahamas</summary><ul style="line-height:1.6">' + li(BS_GOING) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Coming home to the U.S.</summary><ul style="line-height:1.6">' + li(BS_HOME) + '</ul></details>'
            '<p class="wa-bx-ca" hidden style="margin:10px 0 0;font-size:14px;color:#8a3b12;font-weight:600">Flying from Canada? This checklist is written for U.S.-based pilots. Canadian pilots and aircraft have different steps, including returning to Canada through CBSA (CANPASS) and any U.S. stops on the way; confirm with Transport Canada, CBSA and NAV CANADA before you go.</p>'
            f'<p style="margin:12px 0 0;font-size:14px;color:#526471">Checked {BAHAMAS_CHECKED}. Rules and fees change, so confirm before every trip: ' + BS_LINKS + '</p></div></section>' + HOMEJS + END)
if __name__ == '__main__':
  D = dests()
  for path in map(Path, sys.argv[1:]):
    slug = path.parent.name; d = D.get(slug)
    s = BLOCK.sub('', path.read_text())
    if d and d.get('region') in ('Canada', 'Bahamas'):
        i = s.find('<section id="flight"'); j = s.find('</section>', i) + len('</section>')
        s = s[:j] + '\n' + (block(slug, d) if d['region'] == 'Canada' else bahamas_block(d)) + s[j:]
    path.write_text(s)
