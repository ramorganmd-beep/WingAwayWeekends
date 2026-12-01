"""Generate docs/churchill/index.html: Churchill, Manitoba (CYYQ): polar bears and belugas."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'churchill', 'name': 'Churchill: Polar Bears & Belugas', 'state': 'Manitoba', 'number': 340, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYYQ', 'nm': 1617, 'flight_time': '~11 hr 00 <small>min</small>', 'style': 'Walk & tour vehicles',
    'place': 'Churchill, Manitoba',
    'description': 'The polar bear capital of the world, on the shore of Hudson Bay: tundra-vehicle tours among the bears in the fall, thousands of beluga whales in summer, and the northern lights, in a town with no road in. An expedition, not a weekend hop.',
    'lede': 'Polar bears, belugas and the northern lights.',
    'intro': 'Churchill sits on the shore of Hudson Bay, reachable only by air or rail. Every fall, polar bears gather nearby waiting for the bay to freeze, and specially built tundra vehicles take visitors out among them. In summer, thousands of beluga whales fill the Churchill River, and the northern lights dance overhead much of the year. This is an expedition for an experienced, well-equipped crew: about 540 nm north of Winnipeg over remote country, with uncertain avgas. Churchill Airport (CYYQ) has a long paved runway a few miles east of town.',
    'pills': ['Wildlife', 'Northern lights', 'Expedition'],
    'flight': {
        'title': 'A remote trip: plan fuel and survival gear first.',
        'intro': 'CYYQ has a paved, lighted runway, 15/33, about 9,200 ft long, and a 4,000-ft gravel runway, close to sea level. 100LL availability is uncertain: pilots have reported needing to pre-arrange drums. Confirm fuel with the airport and suppliers before you commit, and plan fuel stops such as Thompson (CYTH) on the way. It isn’t listed as an airport of entry; from the U.S., clear customs first at Winnipeg (CYWG).',
        'fbo': ['Churchill Airport (Transport Canada)', 'Airport Rd, Churchill, MB', 'Check the CFS for contact details', 'https://tc.canada.ca/en/aviation/operating-airports-aerodromes/list-airports-owned-transport-canada/churchill-airport'],
        'notes': ['Carry survival gear for the remote north, and file a flight plan.',
                  'Weather on Hudson Bay changes fast: fog, low cloud, strong winds and, in the fall, snow and icing.',
                  'Polar bears roam near town and the airport in the fall; don’t walk alone outside town, and follow local guidance.',
                  'Book tours and rooms long in advance, especially for bear season.'],
        'around_title': 'Walk in town; tours do the rest.',
        'around': 'Town is a few miles from the airport; most hotels and tour companies offer pickup. Tours provide the vehicles for bears and whales. Don’t walk outside the townsite, especially at night in bear season.',
    },
    'stay': {
        'title': 'Small inns in a small town.',
        'intro': 'Few rooms; book a year ahead for bear season.',
        'cards': [
            ('Inn · Kelsey Blvd', 'Polar Inn & Suites', 'A highly rated small hotel in town.', 'https://www.polarinn.com/'),
            ('Inn · Downtown', 'Tundra Inn', 'A friendly inn with a pub in the heart of town.', 'https://www.tundrainn.com/'),
            ('Lodge & tours', 'Lazy Bear Lodge', 'A log lodge with a café, running its own bear and whale tours.', 'https://www.lazybearlodge.com/'),
        ],
    },
    'eat': {
        'title': 'Northern cooking.',
        'intro': 'Choices are few; hours follow the tour seasons.',
        'cards': [
            ('Café · Lazy Bear Lodge', 'Lazy Bear Café', 'Northern cooking in a log lodge, including Arctic char.', 'https://www.lazybearlodge.com/'),
            ('Pub · Tundra Inn', 'Tundra Inn', 'A casual pub and dining room in town.', 'https://www.tundrainn.com/'),
        ],
    },
    'explore': {
        'title': 'Bears, whales and history.',
        'intro': 'Book months ahead; bear season sells out.',
        'items': [
            ('Polar bear tours (October–November)', 'Tundra vehicles take you out among the bears waiting for the bay to freeze.', 'https://www.frontiersnorth.com/', 'Frontiers North'),
            ('Beluga whales (July–August)', 'Boat and kayak tours among thousands of belugas in the Churchill River.', 'https://www.seanorthtours.com/', 'Sea North Tours'),
            ('Itsanitaq Museum', 'A remarkable collection of Inuit carvings and artifacts.', 'https://www.travelmanitoba.com/listings/itsanitaq-museum/555/', 'Travel Manitoba'),
        ],
    },
    'events': {
        'url': 'https://www.travelmanitoba.com/', 'button': 'See Travel Manitoba',
        'cards': [
            ('July to August', 'Beluga season', 'Thousands of belugas in the river; mild weather.'),
            ('October to November', 'Polar bear season', 'The famous bear season; cold, windy and busy.'),
            ('January to March', 'Northern lights', 'Clear, very cold nights; serious winter flying.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample three-night trip. No bookings or availability confirmed; fuel and weather come first.',
        'days': [
            ('DAY 1', 'North to the bay', [
                ('All day', 'Fly north with a planned fuel stop, subject to weather and your actual flight plan; land at CYYQ.'),
                ('Evening', 'Dinner at the Lazy Bear Café.')]),
            ('DAY 2', 'Bears or belugas', [
                ('All day', 'A tundra-vehicle bear tour (fall) or a beluga boat tour (summer).'),
                ('Night', 'Watch for the northern lights.')]),
            ('DAY 3', 'Town and history', [
                ('Morning', 'The Itsanitaq Museum.'),
                ('Afternoon', 'A guided walk or a second tour.')]),
            ('DAY 4', 'Fly south', [
                ('Morning', 'Confirm fuel and weather, then fly south.')]),
        ],
    },
    'know': [
        ('Fuel', 'Avgas is uncertain; confirm or pre-arrange before you go.'),
        ('Remote', 'No roads in; carry survival gear and file a flight plan.'),
        ('Bear safety', 'Polar bears are dangerous; follow local guidance and stay in town.'),
        ('Book early', 'Bear-season rooms and tours sell out a year ahead.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
