"""Generate docs/florence-oregon/index.html: Florence & the Oregon Dunes, via 6S2 and the Woahink and Siltcoos lake seaplane bases."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'florence-oregon', 'name': 'Florence & the Oregon Dunes', 'state': 'Oregon', 'number': 352,
    'reviewed': 'December 6, 2026', 'researched': 'December 6, 2026',
    'airport': '6S2', 'nm': 2172, 'flight_time': '~14 hr 44 <small>min</small>', 'style': 'Walk, courtesy car or rental',
    'place': 'Florence, Oregon',
    'description': 'A small Oregon coast town on the Siuslaw River: walk from the airport to Old Town, ride the Oregon Dunes in a dune buggy, see Sea Lion Caves and Heceta Head Lighthouse, and land on two public seaplane lakes just south of town.',
    'lede': 'Walk to Old Town. Land on a dune lake.',
    'intro': 'Florence sits where the Siuslaw River meets the Pacific, at the north end of the Oregon Dunes, the largest coastal sand dunes in North America. Old Town is a short walk from the airport, with seafood on the river and a historic bridge. Ride the dunes, watch sea lions in a sea cave, and walk out to Heceta Head, one of the most photographed lighthouses on the coast. Two dune lakes south of town, Woahink and Siltcoos, are public seaplane bases.',
    'pills': ['Coast', 'Dunes', 'Seaplane lakes'],
    'flight': {
        'title': 'A coastal strip a mile from town.',
        'intro': '6S2, Florence Municipal, is a city airport at about 50 ft with one 3,000-ft runway, about a mile from downtown. It is non-towered (CTAF/UNICOM 122.8).',
        'fbo': ['Florence Municipal Airport (city)', 'Florence, OR · city 541-997-3437', '541-997-3437'],
        'notes': ['Self-serve 100LL and Jet A are listed. Pilot reports mention a courtesy car run by volunteers; call ahead. No live fuel price is shown.',
                  'Coastal weather: summer marine layer and fog that can sit on the coast until midday, strong afternoon north winds in summer, and wet winters. About 2,170 nm from Myrtle Beach: two long days each way. Plan a week.'],
        'around_title': 'Walk to Old Town.',
        'around': 'Old Town and the river are about a mile from the airport, an easy walk. Rent a car for the dunes, Sea Lion Caves and Heceta Head.',
        'water': {
            'base': ('Lake Woahink Seaplane Base (1O0)', 'Woahink Lake, about 5 miles south of Florence, OR', '541-991-7589'),
            'lanes': 'N/S 9,000 × 1,000 ft; NW/SE 3,200 × 1,000 ft. Lanes are not marked. Tie-downs at the docks.',
            'notes': ['Noise abatement: avoid flying over homes around the lake. Monitor the Florence (6S2) CTAF on 122.8 for traffic. (FAA chart supplement remarks.)',
                      'Siltcoos Lake (5J2), a little farther south at Darlings Marina Resort, is also public-use, with a 5,000 × 1,000-ft lane (manager 541-999-1979).',
                      'No fuel at either lake; fuel at 6S2. Call the base before you go.']},
    },
    'stay': {
        'title': 'On the river, the beach or a lighthouse.',
        'intro': 'Summer weekends and the Rhododendron Festival book early. Rates need travel dates.',
        'cards': [
            ('Old Town · On the river', 'River House Inn', 'Rooms over the Siuslaw River next to Old Town, with views of the bridge.', 'https://riverhouseflorence.com/'),
            ('Oceanfront · Heceta Beach', 'Driftwood Shores', 'An oceanfront hotel on the beach north of town, with an indoor pool.', 'https://www.driftwoodshores.com/'),
            ('Lighthouse · B&B', 'Heceta Lighthouse Bed & Breakfast', 'Stay in the lighthouse keeper’s house at Heceta Head, about 13 miles north, with a big multi-course breakfast.', 'https://www.hecetaheadlighthouse.com/'),
        ],
    },
    'eat': {
        'title': 'Chowder and seafood in Old Town.',
        'intro': 'Old Town is small; walk between them.',
        'cards': [
            ('Dinner · Old Town', 'Waterfront Depot', 'A small, popular restaurant in an old railroad depot on the river. Go early or expect a wait.', 'https://www.thewaterfrontdepot.com/'),
            ('Lunch · Chowder', 'Mo’s Florence', 'The Oregon coast’s classic chowder house, on the river in Old Town.', 'https://mosrestaurants.com/'),
            ('Dinner · Local', 'Homegrown Public House', 'Farm-to-table food and local beer in Old Town.', gmap('Homegrown Public House Florence OR'), 'Map'),
        ],
    },
    'explore': {
        'title': 'Dunes, sea lions and a lighthouse.',
        'intro': 'Mix one big outing a day with time in Old Town.',
        'items': [
            ('Oregon Dunes', 'Mountains of sand behind the beach, with hiking trails and areas for dune buggies.', 'https://www.fs.usda.gov/r06/siuslaw/recreation', 'Siuslaw National Forest'),
            ('Sandland Adventures', 'Guided dune buggy rides at the edge of town.', 'https://www.sandland.com/', 'Sandland Adventures'),
            ('Sea Lion Caves', 'An elevator down into a huge sea cave where Steller sea lions gather, 11 miles north.', 'https://www.sealioncaves.com/', 'Sea Lion Caves'),
            ('Heceta Head Lighthouse', 'A short walk up to an 1894 lighthouse on a headland above the Pacific.', gmap('Heceta Head Lighthouse State Scenic Viewpoint'), 'Map'),
        ],
    },
    'events': {
        'url': 'https://florencechamber.com/', 'button': 'Browse Florence events',
        'cards': [
            ('May', 'Rhododendron Festival', 'Florence’s biggest weekend, with a parade and the rhododendrons in bloom.'),
            ('July to September', 'Dry season', 'The best weather, though fog can linger on the coast.'),
            ('Winter', 'Storm watching', 'Big surf on the coast; flying weather is often poor.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample coast weekend. This is a two-day flight each way; plan a week. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at 6S2, or on Woahink Lake on floats, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Walk into Old Town and along the river.'),
                ('Evening', 'Dinner at the Waterfront Depot.')]),
            ('DAY 2', 'Dunes', [
                ('Morning', 'A dune buggy ride, or hike into the dunes.'),
                ('Afternoon', 'Chowder at Mo’s, then a nap.'),
                ('Evening', 'Sunset on the beach.')]),
            ('DAY 3', 'North coast', [
                ('Morning', 'Sea Lion Caves.'),
                ('Afternoon', 'Walk up to Heceta Head Lighthouse.'),
                ('Evening', 'Dinner at Homegrown Public House.')]),
            ('DAY 4', 'Home', [
                ('Fly home', 'Wait for coastal fog to lift.')]),
        ],
    },
    'know': [
        ('Very long flight', 'About 2,170 nm from Myrtle Beach: two long days each way.'),
        ('Short runway', '3,000 ft; afternoon crosswinds in summer.'),
        ('Fog', 'Summer mornings can be fogged in; plan late-morning departures.'),
        ('Seaplane lakes', 'Woahink and Siltcoos are public-use; call before landing.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
