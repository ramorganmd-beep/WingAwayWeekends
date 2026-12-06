"""Generate docs/katahdin/index.html: Millinocket & Katahdin, Maine, via KMLT and Katahdin Air's seaplane base (70B)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'katahdin', 'name': 'Millinocket & Katahdin', 'state': 'Maine', 'number': 349,
    'reviewed': 'December 6, 2026', 'researched': 'December 6, 2026',
    'airport': 'KMLT', 'nm': 859, 'flight_time': '~5 hr 59 <small>min</small>', 'style': 'Rental car or lodge pickup',
    'place': 'Millinocket, Maine',
    'description': 'Maine’s North Woods from the air and the water: Mount Katahdin and Baxter State Park, Katahdin Woods and Waters National Monument, whitewater on the Penobscot, and a classic floatplane base on Millinocket Lake.',
    'lede': 'Bush flying, Maine style.',
    'intro': 'Millinocket is the last town before Maine’s great North Woods, with Mount Katahdin, the end of the Appalachian Trail, rising over Baxter State Park. Katahdin Air flies floatplanes from Millinocket Lake, to remote sporting camps and on sightseeing flights over the mountain. Land at the town airport or on the lake, stay in a cabin, hike or raft, and look for moose at dusk.',
    'pills': ['Wilderness', 'Floatplanes', 'Hiking'],
    'flight': {
        'title': 'A town field, and a lake full of floats.',
        'intro': 'KMLT, Millinocket Municipal, is a non-towered town airport about a mile from downtown, with runways of about 4,700 ft and 4,000 ft. Parachute jumping takes place over the field from 7 a.m. to sunset daily, up to 10,500 ft.',
        'fbo': ['Millinocket Municipal Airport (town)', 'Millinocket, ME', '207-723-6649'],
        'notes': ['The town runs the airport. 100LL and Jet A are listed; FAA remarks say fuel is available 24 hours by credit card. Call for parking and attendance. No live fuel price is shown.',
                  'Wildlife on and near the runways; watch for deer and moose.',
                  'Northern New England weather: low clouds and fog, fast-changing mountain weather near Katahdin, and long winters. About 860 nm from Myrtle Beach: plan a fuel stop and three or four nights.'],
        'around_title': 'You’ll need a ride.',
        'around': 'There is no public transit. Arrange a rental car or a pickup with your lodge ahead of time. Baxter State Park’s south gate is about 18 miles from town.',
        'water': {
            'base': ('Katahdin Air Seaplane Base (70B)', 'Millinocket Lake, Millinocket, ME', '207-723-8378', 'https://www.flykatahdin.com/'),
            'lanes': 'All directions, 4,000 × 500 ft. Preferred takeoff and landing direction 04/22. 100LL listed. Open May to October; closed October 31 to April 30.',
            'notes': ['Water level changes by about 10 ft, lowest in September and October. Buoys mark rocks at low water; land and take off along 04/22 with the buoys at the outer edges of the lane. Expect boat traffic. (FAA chart supplement remarks.)',
                      'An unlighted 199-ft cell tower 2 miles southeast of the dock lies under the downwind-to-base leg when landing to the southwest.',
                      'Call Katahdin Air before you go about a dock or mooring. The New England Outdoor Center’s cabins are on the same lake.']},
    },
    'stay': {
        'title': 'Cabins with a view of the mountain.',
        'intro': 'Summer and fall foliage weekends book early. Rates need travel dates.',
        'cards': [
            ('Millinocket Lake · Cabins', 'New England Outdoor Center', 'Lakeside cabins with views of Katahdin, a restaurant, and rafting and guided trips. On the same lake as the seaplane base.', 'https://neoc.com/lodging/cabins/'),
            ('South Twin Lake · Lodge', '5 Lakes Lodge', 'A small lodge on the water with views of Katahdin, a short drive from town.', 'https://5lakeslodge.com/'),
            ('In town · Simple', 'Katahdin Inn & Suites', 'A plain hotel in Millinocket, near the airport and restaurants.', gmap('Katahdin Inn & Suites Millinocket ME'), 'Map'),
        ],
    },
    'eat': {
        'title': 'Lodge dinners and trail breakfasts.',
        'intro': 'Choices are few; check hours, especially outside summer.',
        'cards': [
            ('Dinner · Mountain view', 'River Drivers', 'The New England Outdoor Center’s restaurant, in a rustic lodge with views of Katahdin.', 'https://neoc.com/river-drivers/'),
            ('Breakfast · Hikers’ favorite', 'Appalachian Trail Café', 'Big breakfasts on Penobscot Avenue, where thru-hikers celebrate finishing the trail.', gmap('Appalachian Trail Cafe Millinocket ME'), 'Map'),
            ('Lunch or dinner · In town', 'Scootic In', 'A long-time local restaurant and bar in downtown Millinocket.', gmap('Scootic In Millinocket ME'), 'Map'),
        ],
    },
    'explore': {
        'title': 'A mountain, a river and the deep woods.',
        'intro': 'Reserve Katahdin trailhead parking ahead; it fills on summer weekends.',
        'items': [
            ('Baxter State Park & Katahdin', 'Maine’s highest peak and the northern end of the Appalachian Trail. The summit hikes are long and hard; shorter walks to ponds and waterfalls are easier.', 'https://baxterstatepark.org/', 'Baxter State Park'),
            ('Flightseeing with Katahdin Air', 'A floatplane flight over Katahdin and the lakes, if you didn’t bring your own.', 'https://www.flykatahdin.com/', 'Katahdin Air'),
            ('Katahdin Woods and Waters', 'A national monument east of Baxter with a scenic loop road, rivers and dark night skies.', 'https://www.nps.gov/kaww/index.htm', 'National monument'),
            ('Penobscot whitewater', 'Guided rafting on the West Branch below Katahdin, from the New England Outdoor Center.', 'https://neoc.com/', 'New England Outdoor Center'),
        ],
    },
    'events': {
        'url': 'https://www.katahdinmaine.com/', 'button': 'Browse Katahdin region events',
        'cards': [
            ('Late May to early October', 'Floatplane season', 'The seaplane base is open May to October.'),
            ('June and July', 'Moose and black flies', 'Moose at dawn and dusk; bring bug repellent.'),
            ('Late September to early October', 'Fall color', 'Peak foliage around the lakes and the mountain.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample North Woods weekend. Plan three or four nights for the flight. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KMLT, or at 70B on floats, subject to weather, your fuel stop and your actual flight plan.'),
                ('Afternoon', 'Settle into a cabin on Millinocket Lake.'),
                ('Evening', 'Dinner at River Drivers with the mountain in view.')]),
            ('DAY 2', 'Baxter', [
                ('Early', 'Into Baxter State Park for a hike; start early.'),
                ('Evening', 'Watch for moose on the drive back.')]),
            ('DAY 3', 'From the air or the river', [
                ('Morning', 'A flightseeing trip over Katahdin, or rafting on the Penobscot.'),
                ('Afternoon', 'Paddle the lake.'),
                ('Evening', 'Dinner in town.')]),
            ('DAY 4', 'Home', [
                ('Morning', 'Breakfast at the Appalachian Trail Café.'),
                ('Fly home', 'Allow for morning fog in the valleys.')]),
        ],
    },
    'know': [
        ('Book in this order', 'Cabin, then a car or pickup, then Katahdin trailhead parking.'),
        ('Seasons', 'The seaplane base is open May to October.'),
        ('Parachute jumping', 'Jumpers over KMLT daily, 7 a.m. to sunset.'),
        ('Remote', 'Few services and patchy cell coverage outside town.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
