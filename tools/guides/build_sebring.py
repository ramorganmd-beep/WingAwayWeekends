"""Generate docs/sebring/index.html: Sebring, Florida, via Sebring Regional (KSEF)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'sebring', 'name': 'Sebring', 'state': 'Florida', 'number': 359,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'KSEF', 'nm': 394, 'flight_time': '~2 hr 53 <small>min</small>', 'style': 'Rental car; the raceway is next door',
    'place': 'Sebring, Florida',
    'description': 'A lakeside Florida town where the airport and the famous Sebring International Raceway share an old World War II airfield: a hotel at the track, a café on the ramp, a historic downtown circle on Lake Jackson and the old-growth hammock of one of Florida’s first state parks.',
    'lede': 'A racetrack, a lake and a café on the ramp.',
    'intro': 'Sebring grew up around a circle of streets on Lake Jackson in the 1910s, and its downtown still has the circle, a few historic hotels and restaurants. During World War II the Army trained bomber crews at Hendricks Field, east of town; after the war the field became both Sebring’s airport and, from 1950, the Sebring International Raceway, home of the 12 Hours of Sebring. Today you can taxi to the Runway Cafe for lunch, sleep at a hotel overlooking the track and spend a morning on the boardwalks of Highlands Hammock State Park.',
    'pills': ['Racing', 'Fly-in lunch', 'State park'],
    'flight': {
        'title': 'An old bomber base, with a racetrack next door.',
        'intro': 'KSEF, Sebring Regional, uses runways 1/19 (about 5,200 ft by 150 ft, asphalt) and 14/32 (4,990 ft by 100 ft, concrete), at 62 ft elevation. It’s non-towered (CTAF 122.7) with an AWOS (119.475). The FBO is attended Monday to Friday 0730–1800 and weekends 0730–1700.',
        'fbo': ['Sebring Flight Center', '128 Authority Ln, Sebring, FL', '863-314-1305', 'https://sebring-airport.com/'],
        'notes': ['100LL, Jet A and UL94 are listed; for fuel after hours call 863-655-6455. No live fuel price is shown.',
                  'Race weeks are very busy, especially the 12 Hours of Sebring in March: expect special procedures, NOTAMs, parking reservations and higher fees. Check with the FBO before you plan a race-week trip.',
                  'Central Florida weather: summer afternoon thunderstorms almost daily, and fog on some winter mornings.',
                  'About 390 nm from Myrtle Beach: nonstop for many piston singles, but plan a fuel reserve.'],
        'around_title': 'A car for town and the park.',
        'around': 'The Runway Cafe is on the field, and the Seven Sebring Raceway Hotel is at the track next door; ask the FBO about getting there. For downtown (about 15 minutes) and Highlands Hammock, you’ll want a car: Enterprise in Sebring is at 863-385-6969, and the FBO can help with rental arrangements.',
    },
    'stay': {
        'title': 'At the track or on the lake.',
        'intro': 'Race weekends sell out months ahead and cost more. Rates and availability need travel dates.',
        'cards': [
            ('Our pick · At the raceway', 'Seven Sebring Raceway Hotel', 'A hotel at the track with views over the circuit, and a restaurant, Apex.', 'https://www.sevensebringhotel.com/'),
            ('Historic · Downtown circle', 'The Roanoke Hotel', 'A small, restored historic hotel on the downtown circle, steps from restaurants.', 'https://roanokehotelsebring.com/'),
            ('Lakefront · Resort', 'Inn on the Lakes', 'A lakefront hotel with a pool and restaurant, about 10 minutes from downtown.', 'https://innonthelakes.com/'),
        ],
    },
    'eat': {
        'title': 'Lunch on the ramp, dinner on the circle.',
        'intro': 'Downtown restaurants cluster around Circle Park.',
        'cards': [
            ('Lunch · On the field', 'Runway Cafe', 'Breakfast and lunch at the airport, with a view of the ramp.', 'http://www.runwaycafefl.com/'),
            ('Dinner · Beer garden', 'Faded Bistro & Beer Garden', 'A popular downtown spot with a big outdoor beer garden.', 'https://www.fadedbistro.com/'),
            ('Dinner · Irish pub', 'Gavaghan’s Irish Pub & Kitchen', 'A pub on the downtown circle.', 'http://gavaghanspub.com/'),
            ('Dinner · Cuban', 'Havana on the Circle', 'Cuban food on the circle.', 'http://havana-on-the-circle.com/'),
            ('Dinner · Lakeside', 'The Grill at Lake Jackson', 'A well-reviewed restaurant near the lake.', 'https://www.thegrillatlj.com/'),
        ],
    },
    'explore': {
        'title': 'Race cars and cypress swamps.',
        'intro': 'The raceway is busy most weekends; check the schedule.',
        'items': [
            ('Sebring International Raceway', 'One of America’s oldest road courses, on the old Hendricks Field runways. The 12 Hours of Sebring is in March, with other races, track days and driving schools through the year.', 'https://www.sebringraceway.com/', 'Raceway'),
            ('Highlands Hammock State Park', 'One of Florida’s original state parks: a boardwalk through a cypress swamp, old-growth hammock, a tram tour and bike paths.', 'https://www.floridastateparks.org/park/Highlands-Hammock', 'Florida State Parks'),
            ('Downtown Circle and Lake Jackson', 'Sebring’s 1910s downtown circle, a short walk from the Lake Jackson waterfront.', 'https://www.visitsebring.com/', 'Visit Sebring'),
            ('Highlands Lakeside Theatre', 'Community theater by Lake Jackson; check the season.', 'https://highlandslakesidetheatre.org/', 'Theatre'),
            ('Secret Gardens Winery', 'A small farm winery south of town, with tastings.', gmap('Secret Gardens Winery Sebring FL'), 'Map'),
        ],
    },
    'events': {
        'url': 'https://www.sebringraceway.com/events/', 'button': 'See the raceway schedule',
        'cards': [
            ('March', '12 Hours of Sebring', 'The big endurance race. The airport and lodging are very busy.'),
            ('November to April', 'Dry season', 'The most comfortable months, with mild days and fewer storms.'),
            ('Most weekends', 'Track days and club races', 'Something is usually happening at the raceway.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KSEF, subject to weather and your actual flight plan.'),
                ('Midday', 'Lunch at the Runway Cafe.'),
                ('Afternoon', 'Check in at the Seven Sebring and watch the track.'),
                ('Evening', 'Dinner at Apex, or downtown on the circle.')]),
            ('DAY 2', 'Park and lake', [
                ('Morning', 'Highlands Hammock State Park.'),
                ('Afternoon', 'Downtown and the Lake Jackson waterfront.'),
                ('Evening', 'Dinner at Faded Bistro.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Breakfast at the Runway Cafe.'),
                ('Fly home', 'About three hours to the Grand Strand.')]),
        ],
    },
    'know': [
        ('Race weeks', 'March’s 12 Hours brings special procedures and full hotels. Avoid it, or plan far ahead.'),
        ('Fly-in lunch', 'The Runway Cafe is on the field.'),
        ('Rental car', 'Needed for downtown and the state park.'),
        ('Best season', 'November to April.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
