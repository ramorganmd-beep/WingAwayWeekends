"""Generate docs/lake-oconee/index.html."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'lake-oconee', 'name': 'Lake Oconee & Reynolds', 'state': 'Georgia', 'number': 317, 'reviewed': 'November 30, 2026',
    'researched': 'November 30, 2026',
    'airport': 'KCPP', 'nm': 210, 'flight_time': '~1 hr 39 <small>min</small>', 'style': 'Rental car',
    'place': 'Greensboro, Georgia',
    'description': 'A Lake Oconee weekend in Georgia: land at Greene County Regional, stay on the water, play the Reynolds golf courses, have Italian by the lake and spend a morning in historic Madison.',
    'lede': 'A lake, championship golf and an antebellum town.',
    'intro': 'Greene County Regional sits just outside Greensboro, about 20 to 25 minutes from the hotels on Lake Oconee. Stay lakefront at The Lodge on Lake Oconee or splurge at The Ritz-Carlton Reynolds, play one of the Reynolds Lake Oconee courses, rent a boat for an afternoon on the water, have dinner at the Italian Chophouse next to the Lodge, and spend a morning walking the historic homes of Madison.',
    'pills': ['Lake', 'Golf', 'History'],
    'flight': {
        'title': 'An easy, uncontrolled field with approaches.',
        'intro': 'KCPP has one runway, 7/25, 5,500 by 100 ft, with lights and RNAV (GPS) and localizer approaches. No tower. Spirit Aviation runs the FBO, open 8 a.m. to 5 p.m., with full-service and self-serve 100LL and Jet A.',
        'fbo': ['Spirit Aviation', 'Greene County Regional Airport, 2550 Union Point Hwy, Greensboro, GA', '706-453-2715', 'https://www.airnav.com/airport/KCPP'],
        'notes': ['Deer on and near the field, especially at dawn and dusk. For IFR clearances, Atlanta Approach on the ground frequency or by phone. FBO hours are 8 a.m. to 5 p.m.: arrange late arrivals ahead. Special takeoff minimums apply; check the procedures.',
                  'Summer afternoons bring heat and thunderstorms; plan morning flights.'],
        'around_title': 'Rental car.',
        'around': 'The lake hotels are about 20 to 25 minutes from the airport and Madison about 25 minutes west. Ask the FBO about a car when you call ahead; rideshare is thin in rural Greene County.',
    },
    'stay': {
        'title': 'On the water.',
        'intro': 'Rates and availability need travel dates. Golf and summer weekends fill early.',
        'cards': [
            ('Lakefront · Hotel', 'The Lodge on Lake Oconee', 'A lakefront hotel with a pool, docks for guests arriving by boat, a fire pit at the water’s edge and lake view suites.', 'https://thelodgeonlakeoconee.com/'),
            ('Resort · Splurge', 'The Ritz-Carlton Reynolds, Lake Oconee', 'A lakeside resort with a spa, indoor and outdoor pools and golf at Reynolds Lake Oconee.', 'https://www.ritzcarlton.com/en/hotels/ahnrz-the-ritz-carlton-reynolds-lake-oconee/overview/'),
            ('Near Madison · Garden inn', 'The Inn at Wildflower Madison', 'Formerly The Farmhouse Inn: a garden estate on 26 acres with a stocked pond, canoes and paddle boats, ten minutes from historic Madison.', 'https://www.thefarmhouseinn.com/'),
        ],
    },
    'eat': {
        'title': 'Italian by the lake and a Madison steakhouse.',
        'intro': 'Reserve weekend dinners.',
        'cards': [
            ('Saturday dinner · Lakefront Italian', 'Italian Chophouse on Lake Oconee', 'Italian dinners in a lakefront setting, right next door to The Lodge on Lake Oconee.', 'https://italianchophouseonlakeoconee.com/'),
            ('Friday dinner · Italian', 'Santoro’s Italian Kitchen', 'A popular Italian kitchen in Lake Oconee Village, a short drive from the lake hotels.', 'https://santoroskitchen.com/'),
            ('Lunch · Madison', 'Madison Chophouse Grille', 'A busy downtown Madison grill on Main Street, a good lunch on a historic-homes morning.', 'https://madisonchophousegrille.com/'),
        ],
    },
    'explore': {
        'title': 'Golf, boats and old Madison.',
        'intro': 'A lake day, a golf day and a morning of history.',
        'items': [
            ('Reynolds Lake Oconee golf', 'Several championship courses around the lake, including Great Waters and The National. Tee times through Reynolds; resort guests get access.', 'https://www.reynoldslakeoconee.com/', 'Reynolds Lake Oconee'),
            ('A pontoon on the lake', 'Rent a pontoon from Oconee Wild Watersports on Lake Oconee Parkway and cruise the lake for the afternoon; jet skis too. A WingAway pilot’s favorite, and the rental The Lodge on Lake Oconee recommends.', 'https://www.oconeewildwatersports.com/', 'Oconee Wild Watersports'),
            ('Historic Madison', 'One of Georgia’s best-preserved antebellum towns: walk the historic district and its 19th-century homes.', 'https://visitmadisonga.com/', 'Visit Madison'),
            ('Heritage Hall', 'A historic house museum on Main Street in Madison, with docent-led tours of about 45 minutes; the Historical Society also shows the Rogers House and Rose Cottage.', 'https://mchistorical.com/', 'Morgan County Historical Society'),
        ],
    },
    'events': {
        'url': 'https://visitmadisonga.com/', 'button': 'Browse Madison events',
        'cards': [
            ('Spring', 'Golf season', 'Mild weather and the busiest golf weeks; book tee times and rooms early.'),
            ('Summer', 'Lake season', 'Boating and swimming; afternoon thunderstorms are common.'),
            ('December', 'Holidays in Madison', 'Madison’s historic homes and downtown dress up for the holidays; check the town calendar.', 'https://visitmadisonga.com/'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend: the lake, golf and Madison. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive & the lake', [
                ('Arrival', 'Land at KCPP, subject to weather and your actual flight plan; pick up the car.'),
                ('Afternoon', 'Check in, then rent a pontoon from Oconee Wild Watersports and cruise the lake.'),
                ('Evening', 'Dinner at the Italian Chophouse.')]),
            ('DAY 2', 'Golf or the spa', [
                ('Morning', 'A round at Reynolds Lake Oconee, or the spa at the Ritz-Carlton.'),
                ('Afternoon', 'Pool and lake time.'),
                ('Evening', 'Dinner at Santoro’s.')]),
            ('DAY 3', 'Madison & home', [
                ('Morning', 'Drive to Madison: the historic district and Heritage Hall.'),
                ('Lunch', 'Madison Chophouse Grille.'),
                ('Fly home', 'Back at KCPP before the FBO closes at 5 p.m.')]),
        ],
    },
    'know': [
        ('FBO hours', 'Spirit Aviation is open 8 a.m. to 5 p.m.; arrange anything after hours ahead.'),
        ('Wildlife', 'Deer on and near the runway, especially at dawn and dusk.'),
        ('Book in this order', 'Hotel and tee times first, then the rental car or a ride from the airport.'),
        ('Summer weather', 'Afternoon thunderstorms are common; plan morning flights.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
