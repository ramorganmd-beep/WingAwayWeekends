"""Generate docs/mammoth-lakes/index.html: Mammoth Lakes, California (KMMH), in the Eastern Sierra."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'mammoth-lakes', 'name': 'Mammoth Lakes', 'state': 'California', 'number': 379,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'KMMH', 'nm': 1947, 'flight_time': '~13 hr 37 <small>min</small>', 'style': 'Rental car at the airport; town about 15 minutes away',
    'place': 'Mammoth Lakes, California',
    'description': 'A high-country mountain town in the Eastern Sierra: alpine lakes, Devils Postpile, a gondola to an 11,000-foot summit, mountain biking, hot creeks and one of California’s biggest ski mountains, from a 7,000-foot runway that rewards careful planning.',
    'lede': 'Alpine lakes and big mountains, from a 7,000-foot runway.',
    'intro': 'Mammoth Lakes sits high on the east side of the Sierra Nevada, surrounded by granite peaks, pine forest and a chain of alpine lakes. In summer, the gondola climbs to the top of Mammoth Mountain, the bike park opens, and a short drive takes you to the basalt columns of Devils Postpile, the Lakes Basin and Convict Lake. In winter it’s one of California’s big ski towns. The airport is in the valley east of town, at about 7,135 ft, with a long runway but real mountain-flying demands: density altitude, strong winds and terrain. Plan it like the high-country trip it is.',
    'pills': ['Mountains', 'Lakes', 'Hiking'],
    'flight': {
        'title': 'A high, windy mountain airport.',
        'intro': 'KMMH, Mammoth Yosemite, sits at about 7,135 ft. Runway 9/27 is 7,000 ft by 100 ft, grooved asphalt, with an RNAV (GPS) approach to runway 27. It’s non-towered: CTAF 122.8, AWOS on 118.05. 100LL is self-serve around the clock by card lock, and landing fees apply. Confirm everything in the Chart Supplement and NOTAMs.',
        'fbo': ['Hot Creek Aviation', 'FBO at KMMH · 1334 Airport Rd', '760-924-9127', 'http://www.hotcreekaviation.com/'],
        'notes': ['Density altitude is the big issue: on a summer afternoon the field can feel well above 10,000 ft. Fly in the morning, run the numbers and lean properly.',
                  'The Chart Supplement warns of strong winds and turbulence, a ridge north of runway 27, possible wind shear on the first part of runway 27 with strong southerly crosswinds, and says night flying is not recommended without local knowledge.',
                  'Coming from the east means crossing high terrain and long, empty stretches of desert. Consider a mountain-flying course before you go.',
                  'About 1,950 nm from the Southeast: plan two long days each way.',
                  'Winter snow and storms; summer afternoon thunderstorms and wildfire smoke.'],
        'around_title': 'Rent a car at the airport.',
        'around': 'Enterprise and National have counters at the airport; book ahead. Town is about 15 minutes west by car. Town trolleys and the Mammoth Mountain shuttles help once you’re there.',
    },
    'stay': {
        'title': 'In the Village, or by a lake.',
        'intro': 'Ski weeks and summer weekends book early. Rates need travel dates.',
        'cards': [
            ('Our pick · Lakes Basin', 'Tamarack Lodge', 'A historic lodge and cabins on Twin Lakes, above town. 760-934-2442.', 'http://www.tamaracklodge.com/'),
            ('The Village', 'The Village Lodge', 'Condo-style rooms in the walkable Village at Mammoth. 760-934-1982.', 'http://www.thevillagelodgemammoth.com/'),
            ('Lakeside cabins', 'Convict Lake Resort', 'Cabins and a well-known restaurant at Convict Lake, near the airport. 760-934-3800.', 'http://www.convictlake.com/'),
        ],
    },
    'eat': {
        'title': 'Mountain-town dining.',
        'intro': 'Reserve dinner on busy weekends.',
        'cards': [
            ('Dinner · Main Street', 'Skadi', 'A very highly rated restaurant in town. 760-914-0962.', 'https://skadirestaurant.com/'),
            ('Breakfast · Old Mammoth Rd', 'The Stove', 'A classic breakfast spot. 760-934-2821.', 'http://www.thestovemammoth.com/'),
            ('Dinner · Steaks', 'The Mogul', 'A long-running steakhouse. 760-934-3039.', 'http://themogul.com/'),
            ('Beer · Town', 'Mammoth Brewing Company', 'The local brewery, with a beer garden. 760-934-7141.', 'http://www.mammothbrewingco.com/'),
        ],
    },
    'explore': {
        'title': 'Lakes, basalt and a summit gondola.',
        'intro': 'Do the high places in the morning, before the afternoon wind and storms.',
        'items': [
            ('Devils Postpile', 'A wall of basalt columns and Rainbow Falls, in a national monument below Mammoth Mountain. In summer, access is usually by shuttle bus; check the National Park Service site.', 'http://www.nps.gov/depo/', 'NPS'),
            ('Panorama Gondola', 'Ride to the summit of Mammoth Mountain, at about 11,000 ft, for views across the Sierra.', 'https://www.mammothmountain.com/things-to-do/activities/scenic-gondola', 'Gondola'),
            ('Lakes Basin', 'A string of alpine lakes just above town, with easy walks, fishing and paddling.', gmap('Lakes Basin Mammoth Lakes'), 'Map'),
            ('Convict Lake', 'A dramatic mountain lake near the airport, with a loop trail and boat rentals in season.', 'http://www.convictlake.com/', 'Convict Lake'),
            ('Hot Creek', 'Boiling springs in a creek gorge near the airport. Look from the trail only: swimming is banned and the water can be deadly hot.', 'http://www.fs.usda.gov/recarea/inyo/recarea/?recid=20414', 'Forest Service'),
            ('Mammoth Mountain', 'Skiing and snowboarding in winter, often into late spring; mountain biking in summer.', 'https://www.mammothmountain.com/', 'Mammoth Mountain'),
        ],
    },
    'events': {
        'url': 'https://www.visitmammoth.com/', 'button': 'See Visit Mammoth',
        'cards': [
            ('July to September', 'High country', 'Trails, lakes and the gondola; fly early to beat density altitude.'),
            ('Fall', 'Aspen colour', 'Golden aspens in the canyons around early October.'),
            ('Winter to spring', 'Ski season', 'Big snow; check the airport and mountain passes before you go.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample summer weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KMMH in the morning, subject to weather, density altitude and your actual flight plan.'),
                ('Afternoon', 'A walk around Convict Lake.'),
                ('Evening', 'Beer at Mammoth Brewing, dinner at Skadi.')]),
            ('DAY 2', 'High country', [
                ('Morning', 'The gondola to the summit, then Devils Postpile and Rainbow Falls.'),
                ('Afternoon', 'The Lakes Basin.'),
                ('Evening', 'Dinner at The Mogul.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Breakfast at The Stove, then Hot Creek on the way to the airport.'),
                ('Fly', 'Depart early, before the afternoon heat and wind.')]),
        ],
    },
    'know': [
        ('Density altitude', 'A 7,135-ft field: fly early and run the numbers.'),
        ('Wind', 'Expect strong winds and turbulence.'),
        ('Long trip', 'About 1,950 nm: two days each way.'),
        ('Time zone', 'Pacific time, three hours behind Eastern.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
