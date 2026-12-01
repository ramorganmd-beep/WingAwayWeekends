"""Generate docs/pei/index.html: Charlottetown & Prince Edward Island (CYYG, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'pei', 'name': 'Charlottetown & Prince Edward Island', 'state': 'Prince Edward Island', 'number': 330, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYYG', 'nm': 1045, 'flight_time': '~7 hr 06 <small>min</small>', 'style': 'Rental car',
    'place': 'Charlottetown, Prince Edward Island',
    'description': 'Canada’s gentle island province: red-sand beaches, lobster suppers, Green Gables, seaside golf and a walkable little capital with a big food scene, from an airport five minutes from downtown.',
    'lede': 'Red-sand beaches, lobster suppers and Green Gables.',
    'intro': 'Prince Edward Island is small, green and easy: red cliffs and sandy beaches, farm stands and fishing harbours, and Charlottetown, a walkable little capital with a lively waterfront and some of the best restaurants in Atlantic Canada. Drive 30 minutes to the north shore for Prince Edward Island National Park, the Green Gables farmhouse that inspired <i>Anne of Green Gables</i>, and a classic lobster supper. Charlottetown Airport (CYYG) is just north of town, an airport of entry with two long lighted runways.',
    'pills': ['Beach', 'Dining', 'Golf'],
    'flight': {
        'title': 'Two long runways, five minutes from town.',
        'intro': 'CYYG (renamed Charlottetown Alexander B. Campbell Airport in 2026) has two paved, lighted runways of about 7,000 ft, 3/21 and 10/28, at 160 ft elevation. It is an airport of entry. Avgas has been reported available during daytime hours with a call-out charge outside them; confirm fuel and customs hours before you go.',
        'fbo': ['Charlottetown Airport Authority', '250 Maple Hills Ave, Charlottetown, PE', '902-566-7997', 'https://www.tourismpei.com/'],
        'notes': ['Call ahead for fuel and parking, and for customs hours if you’re coming from the U.S.',
                  'Sea fog and low cloud are common in spring and early summer.',
                  'The flight over the Northumberland Strait is short; the Confederation Bridge is a good landmark on the way in from New Brunswick.'],
        'around_title': 'Rent a car at the terminal.',
        'around': 'Avis, Budget, Enterprise, Hertz and National are in the terminal. Downtown Charlottetown is about 10 minutes away; the north shore beaches and Cavendish are about 30 to 40 minutes.',
    },
    'stay': {
        'title': 'Downtown inns, or by the sea.',
        'intro': 'Summer is busy; book ahead.',
        'cards': [
            ('Boutique · Downtown', 'Sydney Boutique Inn & Suites', 'A highly rated small inn in a heritage building, a short walk from the waterfront.', 'https://sydneyinn.com/'),
            ('Boutique · Downtown', 'The Hotel on Pownal', 'A friendly, modern small hotel downtown.', 'https://thehotelonpownal.com/'),
            ('Historic inn · North shore', 'Dalvay by the Sea', 'A 1890s summer mansion inside the national park, by the beach.', 'https://www.dalvaybythesea.com/'),
        ],
    },
    'eat': {
        'title': 'Oysters, mussels and lobster.',
        'intro': 'Reserve dinner downtown in summer.',
        'cards': [
            ('Gastropub · Downtown', 'Slaymaker & Nichols', 'A busy, highly rated gastro house in a heritage building.', 'https://slaymaker.ca/'),
            ('Dinner · Downtown', 'The Pilot House', 'A long-time favourite in a historic building downtown.', 'https://thepilothouse.ca/'),
            ('Seasonal · North shore', 'New Glasgow Lobster Suppers', 'The classic PEI lobster supper, an island tradition for decades. Seasonal: open roughly late spring to early fall.', 'https://www.peilobstersuppers.com/'),
        ],
    },
    'explore': {
        'title': 'Beaches, Anne and golf.',
        'intro': 'Everything is within an hour’s drive.',
        'items': [
            ('Prince Edward Island National Park', 'Red cliffs, dunes and long beaches on the north shore, including Cavendish Beach.', 'https://parks.canada.ca/pn-np/pe/pei-ipe', 'Parks Canada'),
            ('Green Gables Heritage Place', 'The farmhouse and trails that inspired L. M. Montgomery’s <i>Anne of Green Gables</i>.', 'https://parks.canada.ca/lhn-nhs/pe/greengables', 'Parks Canada'),
            ('Seaside golf', 'The Links at Crowbush Cove and Brudenell River are among the island’s best courses.', 'https://www.peisfinestgolf.com/', 'PEI’s Finest Golf'),
        ],
    },
    'events': {
        'url': 'https://www.tourismpei.com/', 'button': 'See Tourism PEI',
        'cards': [
            ('June to September', 'Beach & lobster season', 'Warm water, lobster suppers and theatre in Charlottetown.'),
            ('September', 'Fall Flavours', 'The island’s food festival, with chefs and oysters across PEI.'),
            ('Winter', 'Quiet season', 'Many seasonal places close; downtown Charlottetown stays open.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive on the island', [
                ('Afternoon', 'Land at CYYG, subject to weather and your actual flight plan, and drive downtown.'),
                ('Evening', 'Dinner at Slaymaker & Nichols and a walk on the waterfront.')]),
            ('SATURDAY', 'North shore', [
                ('Morning', 'Green Gables Heritage Place.'),
                ('Afternoon', 'Cavendish Beach in the national park.'),
                ('Evening', 'A lobster supper in New Glasgow (in season).')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'Breakfast downtown, or nine holes at Crowbush Cove.'),
                ('Midday', 'Fly home.')]),
        ],
    },
    'know': [
        ('Fuel hours', 'Avgas has been reported during daytime hours only; call ahead.'),
        ('Seasonal', 'Lobster suppers and many attractions are seasonal; check dates.'),
        ('Customs', 'CYYG is an airport of entry; confirm hours if you’re coming from the U.S.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
