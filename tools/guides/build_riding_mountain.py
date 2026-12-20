"""Generate docs/riding-mountain/index.html: Riding Mountain National Park & Clear Lake, Manitoba, via Brandon (CYBR, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'riding-mountain', 'name': 'Riding Mountain & Clear Lake', 'state': 'Manitoba', 'number': 376,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'CYBR', 'nm': 1346, 'flight_time': '~9 hr 25 <small>min</small>', 'style': 'Rental car at the airport; park about 1 hr 15 min north',
    'place': 'Wasagaming, Manitoba',
    'description': 'A national park rising out of the Prairies: a clear blue lake with a little resort village, a bison herd, elk and moose, hiking, paddling and lakeside golf, with customs, fuel, a rental car and an air training museum at Brandon.',
    'lede': 'A forested lake park in the middle of the Prairies.',
    'intro': 'Riding Mountain rises out of the Manitoba farmland as a long, forested escarpment, and the national park on top of it feels a world away from the wheat fields below. Its heart is Clear Lake, a deep, blue lake with a small, old-fashioned resort village, Wasagaming, on the south shore: log buildings, a pier, ice cream and a beach. Around it are hundreds of kilometres of trails, a bison herd at Lake Audy, and a good chance of seeing elk, moose and black bears. Fly into Brandon, an airport of entry with a rental car counter and a Second World War air training museum, and it’s a pretty drive north.',
    'pills': ['Lake', 'Wildlife', 'Hiking'],
    'flight': {
        'title': 'Customs and a rental car at Brandon.',
        'intro': 'CYBR, Brandon Municipal, sits at about 1,343 ft. Runway 08/26 is 6,505 ft by 150 ft, asphalt; runway 14/32 is 2,901 ft by 60 ft. There is no tower: Brandon Radio provides a mandatory frequency service within 5 nm during the day, and at other times use traffic 122.1. 100LL (self-serve by credit card after hours) and Jet A-1 are listed, and landing fees apply. Confirm everything in the Canada Flight Supplement and NOTAMs.',
        'fbo': ['Brandon Flight Centre', 'FBO at CYBR · Hangar 2, 425 Agnew Dr', '204-728-7691', 'http://brandonflightcentre.com/'],
        'notes': ['CYBR is listed as an airport of entry, with customs about 15–23Z. Call CANPASS at 1-888-226-7277 and confirm the current hours and notice before you go.',
                  'Going home, clear U.S. customs at Minot (KMOT), about 112 nm, or Grand Forks (KGFK), about 161 nm. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                  'This is a long trip from the Southeast, about 1,350 nm: plan an overnight each way.',
                  'Summer thunderstorms build over the Prairies in the afternoon; fly early.'],
        'around_title': 'Rent a car at the airport.',
        'around': 'Enterprise has an office at Brandon airport (204-725-1300); book ahead for summer. Wasagaming and Clear Lake are about 1 hour 15 minutes north. You need a Parks Canada pass to enter the park; buy one at the gate or online.',
    },
    'stay': {
        'title': 'A lakeside village inn or a resort.',
        'intro': 'Wasagaming is busy on summer weekends; book early. Rates need travel dates.',
        'cards': [
            ('Our pick · Wasagaming', 'The Stowaway Inn', 'A small, very highly rated inn in the village, steps from the lake. 204-848-2004.', 'http://www.thestowawayinn.ca/'),
            ('Resort · Onanole', 'Elkhorn Resort', 'A larger resort just outside the park gate, with a spa and restaurant. 204-848-2802.', 'http://www.elkhornresort.mb.ca/'),
            ('Village hotel', 'The Lakehouse', 'Rooms and a busy restaurant in the centre of Wasagaming. 204-848-7366.', 'http://www.staylakehouse.ca/'),
        ],
    },
    'eat': {
        'title': 'Simple and seasonal.',
        'intro': 'Wasagaming has a handful of places, many open only in summer.',
        'cards': [
            ('Lunch or dinner · Wasagaming', 'The Lakehouse', 'The village’s main restaurant, with a patio and a coffee shop. 204-848-7366.', 'http://www.staylakehouse.ca/'),
            ('Dinner · Onanole', 'Elkhorn Resort', 'Steakhouse dining at the resort just outside the park. 204-848-2802.', 'https://www.elkhornresort.mb.ca/dining'),
            ('Picnic · The lake', 'Pack a lunch', 'Grab supplies in the village and eat at the beach or on a trail.', gmap('Wasagaming Main Beach Manitoba'), ),
        ],
    },
    'explore': {
        'title': 'Bison, elk and a clear blue lake.',
        'intro': 'Watch for wildlife at dawn and dusk, and drive the park roads slowly.',
        'items': [
            ('Clear Lake', 'Swim from the main beach, rent a boat, kayak or paddleboard at the marina in season, or walk the lakeshore trail.', 'http://www.clearlakemarina.ca/', 'Clear Lake Marina'),
            ('Lake Audy bison', 'A herd of plains bison in a large enclosure on the west side of the park, with a viewing area.', 'https://parks.canada.ca/pn-np/mb/riding/nature/animals/mammals/bison', 'Parks Canada'),
            ('Hiking', 'Hundreds of kilometres of trails, from short boardwalks to the escarpment views on the park’s east side.', 'https://parks.canada.ca/pn-np/mb/riding', 'Riding Mountain'),
            ('Clear Lake Golf Course', 'A well-liked course just above the lake. 204-848-4653.', 'https://www.clearlakegolfcourse.com/', 'Golf'),
            ('Visitor centre', 'The Parks Canada visitor centre in Wasagaming, in a historic building, for maps, passes and trail updates.', 'https://parks.canada.ca/pn-np/mb/riding/visit/visi-cent', 'Visitor centre'),
            ('Air training museum', 'The Commonwealth Air Training Plan Museum at Brandon airport, about the Second World War pilot training programme. Check opening hours.', 'http://www.airmuseum.ca/', 'Museum'),
        ],
    },
    'events': {
        'url': 'https://parks.canada.ca/pn-np/mb/riding', 'button': 'See Riding Mountain National Park',
        'cards': [
            ('July and August', 'Lake season', 'Warm days, swimming and the busiest weekends.'),
            ('September', 'Elk rut', 'Fall colour, fewer people and elk bugling at dusk.'),
            ('Winter', 'Quiet park', 'Cross-country skiing; most village businesses close.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYBR and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Pick up the rental car and drive north to Wasagaming.'),
                ('Evening', 'Dinner at The Lakehouse and a walk on the pier.')]),
            ('DAY 2', 'The park', [
                ('Morning', 'Drive to the Lake Audy bison, watching for elk on the way.'),
                ('Afternoon', 'Paddle Clear Lake, or a round of golf.'),
                ('Evening', 'Dinner at Elkhorn Resort.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'A short hike, then back to Brandon and the air training museum.'),
                ('Fly', 'Clear U.S. customs at Minot or Grand Forks. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Customs', 'Brandon is an airport of entry; call CANPASS ahead.'),
        ('Park pass', 'A Parks Canada pass is required.'),
        ('Wildlife', 'Keep your distance from bison, elk and bears.'),
        ('Time zone', 'Central time, an hour behind Eastern.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
