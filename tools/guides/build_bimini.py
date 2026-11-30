"""Generate docs/bimini/index.html: the closest Bahamas island to Florida (South Bimini, MYBS, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'bimini', 'name': 'Bimini, Bahamas', 'state': 'Bahamas', 'number': 318, 'reviewed': 'November 30, 2026',
    'researched': 'November 30, 2026',
    'airport': 'MYBS', 'nm': 483, 'flight_time': '~3 hr 20 <small>min</small>', 'style': 'Taxi, water taxi & golf cart',
    'place': 'Bimini, The Bahamas',
    'description': 'The closest Bahamas island to Florida, about 50 nm from Fort Lauderdale or Palm Beach: clear customs at South Bimini, take the water taxi to Alice Town, and spend the weekend on golf carts, conch salad, turquoise water and Hemingway history.',
    'lede': 'Your first island in the Bahamas, 50 miles from Florida.',
    'intro': 'Bimini is the easiest way to fly your own plane to the Bahamas. It is about 50 nautical miles from Fort Lauderdale or Palm Beach, so the Gulf Stream crossing takes about 20 minutes in a Cirrus. South Bimini (MYBS) is an airport of entry, so you clear customs and immigration right where you land. A taxi and a short water taxi take you to Alice Town on North Bimini, where golf carts, beach bars and marinas line the island’s one main road. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
    'pills': ['International', 'Beach', 'No rental car'],
    'flight': {
        'title': 'Over the Gulf Stream, and through customs.',
        'intro': 'South Bimini (MYBS) has one paved runway, 10/28, about 5,400 to 5,600 ft long; the Bahamas Ministry of Tourism lists it as an airport of entry with <b>no fuel</b>. Plan on daylight operations only: the Bahamas says only Nassau and Freeport have runway lights for night flying.',
        'fbo': ['South Bimini Airport (customs)', 'South Bimini, The Bahamas', '242-347-3101', 'https://www.bahamas.com/getting-here/private-aviation/pilot-faqs'],
        'notes': ['There is no fuel on Bimini: fill up in Florida for the round trip plus reserves. The nearest Bahamas avgas is at Freeport (MYGF) or Nassau (MYNN).',
                  'Customs and immigration hours are published as 9 a.m. to 5 p.m. Eastern (1400 to 2200Z); call ahead to confirm, and plan to arrive with time to spare.',
                  'You need a flight plan (DVFR or IFR) both ways, eAPIS both ways, a life jacket for everyone aboard, passports and radio licenses. See our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
                  'Afternoon thunderstorms are common over Florida and the Gulf Stream in summer; plan morning crossings.'],
        'around_title': 'Taxi, water taxi, golf cart.',
        'around': 'Taxis meet flights at the airport for the short ride to the ferry dock; a water taxi crosses the narrow channel to Alice Town on North Bimini. On North Bimini, rent a golf cart or walk.',
    },
    'stay': {
        'title': 'On the water in Alice Town, or by the beach.',
        'intro': 'Most places to stay are on North Bimini, a short water-taxi ride from the airport.',
        'cards': [
            ('Marina resort · Alice Town', 'Bimini Big Game Club Resort & Marina', 'A classic sportfishing resort and marina in Alice Town, with the Bimini Seafood Company & Conch Bar on site.', 'https://biggameclubbimini.com/'),
            ('Resort · North Bimini', 'Resorts World Bimini', 'A large resort with a beach, pools, a marina and a casino, at the north end of the island.', 'https://rwbimini.com/'),
            ('Small hotel · Alice Town', 'Bimini Big John’s', 'A small waterfront hotel with a bar and restaurant, in the middle of Alice Town.', 'https://biminisbigjohns.com/'),
            ('Beach resort · South Bimini', 'Bimini Cove Resort & Marina', 'On South Bimini, near the airport and the beach, if you would rather skip the water taxi.', 'https://www.biminicoveresort.com/'),
        ],
    },
    'eat': {
        'title': 'Conch salad and fresh fish.',
        'intro': 'Hours on a small island change with the season; call ahead, especially for dinner.',
        'cards': [
            ('Conch · Bailey Town', 'Stuart’s Conch Stand', 'Conch salad made to order by the water: the snack that defines Bimini. Phone 242-347-2474.', 'https://www.google.com/maps/search/?api=1&query=Stuart+Conch+Salad+Stand+Bimini'),
            ('Seafood · Alice Town', 'Bimini Seafood Company & Conch Bar', 'Seafood and conch at the Big Game Club, overlooking the marina.', 'https://biggameclubbimini.com/dining'),
            ('Local favorite · Alice Town', 'Brennen’s Grill', 'A small, highly rated spot on Kings Highway for Bahamian plates and fresh fish. Phone 242-478-3637.', 'https://www.google.com/maps/search/?api=1&query=Brennen%27s+Grill+Alice+Town+Bimini'),
            ('Beach bar · Porgy Bay', 'Smitty’s Beach Bar & Restaurant', 'Toes-in-the-sand lunch and drinks on the beach. Phone 242-359-4075.', 'https://www.google.com/maps/search/?api=1&query=Smitty%27s+Beach+Bar+Bimini'),
        ],
    },
    'explore': {
        'title': 'Turquoise water, sharks and Hemingway.',
        'intro': 'Book boat and dive trips ahead; they depend on wind and sea conditions.',
        'items': [
            ('Radio Beach', 'The beach in Alice Town: soft sand and very clear water, a short walk from the hotels.', 'https://www.google.com/maps/search/?api=1&query=Radio+Beach+Bimini', 'Beach'),
            ('Snorkel and dive trips', 'The SS Sapona wreck, the Bimini Road stones, reefs and, in season, wild dolphins. Neal Watson’s Bimini Scuba Center is at the Big Game Club.', 'https://www.biminiscubacenter.com/', 'Bimini Scuba Center'),
            ('Dolphin House Museum', 'A house built by hand from recycled materials and found objects, and a museum of Bimini history. Admission is about $20 a person.', 'https://www.google.com/maps/search/?api=1&query=Dolphin+House+Museum+Bimini', 'Museum'),
            ('Bimini Biological Field Station (Shark Lab)', 'A shark research station on South Bimini, known worldwide for lemon and great hammerhead shark research. Check ahead for any public visits or talks.', 'https://www.google.com/maps/search/?api=1&query=Bimini+Biological+Field+Station', 'Shark Lab'),
            ('Island tour', 'Local guides show you the island’s history, from Hemingway’s fishing years to the Prohibition rumrunners.', 'https://tourbimini.com/', 'Bimini Island Tours'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/islands/bimini', 'button': 'See Bimini on Bahamas.com',
        'cards': [
            ('Winter & spring', 'Best flying season', 'Cooler, drier weather and fewer afternoon storms. Great hammerhead shark dives run roughly December through March.'),
            ('Summer', 'Storms & fishing', 'Calm water and big-game fishing, but hot afternoons with thunderstorms; cross early.'),
            ('June to November', 'Hurricane season', 'Watch the tropics closely and have a plan to fly home early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs hours and weather come first.',
        'days': [
            ('FRIDAY', 'Cross & clear customs', [
                ('Before', 'Fuel up in Florida for the round trip, file your flight plan and eAPIS, and submit your Bahamas declaration.'),
                ('Late morning', 'Land at MYBS during customs hours, subject to weather and your actual flight plan; clear customs and immigration.'),
                ('Afternoon', 'Taxi and water taxi to Alice Town; rent a golf cart, then Radio Beach.'),
                ('Evening', 'Dinner overlooking the marina.')]),
            ('SATURDAY', 'On the water', [
                ('Morning', 'A snorkel or dive trip, or a boat to the sandbars.'),
                ('Lunch', 'Conch salad at Stuart’s.'),
                ('Afternoon', 'The Dolphin House Museum and a golf-cart loop of the island.'),
                ('Evening', 'Sunset at a beach bar.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'File eAPIS and your flight plan; call U.S. Customs at your arrival airport.'),
                ('Midday', 'Clear out with Bahamas Customs and pay the departure tax, then fly to a U.S. airport of entry, such as Fort Lauderdale Executive or Palm Beach.')]),
        ],
    },
    'know': [
        ('No fuel', 'There is no fuel on Bimini. Fill up in Florida for the round trip.'),
        ('Daylight & customs hours', 'Plan to arrive and leave in daylight, within customs hours.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
        ('Money', 'The Bahamian dollar is pegged one-to-one to the U.S. dollar, and U.S. dollars are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
