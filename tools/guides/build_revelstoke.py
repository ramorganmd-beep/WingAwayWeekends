"""Generate docs/revelstoke/index.html: Revelstoke, BC (CYRV)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'revelstoke', 'name': 'Revelstoke', 'state': 'British Columbia', 'number': 368,
    'reviewed': 'December 14, 2026', 'researched': 'December 14, 2026',
    'airport': 'CYRV', 'nm': 1997, 'flight_time': '~13 hr 34 <small>min</small>', 'style': 'Rental car or taxi; town is 5 minutes away',
    'place': 'Revelstoke, British Columbia',
    'description': 'A friendly mountain town on the Columbia River: the gondola and the Pipe Mountain Coaster at Revelstoke Mountain Resort, the summit road to the wildflower meadows of Mount Revelstoke, giant cedars, rafting and a railway museum.',
    'lede': 'A real mountain town, five minutes from the runway.',
    'intro': 'Revelstoke sits where the Columbia River runs between the Selkirk and Monashee mountains, with a small historic downtown, a big ski resort and two national parks on its doorstep. In summer, ride the gondola and the Pipe Mountain Coaster at Revelstoke Mountain Resort, drive the Meadows in the Sky Parkway nearly to the summit of Mount Revelstoke for wildflowers, walk among old-growth cedars, or raft the Illecillewaet River. The airport is just south of town, so it’s an easy stop.',
    'pills': ['Mountains', 'Hiking', 'Rafting'],
    'flight': {
        'title': 'A valley airport at the edge of town.',
        'intro': 'CYRV, Revelstoke, has one asphalt runway, 12/30, about 5,155 ft by 100 ft, with a displaced threshold, at 1,457 ft elevation. Traffic is on 122.8, and there’s an automated weather report and a weather camera. 100LL and Jet A-1 are listed, full or self-serve. The airport is run by the Columbia-Shuswap Regional District.',
        'fbo': ['Revelstoke Airport', 'Columbia-Shuswap Regional District · fuel', '250-837-7007', ''],
        'notes': ['This is not an airport of entry. From the U.S., clear Canadian customs first, for example at Kelowna (CYLW), about 75 nm south.',
                  'The valley is narrow, with high terrain on all sides. Brief the departure routes, and leave room for cloud.',
                  'Rogers Pass to the east and the Monashees to the west need good weather in a light airplane.',
                  'Going home, clear U.S. customs at Oroville (KOMK) or Wenatchee (KEAT). File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.'],
        'around_title': 'Five minutes to town.',
        'around': 'A car rental is listed in the terminal building; RevyCar in town (1-888-587-1772) is another option. Taxis serve the airport (Johnnie’s Taxi, 250-837-3000). Downtown is about 5 minutes away, and the resort base about 10.',
    },
    'stay': {
        'title': 'Downtown or at the resort.',
        'intro': 'Rates need travel dates.',
        'cards': [
            ('Our pick · Downtown', 'The Regent Hotel', 'A long-running hotel on First Street, in the heart of downtown. 250-837-2107.', 'https://www.regenthotel.ca/'),
            ('At the resort', 'Sutton Place Hotel Revelstoke Mountain Resort', 'Suites at the base of the gondola. 250-814-5000.', 'https://www.suttonplace.com/revelstoke'),
            ('Value · Trans-Canada Highway', 'Ramada by Wyndham Revelstoke', 'A well-reviewed hotel close to the airport and town. 250-837-4741.', 'https://www.wyndhamhotels.com/ramada/revelstoke-british-columbia/ramada-revelstoke/overview'),
        ],
    },
    'eat': {
        'title': 'A small town that eats well.',
        'intro': 'Downtown is compact and walkable.',
        'cards': [
            ('Dinner · Downtown', 'Old School Eatery', 'A popular restaurant a few blocks from the main street.', 'https://oldschooleatery.ca/'),
            ('Dinner · Downtown', 'Cantina del Centro', 'A busy Mexican restaurant on First Street.', gmap('Cantina del Centro Revelstoke')),
            ('Beer · Near the airport', 'Mt. Begbie Brewing', 'The local brewery’s tasting room and restaurant. 250-837-2756.', 'http://www.mt-begbie.com/'),
        ],
    },
    'explore': {
        'title': 'Gondola, meadows, cedars and a river.',
        'intro': 'The high road and the resort’s summer rides are open roughly late June to September; check before you go.',
        'items': [
            ('Revelstoke Mountain Resort', 'The gondola, the Pipe Mountain Coaster and summer hiking at the top.', 'https://www.revelstokemountainresort.com/', 'Resort'),
            ('Meadows in the Sky Parkway', 'A summit road in Mount Revelstoke National Park, with wildflower meadows near the top in midsummer. A park pass is required.', 'https://parks.canada.ca/pn-np/bc/revelstoke', 'Parks Canada'),
            ('Giant Cedars Boardwalk', 'A short boardwalk through old-growth red cedars, east of town.', 'https://parks.canada.ca/pn-np/bc/revelstoke', 'Parks Canada'),
            ('Rafting', 'Apex Rafting runs trips on the Illecillewaet River. 250-837-6376.', 'http://www.apexrafting.com/', 'Apex Rafting'),
            ('Revelstoke Railway Museum', 'The story of the railway through Rogers Pass, with locomotives and cars.', 'http://www.railwaymuseum.com/', 'Museum'),
            ('Begbie Falls', 'A short walk to a waterfall south of town.', gmap('Begbie Falls Revelstoke'), 'Map'),
        ],
    },
    'events': {
        'url': 'https://seerevelstoke.com/', 'button': 'See Revelstoke tourism',
        'cards': [
            ('July–August', 'Wildflowers', 'The summit meadows peak in midsummer.'),
            ('June–July', 'Long days', 'Light until late evening for walks and patios.'),
            ('September', 'Quiet season', 'Warm days, cool nights and fewer people.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYRV, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Pick up the car and walk downtown.'),
                ('Evening', 'Dinner at the Old School Eatery.')]),
            ('DAY 2', 'Mountain day', [
                ('Morning', 'Drive the Meadows in the Sky Parkway for the summit trails.'),
                ('Afternoon', 'The gondola and the Pipe Mountain Coaster, or a rafting trip.'),
                ('Evening', 'Beer and dinner at Mt. Begbie Brewing.')]),
            ('DAY 3', 'Fly on', [
                ('Morning', 'The Giant Cedars Boardwalk or the railway museum.'),
                ('Fly', 'On to the next stop, or home via U.S. customs at Oroville or Wenatchee.')]),
        ],
    },
    'know': [
        ('Customs', 'Not an airport of entry: clear at Kelowna first.'),
        ('Fuel', '100LL and Jet A-1 listed.'),
        ('Terrain', 'A narrow mountain valley.'),
        ('Season', 'Late June to September for the high road.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
