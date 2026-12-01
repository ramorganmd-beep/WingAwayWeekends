"""Generate docs/waskesiu/index.html: Waskesiu & Prince Albert National Park, via Prince Albert (CYPA)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'waskesiu', 'name': 'Waskesiu & Prince Albert National Park', 'state': 'Saskatchewan', 'number': 338, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYPA', 'nm': 1630, 'flight_time': '~11 hr 05 <small>min</small>', 'style': 'Rental car',
    'place': 'Waskesiu Lake, Saskatchewan',
    'description': 'A classic Canadian summer lake town inside Prince Albert National Park: sandy beaches, boreal forest, canoeing, bison and the cabin of the conservationist Grey Owl, an hour’s drive from Prince Albert.',
    'lede': 'A lake town in the boreal forest.',
    'intro': 'Waskesiu Lake is a small resort town inside Prince Albert National Park, where Saskatchewan’s prairie gives way to boreal forest and hundreds of lakes. Summer brings swimming beaches, canoes and paddleboards, golf, and wildlife from loons to a free-roaming herd of plains bison. Paddlers and hikers can make the trip to Grey Owl’s Cabin, the lakeside home of the famous early conservationist. Fly into Prince Albert (CYPA) and drive about an hour north.',
    'pills': ['Lake', 'Outdoors', 'Families'],
    'flight': {
        'title': 'Prince Albert, an hour south of the lake.',
        'intro': 'CYPA (Prince Albert Glass Field) has a paved, lighted runway, 8/26, about 5,000 ft long, plus a short grass runway, at 1,405 ft elevation. 100LL and Jet A are listed through Transwest Air (306-764-1404). It isn’t listed as an airport of entry; from the U.S., clear customs first at a Canadian airport of entry such as Saskatoon (CYXE).',
        'fbo': ['Transwest Air', 'Prince Albert Glass Field Airport, Prince Albert, SK', '306-764-1404', 'https://www.citypa.ca/'],
        'notes': ['Call ahead for fuel and parking; FBO hours can be limited on weekends.',
                  'Summer thunderstorms build over the prairies in the afternoon; fly in the morning.',
                  'Winters are very cold; preheat and plan for short days.'],
        'around_title': 'Rent a car in Prince Albert.',
        'around': 'Enterprise and others are in Prince Albert; arrange a car ahead. Waskesiu is about an hour north on Highway 2 and 264. A Parks Canada pass is required in the park.',
    },
    'stay': {
        'title': 'Lake lodges and cabins.',
        'intro': 'Summer weekends book up; many places are seasonal.',
        'cards': [
            ('Inn · Waskesiu', 'Hawood Inn', 'A lodge-style inn in the townsite, with Mackenzie’s Dining Room.', 'https://www.hawood.com/'),
            ('Cabins · North shore', 'Kapasiwin Bungalows', 'Historic log cabins by the lake.', 'https://kapasiwin.com/'),
            ('Resort · Elk Ridge', 'Elk Ridge Resort', 'A golf and spa resort just outside the park gates.', 'https://www.elkridgeresort.com/'),
        ],
    },
    'eat': {
        'title': 'Lake-town dining.',
        'intro': 'Hours are seasonal; call ahead outside summer.',
        'cards': [
            ('Italian · Waskesiu', 'Restaurant Pietro', 'The townsite’s highly rated Italian restaurant.', 'https://www.restaurantpietro.ca/'),
            ('Dining room · Waskesiu', 'Mackenzie’s at the Hawood Inn', 'Dinner at the inn in the townsite.', 'https://www.hawood.com/'),
        ],
    },
    'explore': {
        'title': 'Beaches, canoes and Grey Owl.',
        'intro': 'Bring bug spray in early summer.',
        'items': [
            ('Prince Albert National Park', 'Beaches at Waskesiu, canoe routes, hiking, bison and the boreal forest.', 'https://parks.canada.ca/pn-np/sk/princealbert', 'Parks Canada'),
            ('Grey Owl’s Cabin', 'A 20-km hike or a canoe trip across Kingsmere Lake to the cabin of the famous conservationist.', 'https://parks.canada.ca/pn-np/sk/princealbert', 'Parks Canada'),
            ('Golf', 'Waskesiu’s classic lakeside course, and Elk Ridge just outside the park.', 'https://www.elkridgeresort.com/', 'Elk Ridge Resort'),
        ],
    },
    'events': {
        'url': 'https://www.tourismsaskatchewan.com/', 'button': 'See Tourism Saskatchewan',
        'cards': [
            ('June to August', 'Lake season', 'Beaches, boats and the busiest weekends.'),
            ('September', 'Fall colours', 'Quiet trails and golden aspens.'),
            ('Winter', 'Cross-country skiing', 'Very cold and quiet; many places close.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'North to the lake', [
                ('Afternoon', 'Land at CYPA, subject to weather and your actual flight plan, and drive north.'),
                ('Evening', 'Dinner at Pietro.')]),
            ('SATURDAY', 'On the water', [
                ('Morning', 'Canoe or paddleboard on Waskesiu Lake.'),
                ('Afternoon', 'The beach, or a round of golf.'),
                ('Evening', 'Sunset on the main beach.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'Look for bison along the park roads.'),
                ('Midday', 'Drive back to CYPA and fly before afternoon storms.')]),
        ],
    },
    'know': [
        ('Park pass', 'A Parks Canada pass is required.'),
        ('Seasonal', 'Most of the townsite runs late May to September.'),
        ('Customs', 'From the U.S., clear first at Saskatoon (CYXE) or another airport of entry.'),
        ('Wildlife', 'Give bison and bears plenty of room.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
