"""Generate docs/treasure-cay/index.html: Treasure Cay (MYAT, airport of entry) and Green Turtle Cay by ferry, Abacos."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'treasure-cay', 'name': 'Treasure Cay & Green Turtle Cay, Abaco', 'state': 'Bahamas', 'number': 324, 'reviewed': 'December 1, 2026',
    'researched': 'December 1, 2026',
    'airport': 'MYAT', 'nm': 429, 'flight_time': '~2 hr 55 <small>min</small>', 'style': 'Taxi, ferry & golf cart',
    'place': 'Treasure Cay, Abaco, The Bahamas',
    'description': 'Land at Treasure Cay in the northern Abacos, an airport of entry, for one of the most beautiful beaches in the Bahamas, then take the ferry to Green Turtle Cay and the old loyalist village of New Plymouth: golf carts, beach bars and quiet water.',
    'lede': 'A famous beach, and a ferry to an old island village.',
    'intro': 'Treasure Cay, in the northern Abacos, is known for its long, curving beach of soft white sand and shallow turquoise water. A few miles north, a short ferry ride takes you to Green Turtle Cay and New Plymouth, a village founded by loyalists in the 1780s, with narrow lanes, pastel houses, beach bars and golf carts. Treasure Cay airport (MYAT) is an airport of entry with a long runway. Abaco was hit hard by Hurricane Dorian in 2019 and has been rebuilding since. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
    'pills': ['International', 'Beach', 'Ferry to Green Turtle Cay'],
    'flight': {
        'title': 'A long runway and customs; check on avgas.',
        'intro': 'MYAT has one paved runway, 14/32, about 7,000 ft long and 150 ft wide, close to sea level. It is an airport of entry; published customs hours are 1400 to 2200Z, though one source lists weekdays only, so call ahead. Jet A is listed; avgas is listed by some sources but not by the Bahamas government, so <b>don’t count on 100LL</b>. Marsh Harbour (MYAM), about 21 nm southeast, lists 100LL.',
        'fbo': ['Treasure Cay airport (Bahamas government)', 'Treasure Cay, Abaco', '242-365-8919', 'https://www.bahamas.com/getting-here/private-aviation/pilot-faqs'],
        'notes': ['Confirm customs hours and fuel before you go; plan to arrive with enough avgas to reach Marsh Harbour or home if needed.',
                  'You need a flight plan both ways, eAPIS both ways, a life jacket for everyone aboard, passports and radio licenses. See our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
                  'Treasure Cay is about 150 nm from Fort Lauderdale Executive, mostly over water; plan for good weather and consider a life raft.',
                  'Plan daylight arrivals: the Bahamas says only Nassau and Freeport have runway lights for night flying.'],
        'around_title': 'Taxi, ferry, golf cart.',
        'around': 'Taxis meet flights. For Treasure Cay, it’s a short ride to the beach and marina; rent a golf cart or a car there. For Green Turtle Cay, take a taxi to the ferry dock a few minutes north of the airport, then the Green Turtle Cay Ferry (242-475-3841) across to New Plymouth, and get around by golf cart.',
    },
    'stay': {
        'title': 'On the beach, or across on Green Turtle Cay.',
        'intro': 'Book ahead in winter and spring.',
        'cards': [
            ('Beach resort · Treasure Cay', 'Bahama Beach Club', 'Condos right on Treasure Cay Beach, with a pool.', 'https://www.bahamabeachclub.com/'),
            ('Resort & marina · Green Turtle Cay', 'Green Turtle Club', 'A classic Abaco resort and marina on White Sound, with a restaurant and bar. Take the ferry from the dock north of the airport.', 'https://greenturtleclub.com/'),
            ('Beach resort · Green Turtle Cay', 'Bluff House Beach Resort & Marina', 'On a hill above the beach and White Sound, with the Boathouse Restaurant.', 'https://bluffhouse.com/'),
        ],
    },
    'eat': {
        'title': 'Beach bars and New Plymouth favorites.',
        'intro': 'Small-island hours change with the season; call ahead, especially for dinner.',
        'cards': [
            ('Beach bar · Treasure Cay', 'Treasure Sands Club', 'A beach club restaurant and bar on Treasure Cay, with a pool and lunch by the water.', 'https://www.treasuresandsclub.com/'),
            ('Sunset bar · Green Turtle Cay', 'Pineapples Bar & Grill', 'A waterfront bar and grill by the harbor in New Plymouth, popular for sunset. Phone 242-365-4226.', 'https://www.facebook.com/pineapplessunset'),
            ('Waterfront · New Plymouth', 'Sundowners', 'A casual waterfront bar and restaurant in New Plymouth. Phone 242-816-0925.', 'https://www.facebook.com/SundownersGTC'),
            ('Dinner · Green Turtle Cay', 'Green Turtle Club', 'Dinner at the resort on White Sound; reserve ahead.', 'https://greenturtleclub.com/'),
        ],
    },
    'explore': {
        'title': 'The beach, the village and the cays.',
        'intro': 'A golf cart and a boat are all you need.',
        'items': [
            ('Treasure Cay Beach', 'A long crescent of soft white sand and shallow, clear water, often named among the best beaches in the world.', 'https://www.bahamas.com/vendor/treasure-cay-beach', 'Bahamas.com'),
            ('New Plymouth', 'Walk the lanes of a village founded by loyalists after the American Revolution: pastel houses, churches and the harbor.', 'https://www.greenturtleferry.com/', 'Green Turtle Cay Ferry'),
            ('Albert Lowe Museum', 'A small museum of island history in a restored 19th-century house in New Plymouth.', 'https://www.albertlowemuseum.org/', 'Albert Lowe Museum'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/islands/abacos', 'button': 'See the Abacos on Bahamas.com',
        'cards': [
            ('Winter & spring', 'Best season', 'Cooler, drier weather and the main boating season; book early.'),
            ('Summer', 'Calm & warm', 'Calm, warm water, but afternoon thunderstorms; cross early.'),
            ('June to November', 'Hurricane season', 'Watch the tropics closely and have a plan to fly home early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs hours, fuel and weather come first.',
        'days': [
            ('FRIDAY', 'Cross & clear customs', [
                ('Before', 'File your flight plan and eAPIS (then wait for CBP departure clearance), and submit your Bahamas declaration.'),
                ('Midday', 'Land at MYAT during customs hours, subject to weather and your actual flight plan; clear customs and immigration.'),
                ('Afternoon', 'Taxi to the ferry dock and cross to Green Turtle Cay; pick up a golf cart.'),
                ('Evening', 'Sunset at Pineapples, then dinner.')]),
            ('SATURDAY', 'Village & beach', [
                ('Morning', 'New Plymouth and the Albert Lowe Museum.'),
                ('Afternoon', 'Ferry back for a few hours on Treasure Cay Beach, or a boat to the cays.'),
                ('Evening', 'Dinner on White Sound.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'File your flight plan. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Midday', 'Clear out with Bahamas Customs and pay the departure tax; fuel at Marsh Harbour if you need avgas; fly to a U.S. airport of entry.')]),
        ],
    },
    'know': [
        ('Avgas uncertain', 'Jet A is listed at MYAT; for 100LL, plan on Marsh Harbour (MYAM) unless the airport confirms otherwise.'),
        ('Ferry to Green Turtle', 'The Green Turtle Cay Ferry runs from a dock a few minutes north of the airport; check the schedule.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
        ('Money', 'The Bahamian dollar is pegged one-to-one to the U.S. dollar, and U.S. dollars are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
