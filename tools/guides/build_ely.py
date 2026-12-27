"""Generate docs/ely/index.html: Ely & the Boundary Waters (KELO).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Recreation.gov's Boundary Waters permit page;
the International Wolf Center's own site; Grand Ely Lodge's and Stay Inn Ely's own sites; Ely's chamber of commerce site.
Not verified, so left out: Adventure Inn beyond travel listings, restaurants other than Grand Ely Lodge's, outfitters, summer wolf-center hours,
rental cars, rides, the Bear Center and Dorothy Molter Museum (their sites did not load).
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'ely', 'name': 'Ely & the Boundary Waters', 'state': 'Minnesota', 'number': 385, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KELO', 'nm': 1029, 'flight_time': '~6 hr 59 <small>min</small>', 'style': 'Car needed',
    'place': 'Ely, Minnesota',
    'description': 'A north-woods fly-in: land at Ely Municipal, four miles from town, then paddle the Boundary Waters Canoe Area Wilderness, visit the International Wolf Center and stay at a lakeside lodge or a restored downtown inn.',
    'lede': 'The gateway to a million-acre canoe wilderness.',
    'intro': 'Ely, Minnesota is the main gateway to the Boundary Waters Canoe Area Wilderness, more than a million acres of lakes and forest in the Superior National Forest. Ely Municipal (KELO) has a 5,596-ft runway with 100LL and Jet A, but no tower and no FBO, so plan to arrange your own ride into town. It is a long flight from the Southeast, so most pilots will fly in for several days in summer or early fall.',
    'pills': ['Outdoors', 'Lake', 'Scenic views'],
    'flight': {
        'title': 'A small city airport with fuel but no FBO.',
        'intro': 'KELO has no control tower and one runway, 12/30, 5,596 by 100 ft of asphalt in good condition, at 1,456 ft elevation. AirNav lists 100LL and Jet A, hangars and tiedowns, and no maintenance. The airport is attended from 0800 to 1700, and after hours AirNav says to call 218-343-8774. The CTAF is 122.8 and the AWOS-3PT is 132.025. The data was effective December 24, 2026.',
        'fbo': ['Ely Municipal Airport', '1583 Highway 1, Ely, MN (city airport office)', '218-365-5600', 'https://www.airnav.com/airport/KELO'],
        'notes': ['AirNav lists no FBO, only the city airport itself. Call before you go about fuel, after-hours service and tiedowns.',
                  'The airport has no tower. Use the CTAF and check the AWOS before you land. Minneapolis Center handles clearances at 651-463-5588, per AirNav.',
                  'Summer thunderstorms, wildfire smoke and winter ice are all possible. Allow weather days in the schedule.'],
        'around_title': 'Arrange a ride before you land.',
        'around': 'The airport is about four miles south of Ely. We could not confirm a rental car, a courtesy car or a taxi at the field. Ask your lodge or outfitter about a pickup, and book anything else ahead.',
    },
    'stay': {
        'title': 'A lodge, a restored inn or an in-town motel.',
        'intro': 'Confirm rates, pet policies and parking before you book.',
        'cards': [
            ('Lodge · Lakeside resort', 'Grand Ely Lodge', 'At 400 N Pioneer Rd, 218-365-6565. Its site lists an indoor heated pool and sauna, the Evergreen Restaurant, the Antlers Lounge, a game room and a marina shop.', 'https://grandelylodge.com/'),
            ('Boutique inn · Downtown', 'Stay Inn Ely', 'At 112 W Sheridan St, 218-365-6010. Five renovated suites in a historic building, with Wi-Fi included, a shared kitchen and a fireplace sitting room per its site. Some suites are pet friendly, and the inn is smoke free.', 'https://www.stayinnely.com/'),
            ('Motel · East Sheridan St', 'Adventure Inn', 'Travel listings give 1145 E Sheridan St. We could not open the inn’s own site, so confirm the address, rooms and rates when you call.', 'https://www.ely.org/lodging/'),
        ],
    },
    'eat': {
        'title': 'Breakfast, a brewpub and dinner downtown.',
        'intro': 'Addresses and phones come from the Ely chamber of commerce and each place’s site where it loaded. Check hours before you go.',
        'cards': [
            ('Breakfast · Downtown', 'Britton’s Café', 'A café at 5 E Chapman St, 218-365-3195, listed by the Ely chamber of commerce. Its own site did not load, so call for hours.', 'https://www.ely.org/food-drink/'),
            ('Brewpub · Downtown', 'Boathouse Brewpub & Restaurant', 'At 47 E Sheridan St, 218-365-4301. Its site lists hours of 11 a.m. to 9 p.m. daily, in-house beers and growlers, and says its space was renovated in May 2026.', 'https://www.boathousebrewpub.com/'),
            ('Dinner · Downtown', 'Insula Restaurant', 'At 145 E Sheridan St, 218-365-4855, listed by the Ely chamber of commerce. Its own site did not load, so confirm hours and the menu.', 'https://www.insularestaurant.com/'),
            ('Dinner · Grand Ely Lodge', 'Evergreen Restaurant', 'The lodge’s restaurant, 218-365-6875, with the Antlers Lounge beside it. Confirm hours and reservations with the lodge.', 'https://grandelylodge.com/'),
            ('Plan more', 'Ely Chamber of Commerce', 'The chamber’s site lists lodging, restaurants, outfitters and events.', 'https://www.ely.org/'),
        ],
    },
    'explore': {
        'title': 'Paddle, then meet the wolves.',
        'intro': 'The Boundary Waters need planning. Permits are the first step, and an outfitter can handle gear, shuttles and permits.',
        'items': [
            ('Boundary Waters Canoe Area Wilderness', 'Recreation.gov says that from May 1 to September 30 overnight paddle, motor or hiking trips, and motorized day trips, need a quota permit reserved through Recreation.gov, and that walk-in permits may be available at an issuing station on the entry day or the day before. From October 1 to April 30, self-issued permits are required for all visitors, from kiosks at entry points and Forest Service offices. Reserve early for summer.', 'https://www.recreation.gov/permits/233396', 'Recreation.gov'),
            ('International Wolf Center', 'At 1396 Highway 169, with exhibits and live wolves. Its site lists winter hours of 10 a.m. to 5 p.m. on Fridays and Saturdays and 10 a.m. to 2 p.m. on Sundays from October 19, 2026 to May 27, 2027, with closures around Thanksgiving and Christmas weekends. We did not verify summer hours.', 'https://www.wolf.org/', 'International Wolf Center'),
            ('Piragis Northwoods Company', 'A full-service canoe outfitter and shop at 105 N Central Ave, toll-free 800-223-6565 or 218-365-6745. Its site lists canoe rental, full and partial outfitting, permits, guided trips, and fly-in trips, shuttles and tows, and says it is open seven days a week (9 to 5, Sundays 10 to 4). Hours may change by season.', 'https://piragis.com/', 'Piragis Northwoods Company'),
            ('Voyageur North Outfitters', 'A full-service outfitter and resort at 1829 E Sheridan St, 218-365-3251, specializing in Boundary Waters and Quetico canoe trips. Its site lists summer hours of 5 a.m. to 10 p.m. (May 15 to Aug 30), fall by phone and weekday winter hours of 9 to 4.', 'https://www.vnorth.com/', 'Voyageur North Outfitters'),
            ('More in Ely', 'The chamber of commerce site lists other outfitters, tours, fishing, hiking and winter activities. Confirm what is included before you book.', 'https://www.ely.org/', 'Ely Chamber of Commerce'),
        ],
    },
    'events': {
        'url': 'https://www.ely.org/', 'button': 'See what’s on in Ely',
        'cards': [
            ('May to September', 'Quota permits', 'Peak paddling season: reserve a permit well ahead.'),
            ('October to April', 'Self-issued permits', 'Free self-issued permits at entry points and Forest Service offices, for all visitors.'),
            ('Winter', 'Wolf Center hours', 'Shorter hours on Fridays, Saturdays and Sundays; check closures.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample long weekend. No bookings or availability confirmed; check permits and hours first.',
        'days': [
            ('FRIDAY', 'Fly in', [
                ('Afternoon', 'Land at KELO before the 1700 attendant cut-off, arrange your ride and check in.'),
                ('Evening', 'Dinner at the lodge and an early night.')]),
            ('SATURDAY', 'Paddle', [
                ('Morning', 'Pick up your permit and gear, then paddle a day trip or start an overnight.'),
                ('Evening', 'Back in Ely for dinner, or camp.')]),
            ('SUNDAY', 'The Wolf Center and home', [
                ('Morning', 'The International Wolf Center (check Sunday hours).'),
                ('Afternoon', 'Fuel and fly home.')]),
        ],
    },
    'know': [
        ('No FBO', 'The airport is attended 0800 to 1700; after hours call 218-343-8774 (per AirNav).'),
        ('No tower', 'Use the CTAF, 122.8, and check the AWOS-3PT, 132.025.'),
        ('Permits', 'A permit is required to enter the Boundary Waters; reserve through Recreation.gov for May to September.'),
        ('Ride', 'We could not confirm a rental car or taxi; arrange transport ahead.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Outdoors · Three nights').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>Three nights ')
    open(sys.argv[1], 'w').write(t)
