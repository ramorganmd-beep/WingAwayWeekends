"""Generate docs/saint-john/index.html: Saint John & St. Andrews by-the-Sea, New Brunswick (CYSJ, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'saint-john', 'name': 'Saint John & St. Andrews by-the-Sea', 'state': 'New Brunswick', 'number': 371,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'CYSJ', 'nm': 921, 'flight_time': '~6 hr 26 <small>min</small>', 'style': 'Rental car; St. Andrews about an hour away',
    'place': 'Saint John, New Brunswick',
    'description': 'Two Bay of Fundy towns in one weekend: Saint John’s old uptown, city market and Reversing Falls, then a seaside resort town with whale watching, a grand hotel and garden, an hour down the coast.',
    'lede': 'Fundy tides, a port city and a seaside resort town.',
    'intro': 'Saint John is New Brunswick’s old port city, at the mouth of the Saint John River on the Bay of Fundy. Its hilly uptown has Victorian brick streets, a city market that has been trading for well over a century, and some of the best restaurants in Atlantic Canada. At Reversing Falls, the bay’s huge tides push the river backwards twice a day. An hour down the coast, St. Andrews by-the-Sea is a summer resort town with a grand old resort hotel, whale-watching boats from the wharf and a big public garden. Fly in to an airport of entry with customs and avgas, rent a car, and split the weekend between the two.',
    'pills': ['Coast', 'Whales', 'Food'],
    'flight': {
        'title': 'An airport of entry with two long runways.',
        'intro': 'CYSJ, Saint John, sits about 357 ft above sea level, northeast of the city. Runway 05/23 is 7,201 ft by 148 ft, asphalt, with approach lights; runway 14/32 is 5,100 ft by 148 ft with PAPI. There is no control tower: use the mandatory frequency, 118.5, within 5 nm. 100LL is listed as self-serve around the clock, and Jet A-1 during weekday hours with call-out at other times. Confirm everything in the Canada Flight Supplement and NOTAMs.',
        'fbo': ['Atlantic Flight Centre', 'FBO at CYSJ · 123.3 · after hours 506-650-8402', '506-634-5565', 'https://www.afcfbo.com/'],
        'notes': ['CYSJ is listed as an airport of entry, with customs about 12–04Z and 2 hours’ notice. Call CANPASS at 1-888-226-7277 and confirm the current hours and notice before you go.',
                  'Going home, clear U.S. customs at Bangor (KBGR), about 128 nm, or Houlton (KHUL), about 93 nm. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                  'Fundy fog is common, especially on summer mornings when warm air meets the cold bay. Have a plan B, and leave a spare day if you can.',
                  'The terminal has food, taxis and car rental counters.'],
        'around_title': 'Rent a car at the terminal.',
        'around': 'Budget, Avis, Alamo, National and Enterprise have counters at the airport. Uptown Saint John is about 20 to 25 minutes by car, and St. Andrews about an hour and a quarter southwest. Taxis can cover a Saint John-only weekend, but you’ll want a car for St. Andrews and the coast.',
    },
    'stay': {
        'title': 'A night uptown, a night by the sea.',
        'intro': 'Book St. Andrews early for summer weekends. Rates need travel dates.',
        'cards': [
            ('Our pick · St. Andrews', 'The Algonquin Resort', 'The grand, red-roofed resort hotel above St. Andrews, now part of Marriott’s Autograph Collection, with a golf course, pool and spa. 506-529-8823.', 'https://www.marriott.com/en-us/hotels/ysjak-the-algonquin-resort-st-andrews-by-the-sea-autograph-collection/overview/'),
            ('Inn · St. Andrews', 'Rossmount Inn', 'A small country inn outside St. Andrews, known for its restaurant. 506-529-3351.', 'http://www.rossmountinn.com/'),
            ('Uptown · Saint John', 'Saint John Harbourfront Hotel', 'A hotel on the uptown waterfront, walkable to the market and restaurants. 506-693-8484.', 'https://www.saintjohnharbourfronthotel.com/'),
            ('Uptown · Saint John', 'Château Saint John', 'A highly rated hotel with suites, at the edge of uptown. 506-644-4444.', 'http://www.chateausaintjohn.ca/en/'),
        ],
    },
    'eat': {
        'title': 'Uptown restaurants and a seaside pub.',
        'intro': 'Saint John’s uptown has the best dinners; reserve on weekends.',
        'cards': [
            ('Dinner · Uptown', 'Port City Royal', 'A small, top-rated uptown restaurant with a seasonal menu and cocktails. 506-631-3714.', 'http://www.portcityroyal.com/'),
            ('Dinner · Uptown', 'Sumac & Thyme', 'A very highly rated uptown restaurant. 506-642-2100.', 'http://sumacandthyme.com/'),
            ('Lunch or dinner · Uptown', 'East Coast Bistro', 'A popular bistro using local produce and seafood. 506-696-3278.', 'http://eastcoastbistro.com/'),
            ('Lunch · Uptown', 'Saint John City Market', 'A historic covered market on Charlotte Street, with food stalls, dulse, fish and crafts.', 'http://www.sjcitymarket.ca/'),
            ('Dinner · St. Andrews', 'Treadwell Inn & Chandler Room', 'A waterfront wine bar and kitchen on Water Street. 506-529-1011.', 'http://treadwellinn.com/'),
            ('Lunch or dinner · St. Andrews', 'The Herring Pub', 'A busy, casual pub in St. Andrews. 506-529-8455.', 'http://redherringpub.ca/'),
        ],
    },
    'explore': {
        'title': 'Tides, whales and a garden by the sea.',
        'intro': 'Check the tide tables: the timing of high and low water shapes the whole day here.',
        'items': [
            ('Reversing Falls', 'Rapids at the mouth of the Saint John River that change direction with the Fundy tides. Watch from the lookouts; slack tide and full flood look completely different.', 'https://tourismnewbrunswick.ca/listing/reversing-falls-rapids', 'Tourism NB'),
            ('Whale watching', 'Boats leave the St. Andrews wharf in summer and early fall to look for finback, minke and humpback whales in Passamaquoddy Bay and beyond. Jolly Breeze, Quoddy Link Marine and Fundy Tide Runners all run trips; book ahead.', 'http://jollybreeze.com/', 'Jolly Breeze'),
            ('Kingsbrae Garden', 'A large public garden in St. Andrews, open in season; closed in winter.', 'https://kingsbraegarden.com/', 'Kingsbrae'),
            ('Fundy Discovery Aquarium', 'A small aquarium at the Huntsman Marine Science Centre in St. Andrews, good with kids.', 'http://www.huntsmanmarine.ca/', 'Huntsman'),
            ('St. Martins Sea Caves', 'Red sandstone caves on the beach at St. Martins, about 45 minutes east of Saint John. Walk in at low tide only.', gmap('St. Martins Sea Caves New Brunswick'), 'Map'),
            ('Fundy Trail Parkway', 'A scenic coastal road beyond St. Martins with lookouts, waterfalls and trails; seasonal, and a fee applies.', 'http://www.fundytrailparkway.com/', 'Fundy Trail'),
        ],
    },
    'events': {
        'url': 'https://tourismnewbrunswick.ca/', 'button': 'See Tourism New Brunswick',
        'cards': [
            ('June to September', 'Whale season', 'Whale-watching boats run from St. Andrews; book a calm morning.'),
            ('July and August', 'Peak summer', 'Warmest weather, busiest weekends; book the Algonquin early.'),
            ('Fall', 'Quieter coast', 'Fall colour and fewer crowds; many seasonal places close by mid-October.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Saint John', [
                ('Arrival', 'Land at CYSJ and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Lunch at the City Market, then Reversing Falls.'),
                ('Evening', 'Dinner uptown at Port City Royal or Sumac & Thyme.')]),
            ('DAY 2', 'St. Andrews', [
                ('Morning', 'Drive to St. Andrews and take a whale-watching trip.'),
                ('Afternoon', 'Kingsbrae Garden and a walk along Water Street.'),
                ('Evening', 'Dinner at the Chandler Room; stay at the Algonquin.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Breakfast by the sea, then back to CYSJ.'),
                ('Fly', 'Clear U.S. customs at Bangor or Houlton. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Customs', 'CYSJ is an airport of entry; call CANPASS ahead.'),
        ('Fog', 'Summer fog on the Bay of Fundy is common.'),
        ('Tides', 'Plan the sea caves and Reversing Falls around the tide.'),
        ('Time zone', 'New Brunswick is on Atlantic time, an hour ahead of Eastern.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
