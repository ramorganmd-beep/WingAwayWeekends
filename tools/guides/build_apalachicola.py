"""Generate docs/apalachicola/index.html: Apalachicola & St. George Island, Florida, via Apalachicola Regional (KAAF)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'apalachicola', 'name': 'Apalachicola', 'state': 'Florida', 'number': 358,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'KAAF', 'nm': 391, 'flight_time': '~2 hr 51 <small>min</small>', 'style': 'Rental car from the FBO',
    'place': 'Apalachicola, Florida',
    'description': 'Old Florida on the Forgotten Coast: a 19th-century cotton port turned fishing town, with the 1907 Gibson Inn, raw bars on the river, a craft brewery and St. George Island’s empty beaches and lighthouse across the bay. The airport is two miles from town, with rental cars at the FBO.',
    'lede': 'Old Florida, oysters and an empty beach.',
    'intro': 'Apalachicola was once one of the busiest cotton ports on the Gulf, and later famous for its oysters. Today it is a small, unhurried town of historic houses, working boats and seafood restaurants where the Apalachicola River meets the bay. Across the bridge, St. George Island has miles of uncrowded beach, a state park and a rebuilt lighthouse. The town’s airport, with three long concrete runways, is two miles west, and the FBO has rental cars on site.',
    'pills': ['Seafood', 'Beach', 'Old Florida'],
    'flight': {
        'title': 'Three runways two miles from town.',
        'intro': 'KAAF, Apalachicola Regional, has three concrete runways: 14/32 at 5,425 ft, 6/24 at 5,271 ft and 18/36 at 5,251 ft, all 150 ft wide, at 20 ft elevation. It’s non-towered (CTAF 122.8) with an ASOS (119.925); Tyndall Approach (124.15) handles the area. The airport is attended 0800–1900, and a landing fee is listed.',
        'fbo': ['Centric Aviation', 'Apalachicola Regional Airport, Apalachicola, FL', '850-290-8282'],
        'notes': ['Centric lists 100LL and Jet A, hangars and ground handling. No live fuel price is shown; call about the landing fee and overnight parking.',
                  'The Chart Supplement lists unlit trees in several approaches. Review the restricted and military operating areas around Tyndall and Eglin, and current NOTAMs.',
                  'Gulf weather: summer afternoon thunderstorms, fog on cool mornings and hurricane season from June to November.',
                  'About 390 nm from Myrtle Beach: nonstop for many piston singles, but plan a fuel reserve.'],
        'around_title': 'Rental car at the FBO.',
        'around': 'Quest Car Rental works from the FBO (850-290-8282); reserve ahead. Downtown Apalachicola is about 5 minutes away and walkable once you’re there. St. George Island is about 25 minutes across the bridge.',
    },
    'stay': {
        'title': 'A grand old inn or the waterfront.',
        'intro': 'Rates and availability need travel dates. Island rental houses are another option for longer stays.',
        'cards': [
            ('Our pick · Since 1907', 'The Gibson Inn', 'Apalachicola’s landmark hotel, with wide porches, a bar and a restaurant, a block from the river.', 'https://www.gibsoninn.com/'),
            ('Waterfront · Marina', 'Water Street Hotel & Marina', 'Suites with balconies on the river, a short walk from downtown.', gmap('Water Street Hotel Marina Apalachicola FL'), 'Map'),
            ('Quiet · Historic district', 'Riverwood Suites', 'Small, highly rated suites in the historic district.', 'http://riverwoodsuites.com/'),
        ],
    },
    'eat': {
        'title': 'Raw bars on the river.',
        'intro': 'Apalachicola Bay’s wild oyster harvest has been closed in recent years to let the reefs recover, so ask where your oysters come from. The seafood is still the reason to go.',
        'cards': [
            ('Lunch · On the river', 'Up the Creek Raw Bar', 'Seafood with views over the river marsh, a short walk from downtown.', 'http://www.upthecreekrawbar.com/'),
            ('Lunch · Raw bar', 'The Station Raw Bar', 'A highly rated raw bar on Market Street.', 'http://www.thestationrawbar.com/'),
            ('Dinner · Downtown', 'Owl Café', 'A long-running downtown restaurant, with The Tap Room below.', 'http://www.owlcafeflorida.com/'),
            ('Casual · Seafood', 'Hole in the Wall', 'A small, popular raw bar and seafood spot on Avenue D.', gmap('Hole In The Wall Seafood 23 Ave D Apalachicola FL'), 'Map'),
            ('Beer · Downtown', 'Oyster City Brewing Company', 'Apalachicola’s own brewery, in the middle of town.', 'https://oystercity.beer/'),
            ('Across the bridge · Eastpoint', 'Lynn’s Quality Oysters', 'A busy seafood house on the bay in Eastpoint, on the way to the island.', 'http://www.lynnsqualityoysters.com/'),
        ],
    },
    'explore': {
        'title': 'A lighthouse, a state park and the bay.',
        'intro': 'Spend one day in town and one on the island.',
        'items': [
            ('St. George Island State Park', 'Miles of undeveloped beach and dunes at the east end of the island.', 'https://www.floridastateparks.org/park/St-George-Island', 'Florida State Parks'),
            ('St. George Island Lighthouse', 'The rebuilt Cape St. George Light, which you can climb, with a small museum.', 'http://www.stgeorgelight.org/', 'Lighthouse'),
            ('Orman House Historic State Park', 'An 1838 merchant’s house above the river, with gardens.', 'https://www.floridastateparks.org/parks-and-trails/orman-house-historic-state-park', 'Florida State Parks'),
            ('John Gorrie Museum', 'A small state museum honoring the doctor whose ice machine helped lead to air conditioning.', 'https://www.floridastateparks.org/parks-and-trails/john-gorrie-museum-state-park', 'Florida State Parks'),
            ('Apalachicola Reserve', 'The estuarine research reserve’s nature center in Eastpoint, with exhibits on the bay.', 'http://apalachicolareserve.com/', 'ANERR'),
            ('On the water', 'River cruises, fishing charters and boat tours leave from the downtown docks at Battery Park.', 'http://brockshiverguideco.com/', 'River cruises'),
        ],
    },
    'events': {
        'url': 'https://www.floridasforgottencoast.com/', 'button': 'Browse Forgotten Coast events',
        'cards': [
            ('March to May', 'Spring', 'Mild weather and the best time for the beach and the bay.'),
            ('October', 'Fall', 'Warm water, fewer crowds and usually calmer weather after summer storms.'),
            ('Early November', 'Florida Seafood Festival', 'Usually the first weekend of November, and often called Florida’s oldest maritime festival: two days in Battery Park with seafood, oyster shucking and eating contests, a blessing of the fleet, a Saturday parade down US 98 and live music. We’ve been, and the parade is great fun. About 25,000 people come, so book rooms and the rental car early, and expect a busy airport.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KAAF and pick up the rental car at the FBO, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in at the Gibson Inn and walk downtown.'),
                ('Evening', 'A beer at Oyster City, then dinner at the Owl Café.')]),
            ('DAY 2', 'The island', [
                ('Morning', 'Drive to St. George Island and climb the lighthouse.'),
                ('Midday', 'Beach time at the state park.'),
                ('Evening', 'Dinner at Lynn’s Quality Oysters on the way back.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'The Orman House or a river cruise.'),
                ('Fly home', 'About three hours to the Grand Strand.')]),
        ],
    },
    'know': [
        ('Oysters', 'The bay’s wild oyster harvest has been closed in recent years; ask where yours come from.'),
        ('Rental car', 'Reserve Quest at the FBO ahead of time.'),
        ('Military airspace', 'Tyndall and Eglin are nearby; check NOTAMs and active areas.'),
        ('Seafood Festival', 'We loved the Saturday parade. The festival weekend in early November fills the town, so book early.'),
        ('Best season', 'March to May and October to November.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
