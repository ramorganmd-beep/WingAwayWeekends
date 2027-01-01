"""Generate docs/toronto/index.html: Toronto, Ontario, via Billy Bishop Toronto City (CYTZ)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'toronto', 'name': 'Toronto', 'state': 'Ontario', 'number': 362,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'CYTZ', 'nm': 598, 'flight_time': '~4 hr 14 <small>min</small>', 'style': 'Walk the tunnel to downtown, no car needed',
    'place': 'Toronto, Ontario',
    'description': 'Land on an island in the harbor and walk to downtown: Billy Bishop Toronto City Airport sits beside the skyline, with customs on the field and a pedestrian tunnel to the city. The CN Tower, St. Lawrence Market, the Royal Ontario Museum, the Distillery District and some of Canada’s best restaurants, all without a car.',
    'lede': 'Land in the harbor. Walk to dinner.',
    'intro': 'Few big cities let you land this close. Billy Bishop Toronto City Airport is on the Toronto Islands, across a narrow channel from downtown; a pedestrian tunnel and a 90-second ferry connect it to the foot of Bathurst Street. On final, the CN Tower and the skyline fill the windshield. Then leave the plane and spend the weekend on foot and by streetcar: the market, the museums, the waterfront and restaurants from every corner of the world.',
    'pills': ['City', 'Food', 'No car needed'],
    'flight': {
        'title': 'An island airport beside the skyline.',
        'intro': 'CYTZ, Billy Bishop Toronto City, has runway 08/26 at 3,988 ft by 150 ft and a shorter 06/24 at about 2,900 ft, at 252 ft elevation. It’s towered (118.2, ground 121.7, ATIS 133.6, listed 1130–0400Z), with Toronto Terminal arrival on 133.4, inside busy airspace around Toronto Pearson. Customs is listed daily, 13–05Z (AOE/90).',
        'fbo': ['Stolport FBO', 'Hangar 1, Billy Bishop Toronto City Airport · private advisory 130.57', '416-203-1144', 'http://www.stolport.com/'],
        'notes': ['Porter FBO (416-203-2424, 123.35) is also listed. 100LL and Jet A-1 are available; no live fuel price is shown. Expect fees for landing, parking and handling; call ahead about overnight parking.',
                  'The airport has a nighttime curfew: the Canada Flight Supplement (July 2026 edition) lists no arrivals or departures between 0400 and 1145Z daily except medevac and emergencies, prohibits jets and certain propeller types, and asks pilots to check with airport operations before arriving. Customs hours (13–05Z) run past the curfew, so a late arrival may clear customs but not be allowed to land. Confirm in the current Canada Flight Supplement before you plan an evening flight. Watch for birds over the lake and the CN Tower and downtown towers just north.',
                  'Plan a U.S. customs airport such as Niagara Falls or Buffalo on the way home. See the Flying to Canada checklist below.',
                  'Lake Ontario weather: summer thunderstorms, lake-effect clouds and snow in winter, and gusty crosswinds.'],
        'around_title': 'Through the tunnel, then the streetcar.',
        'around': 'The pedestrian tunnel and the ferry run during airport hours and are the only way on and off the island. From the mainland terminal at Bathurst Street, the waterfront streetcar and taxis reach downtown hotels in about 10 minutes. Toronto is easy without a car: walk, take the subway and streetcars, or use taxis and rideshare.',
    },
    'stay': {
        'title': 'Downtown, or near the island.',
        'intro': 'Rates need travel dates and rise during big events.',
        'cards': [
            ('Our pick · Classic', 'Fairmont Royal York', 'The grand 1929 railway hotel across from Union Station, close to everything.', 'https://www.fairmont.com/en/hotels/toronto/fairmont-royal-york.html'),
            ('Near the airport · Lakefront', 'Hotel X Toronto', 'A modern resort-style hotel at Exhibition Place, a short taxi ride from the airport terminal.', 'https://www.hyatt.com/destination-by-hyatt/en-US/tordh-hotel-x-toronto'),
            ('Yorkville · Boutique', 'The Hazelton Hotel', 'A small luxury hotel in Yorkville, near the ROM and the shops.', 'https://www.thehazeltonhotel.com/'),
        ],
    },
    'eat': {
        'title': 'From the 54th floor to the market.',
        'intro': 'Reserve the dinners well ahead.',
        'cards': [
            ('Friday dinner · With a view', 'Canoe', 'Canadian cooking on the 54th floor of a bank tower, with views to the islands.', 'http://www.canoerestaurant.com/'),
            ('Saturday dinner · Tasting menu', 'Alo', 'One of Canada’s top-rated restaurants: a French tasting menu above Spadina Avenue.', 'https://alorestaurant.com/'),
            ('Dinner · Thai', 'PAI', 'Very popular Northern Thai food downtown; expect a wait.', 'http://www.paitoronto.com/'),
            ('Dinner · Italian', 'Gusto 101', 'A busy Italian restaurant in a former garage on Portland Street.', 'https://www.gusto101.com/'),
            ('Lunch · Market', 'St. Lawrence Market', 'More than 100 vendors; try a peameal bacon sandwich. Closed Sundays and Mondays.', 'https://www.stlawrencemarket.com/'),
        ],
    },
    'explore': {
        'title': 'A tower, a market and the islands.',
        'intro': 'Mix one big sight a day with a neighborhood walk.',
        'items': [
            ('CN Tower', 'The view from the top, a glass floor and, for the brave, the EdgeWalk around the outside.', 'https://www.cntower.ca/', 'CN Tower'),
            ('Toronto Islands', 'Ferries from Jack Layton Terminal to beaches, bike paths and the best skyline views.', 'https://www.toronto.ca/explore-enjoy/parks-gardens-beaches/toronto-island-park/', 'City of Toronto'),
            ('Royal Ontario Museum', 'Natural history and world cultures, with dinosaurs, in a crystal-shaped addition.', 'https://www.rom.on.ca/', 'ROM'),
            ('Art Gallery of Ontario', 'A large Canadian collection in a Frank Gehry building.', 'https://ago.ca/', 'AGO'),
            ('Distillery District', 'Victorian industrial buildings turned into shops, galleries and restaurants; a Christmas market in season.', 'http://www.thedistillerydistrict.com/', 'Distillery District'),
            ('Hockey Hall of Fame', 'The Stanley Cup and a century of hockey, in an old bank downtown.', 'https://www.hhof.com/', 'HHOF'),
        ],
    },
    'events': {
        'url': 'https://www.destinationtoronto.com/', 'button': 'Browse Toronto events',
        'cards': [
            ('September', 'Toronto International Film Festival', 'Red carpets downtown; hotels fill early.'),
            ('Late August', 'Canadian National Exhibition', 'The CNE fair at Exhibition Place, with an air show on Labour Day weekend. Expect airspace restrictions.'),
            ('November to December', 'Distillery Winter Village', 'A Christmas market in the Distillery District.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample long weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYTZ, clear customs and walk the tunnel, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in and go up the CN Tower.'),
                ('Evening', 'Dinner at Canoe.')]),
            ('DAY 2', 'Market and museums', [
                ('Morning', 'St. Lawrence Market.'),
                ('Afternoon', 'The ROM, then Yorkville.'),
                ('Evening', 'Dinner at Alo.')]),
            ('DAY 3', 'Islands', [
                ('Morning', 'A ferry to the Toronto Islands and a bike ride.'),
                ('Afternoon', 'The Distillery District.'),
                ('Evening', 'Dinner at PAI.')]),
            ('DAY 4', 'Home', [
                ('Before leaving', 'File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Fly home', 'Clear U.S. customs at Niagara Falls or Buffalo, then continue south.')]),
        ],
    },
    'know': [
        ('No car needed', 'Walk the tunnel and use the streetcar.'),
        ('Customs on the field', 'Listed daily; check hours and the curfew.'),
        ('Border', 'eAPIS out (wait for CBP departure clearance), CANPASS in, and before the flight home, U.S. arrival eAPIS and CBP permission to land at a U.S. airport of entry.'),
        ('Best season', 'May to October.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
