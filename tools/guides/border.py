"""Add a "Flying to Canada" section to guides in the Canada region.

Usage: python3 tools/guides/border.py docs/<slug>/index.html [...]
Idempotent (replaces the block between wa-border markers). Inserted right after the flight section.
The guide supplies the U.S. customs airports for the return via RETURN below.
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
# ---- U.S. customs steps, one wording everywhere (checklists, pilot Q&A, trip pages). Checked Dec 19, 2026 against
# CBP's "General Aviation Lifecycle" fact sheet (Feb 2025): for arrivals, file APIS, contact CBP at the airport of
# intended arrival and secure permission to land; for departures, file APIS and follow the Notification of Receipt email. ----
CBP_RETURN = ('File U.S. arrival eAPIS at least 60 minutes before takeoff and wait for the confirmation email. <b>Do not take off until CBP has given you permission to land:</b> '
              'before leaving the foreign airport, contact CBP at your first U.S. airport of entry, get permission to land, and note the officer’s name and phone number. '
              'Confirm that port’s hours, notice window, and ETA rules.')
CBP_DEPART = ('File departure eAPIS at least 60 minutes before takeoff, then wait for CBP departure clearance, as set out in your eAPIS '
              'Notification of Receipt email, before you leave the U.S.')
CBP_SOURCE = 'https://www.cbp.gov/sites/default/files/2025-02/25_0206_cbp-ga-lifecycle-fact-sheet.pdf'
CBP_LINK = f'<a href="{CBP_SOURCE}" target="_blank" rel="noopener">CBP general aviation steps (PDF)</a>'

START, END = '<!--wa-border-->', '<!--/wa-border-->'
BLOCK = re.compile(re.escape(START) + '.*?' + re.escape(END), re.S)
FIRST_AOE = {'midland-georgian-bay': 'Muskoka (CYQA)', 'miramichi': 'Fredericton (CYFC)', 'riviere-du-loup': 'Québec City (CYQB)', 'gaspe': 'Québec City (CYQB)', 'st-anthony': 'Gander (CYQX)', 'watson-lake': 'Whitehorse (CYXY)', 'summerside': 'Charlottetown (CYYG)', 'flin-flon': 'Winnipeg (CYWG)', 'dauphin': 'Winnipeg (CYWG)', 'swift-current': 'Regina (CYQR)', 'yorkton': 'Regina (CYQR)', 'waterton': 'Calgary/Springbank (CYBW)', 'medicine-hat': 'Calgary/Springbank (CYBW)', 'red-deer': 'Calgary/Springbank (CYBW)', 'waskesiu': 'Saskatoon (CYXE)', 'moose-jaw': 'Regina (CYQR)', 'churchill': 'Winnipeg (CYWG)', 'gimli': 'Winnipeg (CYWG)', 'prince-edward-county': 'Kingston (CYGK)', 'drumheller': 'Calgary International (CYYC)', 'tofino': 'Victoria (CYYJ)', 'charlevoix': 'Québec City (CYQB)', 'lunenburg': 'Halifax (CYHZ)', 'maniwaki': 'Ottawa (CYOW)', 'pembroke': 'Ottawa (CYOW)', 'jasper': 'Calgary/Springbank (CYBW)', 'revelstoke': 'Kelowna (CYLW)', 'radium-hot-springs': 'Calgary/Springbank (CYBW) or Kelowna (CYLW)'}
RETURN = {'sault-ste-marie-on': 'Sault Ste. Marie, Michigan (KANJ), where our Michigan guide lists customs on request', 'moncton': 'Bangor (KBGR)', 'digby': 'Bangor (KBGR)', 'miramichi': 'Bangor (KBGR) or Presque Isle (KPQI)', 'trois-rivieres': 'Burlington (KBTV) or Plattsburgh (KPBG)', 'saguenay': 'Presque Isle (KPQI) or Bangor (KBGR)', 'riviere-du-loup': 'Presque Isle (KPQI) or Bangor (KBGR)', 'gaspe': 'Bangor (KBGR) or Presque Isle (KPQI)', 'sherbrooke': 'Burlington (KBTV) or Newport State (KEFK)', 'yarmouth': 'Bangor (KBGR)', 'st-anthony': 'Bangor (KBGR)', 'watson-lake': 'Northway, Alaska (PAOR), or Bellingham (KBLI)', 'fredericton': 'Bangor (KBGR) or Houlton (KHUL)', 'summerside': 'Bangor (KBGR)', 'gander': 'Bangor (KBGR)', 'winnipeg': 'Grand Forks (KGFK)', 'flin-flon': 'Grand Forks (KGFK)', 'dauphin': 'Minot (KMOT) or Grand Forks (KGFK)', 'regina': 'Minot (KMOT)', 'swift-current': 'Great Falls (KGTF)', 'yorkton': 'Minot (KMOT) or Grand Forks (KGFK)', 'waterton': 'Great Falls (KGTF)', 'medicine-hat': 'Great Falls (KGTF)', 'red-deer': 'Great Falls (KGTF)', 'waskesiu': 'Minot (KMOT)', 'moose-jaw': 'Minot (KMOT)', 'churchill': 'Grand Forks (KGFK)', 'gimli': 'Grand Forks (KGFK)', 'okanagan': 'Wenatchee (KEAT) or Oroville (KOMK)', 'prince-edward-county': 'Watertown (KART)', 'canmore-banff': 'Great Falls (KGTF)', 'drumheller': 'Great Falls (KGTF)', 'st-johns': 'Bangor (KBGR)', 'gros-morne': 'Bangor (KBGR)', 'pei': 'Bangor (KBGR)', 'halifax': 'Bangor (KBGR) or Presque Isle (KPQI)', 'riding-mountain': 'Minot (KMOT) or Grand Forks (KGFK)', 'saskatoon': 'Minot (KMOT)', 'whitehorse-dawson': 'Northway, Alaska (PAOR), or Bellingham (KBLI)', 'saint-john': 'Bangor (KBGR) or Houlton (KHUL)', 'magdalen-islands': 'Presque Isle (KPQI) or Bangor (KBGR), after refuelling at Charlottetown', 'cape-breton': 'Bangor (KBGR)', 'lunenburg': 'Bangor (KBGR)', 'bay-of-fundy': 'Bangor (KBGR) or Houlton (KHUL)', 'tofino': 'Bellingham (KBLI) or Friday Harbor (KFHR)', 'mont-tremblant': 'Plattsburgh (KPBG) or Burlington (KBTV)',
          'charlevoix': 'Burlington (KBTV) or Bangor (KBGR)', 'muskoka': 'Buffalo (KBUF) or Niagara Falls International (KIAG)',
          'niagara-on-the-lake': 'Niagara Falls International (KIAG) or Buffalo (KBUF)',
          'quebec-city': 'Plattsburgh (KPBG) or Burlington (KBTV)',
          'victoria-bc': 'Friday Harbor (KFHR) or Bellingham (KBLI)', 'vancouver': 'Bellingham (KBLI)', 'kenora': 'International Falls (KINL)',
          'montreal': 'Plattsburgh (KPBG) or Burlington (KBTV)', 'ottawa': 'Ogdensburg (KOGS) or Watertown (KART)',
          'toronto': 'Niagara Falls International (KIAG) or Buffalo (KBUF)', 'stratford': 'Port Huron (KPHN) or Buffalo (KBUF)', 'maniwaki': 'Ogdensburg (KOGS) or Watertown (KART)', 'pembroke': 'Ogdensburg (KOGS) or Watertown (KART)', 'calgary-kananaskis': 'Great Falls (KGTF)', 'jasper': 'Great Falls (KGTF)', 'revelstoke': 'Oroville (KOMK) or Wenatchee (KEAT)', 'kelowna': 'Oroville (KOMK) or Wenatchee (KEAT)', 'radium-hot-springs': 'Spokane (KGEG) or Great Falls (KGTF)'}
def dests():
    s = (ROOT / 'docs/destinations.js').read_text(); s = s[s.index('['):s.rindex(']') + 1]
    return {d['guide'].strip('/'): d for d in json.loads(s) if d.get('guide')}
HOMEJS = ('<script>window.addEventListener("load",function(){try{var q=new URLSearchParams(location.search).get("from"),h="";try{h=localStorage.getItem("wingaway-home")||""}catch(e){}'
          'h=(q||h).trim().toUpperCase();if(!h)return;var A=window.WINGAWAY_AIRPORTS||[],a=null;for(var i=0;i<A.length;i++){var x=A[i];if(x[0]===h||x[1]===h||x[0]==="K"+h){a=x;break}}'
          'if(!a||!/^(AB|BC|MB|NB|NL|NS|NT|NU|ON|PE|QC|SK|YT)$/.test(a[4]))return;var b=document.getElementById("border");if(!b)return;'
          'if(b.classList.contains("wa-bx-sec"))b.hidden=false;b.querySelectorAll(".wa-bx-ca").forEach(function(e){e.hidden=false});var u=b.querySelector(".wa-bx-us");if(u){var t=document.createElement("details");t.innerHTML="<summary style=\\"cursor:pointer;font-weight:700;margin-top:8px\\">Show the checklist for U.S. pilots</summary>";u.parentNode.insertBefore(t,u);t.appendChild(u)}}catch(e){}})</script>')
def li(items): return ''.join(f'<li>{x}</li>' for x in items)
def block(slug, d):
    ret = RETURN.get(slug, 'a U.S. airport with customs')
    before = ['<b>Passports</b> for everyone aboard, plus your pilot certificate and medical. <b>Canada does not accept BasicMed or a sport pilot certificate:</b> you need at least a private pilot certificate and a third-class medical.',
              '<b>Radio paperwork:</b> an FCC Restricted Radiotelephone Operator Permit for the pilot and an aircraft radio station license for international flight. '
              'To apply, get an FCC Registration Number (FRN) in <a href="https://apps.fcc.gov/cores/userLogin.do" target="_blank" rel="noopener">FCC CORES</a>, then file online. Allow time before the trip, and carry both on board.',
              '<b>Insurance:</b> proof of liability insurance that meets Canadian requirements, carried on board.',
              '<b>CBP user-fee decal</b> on the aircraft for the return to the U.S.',
              '<b>Flight plan:</b> file one for the border crossing and keep your transponder on with an assigned code.']
    going = [CBP_DEPART,
             (f'Call <b>CANPASS at 1-888-226-7277</b> 2 to 48 hours before you arrive, and land at {d["airport"]} within your stated arrival window.' if not d.get('noaoe') else
              f'{d["airport"]} <b>isn’t listed as an airport of entry</b>: call <b>CANPASS at 1-888-226-7277</b> 2 to 48 hours ahead and land first at a Canadian airport of entry, such as {FIRST_AOE.get(slug, "one listed in the Canada Flight Supplement")}, then fly on.'),
             '<b>Immediately after landing, call the same CBSA number (1-888-226-7277) again to report your arrival.</b> Everyone stays with the aircraft until CBSA authorizes you to leave. <i>Reader tip, not verified by us:</i> listen to the phone menu for the arrival option; one pilot reports it is answered faster than the line for flights that have not yet left.',
             '<i>Flying to Canada often?</i> The CBSA’s <a href="https://www.cbsa-asfc.gc.ca/prog/canpass/menu-eng.html" target="_blank" rel="noopener">CANPASS Private Aircraft</a> program lets approved members use CANPASS-only airports and land at an airport of entry whenever it is open, and reporting is by phone. Everyone aboard must be a member. Confirm the current rules with CBSA.']
    home = [CBP_RETURN,
            f'Land first at that U.S. airport of entry, such as {ret}, and stay with the aircraft until CBP clears you.',
            'Fuel in Canada is sold by the liter in Canadian dollars, plus taxes. Prices differ from the U.S., so compare before you cross and consider topping off before the return if your range and weight allow.']
    return (START + '<section id="border" style="padding-top:0"><div style="background:#fbf6ec;border:1px solid #eadcc0;border-radius:3px;padding:20px 22px">'
            '<span class="eyebrow">Crossing the border</span><h2 style="margin:6px 0 8px">Flying to Canada</h2>'
            '<div class="wa-bx-ca" hidden><p style="margin:0">Flying from your home field in Canada? This is a domestic flight: no customs, eAPIS or CANPASS needed. The checklist below is for pilots coming from the U.S.</p></div><div class="wa-bx-us">'
            + (f'<p style="margin:0 0 10px">{d["airport"]} is a Canadian airport of entry. A trip to Canada takes a little paperwork each way; here is the checklist.</p>' if not d.get('noaoe') else
               f'<p style="margin:0 0 10px">{d["airport"]} isn’t listed as a Canadian airport of entry in our sources, so from the U.S. plan to clear customs first at one, such as {FIRST_AOE.get(slug, "one listed in the Canada Flight Supplement")}, unless the Canada Flight Supplement says otherwise. Here is the checklist.</p>') +
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Before you go</summary><ul style="line-height:1.6">' + li(before) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Flying into Canada</summary><ul style="line-height:1.6">' + li(going) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Coming home to the U.S.</summary><ul style="line-height:1.6">' + li(home) + '</ul></details>'
            '<p style="margin:12px 0 0;font-size:14px;color:#526471">Rules change; check the current requirements before every trip: '
            '<a href="https://www.aopa.org/go-fly/destinations/international-travel/canada" target="_blank" rel="noopener">AOPA’s Canada guide</a> · '
            '<a href="https://www.cbsa-asfc.gc.ca/prog/canpass/menu-eng.html" target="_blank" rel="noopener">CBSA CANPASS</a> · '
            '<a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a> · ' + CBP_LINK + '</p></div></div></section>' + HOMEJS + END)

# ---- The Bahamas (verified Nov 30, 2026 against the Bahamas Ministry of Tourism & Aviation 2026 private pilot guide,
# bahamas.com pilot FAQs, Bahamas Customs and CBP; see docs/flying-to-the-bahamas/) ----
BAHAMAS_CHECKED = 'December 21, 2026'
BS_BEFORE = ['<b>Passports</b> for everyone aboard, plus your pilot certificate and medical (the Bahamas accepts FAA BasicMed).',
             '<b>Radio paperwork:</b> an FCC Restricted Radiotelephone Operator Permit for the pilot and an FCC aircraft radio station license for international flight. Get an FCC Registration Number in <a href="https://apps.fcc.gov/cores/userLogin.do" target="_blank" rel="noopener">FCC CORES</a>, then file online; allow time, and carry both on board.',
             '<b>CBP user-fee decal</b> on the aircraft for the return to the U.S., bought online through CBP’s DTOPS system (listed at $38.04 for the year starting October 1, 2026).',
             '<b>eAPIS account:</b> enroll in <a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a> ahead of time.',
             '<b>Equipment:</b> a Mode C (altitude-reporting) transponder and a U.S. Coast Guard-approved life jacket for each person aboard. A life raft is not required but is recommended.',
             '<b>Insurance:</b> ask your insurer to confirm, in writing, that your policy covers flights to the Bahamas.',
             '<b>Fuel plan:</b> many Bahamas airports have no fuel. Plan the round trip, or a fuel stop at an airport that sells it.']
BS_GOING = ['File a <b>flight plan</b> (DVFR or IFR) and activate it before you leave Florida.',
            CBP_DEPART + ' You can file the return manifest at the same time.',
            'Make your first landing at a <b>Bahamas airport of entry</b>, during customs hours (typically 9 a.m. to 5 p.m.; check with the airport).',
            'Close your flight plan with Nassau Radio (124.2 or 128.0), or by phone after landing.',
            'Clear <b>Bahamas Customs and Immigration</b>: the inward declaration and cruising permit (form C7A, also done online through Bahamas Customs <a href="https://www.bahamascustoms.gov.bs/imports-and-exports/about-click2clear/" target="_blank" rel="noopener">Click2Clear</a>) and an immigration card for each person. Bahamas Customs lists the fee for a private recreational aircraft at $150, inbound only; older sources say $50, so confirm the amount before you go.',
            'Keep your stamped cruising permit with you. You don’t need a flight plan between islands, except in Nassau’s airspace.']
BS_HOME = ['Depart from a Bahamas airport of entry. File form C7 (outward), and pay the $29 departure tax for each person, pilots included.',
           CBP_RETURN + ' A flight plan remark is not enough.',
           'File an international flight plan. If you’re flying VFR, get a discrete transponder code from Miami Radio (126.7) <b>before</b> you enter the ADIZ.',
           'Land first at that U.S. airport of entry, such as Fort Lauderdale Executive (KFXE), Palm Beach (KPBI) or Fort Pierce (KFPR).',
           'Unload all baggage and go directly to CBP with everyone aboard.']
BS_LINKS = ('<a href="https://www.bahamas.com/getting-here/private-aviation/pilot-faqs" target="_blank" rel="noopener">Bahamas pilot FAQs</a> · '
            '<a href="https://www.bahamascustoms.gov.bs/" target="_blank" rel="noopener">Bahamas Customs</a> · '
            '<a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a> · ' + CBP_LINK + ' · '
            '<a href="https://www.aopa.org/travel/international-travel/bahamas" target="_blank" rel="noopener">AOPA Bahamas guide</a>')
def bahamas_block(d):
    return (START + '<section id="border" style="padding-top:0"><div style="background:#eef6f8;border:1px solid #c9e0e6;border-radius:3px;padding:20px 22px">'
            '<span class="eyebrow">International flight</span><h2 style="margin:6px 0 8px">Flying to the Bahamas</h2>'
            + (f'<p style="margin:0 0 10px">{d["airport"]}{" has customs listed by AirNav, which we could not confirm with Bahamas Customs, so ask before you plan to clear in here." if d["airport"] == "MYLS" else " is a Bahamas airport of entry."} Flying there takes some paperwork each way. Here is the checklist; our <a href="../flying-to-the-bahamas/">full Bahamas guide</a> has the details.</p>' if not d.get('noaoe') else
               f'<p style="margin:0 0 10px"><b>{d["airport"]} is not an airport of entry:</b> clear Bahamas customs first at an airport of entry, such as Exuma International (MYEF) or Nassau (MYNN), then fly on. Here is the checklist; our <a href="../flying-to-the-bahamas/">full Bahamas guide</a> has the details.</p>') +
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Before you go</summary><ul style="line-height:1.6">' + li(BS_BEFORE) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Flying into the Bahamas</summary><ul style="line-height:1.6">' + li(BS_GOING) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Coming home to the U.S.</summary><ul style="line-height:1.6">' + li(BS_HOME) + '</ul></details>'
            '<p class="wa-bx-ca" hidden style="margin:10px 0 0;font-size:14px;color:#8a3b12;font-weight:600">Flying from Canada? This checklist is written for U.S.-based pilots. Canadian pilots and aircraft have different steps, including returning to Canada through CBSA (CANPASS) and any U.S. stops on the way; confirm with Transport Canada, CBSA and NAV CANADA before you go.</p>'
            f'<p style="margin:12px 0 0;font-size:14px;color:#526471">Checked {BAHAMAS_CHECKED}. Rules and fees change, so confirm before every trip: ' + BS_LINKS + '</p></div></section>' + HOMEJS + END)


# ---- Mexico (our overview /flying-to-mexico/, checked Dec 21, 2026 against AOPA's June 2026 Mexico entry update and AOPA's Mexico page) ----
MEXICO_CHECKED = 'December 21, 2026'
MX_BEFORE = ['<b>Read our <a href="../flying-to-mexico/">Mexico overview</a> first.</b> AOPA reports Mexico’s private-aircraft rules have changed several times since 2024, are applied differently from airport to airport, and are still changing. Many pilots use a Mexico handling company while the rules settle.',
    '<b>Documents on board, matching exactly:</b> airworthiness and registration certificates, radio station licence, pilot certificate and medical, and passports for everyone aboard. The registered owner’s name should match your insurance.',
    '<b>Insurance:</b> a policy that covers Mexico and shows the registration number. AOPA still recommends a Mexican liability policy, because some officials may not accept a U.S. one.',
    '<b>Equipment:</b> a 406 MHz ELT, a Mode C transponder and ADS-B Out (1090 ES) for controlled airspace. U.S.-registered experimental (amateur-built) aircraft are currently prohibited, per AOPA.',
    '<b>Safety:</b> the State Department rates each Mexican state separately. As reported for its May 2026 update, Yucatán was Level 1 and Baja California Sur and Quintana Roo were Level 2; check the current advisory for every state you land in or overfly.']
MX_GOING = ['AOPA reports that since mid-2026 Mexico’s civil aviation agency (AFAC) has asked U.S. aircraft to email a document package and get approval before each flight: the entry, every leg inside Mexico and the departure. Ask your handler what applies on your dates.',
    'File an ICAO flight plan and stay on a flight plan the whole time you are in Mexico. Night VFR is prohibited, with limited exceptions near the border.',
    'File U.S. departure eAPIS at least 60 minutes before takeoff and wait for CBP departure clearance, as set out in your Notification of Receipt email, before you leave the U.S.',
    'Make your <b>first landing at a Mexican airport of entry</b>; no stops before it. Tourist entry forms are handled there. Mexico also has its own electronic passenger and crew list, in two steps (before departure, and again after the doors close), separate from U.S. eAPIS.',
    'AOPA reports a per-flight fee of about US$160 for private flights in and out, plus airport charges that vary. Mexico’s military now operates the civil airports and pilots have reported ramp checks.']
MX_HOME = [CBP_RETURN,
    'Land first at a U.S. airport of entry and stay with the aircraft until CBP clears you.',
    'Foreign aircraft may not use airstrips classed as private use, so plan on airports in Mexico’s AIP.']
MX_LINKS = ('<a href="https://www.aopa.org/travel/international-travel/mexico" target="_blank" rel="noopener">AOPA Mexico page</a> · '
            '<a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a> · ' + CBP_LINK + ' · '
            '<a href="https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html/" target="_blank" rel="noopener">State Department advisories</a>')
def mexico_block(d):
    return (START + '<section id="border" style="padding-top:0"><div style="background:#fbf1ea;border:1px solid #ecd0bd;border-radius:3px;padding:20px 22px">'
            '<span class="eyebrow">International flight</span><h2 style="margin:6px 0 8px">Flying to Mexico</h2>'
            f'<p style="margin:0 0 10px"><b>Read this first.</b> {d["airport"]} is in Mexico, and the rules for private aircraft are in flux. Treat this as an overview, not a checklist, and use a handler if you can. Our <a href="../flying-to-mexico/">Mexico overview</a> has more.</p>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Before you go</summary><ul style="line-height:1.6">' + li(MX_BEFORE) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Flying into Mexico</summary><ul style="line-height:1.6">' + li(MX_GOING) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Coming home to the U.S.</summary><ul style="line-height:1.6">' + li(MX_HOME) + '</ul></details>'
            f'<p style="margin:12px 0 0;font-size:14px;color:#526471">Checked {MEXICO_CHECKED}. Rules and fees change, so confirm before every trip: ' + MX_LINKS + '</p></div></section>' + HOMEJS + END)

# ---- Canada -> U.S. (checked Dec 2, 2026 against Transport Canada ASL 3/2026, CBSA CANPASS "Report your entry", CBP GA FAQ and DTOPS) ----
CA2US_CHECKED = 'December 2, 2026'
CA2US_BEFORE = ['<b>Passports</b> (or NEXUS cards) for everyone aboard.',
    '<b>Your licence:</b> at least a Canadian private pilot licence with a valid Category 3 medical. A recreational pilot permit can’t be used to fly a certified airplane in the U.S.',
    '<b>Radio:</b> carry your Restricted Operator Certificate (ROC-A), and check with Innovation, Science and Economic Development Canada (ISED) whether your aircraft needs a radio station licence for flights outside Canada.',
    '<b>CBP user-fee decal</b> for the aircraft, bought online through CBP’s <a href="https://dtops.cbp.dhs.gov/" target="_blank" rel="noopener">DTOPS</a> (listed at $38.04 per calendar year); you can also pay when you report to CBP.',
    '<b>eAPIS account:</b> enroll in <a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a> ahead of time.',
    '<b>Insurance:</b> confirm in writing that your policy covers flights in the U.S.']
CA2US_GOING = ['File a <b>flight plan</b> for the border crossing, squawk your assigned code and stay in contact with ATC.',
    CBP_RETURN,
    'Land first at that U.S. airport of entry, on time for your ETA; stay with the aircraft until CBP clears you, then fly on to your destination.']
CA2US_HOME = [CBP_DEPART,
    'Call the <b>CBSA Telephone Reporting Centre at 1-888-226-7277</b> (905-679-2073 from outside Canada and the U.S.) at least 2 and no more than 48 hours before you arrive. Give your ETA, tail number, airport of arrival and everyone’s details.',
    'Land at a Canadian <b>airport of entry</b> (or a CANPASS-only airport if everyone aboard is a CANPASS Private Aircraft member), and follow CBSA’s instructions. Tell CBSA before you arrive if your ETA changes by more than 30 minutes.',
    'File your flight plan with NAV CANADA as usual; the CBSA call doesn’t replace it.']
CA2US_LINKS = ('<a href="https://tc.canada.ca/en/aviation/publications/aviation-safety-letter/issue-3-2026/canadian-united-states-us-pilots-flying-importing-aircraft-canada-united-states-america-usa" target="_blank" rel="noopener">Transport Canada</a> · '
    '<a href="https://www.cbsa-asfc.gc.ca/prog/canpass/canpass-6-eng.html" target="_blank" rel="noopener">CBSA reporting</a> · '
    '<a href="https://eapis.cbp.dhs.gov/" target="_blank" rel="noopener">CBP eAPIS</a> · ' + CBP_LINK + ' · '
    '<a href="https://dtops.cbp.dhs.gov/" target="_blank" rel="noopener">CBP decal (DTOPS)</a>')
def us_from_canada_block(d):
    return (START + '<section id="border" class="wa-bx-sec" hidden style="padding-top:0"><div style="background:#fbf6ec;border:1px solid #eadcc0;border-radius:3px;padding:20px 22px">'
            '<span class="eyebrow">Crossing the border</span><h2 style="margin:6px 0 8px">Flying to the U.S. from Canada</h2>'
            '<p style="margin:0 0 10px">Your home airport is in Canada, so this trip crosses the border. Land first at a U.S. airport with customs service, then fly on to ' + d["airport"] + '. Here is the checklist; our <a href="../flying-to-the-us-from-canada/">full guide</a> has the details.</p>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Before you go</summary><ul style="line-height:1.6">' + li(CA2US_BEFORE) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Flying into the U.S.</summary><ul style="line-height:1.6">' + li(CA2US_GOING) + '</ul></details>'
            '<details style="margin:6px 0"><summary style="cursor:pointer;font-weight:700">Coming home to Canada</summary><ul style="line-height:1.6">' + li(CA2US_HOME) + '</ul></details>'
            f'<p style="margin:12px 0 0;font-size:14px;color:#526471">Checked {CA2US_CHECKED}. Rules change; confirm before every trip: ' + CA2US_LINKS + '</p></div></section>' + HOMEJS + END)

if __name__ == '__main__':
  D = dests()
  for path in map(Path, sys.argv[1:]):
    slug = path.parent.name; d = D.get(slug)
    s = BLOCK.sub('', path.read_text())
    if d:
        i = s.find('<section id="flight"'); j = s.find('</section>', i) + len('</section>')
        if i >= 0:
            blk = block(slug, d) if d.get('region') == 'Canada' else bahamas_block(d) if d.get('region') == 'Bahamas' else mexico_block(d) if d.get('region') == 'Mexico' else us_from_canada_block(d)
            s = s[:j] + '\n' + blk + s[j:]
    path.write_text(s)
