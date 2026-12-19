"""Generate docs/staniel-cay/index.html: Staniel Cay in the Exuma Cays (MYES: not an airport of entry, no fuel)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'staniel-cay', 'name': 'Staniel Cay & the Swimming Pigs', 'state': 'Bahamas', 'number': 323, 'reviewed': 'December 1, 2026',
    'researched': 'December 1, 2026',
    'airport': 'MYES', 'nm': 591, 'flight_time': '~4 hr 01 <small>min</small>', 'style': 'Golf cart & boat',
    'place': 'Staniel Cay, Exuma Cays, The Bahamas',
    'description': 'A tiny island in the middle of the Exuma Cays, home of the Staniel Cay Yacht Club, a short boat ride from the swimming pigs of Big Major Cay and Thunderball Grotto. Clear customs first at an airport of entry such as Exuma International, then hop over to Staniel’s short strip.',
    'lede': 'Swimming pigs, Thunderball Grotto and a 3,000-ft strip.',
    'intro': 'Staniel Cay is a small island in the middle of the Exuma Cays, with one road, a handful of places to stay and the famous Staniel Cay Yacht Club. From here, the swimming pigs of Big Major Cay and Thunderball Grotto, the underwater cave from the James Bond films, are each a few minutes away by boat. Staniel Cay is <b>not an airport of entry</b> and has <b>no fuel</b>, so clear customs and fill up first, at Exuma International (MYEF), about 50 nm southeast, or Nassau, then hop over. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
    'pills': ['International', 'Beach', 'No rental car'],
    'flight': {
        'title': 'A short strip: clear customs and fuel up first.',
        'intro': 'MYES has one paved runway, about 3,030 ft long and 75 ft wide, close to sea level and next to the water. Sources disagree on the runway numbers, so check the current chart. There is no FBO, no fuel and no customs on the field.',
        'fbo': ['Staniel Cay Airport (no FBO)', 'Staniel Cay, Exuma Cays', '242-355-2024 (Staniel Cay Yacht Club)', 'https://stanielcay.com/'],
        'notes': ['Not an airport of entry: land first at Exuma International (MYEF), Nassau or another airport of entry to clear customs, buy fuel, then fly the short hop to Staniel Cay.',
                  'No fuel on the island: you fly out on what you landed with. Plan the round trip to your next fuel stop with reserves.',
                  'The runway is short and ends at the water: check your landing and takeoff numbers, the wind and your weight before you commit. Daylight only.',
                  'Call the Staniel Cay Yacht Club ahead about your arrival, parking and a ride; it is the island’s gathering place.'],
        'around_title': 'Golf cart or walk; boats to the cays.',
        'around': 'The island is small: walk or rent a golf cart, for example through Isles Inn (242-355-2007). The swimming pigs, Thunderball Grotto and the sandbars are reached by boat: rent a small boat or book a guide.',
    },
    'stay': {
        'title': 'Small and on the water.',
        'intro': 'There are only a few places to stay; book early, especially in winter and spring.',
        'cards': [
            ('Yacht club · Staniel Cay', 'Staniel Cay Yacht Club', 'Colorful waterfront cottages, a marina, and the island’s main bar and restaurant. Each stay usually comes with a small boat or golf cart; ask when you book.', 'https://stanielcay.com/'),
            ('Small resort · By the airstrip', 'Embrace Resort', 'Modern rooms and suites a short walk from the airstrip, with the Flyin’ Pig Café.', 'https://www.embraceresort.com/'),
            ('Inn · Staniel Cay', 'Isles Inn', 'A small inn with rooms and golf-cart rentals, close to the beach.', 'https://www.islesinnbahamas.com/'),
            ('Private island · Splurge', 'Fowl Cay Resort', 'An all-inclusive private-island resort near Staniel Cay, with villas and your own boat.', 'https://www.fowlcay.com/'),
        ],
    },
    'eat': {
        'title': 'The yacht club and a café by the strip.',
        'intro': 'Choices are few on a small island; reserve dinner at the yacht club.',
        'cards': [
            ('Bar & dinner · Waterfront', 'Staniel Cay Yacht Club', 'The island’s classic bar and restaurant over the water, where pilots, boaters and locals all end up. Reserve dinner ahead.', 'https://stanielcay.com/'),
            ('Café · By the airstrip', 'Flyin’ Pig Café', 'A highly rated café at Embrace Resort for breakfast, coffee and lunch, steps from the runway.', 'https://cafe.embraceresort.com/'),
        ],
    },
    'explore': {
        'title': 'Pigs, a grotto and sandbars.',
        'intro': 'Everything here is by boat; go at slack tide for the grotto, and check the weather.',
        'items': [
            ('The swimming pigs', 'On Big Major Cay, a few minutes north by boat, pigs swim out to meet visitors. Follow local guidance: don’t feed them on the sand or bring alcohol to the beach.', 'https://stanielcayadventures.com/', 'Staniel Cay Adventures'),
            ('Thunderball Grotto', 'A cave in a small cay where the James Bond film Thunderball was shot. Snorkel in at slack low tide to see light pour through openings in the roof onto the fish.', 'https://stanielcayadventures.com/', 'Staniel Cay Adventures'),
            ('Rent a boat', 'Small boats let you explore the cays, sandbars and beaches on your own. Several companies on the island rent them by the day.', 'https://www.stanielrentals.com/', 'Staniel Rentals'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/islands/exumas', 'button': 'See the Exumas on Bahamas.com',
        'cards': [
            ('Winter & spring', 'Best season', 'Cooler, drier weather and the busiest boating season; book rooms early.'),
            ('Summer', 'Calm & hot', 'Calm, warm water, but hot afternoons with thunderstorms; fly early.'),
            ('June to November', 'Hurricane season', 'Watch the tropics closely and have a plan to fly home early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs hours, fuel and weather come first.',
        'days': [
            ('FRIDAY', 'Customs, fuel, then the hop', [
                ('Before', 'File your flight plan and eAPIS (then wait for CBP departure clearance), and submit your Bahamas declaration.'),
                ('Midday', 'Land at Exuma International (MYEF), clear customs and immigration and fill up.'),
                ('Afternoon', 'Fly the short hop to Staniel Cay, subject to weather and your runway numbers.'),
                ('Evening', 'Sunset drinks and dinner at the yacht club.')]),
            ('SATURDAY', 'Pigs & the grotto', [
                ('Morning', 'Boat to the swimming pigs on Big Major Cay.'),
                ('Midday', 'Snorkel Thunderball Grotto at slack tide.'),
                ('Afternoon', 'A sandbar and a nap.'),
                ('Evening', 'Dinner at the yacht club.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'Fly to an airport of entry with fuel, such as Exuma International or Nassau, to fuel and clear out; then file U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Midday', 'Fly home to a U.S. airport of entry.')]),
        ],
    },
    'know': [
        ('Not an airport of entry', 'Clear customs first at Exuma International, Nassau or another airport of entry.'),
        ('No fuel', 'Fill up before you come; you fly out on what you landed with.'),
        ('Short runway', 'About 3,030 ft and ending at the water: check your numbers, daylight only.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
