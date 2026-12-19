"""Generate docs/andros/index.html: Andros Town / Fresh Creek, Central Andros (MYAF, airport of entry, no fuel)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'andros', 'name': 'Andros: Blue Holes, Bonefish & the Barrier Reef', 'state': 'Bahamas', 'number': 325, 'reviewed': 'December 1, 2026',
    'researched': 'December 1, 2026',
    'airport': 'MYAF', 'nm': 547, 'flight_time': '~3 hr 43 <small>min</small>', 'style': 'Lodge pickup',
    'place': 'Andros Town, Central Andros, The Bahamas',
    'description': 'The largest and wildest island in the Bahamas: land at Andros Town, an airport of entry, and stay at a lodge for diving the Andros Barrier Reef, swimming in blue holes, world-class bonefishing and Androsia batik. No fuel at Andros Town.',
    'lede': 'Blue holes, bonefish and a giant barrier reef.',
    'intro': 'Andros is the largest island in the Bahamas and one of the least developed: pine forest, mangrove creeks, inland blue holes and, just offshore, the Andros Barrier Reef, among the largest in the world. It is famous for bonefishing and diving, and most visitors stay at a lodge that meets their plane, feeds them and arranges the boats. Andros Town (MYAF), at Fresh Creek in Central Andros, is an airport of entry. It has <b>no fuel</b>; San Andros (MYAN), about 25 nm north, lists 100LL. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
    'pills': ['International', 'Diving & fishing', 'No rental car'],
    'flight': {
        'title': 'An airport of entry with no fuel.',
        'intro': 'MYAF has one paved runway, 9/27; sources give its length as about 4,050 to 4,350 ft, so check the current chart. Customs and immigration are on the field; confirm hours before you go. There is no fuel at Andros Town.',
        'fbo': ['Andros Town Airport (customs)', 'Fresh Creek, Central Andros', '242-368-2030', 'https://www.bahamas.com/getting-here/private-aviation/pilot-faqs'],
        'notes': ['No fuel: arrive with enough for the trip out, or plan a stop at San Andros (MYAN), about 25 nm north, which the Bahamas lists with 100LL. Call ahead to confirm.',
                  'Andros Town is about 155 nm from Fort Lauderdale Executive, past Bimini and across the shallow Great Bahama Bank; plan for good weather and consider a life raft.',
                  'You need a flight plan both ways, eAPIS both ways, a life jacket for everyone aboard, passports and radio licenses. See our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
                  'Plan daylight arrivals: the Bahamas says only Nassau and Freeport have runway lights for night flying.'],
        'around_title': 'Your lodge picks you up.',
        'around': 'Most lodges meet guests at the airport; arrange it when you book. Taxis are available but few, and rental cars are limited, so plan ahead.',
    },
    'stay': {
        'title': 'Lodges built around the water.',
        'intro': 'Most stays are all-inclusive lodges with diving or fishing; book well ahead.',
        'cards': [
            ('Dive lodge · Small Hope Bay', 'Small Hope Bay Lodge', 'A long-running, family-owned beachfront dive lodge a few miles north of the airport, all-inclusive, with reef and blue-hole dives.', 'https://www.smallhope.com/'),
            ('Private island · Splurge', 'Kamalame Cay', 'An all-inclusive private-island resort off Staniard Creek, north of Andros Town, with a spa and beach.', 'https://www.kamalame.com/'),
            ('Fishing lodge · Fresh Creek', 'Stafford Creek Lodge', 'A small, highly rated bonefishing lodge on Stafford Creek, north of Andros Town.', 'https://staffordcreeklodge.com/'),
            ('Fishing lodge · Behring Point', 'Andros Island Bonefish Club', 'A classic bonefishing lodge on the creeks of Central Andros, south of Andros Town.', 'https://www.androsbonefishing.com/'),
        ],
    },
    'eat': {
        'title': 'Mostly at your lodge.',
        'intro': 'Restaurants are few and far apart; lodges include meals. Ask your lodge about local spots in Fresh Creek.',
        'cards': [
            ('All-inclusive · Small Hope Bay', 'Small Hope Bay Lodge', 'Family-style Bahamian meals on the beach, included with your stay.', 'https://www.smallhope.com/'),
            ('All-inclusive · Kamalame Cay', 'Kamalame Cay', 'Resort dining on the private island, included with your stay.', 'https://www.kamalame.com/'),
        ],
    },
    'explore': {
        'title': 'Reef, blue holes and flats.',
        'intro': 'Book dives and fishing guides through your lodge.',
        'items': [
            ('Dive the Andros Barrier Reef', 'Among the largest barrier reefs in the world, with walls dropping into the Tongue of the Ocean and ocean blue holes. Small Hope Bay Lodge runs daily dives.', 'https://www.smallhope.com/', 'Small Hope Bay Lodge'),
            ('Captain Bill’s Blue Hole', 'An inland blue hole in the forest near Fresh Creek, with a deck for swimming and jumping in.', 'https://www.bahamas.com/vendor/captain-bills-blue-hole', 'Bahamas.com'),
            ('Blue Holes National Park', 'A national park protecting dozens of inland blue holes in Central Andros.', 'https://bnt.bs/explore/andros/', 'Bahamas National Trust'),
            ('Bonefishing', 'Andros calls itself the bonefishing capital of the world: miles of flats and creeks with expert local guides.', 'https://www.androsbonefishing.com/', 'Andros Island Bonefish Club'),
            ('Androsia batik', 'Watch Androsia’s hand-made batik fabric being made in Andros Town, and shop for it.', 'https://www.androsia.com/', 'Androsia'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/islands/andros', 'button': 'See Andros on Bahamas.com',
        'cards': [
            ('Winter & spring', 'Best season', 'Cooler, drier weather; prime bonefishing and diving.'),
            ('Summer', 'Calm & warm', 'Calm seas and warm water for diving; afternoon thunderstorms and bugs inland.'),
            ('June to November', 'Hurricane season', 'Watch the tropics closely and have a plan to fly home early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs hours, fuel and weather come first.',
        'days': [
            ('FRIDAY', 'Cross & clear customs', [
                ('Before', 'File your flight plan and eAPIS (then wait for CBP departure clearance), submit your Bahamas declaration, and fill up for the round trip or a stop at San Andros.'),
                ('Midday', 'Land at MYAF during customs hours, subject to weather and your actual flight plan; clear customs and meet your lodge.'),
                ('Afternoon', 'A swim at Captain Bill’s Blue Hole.'),
                ('Evening', 'Dinner at the lodge.')]),
            ('SATURDAY', 'Reef or flats', [
                ('Morning', 'Two dives on the barrier reef, or a morning on the flats with a bonefishing guide.'),
                ('Afternoon', 'Androsia batik in Andros Town.'),
                ('Evening', 'Sunset on the beach.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'File your flight plan. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Midday', 'Clear out with Bahamas Customs and pay the departure tax, fuel at San Andros if you need it, then fly to a U.S. airport of entry.')]),
        ],
    },
    'know': [
        ('No fuel at Andros Town', 'Plan the round trip, or a stop at San Andros (MYAN), which lists 100LL; call ahead.'),
        ('Book a lodge', 'Lodges meet your plane, feed you and arrange boats; restaurants and cars are scarce.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
        ('Money', 'The Bahamian dollar is pegged one-to-one to the U.S. dollar, and U.S. dollars are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
