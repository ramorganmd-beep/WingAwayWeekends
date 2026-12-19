"""Generate docs/vancouver/index.html: Vancouver, British Columbia, via Boundary Bay (CZBB) and the Vancouver Harbour water aerodrome (CYHC)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'vancouver', 'name': 'Vancouver', 'state': 'British Columbia', 'number': 353,
    'reviewed': 'December 8, 2026', 'researched': 'December 8, 2026',
    'airport': 'CZBB', 'nm': 2152, 'flight_time': '~14 hr 36 <small>min</small>', 'style': 'Rental car, taxi or seaplane',
    'place': 'Vancouver, British Columbia',
    'description': 'Mountains, ocean and one of North America’s great food cities: land at Boundary Bay, south of the city, or fly floats right into Coal Harbour downtown. Stanley Park, Granville Island, Grouse Mountain and the Capilano Suspension Bridge.',
    'lede': 'Fly floats into downtown, or land at the bay.',
    'intro': 'Vancouver sits between the Coast Mountains and the Pacific, with a seawall around Stanley Park, a market on Granville Island and ski runs 30 minutes from downtown. Pilots have two good ways in. Boundary Bay (CZBB), a busy general aviation airport in Delta, is an airport of entry about 40 minutes south of downtown by road. Floatplanes can land in Coal Harbour at the Vancouver Harbour water aerodrome (CYHC), a short walk from the downtown hotels.',
    'pills': ['City & food', 'Mountains & sea', 'Seaplane harbour'],
    'flight': {
        'title': 'A GA airport south of the city, or the harbour.',
        'intro': 'CZBB, Vancouver/Boundary Bay, is a towered airport of entry near sea level with runways of 6,015 ft (07/25) and 5,605 ft (13/31). The Canada Flight Supplement lists it as prior permission required: read the procedures and call the operator, Alpha Aviation (604-946-5361), before you go.',
        'fbo': ['Boundary Bay Air Services', 'Boundary Bay Airport, Delta, BC', '866-946-2922', 'https://czbb.com/'],
        'notes': ['100LL (truck, or 24-hour cardlock) and Jet A-1 are listed. Customs (CANPASS) is listed for 14–05Z, about 7 a.m. to 10 p.m. Pacific daylight time; confirm current hours. No live fuel price is shown.',
                  'Busy airspace: Boundary Bay is one of Canada’s busiest training airports, under Vancouver’s terminal area. Brief the VFR routes and the tower and ground frequencies, and expect lots of student traffic.',
                  'Pacific Northwest weather: marine stratus, rain and low ceilings much of the year, with clearer summers. About 2,150 nm from Myrtle Beach: two long days each way. Plan a week.',
                  'Coming from the U.S.? See the Flying to Canada checklist below.'],
        'around_title': 'Rent a car, or take a taxi downtown.',
        'around': 'The Canada Flight Supplement lists car rental and taxis at the terminal. Downtown is about 40 minutes north by road. Downtown, the seawall, Stanley Park and the harbour are walkable, and the SeaBus and SkyTrain cover the rest.',
        'water': {
            'base': ('Vancouver Harbour water aerodrome (CYHC)', 'Coal Harbour, downtown Vancouver · Vancouver Harbour Flight Centre 604-647-7570', '604-647-7570'),
            'lanes': 'A tower-controlled harbour (118.4) with an ATIS; prior notice is required. Fuel (100LL, Jet A-1) is listed through the Flight Centre with prior notice.',
            'notes': ['CYHC is an airport of entry for up to 15 people (CANPASS 1-888-226-7277). Call the Flight Centre or Harbour Air (1-800-665-0212) before you go: transient dock space isn’t assured.',
                      'Expect busy commercial floatplane traffic, ferries, ships and pleasure boats in the harbour. Brief the procedures in the Canada Flight Supplement and Water Aerodrome Supplement.']},
    },
    'stay': {
        'title': 'On the harbour, or a classic downtown hotel.',
        'intro': 'Summer and cruise-ship season book early. Rates need travel dates.',
        'cards': [
            ('Coal Harbour · Walk to the seaplanes', 'Fairmont Pacific Rim', 'A modern luxury hotel on the waterfront, steps from the Flight Centre and the seawall.', 'https://www.fairmont.com/en/hotels/vancouver/fairmont-pacific-rim.html'),
            ('Downtown · Historic', 'Fairmont Hotel Vancouver', 'The city’s 1939 château-style landmark, a few blocks from the harbour.', 'https://www.fairmont.com/en/hotels/vancouver/fairmont-hotel-vancouver.html'),
            ('Downtown · Boutique luxury', 'Rosewood Hotel Georgia', 'A restored 1927 hotel with a well-known bar and restaurant.', 'https://www.rosewoodhotels.com/en/hotel-georgia-vancouver'),
            ('Granville Island · On the water', 'Granville Island Hotel', 'A small hotel on False Creek, next to the Public Market.', 'https://granvilleislandhotel.com/'),
        ],
    },
    'eat': {
        'title': 'Seafood, sushi and a market.',
        'intro': 'Reserve weekend dinners.',
        'cards': [
            ('Dinner · Waterfront', 'Miku', 'Aburi (flame-seared) sushi on the waterfront near Canada Place, with harbour views.', 'https://mikurestaurant.com/'),
            ('Dinner · Yaletown', 'Blue Water Cafe', 'One of the city’s best-known seafood restaurants, with a raw bar.', 'https://bluewatercafe.ca/'),
            ('Dinner · Classic', 'Joe Fortes', 'A downtown seafood and chop house with an oyster bar and a rooftop patio.', 'https://www.joefortes.ca/'),
            ('Lunch · Market', 'Granville Island Public Market', 'Food stalls, bakeries and fresh seafood under one roof. Take the little ferry across False Creek.', 'https://granvilleisland.com/public-market', 'Public Market'),
        ],
    },
    'explore': {
        'title': 'Seawall, mountains and a swinging bridge.',
        'intro': 'Mix a city day with a mountain day.',
        'items': [
            ('Stanley Park & the seawall', 'A 1,000-acre park at the edge of downtown, ringed by a seawall path for walking or cycling. Rent bikes near the park entrance.', gmap('Stanley Park Seawall Vancouver'), 'Map'),
            ('Capilano Suspension Bridge Park', 'A swaying footbridge 230 ft above the Capilano River, with treetop walkways and a cliffside walk, on the North Shore.', 'https://www.capbridge.com/', 'Capilano Suspension Bridge'),
            ('Grouse Mountain', 'A gondola from North Vancouver to views over the city and the sea; skiing in winter.', 'https://www.grousemountain.com/', 'Grouse Mountain'),
            ('A seaplane flightseeing tour', 'If you flew in on wheels, take a Harbour Air flight from Coal Harbour over the city and the mountains.', 'https://harbourair.com/', 'Harbour Air'),
        ],
    },
    'events': {
        'url': 'https://www.destinationvancouver.com/', 'button': 'Browse Vancouver events',
        'cards': [
            ('June to September', 'Dry season', 'The best flying weather and the busiest months.'),
            ('Late July', 'Honda Celebration of Light', 'Fireworks over English Bay on several summer nights; check this year’s dates.'),
            ('December to March', 'Ski season', 'Grouse, Cypress and Seymour above the city; wet, low weather for flying.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Vancouver weekend. This is a two-day flight each way; plan a week. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CZBB, or in Coal Harbour on floats, and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'A walk along the Coal Harbour seawall.'),
                ('Evening', 'Dinner at Miku.')]),
            ('DAY 2', 'City', [
                ('Morning', 'Bike the Stanley Park seawall.'),
                ('Afternoon', 'Granville Island and the Public Market.'),
                ('Evening', 'Dinner at Blue Water Cafe.')]),
            ('DAY 3', 'North Shore', [
                ('Morning', 'Capilano Suspension Bridge.'),
                ('Afternoon', 'Grouse Mountain, weather permitting.'),
                ('Evening', 'Dinner at Joe Fortes.')]),
            ('DAY 4', 'Home', [
                ('Before leaving', 'File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Fly home', 'Bellingham (KBLI) is about 20 nm away for U.S. customs.')]),
        ],
    },
    'know': [
        ('Prior permission', 'CZBB is listed PPR, and CYHC needs prior notice. Call ahead for both.'),
        ('Customs', 'eAPIS out (wait for CBP departure clearance), CANPASS in, and before the flight home, U.S. arrival eAPIS and CBP permission to land at a U.S. airport of entry such as Bellingham.'),
        ('Busy airspace', 'Vancouver terminal area: brief the VFR routes before you go.'),
        ('Best season', 'June to September.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
