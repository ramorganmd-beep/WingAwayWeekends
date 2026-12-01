"""Generate docs/cape-breton/index.html: Cape Breton, Cabot Links & the Cabot Trail (CYPD, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'cape-breton', 'name': 'Cape Breton & the Cabot Trail', 'state': 'Nova Scotia', 'number': 331, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYPD', 'nm': 1079, 'flight_time': '~7 hr 20 <small>min</small>', 'style': 'Rental car',
    'place': 'Inverness, Nova Scotia',
    'description': 'Cabot Links and Cabot Cliffs on the sea at Inverness, the Cabot Trail through the Highlands, Celtic music, a whisky distillery, and Baddeck, where Canada’s first powered flight took off over the ice in 1909.',
    'lede': 'Links golf, the Cabot Trail and where Canadian flight began.',
    'intro': 'Cape Breton Island, at the northern tip of Nova Scotia, is one of the great scenic drives in the world: the Cabot Trail loops through the Highlands, over sea cliffs and past fishing villages. On the west coast, Inverness is home to Cabot Links and Cabot Cliffs, two of the world’s top-rated golf courses. Mabou has Celtic music and the Glenora whisky distillery, and Baddeck is where Alexander Graham Bell lived and where the Silver Dart made Canada’s first powered flight in 1909. Fly into Port Hawkesbury (CYPD), an airport of entry about an hour south of Inverness.',
    'pills': ['Golf', 'Scenic views', 'Aviation history'],
    'flight': {
        'title': 'An airport of entry at the Canso Causeway.',
        'intro': 'CYPD (Allan J. MacEachen Port Hawkesbury Airport) has one paved, lighted runway, 11/29, about 5,000 ft long, at 377 ft elevation. 100LL is listed, through Celtic Air Services. It is listed as an airport of entry; confirm customs hours and notice in the Canada Flight Supplement.',
        'fbo': ['Celtic Air Services', '96 Airport Rd, Port Hastings, NS', '902-625-2206', 'https://www.celticairservices.com/'],
        'notes': ['Call Celtic Air Services ahead for fuel, parking and a rental car.',
                  'Closer to Inverness, Margaree (CCZ4) has a 2,500-ft paved runway; check its status and your numbers before you use it.',
                  'Sea fog, strong winds and fast-changing weather are common; summer and early fall are the best flying months.'],
        'around_title': 'Rent a car; the drive is the point.',
        'around': 'Ask Celtic Air Services about a car, or use Enterprise in Port Hawkesbury. Inverness and the Cabot courses are about an hour north; Baddeck about an hour northeast.',
    },
    'stay': {
        'title': 'By the links, or on the river.',
        'intro': 'Cabot books up far ahead for golf season.',
        'cards': [
            ('Golf resort · Inverness', 'Cabot Cape Breton', 'Rooms and villas overlooking Cabot Links and the Gulf of St. Lawrence.', 'https://cabot.com/capebreton/'),
            ('Inn · Mabou', 'Mabou River Inn', 'A well-reviewed inn in Mabou, in the heart of Celtic music country.', 'https://mabouriverinn.com/'),
            ('Distillery inn · Glenville', 'Glenora Inn & Distillery', 'Rooms and chalets at one of North America’s first single-malt whisky distilleries.', 'https://www.glenoradistillery.com/'),
        ],
    },
    'eat': {
        'title': 'Seafood, ceilidhs and whisky.',
        'intro': 'Many places are seasonal; call ahead outside summer.',
        'cards': [
            ('Dinner · Inverness', 'The Annex', 'A highly rated restaurant in Inverness.', 'https://www.theannexinverness.com/'),
            ('Café · Inverness', 'The Dancing Goat', 'A popular café and bakery on the main street.', 'https://www.thedancinggoat.ca/'),
            ('Distillery · Glenville', 'Glenora Inn & Distillery', 'Lunch or dinner with a dram and, in summer, live Celtic music.', 'https://www.glenoradistillery.com/'),
        ],
    },
    'explore': {
        'title': 'Golf, the Trail and the Silver Dart.',
        'intro': 'Plan a full day for the Cabot Trail.',
        'items': [
            ('Cabot Links & Cabot Cliffs', 'Two seaside courses consistently ranked among the best in the world.', 'https://cabot.com/capebreton/', 'Cabot Cape Breton'),
            ('The Cabot Trail', 'A 300-km loop through Cape Breton Highlands National Park, with sea cliffs, lookouts and the Skyline Trail.', 'https://parks.canada.ca/pn-np/ns/cbreton/', 'Parks Canada'),
            ('Alexander Graham Bell National Historic Site', 'In Baddeck: Bell’s inventions, his work on aircraft and the story of the Silver Dart, Canada’s first powered flight in 1909.', 'https://parks.canada.ca/lhn-nhs/ns/grahambell', 'Parks Canada'),
        ],
    },
    'events': {
        'url': 'https://www.cbisland.com/', 'button': 'See Destination Cape Breton',
        'cards': [
            ('June to September', 'Golf & driving season', 'The Cabot courses and the Trail are at their best.'),
            ('October', 'Celtic Colours & fall colours', 'The island’s Celtic music festival during peak fall colour.'),
            ('Winter', 'Quiet season', 'Many seasonal places close; check before you go.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive in Cape Breton', [
                ('Afternoon', 'Land at CYPD, subject to weather and your actual flight plan, and drive north to Inverness.'),
                ('Evening', 'Dinner at The Annex.')]),
            ('SATURDAY', 'Golf or the Trail', [
                ('All day', 'A round at Cabot Links or Cliffs, or a full day on the Cabot Trail.'),
                ('Evening', 'Dinner and music at Glenora.')]),
            ('SUNDAY', 'Baddeck and home', [
                ('Morning', 'The Alexander Graham Bell site in Baddeck.'),
                ('Afternoon', 'Drive back to CYPD and fly home.')]),
        ],
    },
    'know': [
        ('Fuel', '100LL is listed at CYPD through Celtic Air Services; call ahead.'),
        ('Book golf early', 'Cabot tee times and rooms book months ahead for summer.'),
        ('Seasonal', 'Many restaurants and inns close in winter.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
