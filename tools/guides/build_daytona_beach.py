"""Generate docs/daytona-beach/index.html: Daytona Beach, Florida, via KDAB and Halifax River Seaplane Base (F15)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'daytona-beach', 'name': 'Daytona Beach', 'state': 'Florida', 'number': 346,
    'reviewed': 'December 6, 2026', 'researched': 'December 6, 2026',
    'airport': 'KDAB', 'nm': 291, 'flight_time': '~2 hr 11 <small>min</small>', 'style': 'Rental car or rideshare',
    'place': 'Daytona Beach, Florida',
    'description': 'A Daytona Beach weekend for pilots: the hard-packed beach you can drive on, the Speedway next to the airport, the Ponce Inlet lighthouse and seafood on the river, with a public seaplane base on the Halifax River.',
    'lede': 'The World’s Most Famous Beach, and a speedway next to the runway.',
    'intro': 'Daytona Beach is 23 miles of hard-packed sand, wide enough that you can still drive and park on parts of it. The airport sits right beside Daytona International Speedway and Embry-Riddle Aeronautical University, so the flying feels at home here. Spend a day on the beach, climb the Ponce de Leon Inlet Lighthouse, take a Speedway tour, and eat seafood on the Halifax River.',
    'pills': ['Beach', 'Racing', 'Seaplane base'],
    'flight': {
        'title': 'Towered, busy and next to the Speedway.',
        'intro': 'KDAB, Daytona Beach International, is a towered airport inside Class C airspace with a 10,500-ft main runway and two shorter runways. Embry-Riddle’s training fleet keeps the pattern and practice areas busy.',
        'fbo': ['Sheltair Daytona Beach', '563 Pearl Harbor Dr, Daytona Beach, FL 32114', '386-255-0471'],
        'notes': ['Sheltair is on the north side of the field near U.S. 92 and lists customs on site. ATP Jet Center is also on the field. No live fuel price is shown.',
                  'Race weeks (the Daytona 500 in February, and the summer race) bring very heavy traffic, special procedures and higher fees. Read the NOTAMs and call the FBO.',
                  'Summer afternoons bring thunderstorms; plan morning flights.'],
        'around_title': 'A car for the beach.',
        'around': 'The beach hotels are about 5 miles east of the airport. A rental car lets you reach the Ponce Inlet lighthouse and drive on the beach where it is allowed; rideshare covers dinners.',
        'water': {
            'base': ('Halifax River Seaplane Base (F15)', '1125 Riverside Dr, Holly Hill, FL 32117', '386-414-1448'),
            'lanes': '16W/34W, 2,500 × 300 ft on the Halifax River. Unattended; no fuel listed.',
            'notes': ['A privately owned base open to public use. FAA remarks ask pilots to call the manager, Christopher “Doc” Bailey, at 386-414-1448 about possible restrictions.',
                      'Within 300 ft of the shoreline, a manatee speed-limit variance applies. Watch for boats on the river.',
                      'Docking and overnight space are not listed; arrange them before you go.']},
    },
    'stay': {
        'title': 'Oceanfront, every one.',
        'intro': 'Race weeks and Bike Week fill the town; book early or choose other dates.',
        'cards': [
            ('Daytona Beach Shores · Spa', 'The Shores Resort & Spa', 'A quieter oceanfront resort south of the main strip, with a spa and beachfront pool.', 'https://shoresresort.com/'),
            ('Oceanfront · Lively', 'Hard Rock Hotel Daytona Beach', 'A modern oceanfront hotel near the boardwalk, with a pool deck over the sand.', 'https://hotel.hardrock.com/daytona-beach/'),
            ('Oceanfront · Full service', 'Hilton Daytona Beach Oceanfront Resort', 'A large oceanfront hotel with pools, several restaurants and Hyde Park Prime Steakhouse.', gmap('Hilton Daytona Beach Oceanfront Resort'), 'Map'),
        ],
    },
    'eat': {
        'title': 'Seafood on the river and the inlet.',
        'intro': 'Waterfront places get busy at sunset; go early or reserve where you can.',
        'cards': [
            ('Dinner · On the river', 'Aunt Catfish’s on the River', 'A Port Orange favorite on the Halifax River, known for seafood and its cinnamon rolls.', 'https://auntcatfishontheriver.com/'),
            ('Dinner · Ponce Inlet', 'Down the Hatch', 'A casual seafood place on the water at Ponce Inlet, with boats going by.', gmap('Down the Hatch Seafood Restaurant Ponce Inlet FL'), 'Map'),
            ('Lunch · On the beach', 'Racing’s North Turn', 'A beachside bar and grill at Ponce Inlet on the site of the old beach race course.', 'https://racingsnorthturn.com/'),
            ('Dinner · Steakhouse', 'Hyde Park Prime Steakhouse', 'The special-occasion dinner, inside the Hilton on the ocean.', 'https://www.hydeparkrestaurants.com/'),
        ],
    },
    'explore': {
        'title': 'Sand, speed and a lighthouse.',
        'intro': 'Mix beach time with one or two outings.',
        'items': [
            ('Drive on the beach', 'Parts of the beach allow cars at low speed, with a daily fee in season. Check which sections are open and the tide before you go.', 'https://www.daytonabeach.com/things-to-do/beaches/', 'Daytona Beach'),
            ('Ponce de Leon Inlet Lighthouse', 'Florida’s tallest lighthouse, with 203 steps to the top and a museum in the keepers’ houses.', 'https://www.ponceinlet.org/', 'Ponce Inlet Lighthouse'),
            ('Daytona International Speedway', 'Tours of the track and garages, right next to the airport.', gmap('Daytona International Speedway tours'), 'Map'),
            ('Museum of Arts & Sciences', 'A large museum with Florida art, a Cuban collection and a planetarium.', 'https://www.moas.org/', 'MOAS'),
        ],
    },
    'events': {
        'url': 'https://www.daytonabeach.com/', 'button': 'Browse Daytona Beach events',
        'cards': [
            ('February', 'Speedweeks & the Daytona 500', 'The town’s biggest weekend. The airport is extremely busy; expect special procedures.'),
            ('March and October', 'Bike Week & Biketoberfest', 'Huge motorcycle rallies. Lodging fills and prices rise.'),
            ('Late spring and fall', 'Best beach weather', 'Warm water with fewer storms and crowds.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample beach weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive', [
                ('Afternoon', 'Land at KDAB, or on the Halifax River on floats, subject to weather and your actual flight plan.'),
                ('Evening', 'Sunset dinner at Aunt Catfish’s on the River.')]),
            ('SATURDAY', 'Beach and lighthouse', [
                ('Morning', 'Beach time, or a drive on the open sections of sand.'),
                ('Midday', 'Lunch at Racing’s North Turn, then climb the Ponce Inlet Lighthouse.'),
                ('Evening', 'Dinner at Down the Hatch.')]),
            ('SUNDAY', 'Speedway and home', [
                ('Morning', 'A Speedway tour next to the airport.'),
                ('Midday', 'Fly home before the afternoon storms.')]),
        ],
    },
    'know': [
        ('Avoid race weeks', 'Unless racing is the reason for the trip, pick another weekend.'),
        ('Busy airspace', 'Class C, a tower and lots of student traffic.'),
        ('Seaplane base', 'Call the Halifax River base manager before you land.'),
        ('Hurricane season', 'June through November. Keep plans flexible.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
