"""Generate docs/grand-bahama/index.html: Freeport & Lucaya, Grand Bahama (MYGF, towered airport of entry with fuel)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'grand-bahama', 'name': 'Freeport & Lucaya, Grand Bahama', 'state': 'Bahamas', 'number': 322, 'reviewed': 'November 30, 2026',
    'researched': 'November 30, 2026',
    'airport': 'MYGF', 'nm': 432, 'flight_time': '~2 hr 56 <small>min</small>', 'style': 'Rental car',
    'place': 'Freeport, Grand Bahama, The Bahamas',
    'description': 'The easiest big-airport entry to the Bahamas, about 80 nm from Fort Lauderdale: a long lighted runway with a tower, customs and fuel, then Lucaya’s beaches, the Port Lucaya Marketplace and the caves and beach of Lucayan National Park.',
    'lede': 'An easy first crossing, with fuel and a tower.',
    'intro': 'Grand Bahama is one of the closest Bahamas islands to Florida, about 80 nm from Fort Lauderdale Executive. Grand Bahama International (MYGF) in Freeport has a long lighted runway, a control tower, customs and immigration, and fuel, which makes it one of the easiest places for a first crossing or a fuel stop on the way to the out islands. Stay in Lucaya, on the south shore, near the beaches and the Port Lucaya Marketplace, and rent a car to explore the national park and the quiet east end. Grand Bahama was hit hard by Hurricane Dorian in 2019 and has been rebuilding since. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
    'pills': ['International', 'Beach', 'Fuel stop'],
    'flight': {
        'title': 'A big lighted runway, a tower and fuel.',
        'intro': 'MYGF has one paved runway, 6/24, about 11,000 ft long and 150 ft wide, with runway lights and a control tower (118.5; ground 121.7). Customs and immigration are on the field. Freeport Flight Centre lists 100LL and Jet A. Freeport is one of only two Bahamas airports the government lists with lights for night flying.',
        'fbo': ['Freeport Flight Centre', 'Grand Bahama International Airport, Freeport', '242-350-4233', 'https://www.bahamas.com/getting-here/private-aviation/pilot-faqs'],
        'notes': ['Call the FBO ahead to confirm fuel, parking and customs hours, especially for evening arrivals.',
                  'You need a flight plan both ways, eAPIS both ways, a life jacket for everyone aboard, passports and radio licenses. See our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist.',
                  'The crossing from Palm Beach or Fort Lauderdale is about 60 to 80 nm over the Gulf Stream; plan for good weather and consider a life raft.',
                  'Summer brings afternoon thunderstorms, and June to November is hurricane season.'],
        'around_title': 'Rent a car; drive on the left.',
        'around': 'Rental cars are at the airport, including Hertz and Avis, and local companies such as Brad’s Car Rental (242-352-7930). Lucaya is about 15 minutes southeast; taxis also meet flights.',
    },
    'stay': {
        'title': 'By the beach and the marina in Lucaya.',
        'intro': 'Most visitors stay in Lucaya, near the beaches and Port Lucaya Marketplace.',
        'cards': [
            ('Harbor hotel · Port Lucaya', 'Pelican Bay Hotel', 'A colorful, well-reviewed hotel on the water next to the Port Lucaya Marketplace, with the Flying Fish GastroBar next door. Phone 242-373-9550.', 'https://www.pelicanbayhotel.com/'),
            ('Beach resort · Taino Beach', 'Taino Beach Resort & Clubs', 'Suites on Taino Beach, east of Lucaya, with pools and a beach bar.', 'https://tainobeach.com/'),
            ('Small inn · Bell Channel', 'Bell Channel Inn', 'A small, dive-friendly inn on the Bell Channel, across from Port Lucaya, with Upstairs on the Bay restaurant.', 'https://www.bellchannelinn.com/en-gb'),
            ('Marina resort · Lucaya', 'Ocean Reef Yacht Club & Resort', 'Suites and villas on a quiet canal marina in Lucaya.', 'https://www.oceanreefresortmarina.com/'),
        ],
    },
    'eat': {
        'title': 'Conch, fresh fish and the marketplace.',
        'intro': 'Hours change with the season; call ahead, especially for dinner.',
        'cards': [
            ('Dinner · Port Lucaya', 'Flying Fish GastroBar', 'Creative Bahamian seafood by the water at Pelican Bay; one of the island’s best-reviewed restaurants. Reserve ahead.', 'https://www.flyingfishbahamas.com/'),
            ('Conch · Port Lucaya', 'Daddy Brown’s Conch Stand', 'Conch salad made to order at a stand in the Port Lucaya Marketplace. It has no website of its own; the link is the marketplace’s official Bahamas page.', 'https://www.bahamas.com/vendor/port-lucaya-marketplace'),
            ('Harbor views · Bell Channel', 'Upstairs on the Bay', 'Breakfast and dinner above the Bell Channel at the Bell Channel Inn, looking across to Port Lucaya.', 'https://www.bellchannelinn.com/upstairs'),
            ('Greek · Port Lucaya', 'Zorbas', 'A popular, casual Greek and Bahamian spot in the marketplace. Phone 242-373-6137.', 'https://www.bahamas.com/vendor/zorbas-greek-cuisine'),
        ],
    },
    'explore': {
        'title': 'Beaches, caves and the marketplace.',
        'intro': 'A car makes it easy to see the island in a day.',
        'items': [
            ('Lucayan National Park', 'About 25 miles east of Lucaya: an underwater cave system said to be among the longest in the world, mangrove boardwalks and Gold Rock Beach, a wide, quiet beach at low tide.', 'https://bnt.bs/explore/grand-bahama/lucayan-national-park/', 'Bahamas National Trust'),
            ('Port Lucaya Marketplace', 'Shops, restaurants, music and a marina on the water in Lucaya.', 'https://www.portlucaya.com/', 'Port Lucaya'),
            ('Taino Beach', 'A long, calm beach east of Lucaya, with beach bars and room to spread out.', 'https://www.google.com/maps/search/?api=1&query=Taino+Beach+Grand+Bahama', 'Beach'),
            ('Garden of the Groves', 'Botanical gardens with waterfalls, a small chapel and a café, east of Freeport. Phone 242-374-7778.', 'https://thegardenofthegroves.com/', 'Gardens'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/islands/grand-bahama-island', 'button': 'See Grand Bahama on Bahamas.com',
        'cards': [
            ('Winter & spring', 'Best season', 'Cooler, drier weather and the easiest Gulf Stream crossings.'),
            ('Summer', 'Storms & calm seas', 'Warm, calm water, but hot afternoons with thunderstorms; cross early.'),
            ('June to November', 'Hurricane season', 'Watch the tropics closely and have a plan to fly home early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs hours and weather come first.',
        'days': [
            ('FRIDAY', 'Cross & clear customs', [
                ('Before', 'File your flight plan and eAPIS (then wait for CBP departure clearance), and submit your Bahamas declaration.'),
                ('Afternoon', 'Land at MYGF, subject to weather and your actual flight plan; clear customs and immigration and pick up a rental car.'),
                ('Evening', 'Dinner at Flying Fish, then the marketplace.')]),
            ('SATURDAY', 'East end', [
                ('Morning', 'Drive east to Lucayan National Park: the caves, the boardwalk and Gold Rock Beach.'),
                ('Lunch', 'Conch salad at Daddy Brown’s.'),
                ('Afternoon', 'Taino Beach or the Garden of the Groves.'),
                ('Evening', 'Music and dinner at Port Lucaya.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'File your flight plan. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Midday', 'Fuel up, clear out with Bahamas Customs and pay the departure tax, then fly to a U.S. airport of entry.')]),
        ],
    },
    'know': [
        ('Fuel & a tower', 'Freeport Flight Centre lists 100LL and Jet A; MYGF has a control tower and runway lights.'),
        ('Drive on the left', 'Rent a car at the airport; traffic keeps left in the Bahamas.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
        ('Money', 'The Bahamian dollar is pegged one-to-one to the U.S. dollar, and U.S. dollars are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
