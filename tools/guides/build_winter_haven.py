"""Generate docs/winter-haven/index.html: Winter Haven, Florida, via KGIF and Jack Brown's Seaplane Base (F57)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'winter-haven', 'name': 'Winter Haven & LEGOLAND', 'state': 'Florida', 'number': 345,
    'reviewed': 'December 6, 2026', 'researched': 'December 6, 2026',
    'airport': 'KGIF', 'nm': 367, 'flight_time': '~2 hr 42 <small>min</small>', 'style': 'Rideshare or rental car',
    'place': 'Winter Haven, Florida',
    'description': 'A family weekend in Winter Haven, Florida: LEGOLAND Florida and Peppa Pig Theme Park, a chain of lakes, Bok Tower Gardens, and Jack Brown’s, the seaplane base where thousands of pilots have earned their seaplane rating.',
    'lede': 'LEGOLAND for the kids. A seaplane rating for you.',
    'intro': 'Winter Haven sits on a chain of more than 50 lakes in the middle of Florida, an hour from Orlando and Tampa. LEGOLAND Florida, built on the old Cypress Gardens, is a short ride from the airport, with Peppa Pig Theme Park next door for younger children. For pilots, the draw is Jack Brown’s Seaplane Base on Lake Jessie, right beside the runway, where you can take a seaplane ride or start a seaplane rating while the family is at the park.',
    'pills': ['Family', 'Seaplanes', 'Lakes'],
    'flight': {
        'title': 'A seaplane base beside the runway.',
        'intro': 'KGIF, Winter Haven Regional, is a non-towered, city-owned field with two paved runways, 05/23 (about 5,000 ft) and 11/29 (about 4,000 ft). Gliders and aircraft without radios operate around the field and the seaplane base, so keep a sharp lookout.',
        'fbo': ['City of Winter Haven FBO', '2073 U.S. Highway 92 W, Winter Haven, FL', '863-845-0748', 'https://www.mywinterhaven.com/'],
        'notes': ['The city lists FBO hours of 7 a.m. to 7 p.m. daily, with self-serve fuel 24 hours. Sources disagree on the CTAF frequency; check a current chart. No live fuel price is shown.',
                  'Central Florida brings afternoon thunderstorms most summer days. Plan to arrive and leave in the morning.',
                  'About 370 nm from Myrtle Beach. Many piston singles will want a fuel stop.'],
        'around_title': 'Ride to the parks.',
        'around': 'LEGOLAND and Peppa Pig Theme Park are on the south side of town, roughly 15 minutes by car from the airport. Rideshare works for a park weekend; rent a car if you also want Bok Tower Gardens or the lakes.',
        'water': {
            'base': ('Jack Brown’s Seaplane Base (F57)', 'Lake Jessie, beside Winter Haven Regional, Winter Haven, FL', '863-956-2243', 'https://brownsseaplane.com/'),
            'lanes': '01W/19W, 3,600 × 2,200 ft, unmarked. Daylight, VFR only.',
            'notes': ['FAA remarks recommend a north–south pattern that stays clear of and below the 900-ft traffic pattern at KGIF. Use the KGIF CTAF for boat activity and local traffic. A taxiway connects the base to the airport.',
                      '100LL is listed at the base. Call ahead about docking or tie-down space and fuel.',
                      'No floatplane of your own? Jack Brown’s offers seaplane rides and single-engine seaplane rating courses in Cubs.']},
    },
    'stay': {
        'title': 'Sleep at the park.',
        'intro': 'School holidays and spring weekends book up early. Rates need travel dates.',
        'cards': [
            ('Inside the resort · Families', 'LEGOLAND Hotel', 'Themed rooms, a pool and a short walk to the park gates. The easiest choice with young children.', 'https://www.legoland.com/florida/places-to-stay/legoland-hotel/'),
            ('Inside the resort · Pirate theme', 'LEGOLAND Pirate Island Hotel', 'The resort’s second hotel, with pirate-themed rooms and the same walk to the park.', 'https://www.legoland.com/florida/places-to-stay/pirate-island-hotel/'),
            ('In town · Simple', 'Courtyard Winter Haven', 'A plain, reliable hotel in town with a pool, closer to downtown restaurants.', gmap('Courtyard by Marriott Winter Haven FL'), 'Map'),
        ],
    },
    'eat': {
        'title': 'Downtown on Central Avenue.',
        'intro': 'Downtown Winter Haven is small and walkable. Reserve the dinner spots on weekends.',
        'cards': [
            ('Dinner · Italian', 'Arabella’s Ristorante', 'An upscale Italian restaurant on Central Avenue, often rated the best in town. Ave Bar next door is good for a drink while you wait.', gmap('Arabellas Ristorante 346 W Central Ave Winter Haven FL'), 'Map'),
            ('Dinner · Casual', 'Fire', 'Steaks, burgers, seafood and outdoor seating a few doors away on Central Avenue.', gmap('Fire Restaurant 325 W Central Ave Winter Haven FL'), 'Map'),
            ('Dinner · On the water', 'Harborside Restaurant', 'Steak and seafood with big windows and a patio on Lake Shipp, one of the Chain of Lakes.', gmap('Harborside Restaurant Lake Shipp Winter Haven FL'), 'Map'),
        ],
    },
    'explore': {
        'title': 'Bricks, bells and a lake full of seaplanes.',
        'intro': 'Two park days or one park day and an easy one.',
        'items': [
            ('LEGOLAND Florida', 'Rides, Miniland USA, a water park, and the botanical gardens kept from the old Cypress Gardens. Best for ages 2 to 12.', 'https://www.legoland.com/florida/', 'LEGOLAND Florida'),
            ('Peppa Pig Theme Park', 'A gentle park for toddlers and preschoolers, next to LEGOLAND.', 'https://www.peppapigthemepark.com/florida/', 'Peppa Pig Theme Park'),
            ('Jack Brown’s Seaplane Base', 'Watch Cubs on floats come and go on Lake Jessie, take a seaplane ride, or ask about a seaplane rating.', 'https://brownsseaplane.com/', 'Jack Brown’s'),
            ('Bok Tower Gardens', 'A carillon tower and gardens on one of the highest points in peninsular Florida, about half an hour away in Lake Wales.', 'https://boktowergardens.org/', 'Bok Tower Gardens'),
        ],
    },
    'events': {
        'url': 'https://visitcentralflorida.org/', 'button': 'Browse Central Florida events',
        'cards': [
            ('Early April', 'SUN ’n FUN Aerospace Expo', 'One of the largest fly-ins in the country, at Lakeland Linder (KLAL), about 15 nm west. Expect special procedures and very busy airspace.', 'https://www.flysnf.org/', 'SUN ’n FUN'),
            ('October to April', 'Best season', 'Mild, dry weather and fewer afternoon storms.'),
            ('Holidays', 'LEGOLAND seasonal events', 'Check the park calendar for holiday events and extended hours.', 'https://www.legoland.com/florida/', 'LEGOLAND Florida'),
        ],
    },
    'itinerary': {
        'intro': 'A sample family weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive', [
                ('Morning', 'Land at KGIF, or at Jack Brown’s on floats, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in at the LEGOLAND Hotel and swim.'),
                ('Evening', 'Dinner downtown on Central Avenue.')]),
            ('SATURDAY', 'Park day', [
                ('Morning', 'LEGOLAND at opening, before the heat.'),
                ('Afternoon', 'The water park, or Peppa Pig Theme Park with little ones.'),
                ('Evening', 'Dinner on Lake Shipp at Harborside.')]),
            ('SUNDAY', 'Seaplanes and home', [
                ('Morning', 'A seaplane ride at Jack Brown’s, or Bok Tower Gardens.'),
                ('Midday', 'Fly home before the afternoon storms.')]),
        ],
    },
    'know': [
        ('Book in this order', 'Park hotel and tickets, then a seaplane ride at Jack Brown’s if you want one.'),
        ('Summer storms', 'Fly mornings from May to October.'),
        ('SUN ’n FUN week', 'Lakeland airspace is very busy in early April; read the NOTAM.'),
        ('Seaplane rating', 'Call Jack Brown’s well ahead for training dates.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
