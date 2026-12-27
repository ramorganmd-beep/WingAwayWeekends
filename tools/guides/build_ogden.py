"""Generate docs/ogden/index.html: Ogden & the Hill Aerospace Museum (KOGD).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Compass Rose Lodge, Table Twenty Five and UTOG Brewing own sites;
Visit Ogden listings (Hearth on 25th, Compass Rose Lodge); search listings for the Hill Aerospace Museum (its own site would not load),
Hilton Garden Inn, Hampton Inn & Suites, Stella's on 25th and Roosters Brewing. Not verified, so left out: museum aircraft list and
distance from the airport, hotel distances to the airport, current Stella's and Roosters hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'ogden', 'name': 'Ogden & the Hill Aerospace Museum', 'state': 'Utah', 'number': 386, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KOGD', 'nm': 1629, 'flight_time': '~11 hr 5 <small>min</small>', 'style': 'Car needed',
    'place': 'Ogden, Utah',
    'description': 'A Utah aviation weekend: land at Ogden-Hinckley with a tower and two FBOs, visit the free Hill Aerospace Museum, then eat and drink on historic 25th Street or stay up in Ogden Valley.',
    'lede': 'A free aerospace museum, mountains and a revived Main Street.',
    'intro': 'Ogden-Hinckley Airport (KOGD) sits about 3 miles southwest of Ogden, with an 8,107-ft runway, a control tower, 100LL and Jet A, and two FBOs. The Hill Aerospace Museum, next to Hill Air Force Base, lists free admission, and downtown Ogden’s Historic 25th Street has restaurants and breweries. Ogden Valley, over the canyon to the east, has a mountain lodge with its own observatory.',
    'pills': ['Aviation museums', 'History', 'Dining'],
    'flight': {
        'title': 'A towered airport with a long runway and two FBOs.',
        'intro': 'KOGD has runway 3/21 at 8,107 by 150 ft of grooved asphalt and runway 17/35 at 5,195 by 100 ft. Field elevation is 4,472 ft. AirNav lists 100LL and Jet A. The tower is listed 0700 to 2000 (118.7); ground is 121.7, ATIS 125.55 and UNICOM 122.95. The FAA data was effective December 24, 2026.',
        'fbos': [
            ['Avflight Ogden', '4282 S 1650 W, Ogden · UNICOM 122.95', '801-627-0040', 'https://www.airnav.com/airport/KOGD'],
            ['Mountain Valley Aviation', 'Fuel and restrooms, per AirNav · UNICOM 122.95', '801-394-3400', 'https://www.airnav.com/airport/KOGD'],
        ],
        'notes': ['AirNav lists a landing fee for aircraft over 12,500 lb. Ask the airport office (801-629-8223) about the fee and your weight.',
                  'AirNav remarks require a traffic pattern altitude of 5,200 ft MSL because of interfacing traffic from Hill Air Force Base. Brief the airspace and check NOTAMs before you fly in.',
                  'The tower is closed outside its listed hours; AirNav says the airport operates its CTAF (118.7) then. Check the current status in the Chart Supplement and NOTAMs.',
                  'The tower and FBO hours, fuel prices and crew car or courtesy car availability change often; call the FBO you plan to use.'],
        'around_title': 'You will want a car.',
        'around': 'The Hill Aerospace Museum, Historic 25th Street and Ogden Valley are each a drive from the airport. Ask Avflight or Mountain Valley about a courtesy car, rental car, taxi or ride share before you land. The museum is outside Hill Air Force Base, by the Roy gate near I-15 exit 338, per its listings, so it does not need a base pass.',
    },
    'stay': {
        'title': 'Downtown hotels, or a mountain lodge up the canyon.',
        'intro': 'Compass Rose Lodge is checked against its own site. The two chain hotels are from travel listings because Hilton’s page would not open. Confirm location, rates and parking before you book.',
        'cards': [
            ('Ogden Valley · Lodge', 'Compass Rose Lodge', 'At 198 South 7400 East in Huntsville, in Ogden Valley rather than in Ogden itself, 385-279-4460. Its site lists rooms, an observatory and First Lift Coffee. Expect a drive from the airport and from 25th Street.', 'https://www.compassroselodge.com/'),
            ('Ogden · Hilton', 'Hilton Garden Inn Ogden', 'Listed at 2271 S Washington Blvd, Ogden, phone 801-399-2000, per travel listings. Check Hilton’s page for amenities and the drive to the airport and downtown.', 'https://www.hilton.com/en/hotels/ogdwbgi-hilton-garden-inn-ogden-ut/'),
            ('Ogden · Hampton', 'Hampton Inn & Suites Ogden', 'Listed at 2401 Washington Blvd, Ogden, phone 801-394-9400, per travel listings, which describe it as connected to the convention center. Confirm details with the hotel.', 'https://www.hilton.com/en/hotels/ogduthx-hampton-suites-ogden/'),
            ('Plan more', 'Visit Ogden', 'The local tourism site lists hotels, bed and breakfasts and vacation rentals. We have not verified other properties.', 'https://www.visitogden.com/'),
        ],
    },
    'eat': {
        'title': 'Historic 25th Street, and a brewery on Grant Avenue.',
        'intro': 'Most of these are on or near Historic 25th Street. Hours change, so check before you go.',
        'cards': [
            ('Modern American · 25th Street', 'Table Twenty Five', 'At 195 25th St, Suite 4, 385-244-1825. Its site lists lunch and dinner seven days a week, with brunch on weekends: 11:30 a.m. to 9 p.m. Monday to Thursday, to 10 p.m. Friday, 10:30 a.m. to 10 p.m. Saturday and 10:30 a.m. to 9 p.m. Sunday.', 'https://www.table25ogden.com/'),
            ('Italian · 25th Street', 'Stella’s on 25th', 'An Italian restaurant on 25th Street. Listings give 225 25th St and (385) 333-4184, but other listings show different street numbers, so confirm the address and current hours by phone.', 'https://www.visitogden.com/directory/stellas'),
            ('Live-fire cooking · 25th Street', 'Hearth on 25th', 'Visit Ogden lists scratch seasonal dishes with a focus on live-fire cooking, a Tuscan wood-burning oven and a chef’s tasting menu, phone (801) 399-0088. Reservations are wise.', 'https://www.visitogden.com/directory/hearth-on-25th/'),
            ('Brewpub · 25th Street', 'Roosters Brewing Company', 'A brewpub at 253 25th St, (801) 627-6171, per listings, which Visit Ogden calls an anchor of the street’s revival. Check hours before you go.', 'https://www.visitogden.com/directory/roosters-brewing-co'),
            ('Brewery · Grant Avenue', 'UTOG Brewing Company', 'At 2331 Grant Ave, (801) 689-3476. Its site takes online reservations and recommends booking ahead.', 'https://utogbrewing.com/'),
        ],
    },
    'explore': {
        'title': 'The museum, 25th Street and the valley.',
        'intro': 'Plan the museum for the morning and 25th Street for the evening.',
        'items': [
            ('Hill Aerospace Museum', 'The museum next to Hill Air Force Base lists free admission, with donations welcome. Listings give Tuesday to Saturday, 9 a.m. to 4 p.m., closed Sunday and Monday and on Thanksgiving, Christmas Eve, Christmas Day and New Year’s Day. Base access is not required: it sits off base by the Roy gate. Its own site would not load for us, so call 801-825-5817 to confirm hours and what is on display.', 'https://www.aerospaceutah.org/', 'Hill Aerospace Museum'),
            ('Historic 25th Street', 'Downtown Ogden’s Historic 25th Street is the dining and nightlife stretch, with the restaurants and brewpubs listed above.', 'https://www.visitogden.com/', 'Visit Ogden'),
            ('Ogden Valley', 'East of Ogden, over Ogden Canyon, lies Ogden Valley and the town of Huntsville, where Compass Rose Lodge is. It is the mountain side of the trip.', 'https://www.compassroselodge.com/', 'Compass Rose Lodge'),
        ],
    },
    'events': {
        'url': 'https://www.visitogden.com/', 'button': 'See Ogden events',
        'cards': [
            ('Tuesday to Saturday', 'Museum days', 'The Hill Aerospace Museum is listed open Tuesday to Saturday, 9 to 4, so plan a weekend trip around Saturday.'),
            ('Winter', 'Ski season', 'Ogden Valley and the mountains around it are ski country in winter; check the forecast and density altitude.'),
            ('Summer', 'Mountain heat', 'Summer afternoons can be hot at 4,472 ft; plan performance accordingly.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Ogden weekend. No bookings or availability confirmed; check hours first.',
        'days': [
            ('SATURDAY', 'Fly in and visit the museum', [
                ('Morning', 'Land at KOGD, fuel and arrange a car.'),
                ('Midday', 'The Hill Aerospace Museum, open 9 to 4 Tuesday to Saturday per listings.'),
                ('Afternoon', 'Check in, then walk Historic 25th Street.'),
                ('Evening', 'Dinner at Table Twenty Five, Stella’s or Hearth, then a beer at Roosters or UTOG.')]),
            ('SUNDAY', 'Ogden Valley and home', [
                ('Morning', 'Breakfast, then a drive up Ogden Valley.'),
                ('Afternoon', 'Fuel and fly home.')]),
        ],
    },
    'know': [
        ('Landing fee', 'AirNav lists a landing fee for aircraft over 12,500 lb.'),
        ('Hill AFB traffic', 'AirNav requires a 5,200 ft MSL pattern altitude because of Hill AFB traffic.'),
        ('Car needed', 'The museum, 25th Street and Ogden Valley are each a drive from the airport.'),
        ('Museum closed', 'The museum is closed Sunday and Monday, per listings.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Aviation museum · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
