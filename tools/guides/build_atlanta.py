"""Generate docs/atlanta/index.html: Atlanta: Buckhead & Midtown (KPDK). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'atlanta',
 'name': 'Atlanta: Buckhead & Midtown',
 'state': 'Georgia',
 'number': 508,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KPDK',
 'nm': 268,
 'flight_time': '~1 hr 50 <small>min</small>',
 'style': 'Car needed',
 'place': 'Atlanta, Georgia',
 'description': 'Atlanta from DeKalb-Peachtree (KPDK): Buckhead, Midtown, Piedmont Park, the High Museum and the Botanical Garden, plus which '
                'airport to use for the rest of the metro area.',
 'lede': "Fly into Peachtree-DeKalb and skip the world's busiest airline airport.",
 'intro': "Atlanta has one huge airline airport and a ring of general aviation fields around it. We don't cover Hartsfield-Jackson (KATL), which "
          'sits under Class B airspace and handles airline traffic; the fields below are easier for a piston airplane. DeKalb-Peachtree (KPDK), '
          'about eight miles northeast of downtown, is the best all-round choice for Buckhead, Midtown and the Perimeter area. Going somewhere else '
          'in the metro area? Pick the airport closest to where you are headed: our Other airports card and the guides for Downtown & Westside, '
          'Marietta & Kennesaw, and Gwinnett cover the rest.',
 'pills': ['Museums', 'Parks', 'Dining'],
 'flight': {'title': 'Three FBOs and a tower on a busy field.',
            'intro': 'DeKalb-Peachtree (KPDK) has a 6,001 x 100 ft runway and two shorter ones (3,968 and 3,746 ft). Peachtree Tower is 120.9 '
                     '(127.2 secondary), Ground 121.6 and ATIS 128.4. An electronic flight bag app lists the tower as open 0630-2300 Monday to '
                     'Friday and 0700-2300 Saturday and Sunday, and Peachtree Clearance Delivery on 125.2 while the tower is open; when it is '
                     'closed, clearance is on 120.9. Confirm the hours and the time zone in the Chart Supplement before you go. AirNav lists a '
                     'landing fee (see pdkairport.org for fees and exemptions). Atlantic Aviation, Signature Aviation and Aero Center Atlanta are all '
                     'listed as open 24 hours. Aero Center Atlanta lists crew cars, rental cars, catering and Wi-Fi, and Signature lists crew cars '
                     'and Wi-Fi; call ahead to confirm availability. Origin Aviation lists self-serve avgas. We did not verify fuel prices.',
            'fbo': ['Atlantic Aviation',
                    '770-454-5000 · UNICOM 122.95',
                    'Also listed: Signature 770-452-0010, Aero Center Atlanta 770-458-9851 (crew cars and rental cars listed)',
                    'https://www.airnav.com/airport/KPDK'],
            'notes': ['Which airport? Buckhead, Midtown, Piedmont Park, Perimeter and the Botanical Garden: KPDK. Downtown, the Aquarium and '
                      'Mercedes-Benz Stadium: KFTY (Downtown & Westside guide). Marietta, Kennesaw Mountain and Truist Park: KRYY. Suwanee, Duluth '
                      'and Lawrenceville: KLZU.',
                      'Atlanta Class B and the airline corridors are close: brief the airspace and the tower procedures before you launch.',
                      'The tower is not open around the clock (listed 0630-2300 weekdays, 0700-2300 weekends): confirm hours and the CTAF procedures.'],
            'around_title': 'Plan on a car or rideshare.',
            'around': 'AirNav lists the airport about eight miles northeast of Atlanta. Buckhead and Midtown are a short drive; MARTA rail is also '
                      'an option for some trips, but we did not verify a station close to the airport. Aero Center Atlanta lists crew cars and rental cars; ask the '
                      'FBO about either.'},
 'stay': {'title': 'Where to stay in Buckhead and Midtown.',
          'intro': 'Buckhead is closest to the airport; Midtown is next to the museums and Piedmont Park. Ratings and addresses are from Google '
                   'listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Waldorf Astoria Atlanta Buckhead',
                     '3376 Peachtree Rd NE. Google lists it at 4.6 stars from about 1,716 reviews. 404-995-7500.',
                     'https://www.hilton.com/en/hotels/atlwawa-waldorf-astoria-atlanta-buckhead/'),
                    ('Hotel · 4.4 stars',
                     'Hyatt Centric Buckhead Atlanta',
                     '3301 Lenox Pkwy NE. Google lists it at 4.4 stars from about 719 reviews. 470-391-1234.',
                     'https://www.hyatt.com/hyatt-centric/en-US/atlct-hyatt-centric-buckhead-atlanta'),
                    ('Hotel · 4.2 stars',
                     'Hampton Inn & Suites Atlanta Buckhead Place',
                     '3312 Piedmont Rd NE. Google lists it at 4.2 stars from about 1,169 reviews. 404-816-7309.',
                     'https://www.hilton.com/en/hotels/atlbphx-hampton-suites-atlanta-buckhead-place/'),
                    ('Boutique · 4.2 stars',
                     'Hotel Granada',
                     '1302 W Peachtree St NW, in Midtown. Google lists it at 4.2 stars from about 288 reviews. 404-737-3030.',
                     'https://granadaatlanta.com/')]},
 'eat': {'title': 'Canoe, Mediterranean and Southern cooking.',
         'intro': 'Canoe, in nearby Vinings, is our pick; the rest are Buckhead restaurants with the best Google ratings among those with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Our pick · 4.6 stars',
                    'Canoe',
                    '4199 Paces Ferry Rd SE, in the Vinings area northwest of Buckhead, about 9 miles west of KPDK in a straight line. Google lists it at 4.6 stars from about 5,360 reviews. 770-432-2663.',
                    'https://canoeatl.com/'),
                   ('Mediterranean · 4.9 stars',
                    'Delbar - Buckhead',
                    '3060 Peachtree Rd Ste R-160. Google lists it at 4.9 stars from about 4,925 reviews. 404-738-9302.',
                    'https://www.delbaratl.com/'),
                   ('Restaurant · 4.9 stars',
                    'Aviva by Kameel Buckhead',
                    '3330 Piedmont Rd NE Ste 26. Google lists it at 4.9 stars from about 790 reviews. 470-822-5581.',
                    'https://www.avivabykameel.com/'),
                   ('Southern · 4.8 stars',
                    'The Southern Gentleman',
                    '3035 Peachtree Rd NE. Google lists it at 4.8 stars from about 5,907 reviews. 404-939-9845.',
                    'http://www.thesoutherngentlemanatl.com/'),
                   ('Spanish · 4.8 stars',
                    'The Iberian Pig',
                    'Buckhead. Google lists it at 4.8 stars from about 2,789 reviews. 404-994-4990.',
                    'https://www.iberianpig.com/')]},
 'explore': {'title': 'Museums, a big park and a garden.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('Piedmont Park',
                        'A large park in Midtown with skyline views; Google lists it at 4.8 stars from about 18,208 reviews.',
                        'https://piedmontpark.org/',
                        'Piedmont Park'),
                       ('High Museum of Art',
                        'At the Woodruff Arts Center, 1280 Peachtree St NE; Google lists it at 4.7 stars from about 6,308 reviews.',
                        'https://www.high.org/',
                        'High Museum of Art'),
                       ('Atlanta Botanical Garden',
                        '1345 Piedmont Ave NE; Google lists it at 4.7 stars from about 23,683 reviews.',
                        'https://www.atlantabg.org/',
                        'Atlanta Botanical Garden'),
                       ('Fox Theatre',
                        'A historic theater at 660 Peachtree St NE; Google lists it at 4.7 stars from about 11,622 reviews. Check the show calendar.',
                        'https://www.foxtheatre.org/',
                        'Fox Theatre')]},
 'events': {'url': 'https://www.foxtheatre.org/',
            'button': 'See the Fox Theatre calendar',
            'cards': [('Spring', 'Gardens in bloom', 'Piedmont Park and the Botanical Garden are popular in spring; confirm what is open.'),
                      ('Fall', 'Mild weather', 'A comfortable season for the parks and patios.'),
                      ('Year round', 'Shows', 'Check the Fox and Woodruff Arts Center calendars.')]},
 'itinerary': {'intro': 'A sample Atlanta weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Midtown',
                         [('Morning', 'Fly in to KPDK and take a car or rideshare to Midtown.'),
                          ('Afternoon', 'High Museum, then Piedmont Park.'),
                          ('Evening', 'Dinner in Buckhead at Delbar or The Southern Gentleman.')]),
                        ('SUNDAY', 'Garden and home', [('Morning', 'Atlanta Botanical Garden.'), ('Afternoon', 'Back to KPDK and fly home.')])]},
 'know': [('Airport', 'KPDK is the main airport for this guide; see the Other airports card for the rest of the metro area.'),
          ('Airspace', 'Atlanta Class B is close: brief it.'),
          ('Car', 'Car or rideshare needed.'),
          ('Season', 'Spring and fall are the most comfortable.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Buckhead, museums and the metro airports · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
