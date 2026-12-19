"""Generate docs/harbour-island/index.html: North Eleuthera (MYEH, airport of entry with fuel) and a water taxi to Harbour Island."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'harbour-island', 'name': 'Harbour Island & North Eleuthera', 'state': 'Bahamas', 'number': 320, 'reviewed': 'November 30, 2026',
    'researched': 'November 30, 2026',
    'airport': 'MYEH', 'nm': 511, 'flight_time': '~3 hr 30 <small>min</small>', 'style': 'Taxi, water taxi & golf cart',
    'place': 'Harbour Island, Eleuthera, The Bahamas',
    'description': 'Clear customs and buy fuel at North Eleuthera, take a five-minute taxi and a short water taxi to Harbour Island, and spend the weekend on golf carts, the pink sand of Pink Sands Beach and the pastel streets of Dunmore Town.',
    'lede': 'Pink sand, pastel cottages and golf carts.',
    'intro': 'Harbour Island, which locals call Briland, is a small island off the north end of Eleuthera, famous for its three miles of pink-tinged sand. North Eleuthera (MYEH) is an airport of entry with fuel and an FBO. From there, a short taxi ride takes you to the dock and a water taxi crosses to Dunmore Town, a village of pastel cottages, small hotels and very good restaurants. There are almost no cars on Harbour Island; everyone gets around by golf cart. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
    'pills': ['International', 'Beach', 'No rental car'],
    'flight': {
        'title': 'An airport of entry with fuel, five minutes from the dock.',
        'intro': 'MYEH has one paved runway, 7/25, about 6,000 ft long, close to sea level, with UNICOM on 122.8. Customs and immigration are on the field; published hours are 1400 to 2200Z, though one source lists weekdays only, so call ahead. White Crown Aviation, the FBO, lists 100LL.',
        'fbo': ['White Crown Aviation', 'North Eleuthera Airport', '242-335-1650', 'https://www.whitecrownaviation.com/'],
        'notes': ['Call White Crown Aviation ahead to confirm fuel, parking and customs hours.',
                  'You need a flight plan both ways, eAPIS both ways, a life jacket for everyone aboard, passports and radio licenses. See our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
                  'The flight from Fort Lauderdale or Palm Beach is about 200 nm, mostly over water; consider a life raft and plan for good weather.',
                  'Plan daylight arrivals: the Bahamas says only Nassau and Freeport have runway lights for night flying.'],
        'around_title': 'Taxi, water taxi, golf cart.',
        'around': 'Taxis meet flights for the short ride to the Three Island Dock, where water taxis cross to Harbour Island. On the island, rent a golf cart, such as Dunmore Rentals (242-557-7897), or walk.',
    },
    'stay': {
        'title': 'Small hotels by the pink sand or the harbor.',
        'intro': 'Harbour Island hotels are small and book up in winter and spring; reserve early.',
        'cards': [
            ('Beach hotel · Pink Sands', 'Coral Sands Inn & Cottages', 'On Pink Sands Beach, with cottages and ocean-view rooms.', 'https://www.coralsands.com/'),
            ('Beach resort · Pink Sands', 'Pink Sands Resort', 'Cottages in tropical gardens on Pink Sands Beach.', 'https://www.pinksandsresort.com/'),
            ('Beach hotel · Dunmore Town', 'The Dunmore', 'A small hotel on the beach with a well-known restaurant.', 'https://www.dunmorebeach.com/'),
            ('Marina resort · Harbor side', 'Valentines Resort & Marina', 'On the harbor side of Dunmore Town, with a marina, pool and Rooster Tail Bar & Grill.', 'https://www.valentinesresort.com/'),
            ('Harbor hotel · Bay Street', 'The Landing', 'A historic harbor-front inn and restaurant on Bay Street, steps from the government dock.', 'https://thelandinghi.com/'),
        ],
    },
    'eat': {
        'title': 'Some of the best food in the islands.',
        'intro': 'Reserve dinner in season. Hours change with the season, so call ahead.',
        'cards': [
            ('Lunch · Colebrook Street', 'Sip Sip', 'A famous lunch spot known for conch chili and fresh salads, now at Romora Bay on Colebrook Street. Call 242-333-3316.', 'https://www.bahamas.com/plan-your-trip/restaurants/sip-sip'),
            ('Conch · Bay Street', 'Queen Conch', 'Conch salad made fresh at a stand on the harbor. Phone 242-333-3811.', 'https://www.bahamas.com/vendor/queen-conch'),
            ('Italian · Dunmore Town', 'Acquapazza', 'An Italian wine bar and restaurant in Dunmore Town.', 'https://www.acquapazzabahamas.net/menu'),
            ('Dinner · Bay Street', 'Rock House', 'Dinner at a stylish small hotel overlooking the harbor.', 'https://www.rockhousebahamas.com/'),
        ],
    },
    'explore': {
        'title': 'Pink sand, Dunmore Town and North Eleuthera.',
        'intro': 'Most visitors never need more than a golf cart and a swimsuit.',
        'items': [
            ('Pink Sands Beach', 'Three miles of soft, pink-tinged sand on the ocean side of the island, calm and quiet much of the year.', 'https://www.google.com/maps/search/?api=1&query=Pink+Sands+Beach+Harbour+Island', 'Beach'),
            ('Dunmore Town', 'Walk or ride the lanes of one of the oldest towns in the Bahamas: pastel cottages, picket fences, churches and small shops.', 'https://www.bahamas.com/islands/eleuthera-harbour-island', 'Bahamas.com'),
            ('Glass Window Bridge', 'On Eleuthera, a narrow spot where the deep-blue Atlantic and the turquoise Bight of Eleuthera nearly meet. A drive south of the airport.', 'https://www.bahamas.com/vendor/glass-window-bridge', 'Bahamas.com'),
            ('Preacher’s Cave', 'A historic cave in North Eleuthera where some of the first European settlers of the Bahamas sheltered in the 1640s.', 'https://www.google.com/maps/search/?api=1&query=Preacher%27s+Cave+Eleuthera', 'History'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/islands/eleuthera-harbour-island', 'button': 'See Eleuthera & Harbour Island',
        'cards': [
            ('Winter & spring', 'Best season', 'Cooler, drier weather; the busiest time on Harbour Island, so book early.'),
            ('Summer', 'Quiet & warm', 'Calm, warm water and fewer visitors, but afternoon thunderstorms; cross early.'),
            ('June to November', 'Hurricane season', 'Watch the tropics closely and have a plan to fly home early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs hours and weather come first.',
        'days': [
            ('FRIDAY', 'Cross & clear customs', [
                ('Before', 'File your flight plan and eAPIS (then wait for CBP departure clearance), and submit your Bahamas declaration.'),
                ('Midday', 'Land at MYEH during customs hours, subject to weather and your actual flight plan; clear customs and immigration.'),
                ('Afternoon', 'Taxi and water taxi to Harbour Island; pick up a golf cart and head to Pink Sands Beach.'),
                ('Evening', 'Dinner on Bay Street.')]),
            ('SATURDAY', 'Briland', [
                ('Morning', 'A swim and a walk on Pink Sands Beach.'),
                ('Lunch', 'Sip Sip, or conch salad at Queen Conch.'),
                ('Afternoon', 'A golf-cart loop of Dunmore Town.'),
                ('Evening', 'Sunset over the harbor, then dinner.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'File your flight plan. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Midday', 'Water taxi back, fuel up, clear out with Bahamas Customs and pay the departure tax, then fly to a U.S. airport of entry.')]),
        ],
    },
    'know': [
        ('Fuel on the field', 'White Crown Aviation lists 100LL at MYEH; call ahead to confirm.'),
        ('No car needed', 'Taxi, water taxi and golf carts get you everywhere on Harbour Island.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
        ('Money', 'The Bahamian dollar is pegged one-to-one to the U.S. dollar, and U.S. dollars are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
