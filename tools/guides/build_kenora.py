"""Generate docs/kenora/index.html: Kenora & Lake of the Woods, Ontario, via CYQK and the Kenora seaplane base (CJM9)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'kenora', 'name': 'Kenora & Lake of the Woods', 'state': 'Ontario', 'number': 354,
    'reviewed': 'December 8, 2026', 'researched': 'December 8, 2026',
    'airport': 'CYQK', 'nm': 1184, 'flight_time': '~8 hr 9 <small>min</small>', 'style': 'Rental car, taxi or floats',
    'place': 'Kenora, Ontario',
    'description': 'Classic floatplane country on Lake of the Woods, with more than 14,000 islands: a harbourfront town with a seaplane base and seasonal customs, a sunset dinner cruise on the MS Kenora, a lakeside brewery and some of the best fishing in Canada.',
    'lede': 'Fourteen thousand islands, and floatplanes at the dock.',
    'intro': 'Kenora sits at the north end of Lake of the Woods, just east of the Manitoba border, where floatplanes have long been part of lake life. In summer the harbourfront fills with boats, the MS Kenora heads out on sunset cruises and the lake’s islands are a short boat ride away. Land on the lake at the town’s seaplane base, or at Kenora Airport, about 5 nm east, which is an airport of entry from mid-May to mid-October.',
    'pills': ['Lake country', 'Seaplane base', 'Fishing'],
    'flight': {
        'title': 'A long runway on land, a busy base on the water.',
        'intro': 'CYQK, Kenora, has one 5,800-ft asphalt runway (08/26) at 1,344 ft. It is uncontrolled with a mandatory frequency (122.2) and an ATIS (128.2). The Canada Flight Supplement lists customs (CANPASS, up to 15 people) from 14–02Z, May 15 to October 15 only.',
        'fbo': ['Kenora Airport Shell', 'Kenora Airport, Kenora, ON · airport 807-548-5377', '807-548-9907'],
        'notes': ['100LL and Jet A-1 are listed, with services 11–24Z (call-out charge after hours). Landing fees apply. No live fuel price is shown.',
                  'Outside May 15 to October 15 there is no customs at Kenora: from the U.S., clear first at an airport of entry such as Winnipeg (CYWG).',
                  'Lake-country weather: summer thunderstorms, morning fog over the lake, wildfire smoke some summers and long, very cold winters. The caution in the Canada Flight Supplement warns of aerobatics over the airport at times.',
                  'About 1,180 nm from Myrtle Beach: a long day with two fuel stops, or overnight on the way. Coming from the U.S.? See the Flying to Canada checklist below.'],
        'around_title': 'Car to town, or land at the harbour.',
        'around': 'Enterprise serves the airport from an office nearby: call when you land and they’ll pick you up. Town is about 10 minutes away. Downtown and the harbourfront are walkable, and boat tours, rentals and water taxis leave from the docks.',
        'water': {
            'base': ('Kenora Seaplane Base (CJM9)', 'Kenora harbour, Lake of the Woods · operator River Air 807-468-7104', '807-468-7104'),
            'lanes': 'No marked lanes are listed. Open water from about mid-May to October; 100LL and Jet A-1 are listed.',
            'notes': ['Customs (AOE/15, seaplane) is listed for 14–02Z, May 15 to October 15; call CANPASS at 1-888-226-7277 2 to 48 hours ahead. Kenora’s mandatory frequency (122.2) covers the base.',
                      'The Canada Flight Supplement notes reefs, islands and navigation buoys, visible from the air. Watch for boat traffic in the harbour on summer weekends. Call River Air about tie-down space before you go.']},
    },
    'stay': {
        'title': 'On the lake, near the harbour.',
        'intro': 'Summer weekends and fishing tournaments book early. Rates need travel dates.',
        'cards': [
            ('Lakefront · Walk to the harbour', 'Clarion Lakeside Inn & Conference Centre', 'A tall round hotel on the lake with water views, a short walk from the harbourfront.', gmap('Clarion Lakeside Inn Kenora ON'), 'Map'),
            ('Local guide', 'Lake resorts and cottages', 'Fishing lodges, cottages and island resorts around Lake of the Woods.', 'https://www.visitkenora.ca/', 'Visit Kenora'),
        ],
    },
    'eat': {
        'title': 'Lake beer and a harbour patio.',
        'intro': 'Many places keep shorter hours outside summer.',
        'cards': [
            ('Dinner · Taproom', 'Lake of the Woods Brewing Company', 'Kenora’s own brewery, with a taproom and food downtown.', 'https://lowbrewco.com/'),
            ('Lunch · Harbourfront', 'Bob’s Burger Bar', 'Burgers on the harbourfront, a family-friendly stop after a flight.', gmap('Bobs Burger Bar Kenora ON'), 'Map'),
            ('Dinner · Downtown', 'The Plaza Restaurant & Tavern', 'A long-time downtown spot by the water, known for Greek dishes.', gmap('Plaza Restaurant Tavern 125 Main St S Kenora ON'), 'Map'),
            ('Dinner · On the lake', 'MS Kenora dinner cruise', 'A buffet dinner aboard the cruise boat, timed for the sunset.', 'https://www.mskenora.com/', 'MS Kenora'),
        ],
    },
    'explore': {
        'title': 'Islands, sunsets and a giant muskie.',
        'intro': 'The lake is the attraction; spend at least one day on it.',
        'items': [
            ('MS Kenora cruises', 'Daytime sightseeing and sunset dinner cruises among the islands, May to September, from the harbourfront.', 'https://www.mskenora.com/', 'MS Kenora'),
            ('The harbourfront', 'The Rotary Goodwill Geyser in Safety Bay, Loonie Bear, and Husky the Muskie and the James McMillan tugboat in nearby McLeod Park.', 'https://www.kenora.ca/visit-and-play/see-and-do/', 'City of Kenora'),
            ('Fishing on Lake of the Woods', 'Walleye, muskie, bass and lake trout. Hire a guide, or ask the lodges about boat rentals.', 'https://www.visitkenora.ca/', 'Visit Kenora'),
            ('Rushing River Provincial Park', 'Granite, pines and rapids on the river, about 20 minutes east, with swimming and short trails.', 'https://www.ontarioparks.ca/park/rushingriver', 'Ontario Parks'),
            ('Muse: Lake of the Woods Museum', 'Local history and art in the region’s museum, downtown.', gmap('Lake of the Woods Museum Kenora ON'), 'Map'),
        ],
    },
    'events': {
        'url': 'https://www.visitkenora.ca/', 'button': 'Browse Kenora events',
        'cards': [
            ('Mid-May to mid-October', 'Float season', 'Open water and seasonal customs at the airport and seaplane base.'),
            ('Summer', 'Harbourfront season', 'Farmers’ market, concerts, cruises and boats everywhere.'),
            ('August', 'Kenora Bass International', 'A big bass tournament on the lake; lodging fills up.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample lake weekend. This is a long flight; plan four or more nights. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYQK, or at the harbour on floats, and clear customs (May 15 to October 15), subject to weather and your actual flight plan.'),
                ('Afternoon', 'Walk the harbourfront and see the Goodwill Geyser.'),
                ('Evening', 'Dinner at the Lake of the Woods Brewing Company.')]),
            ('DAY 2', 'On the lake', [
                ('Morning', 'A guided fishing trip.'),
                ('Afternoon', 'Rest, or the Lake of the Woods Museum.'),
                ('Evening', 'The MS Kenora sunset dinner cruise.')]),
            ('DAY 3', 'Parks', [
                ('Morning', 'Rushing River Provincial Park.'),
                ('Afternoon', 'Husky the Muskie and McLeod Park.'),
                ('Evening', 'Dinner downtown.')]),
            ('DAY 4', 'Home', [
                ('Before leaving', 'File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Fly home', 'International Falls (KINL) has U.S. customs about 80 nm southeast.')]),
        ],
    },
    'know': [
        ('Seasonal customs', 'Kenora clears customs only May 15 to October 15.'),
        ('Long flight', 'About 1,180 nm. Plan two fuel stops and four nights.'),
        ('Border', 'eAPIS out (wait for CBP departure clearance), CANPASS in, and before the flight home, U.S. arrival eAPIS and CBP permission to land at a U.S. airport of entry such as International Falls.'),
        ('Best season', 'June to September.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
