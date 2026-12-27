"""Generate docs/kalamazoo/index.html: Kalamazoo & the Air Zoo (KAZO).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Kalamazoo/Battle Creek International's own FBO page (flyazo.com);
the Air Zoo's own site (hours, admission, Kitty Hawk Cafe, address). Not verified, so left out: named hotels (only booking sites loaded),
the airport restaurant's current name, Duncan's own page details, rental car counters, other local restaurants.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'kalamazoo', 'name': 'Kalamazoo & the Air Zoo', 'state': 'Michigan', 'number': 383, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KAZO', 'nm': 601, 'flight_time': '~4 hr 5 <small>min</small>', 'style': 'Car needed',
    'place': 'Kalamazoo, Michigan',
    'description': 'A Michigan aviation day or weekend: land at Kalamazoo/Battle Creek International with Duncan Aviation on the field, then visit the Air Zoo, a Smithsonian-affiliated aerospace museum with historic aircraft, flight simulators and a restoration center just south of the airport.',
    'lede': 'A Smithsonian-affiliated aviation museum next to the field.',
    'intro': 'The Air Zoo in Portage is a Smithsonian-affiliated aerospace and science museum with more than 100 air and space artifacts, indoor rides and full-motion flight simulators, and its Flight Innovation Center is just south of Kalamazoo/Battle Creek International (KAZO). The airport is towered, with a 6,952-ft runway, 100LL and Jet A and Duncan Aviation on the field, so it works as an easy museum day trip from the Great Lakes or a longer weekend from farther away.',
    'pills': ['Aviation museums', 'Family friendly', 'History'],
    'flight': {
        'title': 'A towered airport with a long runway and a full-service FBO.',
        'intro': 'KAZO has a control tower, runway 17/35 at 6,952 by 150 ft of grooved asphalt, and two shorter runways (5/23 at 3,438 by 100 ft and 9/27 at 2,800 by 60 ft). Field elevation is 874 ft. AirNav lists 100LL and Jet A. The FAA data was effective December 24, 2026. The CTAF is 118.3 when the tower is closed.',
        'fbo': ['Duncan Aviation', '5605 Portage Rd, Kalamazoo, MI', '269-343-2548', 'https://www.airnav.com/airport/KAZO'],
        'notes': ['The airport’s own FBO page lists Duncan Aviation as open daily from 4 a.m. to 11 p.m. with fuel and a customer shuttle. AirNav and other listings also mention a courtesy car and a rental car; confirm what is available when you call.',
                  'Kalamazoo Pilots Association offers 24-hour self-service 100LL, per the airport (269-330-7354). Ask them about access before you rely on it.',
                  'AirNav lists a landing fee for general aviation aircraft with a maximum landing weight of 8,000 lb or more. Check the fee and your weight with the airport office (269-388-3668).',
                  'AirNav remarks mention a waterfowl roosting area about 5,500 ft from the approach end of runway 35, and birds on and near the airport.'],
        'around_title': 'You will want a car.',
        'around': 'The Air Zoo’s Flight Innovation Center is at 6151 Portage Rd, just south of the airport, off I-94 exit 78, but it is not a walk from the FBOs. Ask Duncan about a courtesy car or shuttle, a rental car, or a taxi or ride share. The Flight Discovery Center is a separate building at 3101 E Milham Rd, and the Air Zoo runs an electric shuttle between its two buildings.',
    },
    'stay': {
        'title': 'Historic inns, hotels near the airport and downtown.',
        'intro': 'The two inns below are checked against their own sites; for the chains, addresses come from travel listings because their own pages would not open. Confirm location, rates and parking before you book.',
        'cards': [
            ('Bed & breakfast · Downtown', 'The Kalamazoo House', 'At 447 West South St, 269-382-0880. Its site lists 10 guest rooms and suites, a complimentary two-course breakfast and free parking, close to downtown and Western Michigan University.', 'https://www.thekalamazoohouse.com/'),
            ('Historic inn · Castle', 'Henderson Castle', 'At 100 Monroe St, 269-344-1827. A bed and breakfast with an on-site chophouse restaurant, a day spa and a rooftop hot tub, per its site. Dinner needs a reservation.', 'https://www.hendersoncastle.com/'),
            ('East Kalamazoo · Hilton', 'Tru by Hilton Kalamazoo', 'A Tru by Hilton listed at 5185 E Cork St, Kalamazoo, near I-94 and Sprinkle Rd, phone 269-492-1500, per travel listings. Check Hilton’s page for the address, amenities and distance to the airport and the Air Zoo.', 'https://www.hilton.com/en/hotels/azohkru-tru-kalamazoo'),
            ('Downtown · Radisson', 'Radisson Plaza Hotel at Kalamazoo Center', 'A Radisson in downtown Kalamazoo, listed at 100 W Michigan Ave. It is a drive from the airport and the Air Zoo. If you want a Radisson nearer the field, travel sites also list a Country Inn & Suites by Radisson at 1912 E Kilgore Rd in Portage.', 'https://www.choicehotels.com/MI608'),
            ('Near the airport', 'Airport-area hotels', 'The airport’s own site has a hotels search for Kalamazoo/Battle Creek International. Look near I-94 exit 78 for the shortest drive to the Air Zoo.', 'https://flymyairport.flyazo.com/from/AZO/hotels'),
            ('Plan more', 'Discover Kalamazoo', 'The local tourism site lists lodging, restaurants and things to do. We have not verified specific properties.', 'https://www.discoverkalamazoo.com/'),
        ],
    },
    'eat': {
        'title': 'A museum café, then explore Kalamazoo.',
        'intro': 'We verified only the Air Zoo’s own café. Check hours before you go.',
        'cards': [
            ('Lunch · At the Air Zoo', 'Kitty Hawk Café', 'The museum’s café serves snacks, grab-and-go meals, soups and made-to-order items. Its site lists hours of 11 a.m. to 4 p.m. Monday to Saturday and noon to 4 p.m. Sunday, with a few holiday closures, and says it carries some local Kalamazoo favorites.', 'https://www.airzoo.org/kitty-hawk-cafe/'),
            ('Plan more', 'Discover Kalamazoo', 'For dinner and local restaurants near your hotel, start with the local tourism site.', 'https://www.discoverkalamazoo.com/'),
        ],
    },
    'explore': {
        'title': 'The Air Zoo, and what to see inside.',
        'intro': 'Plan most of a day. The museum has two buildings.',
        'items': [
            ('Air Zoo', 'A Smithsonian-affiliated aerospace and science museum. Its site lists general admission for exhibits, interactive experiences, indoor amusement rides and full-motion flight simulators. In December 2026 its site listed adult admission at $19.50, seniors $16.50 and ages 5 to 17 at $17.50, with children 0 to 4 free and free parking. Confirm current prices.', 'https://www.airzoo.org/plan-your-visit/', 'Air Zoo'),
            ('Flight Discovery Center', 'The second building, at 3101 E Milham Rd, includes the museum’s restoration center, which the Air Zoo calls world-renowned, plus more aircraft and exhibits. Its hours are shorter than the main building: Monday to Thursday 9 to 5, Friday and Saturday 11 to 5, Sunday noon to 5.', 'https://www.airzoo.org/faq/', 'Air Zoo'),
            ('Hours and closures', 'The Air Zoo lists Monday to Saturday 9 to 5 and Sunday noon to 5 at the Flight Innovation Center. It is closed on Thanksgiving and Christmas and closes early at 3 p.m. on December 24. I-94 construction near the Portage Rd exit may cause detours, per the museum.', 'https://www.airzoo.org/', 'Air Zoo'),
        ],
    },
    'events': {
        'url': 'https://www.airzoo.org/plan-your-visit/', 'button': 'Plan your Air Zoo visit',
        'cards': [
            ('Daily', 'Open seven days', 'Open Monday to Saturday 9 to 5 and Sunday noon to 5, except Thanksgiving and Christmas.'),
            ('Any time', 'Sensory Friendly Sundays', 'The Air Zoo lists sensory-friendly programs; check its site for dates.'),
            ('Summer to fall', 'Great Lakes weather', 'Summer is the easiest flying; winter can mean ice and snow, so check the forecast.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Air Zoo day. No bookings or availability confirmed; check hours and fees first.',
        'days': [
            ('SATURDAY', 'Fly in and visit the Air Zoo', [
                ('Morning', 'Land at KAZO, fuel at Duncan and pick up a car.'),
                ('Midday', 'The Flight Innovation Center and lunch at the Kitty Hawk Café.'),
                ('Afternoon', 'Ride the shuttle to the Flight Discovery Center and see the restoration center.'),
                ('Evening', 'Check in near exit 78 and have dinner in Kalamazoo.')]),
            ('SUNDAY', 'Downtown and home', [
                ('Morning', 'Breakfast, then more time at the museum if you want it.'),
                ('Afternoon', 'Fuel and fly home.')]),
        ],
    },
    'know': [
        ('Landing fee', 'AirNav lists a general aviation landing fee for aircraft with a maximum landing weight of 8,000 lb or more.'),
        ('Car needed', 'The Air Zoo is close to the field but not walkable; ask Duncan about a courtesy car or shuttle.'),
        ('Two buildings', 'The Flight Discovery Center has different hours and the restoration center; check both.'),
        ('Birds', 'A waterfowl roosting area lies near the approach end of runway 35.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Aviation museum · A day or one night').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A day or one night ')
    open(sys.argv[1], 'w').write(t)
