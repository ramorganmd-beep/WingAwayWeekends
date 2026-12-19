"""Generate docs/marsh-harbour/index.html: Abaco's hub (MYAM, airport of entry with fuel), with ferries to Hope Town and the cays."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'marsh-harbour', 'name': 'Marsh Harbour & Hope Town, Abaco', 'state': 'Bahamas', 'number': 319, 'reviewed': 'November 30, 2026',
    'researched': 'November 30, 2026',
    'airport': 'MYAM', 'nm': 446, 'flight_time': '~3 hr 05 <small>min</small>', 'style': 'Rental car & ferry',
    'place': 'Marsh Harbour, Abaco, The Bahamas',
    'description': 'The hub of the Abacos, about 175 nm from Palm Beach: clear customs and buy fuel at Marsh Harbour, stay on the harbor, and take the ferry to Hope Town’s candy-striped lighthouse, beach bars and quiet cays.',
    'lede': 'Sailboats, ferries and a candy-striped lighthouse.',
    'intro': 'Marsh Harbour is the main town of the Abacos, a chain of islands and cays in the northern Bahamas, about 175 nm from Palm Beach. Its airport, Leonard M. Thompson International (MYAM), is an airport of entry with fuel and an FBO, so it’s an easy first stop in the Bahamas. Abaco was hit hard by Hurricane Dorian in 2019 and has been rebuilding since. Stay on the harbor in town, rent a car (they drive on the left), and take the ferry to Hope Town on Elbow Cay for its lighthouse, beaches and pastel cottages. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
    'pills': ['International', 'Beach', 'Ferry to Elbow Cay'],
    'flight': {
        'title': 'An airport of entry with fuel and an FBO.',
        'intro': 'MYAM has one paved runway, 9/27, about 6,100 ft long, close to sea level. Customs and immigration are on the field, and the Bahamas lists 100LL avgas here. Customs hours are listed as 1400 to 2200Z, with other hours on request; night operations need prior permission.',
        'fbo': ['Cherokee Aviation', 'Leonard M. Thompson International Airport, Marsh Harbour', '242-367-1900', 'https://cherokeeaviationfsp.com/'],
        'notes': ['Call Cherokee Aviation ahead for fuel, parking and help with customs; confirm fuel availability and price before you count on it.',
                  'You need a flight plan both ways, eAPIS both ways, a life jacket for everyone aboard, passports and radio licenses. See our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
                  'The route from Palm Beach crosses about 175 nm, mostly over water: plan the Gulf Stream crossing for good weather, and consider a life raft.',
                  'Summer brings afternoon thunderstorms, and June to November is hurricane season.'],
        'around_title': 'Drive on the left; ferry to the cays.',
        'around': 'Rental car companies serve the airport, about 10 minutes from the harbor. To get to Elbow Cay and Hope Town, or to Man-O-War Cay, take a taxi or drive to the Crossing Beach dock in Marsh Harbour and catch the ferry (G&L Ferry runs both routes). On the cays, walk or rent a golf cart.',
    },
    'stay': {
        'title': 'On the harbor, or across the water in Hope Town.',
        'intro': 'Book ahead in winter and spring, the busy sailing season.',
        'cards': [
            ('Resort & marina · Marsh Harbour', 'Abaco Beach Resort', 'A waterfront resort with a marina, pool and beach, and Colors by the Sea restaurant.', 'https://www.abacobeachresort.com/'),
            ('Harbor hotel · Marsh Harbour', 'The Conch Inn Hotel & Marina', 'A small, highly rated hotel on the harbor, a short walk from Snappas and the waterfront.', 'https://www.conchinn.com/'),
            ('Inn & marina · Hope Town', 'Hope Town Inn & Marina', 'Rooms and cottages by the harbor in Hope Town, across from the lighthouse. Reached by ferry.', 'https://www.hopetownmarina.com/'),
            ('Inn on the beach · Elbow Cay', 'The Abaco Inn', 'A small, much-loved inn on Elbow Cay, a couple of miles south of Hope Town village, set between the ocean beach and the Sea of Abaco, with a restaurant and bar. Take the ferry to Hope Town, then a short golf-cart or taxi ride south. Phone 242-699-1368.', 'https://www.abacoinn.com/'),
            ('Small hotel · Marsh Harbour', 'Island Breezes Hotel', 'A simple, friendly hotel on Bay Street, close to the harbor.', 'https://www.islandbreezeshotel.com/'),
        ],
    },
    'eat': {
        'title': 'Harbor bars and island cooking.',
        'intro': 'Hours on the islands change with the season; call ahead, especially for dinner.',
        'cards': [
            ('Waterfront · Marsh Harbour', 'Snappas Bar & Grill', 'A lively harbor-front bar and grill: fish, burgers and boats.', 'https://snappasbarandgrill.com/'),
            ('Harbor views · Marsh Harbour', 'Colors by the Sea', 'Caribbean and seafood dishes at Abaco Beach Resort, overlooking the water.', 'https://www.facebook.com/colorsbythesea242'),
            ('Lunch & dinner · Marsh Harbour', 'The Jib Room', 'A marina restaurant in Pelican Shores, known for its steak and rib nights.', 'https://www.jibroom.com/'),
            ('Hope Town', 'Cap’n Jack’s', 'On the harbor in Hope Town village: conch, fish and a deck over the water.', 'https://capnjackshopetown.com/'),
            ('Beach bar · Elbow Cay', 'On Da Beach', 'A beach bar and restaurant on the ocean side of Elbow Cay, at Turtle Hill.', 'https://turtlehill.com/'),
        ],
    },
    'explore': {
        'title': 'The lighthouse, the cays and the beaches.',
        'intro': 'Most of the best of Abaco is a ferry or boat ride from Marsh Harbour.',
        'items': [
            ('Ferry to Elbow Cay & Hope Town', 'The best day trip from Marsh Harbour: a short ferry ride across the Sea of Abaco to Elbow Cay (say “key”) and the village of Hope Town, with its harbor, lighthouse, pastel cottages and ocean beaches. Ferries leave from the Crossing Beach dock in Marsh Harbour; take a taxi or drive there and park. In Hope Town, walk the village or rent a golf cart for the beaches. Check the schedule for the last ferry back, or stay the night.', 'https://gandlferry.com/', 'G&L Ferry: schedules'),
            ('Elbow Reef Lighthouse', 'Hope Town’s famous candy-striped lighthouse, one of the last hand-wound, kerosene-burning lighthouses in the world. Climb to the top for the view.', 'https://www.elbowreeflighthousesociety.com/', 'Elbow Reef Lighthouse Society'),
            ('Nipper’s on Great Guana Cay', 'A famous beach bar on Great Guana Cay, with an ocean beach and reef just offshore. Reach it by boat or ferry.', 'https://www.nippersbar.com/', 'Nipper’s'),
            ('Rent a boat', 'The Sea of Abaco is sheltered and shallow, with cays to explore. Several companies in Marsh Harbour and Hope Town rent small boats by the day.', 'https://www.bahamas.com/islands/abacos', 'Bahamas.com'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/islands/abacos', 'button': 'See the Abacos on Bahamas.com',
        'cards': [
            ('Winter & spring', 'Best flying season', 'Cooler, drier weather and the main sailing season. Book rooms ahead.'),
            ('Summer', 'Storms & regattas', 'Calm, warm water, but hot afternoons with thunderstorms; cross early.'),
            ('June to November', 'Hurricane season', 'Watch the tropics closely and have a plan to fly home early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs hours and weather come first.',
        'days': [
            ('FRIDAY', 'Cross & clear customs', [
                ('Before', 'File your flight plan and eAPIS (then wait for CBP departure clearance), and submit your Bahamas declaration.'),
                ('Late morning', 'Land at MYAM during customs hours, subject to weather and your actual flight plan; clear customs and immigration.'),
                ('Afternoon', 'Pick up a rental car and check in on the harbor.'),
                ('Evening', 'Sunset drinks and dinner at Snappas or Colors by the Sea.')]),
            ('SATURDAY', 'Hope Town', [
                ('Morning', 'Ferry to Hope Town and climb the lighthouse.'),
                ('Lunch', 'Cap’n Jack’s on the harbor.'),
                ('Afternoon', 'A golf cart or bike to the ocean beaches; On Da Beach for a late snack.'),
                ('Evening', 'Ferry back, or stay the night in Hope Town.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'File your flight plan. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Midday', 'Fuel up, clear out with Bahamas Customs and pay the departure tax, then fly to a U.S. airport of entry, such as Palm Beach or Fort Pierce.')]),
        ],
    },
    'know': [
        ('Fuel on the field', 'The Bahamas lists 100LL at MYAM; call Cherokee Aviation ahead to confirm.'),
        ('Drive on the left', 'Rental cars are easy to find, but traffic keeps left in the Bahamas.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
        ('Money', 'The Bahamian dollar is pegged one-to-one to the U.S. dollar, and U.S. dollars are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
