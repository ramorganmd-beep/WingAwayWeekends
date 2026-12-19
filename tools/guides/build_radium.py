"""Generate docs/radium-hot-springs/index.html: Radium and Fairmont Hot Springs, BC (CYCZ)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'radium-hot-springs', 'name': 'Radium & Fairmont Hot Springs', 'state': 'British Columbia', 'number': 370,
    'reviewed': 'December 14, 2026', 'researched': 'December 14, 2026',
    'airport': 'CYCZ', 'nm': 1901, 'flight_time': '~12 hr 56 <small>min</small>', 'style': 'Resort next to the runway; shuttle or car',
    'place': 'Radium Hot Springs, British Columbia',
    'description': 'Hot pools under the mountains in the Columbia Valley: a resort next to the runway at Fairmont Hot Springs, the Radium pools and Sinclair Canyon at the gate of Kootenay National Park, bighorn sheep in the village, golf and Lake Windermere.',
    'lede': 'Land, walk to the hot springs.',
    'intro': 'The Columbia Valley runs between the Rockies and the Purcell Mountains in southeastern British Columbia, with two hot springs about 30 minutes apart. Fairmont Hot Springs Resort sits beside the airport, with its own hot pools and golf. Radium Hot Springs, to the north, is a small village at the gate of Kootenay National Park, with public hot pools under the cliffs of Sinclair Canyon and bighorn sheep that wander through town. In between are Invermere and warm Lake Windermere. After a week of mountain flying, it’s an easy, relaxing last stop.',
    'pills': ['Hot springs', 'Mountains', 'Golf'],
    'flight': {
        'title': 'A long runway beside the resort.',
        'intro': 'CYCZ, Fairmont Hot Springs, has one asphalt runway, 16/34, 6,005 ft by 100 ft, with PAPIs and an 821-ft displaced threshold on runway 16, at 2,661 ft elevation. The ATF is 123.2, with automated weather on 122.975. 100LL and Jet A are listed self-serve around the clock by credit card. The Columbia Valley Airport Society runs the field with volunteers, and landing fees apply.',
        'fbo': ['Fairmont Hot Springs Airport', 'Columbia Valley Airport Society · landing fees', '250-345-2121', ''],
        'notes': ['This is not an airport of entry. From the U.S., clear Canadian customs first, for example at Calgary/Springbank (CYBW) or Kelowna (CYLW).',
                  'The field is in the Rocky Mountain Trench, a long valley with high terrain on both sides; expect valley winds and summer thunderstorms.',
                  'Winter maintenance is limited.',
                  'Going home, clear U.S. customs at Spokane (KGEG), about 175 nm, or Great Falls (KGTF), about 250 nm. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.'],
        'around_title': 'Stay at the resort, or take the shuttle.',
        'around': 'Fairmont Hot Springs Resort is a few minutes from the runway; ask about a pickup when you book. Valley Vibes Shuttle in Invermere (250-342-5301) runs local trips. No rental car is confirmed nearby; the closest rental offices are in Cranbrook, about 90 minutes south. Radium is about 30 minutes north and Invermere about 20 minutes.',
    },
    'stay': {
        'title': 'Hot pools at the door.',
        'intro': 'Rates need travel dates.',
        'cards': [
            ('Our pick · Next to the airport', 'Fairmont Hot Springs Resort', 'A big resort with its own hot pools, golf and restaurants, a few minutes from the runway. 1-888-870-8889.', 'https://www.fairmonthotsprings.com/'),
            ('Small inn · Radium', 'Inn on Canyon', 'A small, well-reviewed inn in Radium village. 250-347-9392.', 'http://www.innoncanyon.ca/'),
            ('Condo resort · Radium', 'Bighorn Meadows Resort', 'Suites with kitchens beside a golf course in Radium. 250-347-2323.', 'https://www.bighornmeadows.com/'),
        ],
    },
    'eat': {
        'title': 'Pubs in Radium, cafés in Invermere.',
        'intro': 'A small-town valley; reserve on summer weekends.',
        'cards': [
            ('Dinner · Radium', 'Horsethief Creek Pub & Eatery', 'A popular pub on Main Street. 250-347-6400.', 'http://www.horsethiefpub.ca/'),
            ('Dinner · Radium', 'Goat St Restaurant', 'A well-reviewed restaurant on the highway through the village.', 'http://www.goatst.ca/'),
            ('Breakfast or lunch · Invermere', 'Begginnings Restaurant', 'A top-rated spot in Invermere.', 'http://begginnings.com/'),
            ('Tasting room · Invermere', 'Taynton Bay Spirits', 'A small distillery with a tasting room.', 'https://tayntonbayspirits.com/'),
        ],
    },
    'explore': {
        'title': 'Two hot springs, a canyon and a lake.',
        'intro': 'Soak in the morning or evening, when it’s cooler.',
        'items': [
            ('Radium Hot Springs pools', 'Public hot pools run by Parks Canada, under the cliffs at the park gate. A park pass is required.', 'https://parks.canada.ca/pn-np/bc/kootenay/sources-radium-springs', 'Parks Canada'),
            ('Sinclair Canyon & Kootenay National Park', 'A narrow red-rock canyon on the highway into the park, with short trails beyond.', 'https://parks.canada.ca/pn-np/bc/kootenay', 'Parks Canada'),
            ('Bighorn sheep', 'Herds often graze right in Radium village; ask at the visitor centre.', 'http://www.radiumhotsprings.com/', 'Radium Visitor Centre'),
            ('Lake Windermere', 'A warm lake at Invermere for swimming, paddling and a beach afternoon.', gmap('Lake Windermere Invermere BC'), 'Map'),
            ('Golf', 'Two courses in Radium, plus the resort courses at Fairmont.', 'http://www.radiumgolf.ca/', 'Radium Golf'),
            ('Columbia Wetlands', 'Guided paddles through one of North America’s largest wetlands, north of Radium.', 'https://www.columbiawetlandsoutpost.com/', 'Outpost'),
        ],
    },
    'events': {
        'url': 'https://www.radiumhotsprings.com/', 'button': 'See Radium Hot Springs tourism',
        'cards': [
            ('June–September', 'Summer', 'Lake days, golf and the parks.'),
            ('September', 'Fall', 'Quieter pools and golden larches up high.'),
            ('Year-round', 'Hot pools', 'The springs are open most of the year; check hours.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYCZ, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in at Fairmont Hot Springs Resort and soak.'),
                ('Evening', 'Dinner at the resort.')]),
            ('DAY 2', 'Radium', [
                ('Morning', 'Shuttle or drive to Radium for the pools and Sinclair Canyon.'),
                ('Afternoon', 'Lake Windermere or a round of golf.'),
                ('Evening', 'Dinner at Horsethief Creek Pub.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'One last soak.'),
                ('Fly', 'Clear U.S. customs at Spokane or Great Falls on the way home. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Customs', 'Not an airport of entry.'),
        ('Fuel', 'Self-serve 100LL and Jet A, 24 hours.'),
        ('Ground', 'Stay at the resort, or use the shuttle.'),
        ('Park', 'A Parks Canada pass for Radium pools.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
