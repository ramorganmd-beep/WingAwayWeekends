"""Generate docs/west-yellowstone/index.html: West Yellowstone, Montana, via KWYS (seasonal) and Hebgen Lake (8M3)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'west-yellowstone', 'name': 'West Yellowstone', 'state': 'Montana', 'number': 347,
    'reviewed': 'December 6, 2026', 'researched': 'December 6, 2026',
    'airport': 'KWYS', 'nm': 1624, 'flight_time': '~11 hr 5 <small>min</small>', 'style': 'Rental car',
    'place': 'West Yellowstone, Montana',
    'description': 'Fly into Yellowstone Airport, open in summer only, and stay at the park’s west entrance: Old Faithful, Grand Prismatic Spring and the geyser basins, the Grizzly & Wolf Discovery Center, and Hebgen Lake with its public seaplane base.',
    'lede': 'Land at the park’s front door.',
    'intro': 'West Yellowstone is the town at Yellowstone National Park’s west entrance, the closest gateway to Old Faithful and the big geyser basins. Its airport, a long state-run runway at 6,649 ft, is open only from about May through October, which is also the best time to visit. Rent a car, drive into the park early, and spend your evenings in a small town built for park visitors. Hebgen Lake, just north of town, has a public seaplane base.',
    'pills': ['National park', 'Wildlife', 'Summer only'],
    'flight': {
        'title': 'High, seasonal and long.',
        'intro': 'KWYS, Yellowstone Airport, is a non-towered state airport at 6,649 ft with one 8,400-ft runway and an ILS to runway 1. The FAA lists it as closed from October 31 to May 1, with attendance 8 a.m. to 5 p.m. in season.',
        'fbo': ['Yellowstone Airport FBO', 'Yellowstone Airport, West Yellowstone, MT', '406-646-7359', 'https://yellowstoneairport.mdt.mt.gov/'],
        'notes': ['Directories disagree on the current FBO operator’s name, so call 406-646-7359 for fuel, parking and hours. 100LL and Jet A are listed. No live fuel price is shown.',
                  'Density altitude is the big risk: summer afternoons push it well above 9,000 ft. Fly early, compute performance, and expect afternoon thunderstorms over the mountains.',
                  'About 1,620 nm from Myrtle Beach: two long days each way. Plan a week, or overnight on the way out and back.'],
        'around_title': 'A car for the park.',
        'around': 'Avis and Budget have seasonal counters at the airport; reserve well ahead. Town is a few minutes away, and Old Faithful is about 30 miles into the park.',
        'water': {
            'base': ('Yellowstone Seaplane Base (8M3), Hebgen Lake', 'Hebgen Lake, near West Yellowstone, MT · manager 406-208-3004', '406-208-3004'),
            'lanes': '13W/31W, 12,007 × 3,000 ft. Lake surface about 6,534 ft.',
            'notes': ['FAA remarks say there is no docking location at the base. Call the manager before you plan a landing or an overnight.',
                      'Floatplane performance at this altitude is marginal for many aircraft on warm days. Water landings are not allowed inside Yellowstone National Park.']},
    },
    'stay': {
        'title': 'Cabins, a hotel or a tent with a bed.',
        'intro': 'Summer books months ahead. Rates need travel dates.',
        'cards': [
            ('Cabins · Walk to town', 'Explorer Cabins at Yellowstone', 'Modern cabins with fire pits, a short walk from the park entrance and the Grizzly & Wolf Discovery Center.', 'https://www.yellowstonevacations.com/stay/lodging/explorer-cabins-at-yellowstone/'),
            ('Hotel · Indoor pool', 'Holiday Inn West Yellowstone', 'A full hotel in town with an indoor pool and a restaurant, open year-round.', 'https://www.yellowstonevacations.com/stay/lodging/holiday-inn-west-yellowstone/'),
            ('Glamping · Seasonal', 'Under Canvas West Yellowstone', 'Safari-style tents with real beds, outside town, open in the summer season.', 'https://www.undercanvas.com/camps/west-yellowstone/'),
        ],
    },
    'eat': {
        'title': 'Hearty, close and casual.',
        'intro': 'Many places are seasonal; check hours before you go.',
        'cards': [
            ('Dinner · Wine bar', 'Madison Crossing Lounge', 'The best dinner in town, in a historic schoolhouse, with a deep wine and whiskey list.', 'https://madisoncrossinglounge.com/'),
            ('Dinner · Spanish', 'Café Madriz', 'A small Spanish café with paella and tapas, a surprise in a Montana park town.', 'https://cafemadriz.com/'),
            ('Breakfast · Before the park', 'Running Bear Pancake House', 'A classic early breakfast before you drive in.', 'https://www.runningbearph.com/'),
            ('Lunch or dinner · Casual', 'Bullwinkle’s', 'Burgers, steaks and local beer in the middle of town.', 'https://bullwinkles.com/'),
        ],
    },
    'explore': {
        'title': 'Geysers by day, bears by evening.',
        'intro': 'Enter the park at dawn to beat the traffic and see more wildlife.',
        'items': [
            ('Old Faithful & the Upper Geyser Basin', 'The famous geyser and the largest group of geysers in the world, about 30 miles from town.', 'https://www.nps.gov/yell/index.htm', 'Yellowstone National Park'),
            ('Grand Prismatic Spring', 'The park’s rainbow-colored hot spring. Walk the boardwalk, or hike to the overlook above it.', 'https://www.nps.gov/yell/index.htm', 'Yellowstone National Park'),
            ('Grizzly & Wolf Discovery Center', 'Grizzly bears and gray wolves that can’t live in the wild, at the edge of town. Good with children.', 'https://www.grizzlydiscoveryctr.org/', 'Discovery Center'),
            ('Museum of the Yellowstone', 'Park history in the old Union Pacific depot, from stagecoaches to the 1959 earthquake.', 'https://museumoftheyellowstone.org/yhc', 'Museum of the Yellowstone'),
            ('Hebgen Lake & Earthquake Lake', 'The lake north of town, and the lake created by the 1959 earthquake landslide, with a visitor center.', gmap('Earthquake Lake Visitor Center Montana'), 'Map'),
        ],
    },
    'events': {
        'url': 'https://destinationyellowstone.com/', 'button': 'Browse West Yellowstone events',
        'cards': [
            ('June', 'Wildlife and waterfalls', 'Bison calves, full rivers and the park’s busy season starting.'),
            ('July and August', 'Peak season', 'Every road open, and the most crowds. Book early.'),
            ('September', 'Fall elk rut', 'Cooler, quieter days. The airport closes October 31.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample park weekend. This is a two-day flight each way; plan a week. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Morning', 'Land at KWYS early, subject to weather, density altitude and your actual flight plan.'),
                ('Afternoon', 'Pick up the car and visit the Grizzly & Wolf Discovery Center.'),
                ('Evening', 'Dinner at Madison Crossing Lounge.')]),
            ('DAY 2', 'Geyser country', [
                ('Dawn', 'Into the park early; watch for bison and elk along the Madison River.'),
                ('Morning', 'Grand Prismatic Spring and Midway Geyser Basin.'),
                ('Afternoon', 'Old Faithful and the Upper Geyser Basin boardwalks.'),
                ('Evening', 'Dinner at Café Madriz.')]),
            ('DAY 3', 'Lake and home', [
                ('Morning', 'Hebgen Lake and the Earthquake Lake Visitor Center.'),
                ('Before leaving', 'Compute takeoff performance for the morning temperature.'),
                ('Fly home', 'Leave before the afternoon heat and storms.')]),
        ],
    },
    'know': [
        ('Seasonal airport', 'KWYS is closed October 31 to May 1. Check NOTAMs.'),
        ('Density altitude', '6,649 ft field. Fly early and compute performance.'),
        ('Book early', 'Lodging and rental cars sell out for summer.'),
        ('Wildlife', 'Stay at least 100 yards from bears and wolves and 25 yards from bison and elk, as the park requires.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
