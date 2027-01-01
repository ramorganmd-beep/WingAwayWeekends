"""Generate docs/washington-dc/index.html: Washington, DC: Monuments, Museums & Georgetown (KGAI). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from guide_helpers import card  # noqa: E402

GUIDE = {'slug': 'washington-dc',
 'name': 'Washington, DC: Monuments, Museums & Georgetown',
 'state': 'Washington, DC area',
 'number': 526,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KGAI',
 'nm': 340,
 'flight_time': '~2 hr 19 <small>min</small>',
 'style': 'Car needed',
 'place': 'Washington, DC',
 'description': 'The National Mall, the Smithsonian museums, Georgetown and the Potomac waterfront, from Montgomery County Airpark (KGAI) in '
                'Gaithersburg, with a section on flying the DC SFRA.',
 'lede': 'Monuments, museums and Georgetown, with the airspace rules explained.',
 'intro': 'Montgomery County Airpark (KGAI) is a small untowered field about 3 miles northeast of Gaithersburg, Maryland, and the guide assumes a '
          'drive or rideshare into the city. Washington is also one of the most restricted pieces of airspace in the country: every VFR flight to '
          'any airport here is inside the DC Special Flight Rules Area, so read the SFRA section below before you plan the trip. It is a short '
          'flight from Myrtle Beach: the time shown is a great-circle estimate at 147 knots, about 340 nm.',
 'pills': ['Museums', 'History', 'Dining'],
 'flight': {'title': 'A small field inside the DC SFRA.',
            'intro': 'KGAI has one runway, 14/32, at 4,202 x 75 ft and about 539 ft elevation, with no control tower: the CTAF/UNICOM is 123.075, '
                     'AWOS-3PT is 128.275, and Potomac Approach is 128.7. AirNav remarks list clearance delivery on 121.6 and a Potomac Approach '
                     'phone number for clearance. They also say to be alert that SFRA procedures are in effect, that a noise abatement departure '
                     'applies on Runway 32 (jets asked to refrain from takeoffs between 2300 and 0700), that the Runway 32 PAPI is angled off course '
                     'because of a building, and that deer and birds are on and around the airport. DC Metro Aviation Services (301-963-8043) is the '
                     "listed FBO, and its own listing calls the field the closest general aviation airport to the nation's capital. We did not "
                     'verify fuel prices, fees, crew cars or hours: call ahead.',
            'fbo': ['DC Metro Aviation Services', '301-963-8043 · UNICOM 123.075', 'Listed on AirNav', 'https://www.airnav.com/airport/KGAI'],
            'notes': ['SFRA: KGAI is about 20 nm from the DCA VOR/DME by our calculation, so it is inside the DC SFRA. Read <a href="#sfra">the SFRA '
                      'section</a> before you go.',
                      'Runway 14/32 is 4,202 ft by 75 ft with no tower: check your performance numbers and the noise abatement departure.',
                      'AirNav lists deer and birds on and around the field: expect to look for them on landing.'],
            'around_title': 'You will want a car or rideshare.',
            'around': 'AirNav lists the airport 3 miles northeast of Gaithersburg, Maryland. The monuments and museums on the National Mall are a '
                      'drive or rideshare away, and traffic around Washington is heavy. We did not verify courtesy cars, rental desks or transit '
                      'connections, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Washington.',
          'intro': 'Georgetown is quieter and walkable; downtown puts you near the Mall. Ratings and addresses are from Google listings in December '
                   '2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Canal House of Georgetown, a Tribute Portfolio Hotel',
                     '1023 31st St NW, Washington. Google lists it at 4.8 stars from about 284 reviews. 202-937-0011.',
                     'https://www.marriott.com/en-us/hotels/wasgx-canal-house-of-georgetown-a-tribute-portfolio-hotel/overview/'),
                    ('Hotel · 4.7 stars',
                     'Four Seasons Hotel Washington, DC',
                     '2800 Pennsylvania Ave NW, Georgetown. Google lists it at 4.7 stars from about 2,304 reviews. 202-342-0444.',
                     'https://www.fourseasons.com/washington/'),
                    ('Hotel · 4.6 stars',
                     'Fairmont Washington D.C. Georgetown',
                     '2401 M St NW. Google lists it at 4.6 stars from about 2,081 reviews. 202-429-2400.',
                     'https://www.fairmont.com/en/hotels/washington-dc/fairmont-washington.html'),
                    ('Downtown · 4.5 stars',
                     'Riggs Washington DC',
                     '900 F St NW. Google lists it at 4.5 stars from about 943 reviews. 202-638-1800.',
                     'https://www.riggsdc.com/')]},
 'eat': {'title': 'Seafood, a DC institution and French bistros.',
         'intro': 'Washington restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Seafood · 4.9 stars',
                    'Georgetown Seafood',
                    '1211 Potomac St NW. Google lists it at 4.9 stars from about 4,057 reviews. 202-629-4119.',
                    'http://www.georgetownseafood.com/'),
                   ('Cafe · 4.8 stars',
                    'maman',
                    '1353 Wisconsin Ave NW, Georgetown. Google lists it at 4.8 stars from about 6,765 reviews. 202-506-3372.',
                    'https://mamannyc.com/locations/georgetown'),
                   ('French · 4.7 stars',
                    'La Grande Boucherie DC',
                    '699 14th St NW. Google lists it at 4.7 stars from about 7,471 reviews. 771-208-4804.',
                    'https://www.boucherieus.com/'),
                   ('DC classic · 4.6 stars',
                    'Old Ebbitt Grill',
                    '675 15th St NW. Google lists it at 4.6 stars from about 21,112 reviews. 202-347-4800.',
                    'https://www.ebbitt.com/')]},
 'explore': {'title': 'A memorial, two museums and a waterfront.',
             'intro': 'We did not verify hours, tickets, timed-entry rules or security screening, so check before you go.',
             'items': [('Lincoln Memorial',
                        '2 Lincoln Memorial Cir NW; Google lists it at 4.8 stars from about 54,527 reviews.',
                        'https://www.nps.gov/linc/index.htm',
                        'Lincoln Memorial'),
                       ('Smithsonian National Air and Space Museum',
                        '650 Jefferson Dr SW; Google lists it at 4.6 stars from about 50,626 reviews. Check whether timed passes are needed.',
                        'https://airandspace.si.edu/',
                        'National Air and Space Museum'),
                       ('National Gallery of Art',
                        'Constitution Ave NW; Google lists it at 4.8 stars from about 21,070 reviews.',
                        'https://www.nga.gov/',
                        'National Gallery of Art'),
                       ('Georgetown Waterfront Park',
                        '3303 Water St NW; Google lists it at 4.7 stars from about 7,729 reviews.',
                        'https://www.nps.gov/places/georgetown-waterfront-park.htm',
                        'Georgetown Waterfront Park')]},
 'events': {'url': 'https://www.nps.gov/nationalmall/index.htm',
            'button': 'See the National Mall',
            'cards': [('Spring', 'Cherry blossoms', 'Spring is busy around the Tidal Basin; check the bloom forecast and book early.'),
                      ('Summer', 'Hot and humid', 'Plan early mornings and indoor museums.'),
                      ('Fall', 'Comfortable', 'Fall is comfortable for walking the Mall; not verified.')]},
 'itinerary': {'intro': 'A sample Washington weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The Mall',
                         [('Morning', 'Fly in to KGAI (after filing your DC SFRA flight plan) and head to the National Mall.'),
                          ('Afternoon', 'The Lincoln Memorial and the National Air and Space Museum.'),
                          ('Evening', 'Dinner in Georgetown.')]),
                        ('SUNDAY',
                         'Museums and the waterfront',
                         [('Morning', 'The National Gallery of Art.'),
                          ('Afternoon', 'Georgetown Waterfront Park, then back to Gaithersburg before you fly home.')])]},
 'know': [('Airport', 'KGAI is a small untowered field about 20 nm from the DCA VOR.'),
          ('SFRA', 'Every VFR flight here needs a DC SFRA flight plan and a discrete code.'),
          ('Car', 'Car or rideshare needed; traffic is heavy.'),
          ('Other guides', 'See Manassas, Alexandria & Northern Virginia, Annapolis, Frederick and Virginia Hunt Country.')]}

SFRA_LINKS = {'reg335': 'https://www.law.cornell.edu/cfr/text/14/93.335', 'reg339': 'https://www.law.cornell.edu/cfr/text/14/93.339', 'kneeboard': 'https://www.faasafety.gov/files/gslac/courses/content/405/1310/200115%20Kneeboard%20-%20DC%20SFRA%20Checklist.pdf', 'aopa': 'https://www.aopa.org/news-and-media/all-news/2022/february/07/flying-in-the-washington-dc-frz', 'course': 'https://www.faasafety.gov/gslac/ALC/courseLanding.aspx?cID=405'}
def ext_a(u,txt): return '<a href="%s" target="_blank" rel="noopener">%s</a>'%(u,txt)
def sfra_section():
    L=SFRA_LINKS
    cards=[
     ('The airspace','A circle about 30 nm around DCA','The Washington, DC Special Flight Rules Area (SFRA) runs from the surface up to, but not including, FL 180, in a circle about 30 nautical miles in radius around the DCA VOR/DME ('+ext_a(L['reg335'],'14 CFR 93.335')+' defines it). The Flight Restricted Zone (FRZ) is the tighter inner area, about 15 NM at its widest. The FRZ is inside the SFRA, so every FRZ rule is on top of the SFRA rules.'),
     ('Before you go (VFR)','What you need','From '+ext_a(L['reg339'],'14 CFR 93.339')+' and the '+ext_a(L['kneeboard'],'FAA Safety Team kneeboard (January 2020 revision)')+': an operable two-way radio; a transponder with altitude reporting (Mode C); a DC SFRA flight plan, which is separate from a normal VFR flight plan; and a discrete transponder code from ATC. Never squawk 1200 inside the SFRA. VFR speed is limited to 180 knots indicated inside the SFRA (230 between 30 and 60 NM from DCA). Stay out of the Class B unless ATC explicitly clears you in.'),
     ('Gates','Entry and exit gates','The kneeboard lists filing gates named WOOLY, PALEO, WHINO, GRUBY, BRV, FLUKY, JASEN and LUCKE around the ring, each covering a range of radials from DCA, with its own Potomac frequency and visual checkpoints. You file your flight plan for the gate nearest your route, and ATC gives you a code and frequency before you enter. Get the current gate frequencies from a fresh chart or the kneeboard, not from this page. It also lists special procedures for Leesburg (JYO) and a few small fringe airports.'),
     ('Training','The online course','The FAA Safety Team offers a free online '+ext_a(L['course'],'DC SFRA course')+' at faasafety.gov. AOPA describes it as required before flying within 60 nautical miles of the DCA VOR; check the current rule before you go, because the requirement has changed over the years.'),
     ('The FRZ','Three small airports inside it','College Park, Potomac Airfield and Washington Executive/Hyde Field sit inside the FRZ (the &ldquo;Maryland Three&rdquo;). AOPA ('+ext_a(L['aopa'],'2022 article')+') describes a security course, a PIN application, fingerprinting and a background check before you can land there. None of our Washington guides uses those airports.'),
     ('If something goes wrong','Lost radio, lost transponder, intercept','The kneeboard says: if you cannot transmit the assigned code, contact ATC and follow instructions, and if you cannot contact ATC leave the SFRA by the most direct lateral route. If you lose communications, squawk 7600 and exit by the most direct route, or return to your departure point if it is closer. If you are intercepted, follow the intercepting aircraft, monitor 121.5, and squawk 7700 unless told otherwise.')]
    body='<div id="sfra" style="margin-top:40px"><div class="section-head"><div><span class="eyebrow">Read first / The DC SFRA</span><h2>Flying into Washington: the SFRA, in plain English.</h2></div><p>Every VFR flight to an airport near Washington is inside a special airspace with its own rules. This is a summary from public sources, not a substitute for the FAA course, the current NOTAM and a current chart.</p></div><div class="grid three">'
    body+=''.join(card(t,n_,b) for t,n_,b in cards)+'</div>'
    body+='<p class="note">We did not verify the list of prohibited operations inside the SFRA (such as flight training or aerobatics), current TFRs, or the current gate frequencies. The regulation text is in Part 93 Subpart V; the kneeboard cited above is a January 2020 revision and may have changed. Always check NOTAMs. Sources: '+ext_a(L['reg335'],'14 CFR 93.335')+', '+ext_a(L['reg339'],'93.339')+', '+ext_a(L['kneeboard'],'FAA Safety Team kneeboard')+', '+ext_a(L['aopa'],'AOPA, Flying in the Washington DC FRZ')+'.</p></div>'
    return body

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    _h = open(sys.argv[1]).read().replace('</section>\n<section id="stay">', sfra_section() + '</section>\n<section id="stay">', 1)
    open(sys.argv[1], 'w').write(_h)
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Monuments, museums and Georgetown · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
