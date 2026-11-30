"""Generate docs/exumas/index.html: George Town, Great Exuma (MYEF, airport of entry with fuel)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'exumas', 'name': 'George Town & the Exumas', 'state': 'Bahamas', 'number': 321, 'reviewed': 'November 30, 2026',
    'researched': 'November 30, 2026',
    'airport': 'MYEF', 'nm': 633, 'flight_time': '~4 hr 18 <small>min</small>', 'style': 'Rental car & water taxi',
    'place': 'George Town, Great Exuma, The Bahamas',
    'description': 'Fly to Great Exuma, an airport of entry with fuel, and spend the weekend in George Town: water taxis to Stocking Island and Chat ’N’ Chill, the Tropic of Cancer Beach, and boat trips through the Exuma Cays to the swimming pigs.',
    'lede': 'The bluest water in the Bahamas.',
    'intro': 'The Exumas are a 120-mile chain of cays, sandbars and water in every shade of blue, in the middle of the Bahamas. Exuma International (MYEF), near George Town on Great Exuma, is an airport of entry with fuel and an FBO, so it’s an easy base for a weekend. Rent a car, stay on Elizabeth Harbour, and take a water taxi to Stocking Island’s beaches. For the famous swimming pigs, book a full-day boat tour through the cays. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
    'pills': ['International', 'Beach', 'Boat trips'],
    'flight': {
        'title': 'A long runway, customs and fuel.',
        'intro': 'MYEF has one paved runway, 12/30, about 7,000 ft long, close to sea level. Customs and immigration are on the field; published hours are 1400 to 2200Z, though one source lists weekdays only, so call ahead. Odyssey Aviation, the FBO, lists 100LL and Jet A. Night operations need prior permission.',
        'fbo': ['Odyssey Aviation', 'Exuma International Airport, Moss Town', '242-702-0261', 'https://www.odysseyaviation.com/'],
        'notes': ['Call Odyssey Aviation ahead to confirm fuel, parking and customs hours.',
                  'You need a flight plan both ways, eAPIS both ways, a life jacket for everyone aboard, passports and radio licenses. See our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
                  'Great Exuma is about 280 nm from Fort Lauderdale, mostly over water and past Nassau’s airspace; plan the fuel, file through Nassau as required, and consider a life raft.',
                  'Plan daylight arrivals: the Bahamas says only Nassau and Freeport have runway lights for night flying.'],
        'around_title': 'Rent a car; drive on the left.',
        'around': 'Rental car companies are at the airport, such as Out Island Car Rentals (242-826-9796). George Town is about 15 to 20 minutes south. Water taxis cross Elizabeth Harbour to Stocking Island from the George Town waterfront.',
    },
    'stay': {
        'title': 'On Elizabeth Harbour.',
        'intro': 'Most hotels are along Queen’s Highway near George Town, facing the harbor and Stocking Island.',
        'cards': [
            ('Classic inn · George Town', 'Peace & Plenty', 'A historic waterfront hotel in George Town, a longtime gathering place for sailors.', 'https://www.peaceandplenty.com/'),
            ('Beach resort · Palm Bay', 'Hideaways at Palm Bay', 'Colorful beach cottages and villas on the harbor, with the Splash Bar & Grill.', 'https://www.hideawayspalmbay.com/'),
            ('Small hotel · On the beach', 'Augusta Bay', 'A small, modern beachfront hotel just north of George Town.', 'https://www.augustabaybahamas.com/'),
            ('Waterfront · George Town', 'Regatta Point', 'Apartments on a small point in George Town, with harbor views and a beach.', 'https://www.regattapointbahamas.com/'),
        ],
    },
    'eat': {
        'title': 'Beach bars and the fish fry.',
        'intro': 'Hours on the islands change with the season; call ahead, especially for dinner.',
        'cards': [
            ('Beach bar · Stocking Island', 'Chat ’N’ Chill', 'The famous beach bar on Volleyball Beach, Stocking Island, with conch salad made to order. Take a water taxi across the harbor.', 'https://chatnchill.com/'),
            ('Seafood · Fish Fry', 'Shirley’s Seafood Restaurant', 'A local favorite on Queen’s Highway, north of George Town. Phone 242-336-3737.', 'https://www.google.com/maps/search/?api=1&query=Shirley%27s+Seafood+Restaurant+Exuma'),
            ('Bahamian · George Town', 'Eddie’s Edgewater', 'Bahamian home cooking by Lake Victoria in George Town. Phone 242-336-2050.', 'https://www.google.com/maps/search/?api=1&query=Eddie%27s+Edgewater+George+Town+Exuma'),
            ('Café · George Town', 'Sandpiper Café', 'A highly rated café in George Town for breakfast and lunch.', 'https://www.google.com/maps/search/?api=1&query=Sandpiper+Cafe+George+Town+Exuma'),
        ],
    },
    'explore': {
        'title': 'Stocking Island, the cays and the pigs.',
        'intro': 'Book boat tours ahead; they depend on wind and sea conditions.',
        'items': [
            ('Stocking Island', 'A short water-taxi ride across Elizabeth Harbour: ocean beaches, Chat ’N’ Chill and the trail to the Stocking Island monument. Elvis’ Water Taxi runs from George Town.', 'https://www.elviswatertaxiservice.com/', 'Elvis’ Water Taxi'),
            ('Swimming pigs and the Exuma Cays', 'Full-day boat tours from Great Exuma run up the cays to the swimming pigs, iguanas, sandbars and Thunderball Grotto, depending on the operator and the weather.', 'https://exumawatersports.com/', 'Exuma Water Sports'),
            ('Tropic of Cancer Beach', 'A long, quiet beach on Little Exuma, where the Tropic of Cancer crosses the Bahamas. A drive south of George Town, across the bridge to Little Exuma.', 'https://www.google.com/maps/search/?api=1&query=Tropic+of+Cancer+Beach+Exuma', 'Beach'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/islands/exumas', 'button': 'See the Exumas on Bahamas.com',
        'cards': [
            ('Winter & spring', 'Best season', 'Cooler, drier weather, and Elizabeth Harbour fills with cruising sailboats.'),
            ('April', 'National Family Island Regatta', 'Traditional Bahamian sloops race in Elizabeth Harbour; check dates and book early.'),
            ('June to November', 'Hurricane season', 'Watch the tropics closely and have a plan to fly home early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs hours and weather come first.',
        'days': [
            ('FRIDAY', 'Cross & clear customs', [
                ('Before', 'File your flight plan and eAPIS, and submit your Bahamas declaration.'),
                ('Midday', 'Land at MYEF during customs hours, subject to weather and your actual flight plan; clear customs and immigration.'),
                ('Afternoon', 'Pick up a rental car and check in on the harbor.'),
                ('Evening', 'Dinner at Shirley’s or in George Town.')]),
            ('SATURDAY', 'The cays', [
                ('All day', 'A boat tour through the Exuma Cays to the swimming pigs and sandbars, or a water taxi to Stocking Island and Chat ’N’ Chill.'),
                ('Evening', 'Sunset over Elizabeth Harbour.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'File eAPIS and your flight plan; call U.S. Customs at your arrival airport.'),
                ('Midday', 'Fuel up, clear out with Bahamas Customs and pay the departure tax, then fly to a U.S. airport of entry.')]),
        ],
    },
    'know': [
        ('Fuel on the field', 'Odyssey Aviation lists 100LL and Jet A at MYEF; call ahead to confirm.'),
        ('Drive on the left', 'Rent a car at the airport; traffic keeps left in the Bahamas.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
        ('Money', 'The Bahamian dollar is pegged one-to-one to the U.S. dollar, and U.S. dollars are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
