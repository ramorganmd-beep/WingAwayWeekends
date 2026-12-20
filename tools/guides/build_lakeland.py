"""Generate docs/lakeland/index.html: Lakeland, Florida (KLAL), home of SUN 'n FUN and the Florida Air Museum."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'lakeland', 'name': 'Lakeland & SUN ’n FUN', 'state': 'Florida', 'number': 374,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'KLAL', 'nm': 377, 'flight_time': '~2 hr 38 <small>min</small>', 'style': 'Rental car at the terminal or rideshare',
    'place': 'Lakeland, Florida',
    'description': 'The home of SUN ’n FUN: the Florida Air Museum beside the runway, a walkable downtown of lakes and swans, the world’s largest single-site collection of Frank Lloyd Wright buildings, and good food. SUN ’n FUN 2027 runs April 6 to 11.',
    'lede': 'Air museum, swans and Frank Lloyd Wright.',
    'intro': 'Lakeland Linder is best known for one week in April, when SUN ’n FUN fills the field with thousands of airplanes. The rest of the year, it’s an easy, towered airport with two FBOs and long runways, and the Florida Air Museum sits on the SUN ’n FUN campus next to the field. Downtown Lakeland, about 15 minutes away, is built around small lakes, with the famous swans on Lake Morton, a historic hotel and a strong food scene. Across the lake, Florida Southern College has the largest single-site collection of Frank Lloyd Wright architecture in the world. It’s a short flight from the Southeast and an easy winter weekend.',
    'pills': ['Aviation', 'Architecture', 'Food'],
    'flight': {
        'title': 'Long runways, two FBOs, and SUN ’n FUN in April.',
        'intro': 'KLAL, Lakeland Linder International, sits at about 142 ft, 4 miles southwest of Lakeland. Runway 10/28 is 8,500 ft by 150 ft with an ILS; runway 05/23 is 5,000 ft by 150 ft. The airport has a control tower (124.5) and ATIS (118.025), with Tampa Approach on 120.65. Confirm the tower hours and everything else in the Chart Supplement and NOTAMs.',
        'fbo': ['Aero Center Lakeland', 'FBO at KLAL · 4050 Airport Rd · 100LL and Jet A, self-serve 100LL', '863-644-4460', 'https://aerocenters.com/'],
        'notes': ['A second FBO, Aero Center East, is on the other side of the field (863-647-3911).',
                  'SUN ’n FUN 2027 runs April 6 to 11. The airport and the airspace around it run under a special FAA NOTAM that week, with set arrival procedures. Read the whole NOTAM, plan alternates and fuel, and book rooms or aircraft camping early.',
                  'NOAA’s hurricane hunter aircraft are based here, so you may see them on the ramp.',
                  'Summer afternoon thunderstorms are almost daily; plan to fly in the morning.'],
        'around_title': 'Rent a car at the terminal.',
        'around': 'Avis and Budget have counters at the airport terminal. Downtown Lakeland is about 15 minutes away, and Bok Tower Gardens about 45 minutes. Rideshare works well for a downtown weekend.',
    },
    'stay': {
        'title': 'A historic hotel downtown, or near the field.',
        'intro': 'Rates need travel dates. For SUN ’n FUN week, book months ahead.',
        'cards': [
            ('Our pick · Downtown', 'The Terrace Hotel', 'A restored 1920s hotel on Lake Mirror, now part of Hilton’s Tapestry Collection. 863-688-0800.', 'https://www.hilton.com/en/hotels/tpateup-the-terrace-hotel-lakeland/'),
            ('Downtown', 'SpringHill Suites Lakeland', 'A newer hotel at the edge of downtown. 863-413-1700.', 'https://www.marriott.com/en-us/hotels/tpasl-springhill-suites-lakeland/overview/'),
            ('By the airport', 'Hilton Garden Inn Lakeland', 'Next to the terminal, handy for an early departure. 863-647-0066.', 'https://www.hilton.com/en/hotels/mcolagi-hilton-garden-inn-lakeland/'),
        ],
    },
    'eat': {
        'title': 'A food hall, a brewery and Latin cooking downtown.',
        'intro': 'Downtown has most of the best places, and many are walkable from the Terrace Hotel.',
        'cards': [
            ('Dinner · Downtown', 'Nineteen61', 'Popular Latin American restaurant on Main Street. 863-688-1961.', 'http://nineteen61.com/'),
            ('Food hall · Downtown', 'The Joinery', 'A busy food hall with many kitchens and a bar. 863-808-4025.', 'http://thejoinerylkld.com/'),
            ('Dinner · Near Lake Morton', 'The Peach House', 'A well-loved restaurant a few blocks from Lake Morton. 863-603-8457.', 'http://peachhouselakeland.com/'),
            ('Beer · Downtown', 'Swan Brewing', 'Lakeland’s top-rated brewery. 863-703-0472.', 'https://www.swanbrewing.com/'),
            ('Lunch or dinner · South Lakeland', 'Cob & Pen', 'A popular gastropub just south of downtown. 863-937-8126.', 'https://www.cobandpenlakeland.com/'),
        ],
    },
    'explore': {
        'title': 'Airplanes, lakes and architecture.',
        'intro': 'Start at the museum by the airport, then spend the rest of the weekend downtown.',
        'items': [
            ('Florida Air Museum', 'A museum of aircraft and aviation history on the SUN ’n FUN campus next to the airport.', 'http://www.floridaairmuseum.org/', 'Florida Air Museum'),
            ('Frank Lloyd Wright at Florida Southern', 'The world’s largest single-site collection of Frank Lloyd Wright buildings. Start at the visitor center and book a guided tour. 863-680-4597.', 'https://www.flsouthern.edu/frank-lloyd-wright-home', 'Florida Southern'),
            ('Lake Morton', 'A downtown lake known for its swans, with a walking path all the way around.', 'http://lakemorton.org/', 'Lake Morton'),
            ('Hollis Garden', 'A free city garden on Lake Mirror, a short walk from the Terrace Hotel.', 'https://www.lakelandgov.net/departments/parks-recreation-and-cultural-arts/hollis-garden/', 'Hollis Garden'),
            ('Bok Tower Gardens', 'A singing carillon tower and gardens on a hilltop near Lake Wales, about 45 minutes away.', 'https://www.boktowergardens.org/', 'Bok Tower'),
            ('SUN ’n FUN', 'The Aerospace Expo, April 6 to 11, 2027: air shows, exhibits, forums and thousands of aircraft.', 'https://www.flysnf.org/', 'SUN ’n FUN'),
        ],
    },
    'events': {
        'url': 'https://www.flysnf.org/', 'button': 'See SUN ’n FUN',
        'cards': [
            ('April 6–11, 2027', 'SUN ’n FUN Aerospace Expo', 'Special NOTAM procedures; book rooms or camping early.'),
            ('November to April', 'Best weather', 'Dry, mild days and the best flying weather.'),
            ('June to September', 'Hot and stormy', 'Fly in the morning to beat the afternoon storms.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend outside SUN ’n FUN week. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KLAL, subject to weather and your actual flight plan.'),
                ('Afternoon', 'The Florida Air Museum, then check in downtown.'),
                ('Evening', 'Dinner at Nineteen61, then a walk around Lake Mirror.')]),
            ('DAY 2', 'Downtown', [
                ('Morning', 'A Frank Lloyd Wright tour at Florida Southern.'),
                ('Afternoon', 'Swans at Lake Morton and Hollis Garden, or Bok Tower Gardens.'),
                ('Evening', 'The Joinery, then beer at Swan Brewing.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Breakfast downtown.'),
                ('Fly', 'Fly home before the afternoon storms build.')]),
        ],
    },
    'know': [
        ('SUN ’n FUN', 'April 6–11, 2027: read the NOTAM.'),
        ('Storms', 'Summer thunderstorms most afternoons.'),
        ('FLW tours', 'Book Frank Lloyd Wright tours ahead.'),
        ('Car', 'Avis and Budget at the terminal.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
