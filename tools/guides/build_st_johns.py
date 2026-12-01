"""Generate docs/st-johns/index.html: St. John's, Newfoundland (CYYT, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'st-johns', 'name': "St. John's, Newfoundland", 'state': 'Newfoundland and Labrador', 'number': 336, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYYT', 'nm': 1445, 'flight_time': '~9 hr 50 <small>min</small>', 'style': 'Taxi or rental car',
    'place': "St. John's, Newfoundland and Labrador",
    'description': "North America's oldest city and its most easterly: jellybean-coloured row houses, Signal Hill, icebergs and puffins in season, George Street’s music, and some of Canada’s best restaurants.",
    'lede': 'Jellybean row houses, icebergs and puffins.',
    'intro': "St. John's sits at the eastern edge of North America, around a narrow harbour guarded by Signal Hill, where Marconi received the first transatlantic wireless signal in 1901. The downtown streets are lined with brightly painted 'jellybean' row houses, George Street is famous for live music, and the food scene is excellent. In late spring and early summer, icebergs drift past the coast, and boat tours from Bay Bulls visit puffins and whales. St. John's International (CYYT) is an airport of entry about 15 minutes from downtown, with several FBOs.",
    'pills': ['History', 'Dining', 'Whales & puffins'],
    'flight': {
        'title': 'A big airport at the edge of the continent.',
        'intro': 'CYYT has three long paved, lighted runways (about 8,500, 7,000 and 5,000 ft) at 461 ft elevation, with a control tower. It is an airport of entry. Several FBOs serve general aviation; sources disagree on 100LL, so call ahead before you count on avgas.',
        'fbo': ["St. John's International Airport", '100 World Pkwy, St. John’s, NL', '709-758-8500', 'https://www.stjohnsairport.com/'],
        'notes': ['Call an FBO ahead about avgas, parking and handling.',
                  'Fog, low cloud and strong winds are common; St. John’s is one of Canada’s foggiest and windiest cities. Have a solid alternate and plenty of fuel.',
                  'It’s a long way over water and wilderness from the mainland: plan fuel stops (Deer Lake, Gander) and survival gear.'],
        'around_title': 'Taxi or rental car.',
        'around': 'Downtown is about 15 minutes by taxi. Rental cars from Enterprise, Avis, Budget, Alamo and National are at the airport; you’ll want one for Cape Spear and the boat tours at Bay Bulls (about 35 minutes south).',
    },
    'stay': {
        'title': 'Downtown on the harbour.',
        'intro': 'Summer and iceberg season are busy.',
        'cards': [
            ('Hotel · Water Street', 'Alt Hotel St. John’s', 'A modern, highly rated hotel on the harbour.', 'https://www.germainhotels.com/en/alt-hotel/st-johns'),
            ('Boutique · Water Street', 'Blue on Water', 'A small boutique hotel and restaurant downtown.', 'https://www.blueonwater.com/'),
            ('Historic · Harbourfront', 'The Murray Premises Hotel', 'A hotel in a restored 1840s mercantile building on the harbour.', 'https://www.murraypremiseshotel.com/'),
        ],
    },
    'eat': {
        'title': 'Cod, partridgeberries and a brewery.',
        'intro': 'Reserve dinner; the best rooms are small.',
        'cards': [
            ('Italian · Water Street', 'Grotto', 'A well-reviewed Italian restaurant downtown.', 'https://www.grottorestaurant.ca/'),
            ('Brewery · Duckworth St', 'Bannerman Brewing', 'A friendly brewery and café near the harbour.', 'https://www.bannermanbrewing.com/'),
            ('Tasting menus · Water Street', 'snōw white laundry', 'Creative tasting menus in a small dining room; book well ahead.', 'https://www.snowwhitelaundry.co/'),
        ],
    },
    'explore': {
        'title': 'Signal Hill, Cape Spear and the sea.',
        'intro': 'Dress for wind, even in summer.',
        'items': [
            ('Signal Hill', 'Cabot Tower and trails above the harbour, where Marconi received the first transatlantic wireless signal.', 'https://parks.canada.ca/lhn-nhs/nl/signalhill', 'Parks Canada'),
            ('Cape Spear', 'The most easterly point in North America, with a historic lighthouse. Seasonal hours.', 'https://parks.canada.ca/lhn-nhs/nl/spear', 'Parks Canada'),
            ('Puffins, whales and icebergs', 'Boat tours from Bay Bulls visit the seabird islands of Witless Bay; icebergs drift by in late spring and early summer.', 'https://www.obriensboattours.com/', 'O’Brien’s Whale & Bird Tours'),
        ],
    },
    'events': {
        'url': 'https://www.newfoundlandlabrador.com/', 'button': 'See Newfoundland & Labrador tourism',
        'cards': [
            ('May to June', 'Iceberg season', 'Icebergs drift along the coast; check iceberg trackers.'),
            ('June to August', 'Puffins & whales', 'Peak season for boat tours.'),
            ('Winter', 'Wild weather', 'Storms, snow and strong winds; careful flying.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive in St. John’s', [
                ('Afternoon', 'Land at CYYT, subject to weather and your actual flight plan, and taxi downtown.'),
                ('Evening', 'Dinner downtown, then live music on George Street.')]),
            ('SATURDAY', 'Puffins & Cape Spear', [
                ('Morning', 'A puffin and whale tour from Bay Bulls.'),
                ('Afternoon', 'Cape Spear, the continent’s most easterly point.'),
                ('Evening', 'Dinner at Grotto.')]),
            ('SUNDAY', 'Signal Hill and home', [
                ('Morning', 'Walk up Signal Hill to Cabot Tower.'),
                ('Afternoon', 'Fly home.')]),
        ],
    },
    'know': [
        ('Fog & wind', 'Among Canada’s foggiest, windiest cities; plan alternates and extra fuel.'),
        ('Avgas', 'Sources disagree; call an FBO ahead.'),
        ('Time zone', 'Newfoundland time is 30 minutes ahead of Atlantic time.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
