"""Generate docs/tupelo/index.html: Tupelo, Elvis's Birthplace & the Natchez Trace (KTUP).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Tupelo Aviation phone from airport directories; the Elvis Presley Birthplace
site hours as reported in search results (admission not verified). Hotel and restaurant ratings, addresses and phones come from Google Places listings
(Dec 2026). Not verified, so left out: FBO hours, fuel prices, Birthplace admission, Natchez Trace Parkway details, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'tupelo', 'name': 'Tupelo, Elvis’s Birthplace & the Natchez Trace', 'state': 'Mississippi', 'number': 401, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KTUP', 'nm': 491, 'flight_time': '~3 hr 20 <small>min</small>', 'style': 'Car needed',
    'place': 'Tupelo, Mississippi',
    'description': 'Elvis Presley’s birthplace and museum, a historic downtown hotel and a 7,150-ft towered runway: a short northern Mississippi weekend from Myrtle Beach.',
    'lede': 'Elvis’s first home, a historic hotel and downtown dinners.',
    'intro': 'Tupelo, in northeast Mississippi, is the closest of our three new Mississippi guides at about 490 nm from Myrtle Beach. Tupelo Regional (KTUP) is a towered airport with a 7,150-ft runway, an ILS and Tupelo Aviation on the field. Elvis Presley was born here, and the Birthplace and museum are the main draw, with a restored downtown hotel and well-rated restaurants nearby.',
    'pills': ['History', 'Dining', 'Stays'],
    'flight': {
        'title': 'A towered airport with a long runway.',
        'intro': 'KTUP has a control tower: tower 118.775 and ground 121.825, both listed 0600 to 2200, with Memphis Center handling approach. Field elevation is about 343 ft. The single runway, 18/36, is 7,150 by 150 ft of grooved asphalt in excellent condition, with an ILS to runway 36 and a MALSR. AirNav lists 100LL and Jet A, attendance 0600 to 2200, fuel 24 hours by credit card, and airframe and powerplant service. The FAA data was effective December 24, 2026.',
        'fbo': ['Tupelo Aviation', 'Fuel, ground handling and hangars, per airport directories', '662-823-4359', 'https://www.airnav.com/airport/KTUP'],
        'notes': ['AirNav’s remarks caution about helicopter operations at all hours about 700 ft AGL east of the runway; contact the CTAF for advisories.',
                  'For clearance when the tower is closed, AirNav says to call Memphis Center at 901-368-8453 or 8449.',
                  'The airport manager is at 662-841-6570.',
                  'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
        'around_title': 'You will want a car.',
        'around': 'The Birthplace and downtown are each a drive from the airport. Ask Tupelo Aviation about a courtesy car, or plan on a rental car or a ride share.',
    },
    'stay': {
        'title': 'A restored downtown hotel and highly rated chains.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
        'cards': [
            ('Downtown · 4.6 stars', 'Hotel Tupelo', '314 E Main St, 662-362-6200. Google lists it at 4.6 stars from about 302 reviews.', 'https://www.hoteltupelo.com/'),
            ('IHG · 4.5 stars', 'Holiday Inn & Suites Tupelo North', '923 N Gloster St, 662-269-0096. Google lists it at 4.5 stars from about 1,060 reviews.', None),
            ('IHG · 4.5 stars', 'Holiday Inn Express & Suites Tupelo', '1612 McClure Cove, 662-620-8184. Google lists it at 4.5 stars from about 651 reviews.', None),
            ('Hilton · 4.5 stars', 'Home2 Suites by Hilton Tupelo', '1005 Landmark Blvd, 662-350-6256. Google lists it at 4.5 stars from about 329 reviews.', None),
        ],
    },
    'eat': {
        'title': 'Downtown grills, burgers and Indian food.',
        'intro': 'These have the best Google ratings among Tupelo restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Grill · 4.7 stars', 'Fairpark Grill', '343 E Main St, 662-680-3201. Google lists it at 4.7 stars from about 2,180 reviews.', 'http://eatwiththegrill.com/'),
            ('Indian · 4.9 stars', 'Namaste Tupelo Indian Cuisine', '3061 Tupelo Commons Dr, 662-260-3456. Google lists it at 4.9 stars from about 886 reviews.', 'http://namastetupelo.com/'),
            ('Burgers · 4.6 stars', 'Bulldog Burger Company', '311 S Gloster St, Suite 101, 662-844-8800. Google lists it at 4.6 stars from about 1,520 reviews.', 'http://bulldogburgerco.com/'),
            ('Bistro · 4.6 stars', 'Vanelli’s Bistro', '206 W Main St, 662-844-4410. Google lists it at 4.6 stars from about 724 reviews.', 'http://www.vanellis.com/'),
        ],
    },
    'explore': {
        'title': 'Elvis’s birthplace and the Natchez Trace.',
        'intro': 'The Birthplace’s hours are from its site as reported in December 2026; we did not verify admission.',
        'items': [
            ('Elvis Presley Birthplace', 'The site lists the museum open Monday to Saturday 9 a.m. to 4 p.m. and Sunday 1 to 4, with the grounds open 24 hours; one source says it is closed on Thanksgiving and Christmas Day. One ticket covers the house, museum and church, but we could not confirm current prices, so check the site.', 'https://www.elvispresleybirthplace.com/', 'Elvis Presley Birthplace'),
            ('Natchez Trace Parkway', 'The scenic parkway passes Tupelo and is a popular drive; the National Park Service site has current conditions and stops.', 'https://www.nps.gov/natr/', 'NPS Natchez Trace'),
            ('Downtown Tupelo', 'Main Street has Hotel Tupelo, Fairpark Grill and Vanelli’s within a short walk.', 'https://www.visittupelo.org/', 'Visit Tupelo'),
        ],
    },
    'events': {
        'url': 'https://www.visittupelo.org/', 'button': 'See Tupelo events',
        'cards': [
            ('Year round', 'Elvis Presley Birthplace', 'Open daily; check holidays.'),
            ('Spring and fall', 'Best weather', 'Mild days suit the Natchez Trace drive.'),
            ('Summer', 'Heat', 'Summers are hot and humid.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Tupelo weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Elvis and downtown', [
                ('Morning', 'Land at KTUP, fuel at Tupelo Aviation, pick up a car.'),
                ('Afternoon', 'The Elvis Presley Birthplace and museum.'),
                ('Evening', 'Dinner at Fairpark Grill, and a night at Hotel Tupelo.')]),
            ('SUNDAY', 'The Trace and home', [
                ('Morning', 'A drive on the Natchez Trace Parkway.'),
                ('Afternoon', 'Fuel up and fly home.')]),
        ],
    },
    'know': [
        ('Towered airport', 'Tower hours are listed 0600 to 2200; check NOTAMs.'),
        ('Helicopters', 'AirNav cautions about helicopter operations east of the runway.'),
        ('Check admission', 'We did not verify Birthplace prices.'),
        ('Car needed', 'The Birthplace and downtown are a drive from the airport.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and music · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
