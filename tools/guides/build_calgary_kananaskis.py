"""Generate docs/calgary-kananaskis/index.html: Calgary and Kananaskis Country from Springbank (CYBW)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'calgary-kananaskis', 'name': 'Calgary & Kananaskis', 'state': 'Alberta', 'number': 366,
    'reviewed': 'December 14, 2026', 'researched': 'December 14, 2026',
    'airport': 'CYBW', 'nm': 1862, 'flight_time': '~12 hr 40 <small>min</small>', 'style': 'Rental car; city and mountains',
    'place': 'Calgary, Alberta',
    'description': 'Calgary’s general aviation airport, with customs on the field: a night downtown for the river, museums and the Stampede, then an hour west to Kananaskis Country for mountain hiking, a Nordic spa and lakes without the Banff crowds.',
    'lede': 'A western city and quiet mountains, one airport.',
    'intro': 'Springbank sits on the prairie just west of Calgary, with the Rockies filling the windshield on final. Downtown Calgary is about half an hour east: a walkable riverside city with a historic railway hotel, good restaurants, a music museum and, every July, the Calgary Stampede. Kananaskis Country is about an hour west: provincial parkland with big peaks, alpine lakes and trails, a small resort village and a Nordic spa, and fewer crowds than Banff next door. Split the weekend between the two.',
    'pills': ['Mountains', 'City', 'Hiking'],
    'flight': {
        'title': 'A customs airport at the foot of the Rockies.',
        'intro': 'CYBW, Calgary/Springbank, has two paved runways: 17/35, 5,000 ft by 98 ft, and 08/26, about 3,400 ft, at 3,940 ft elevation. The tower is open part of the day; check the Canada Flight Supplement for its hours and the mandatory frequency when it’s closed. 100LL and Jet A-1 are listed self-serve around the clock, with Springbank Aero Services on the field. Springbank is listed as an airport of entry for up to 15 people: call CANPASS at 1-888-226-7277 ahead of time, within the listed customs hours.',
        'fbo': ['Springbank Aero Services', '100LL and Jet A-1 · advisory 123.4', '403-247-8833', 'https://www.ybw.ca/'],
        'notes': ['Calgary International’s Class C airspace is just east. Without a flight plan into the Class C, the supplement says to call ATC for a transponder code before you go.',
                  'High elevation: compute density altitude, especially on summer afternoons.',
                  'Strong westerly winds, mountain wave and chinook winds are common next to the Rockies.',
                  'Customs hours and the 15-person limit are as listed in the supplement; confirm before you go.'],
        'around_title': 'Rent a car for the mountains.',
        'around': 'Arrange a rental car to meet you at Springbank, or pick one up at an Enterprise office in west Calgary or Cochrane. Downtown Calgary is about 30 minutes east. Kananaskis Village is about an hour west, via the Trans-Canada Highway and Highway 40. Parking in Kananaskis Country needs an Alberta Kananaskis Conservation Pass; buy it online.',
    },
    'stay': {
        'title': 'A grand hotel downtown, a lodge in the mountains.',
        'intro': 'One night in the city and one or two in Kananaskis works well. Rates need travel dates, and Stampede week sells out early.',
        'cards': [
            ('Our pick · Downtown', 'Fairmont Palliser', 'Calgary’s historic railway hotel, opened in 1914, a short walk from the Calgary Tower and Stephen Avenue. 403-262-1234.', 'https://www.fairmont.com/en/hotels/calgary/fairmont-palliser.html'),
            ('Mountain lodge · Kananaskis Village', 'Pomeroy Kananaskis Mountain Lodge', 'A lodge in Kananaskis Village, next door to the Yora Nordic Spa and close to the trails. 403-591-7711.', 'https://lodgeatkananaskis.com/'),
            ('Design hotel · Beltline', 'Hotel Arts', 'A modern hotel with a pool, south of downtown in the Beltline restaurant district. 403-266-4611.', 'https://www.hotelarts.ca/'),
        ],
    },
    'eat': {
        'title': 'Island dining in the city, pub dinners near the peaks.',
        'intro': 'Reserve ahead for downtown dinners in summer.',
        'cards': [
            ('Dinner · Prince’s Island Park', 'River Café', 'A long-running restaurant on an island park in the Bow River, with Canadian ingredients. Reach it on foot over a bridge.', 'https://www.river-cafe.com/'),
            ('Dinner with a view · Calgary Tower', 'Sky 360', 'A rotating restaurant at the top of the Calgary Tower; dinner includes the observation deck.', 'https://www.sky360.ca/'),
            ('After the hike · Canmore', 'Iron Goat Pub & Grill', 'A busy pub with a patio facing the mountains, on the way back from Kananaskis.', 'https://www.irongoat.ca/'),
        ],
    },
    'explore': {
        'title': 'Rodeo, music, lakes and trails.',
        'intro': 'Save a clear day for Kananaskis.',
        'items': [
            ('Calgary Stampede', 'Ten days of rodeo, chuckwagon races, a midway and concerts; most listings give July 9 to 18, 2027.', 'https://www.calgarystampede.com/', 'Stampede'),
            ('Peter Lougheed Provincial Park', 'Alpine lakes, easy shoreline walks and bigger hikes in the heart of Kananaskis.', 'https://www.albertaparks.ca/parks/kananaskis/peter-lougheed-pp/', 'Alberta Parks'),
            ('Yora Nordic Spa', 'Outdoor hot and cold pools and saunas in Kananaskis Village.', 'https://yoranordicspa.com/kananaskis/', 'Nordic spa'),
            ('Studio Bell', 'The National Music Centre: Canadian music history, instruments and recording gear.', 'https://www.studiobell.ca/', 'Studio Bell'),
            ('Heritage Park', 'A large living-history village with a steam train and paddlewheeler, open in summer.', 'https://www.heritagepark.ca/', 'Heritage Park'),
            ('Canmore & Banff', 'Our Canmore & Banff guide, from the same airport.', '../canmore-banff/', 'Guide'),
        ],
    },
    'events': {
        'url': 'https://www.visitcalgary.com/', 'button': 'See Tourism Calgary events',
        'cards': [
            ('July', 'Calgary Stampede', 'The city’s biggest event; book rooms months ahead.'),
            ('June–September', 'Hiking season', 'The high trails in Kananaskis are usually snow-free from July.'),
            ('September', 'Larch season', 'Golden larches on the high trails late in the month.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYBW and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Pick up the car, check in downtown and walk the Bow River paths.'),
                ('Evening', 'Dinner at River Café.')]),
            ('DAY 2', 'Kananaskis', [
                ('Morning', 'Drive west to Peter Lougheed Provincial Park for a lakeside hike.'),
                ('Afternoon', 'The Yora Nordic Spa.'),
                ('Evening', 'Dinner in Kananaskis Village or Canmore.')]),
            ('DAY 3', 'Fly on', [
                ('Morning', 'An early walk, then back to Springbank before the afternoon winds.'),
                ('Fly', 'On to the next stop, or clear U.S. customs at Great Falls: file U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Customs', 'Listed at Springbank; call 1-888-226-7277 ahead.'),
        ('Car', 'Arrange one to meet you at the field.'),
        ('Pass', 'Kananaskis parking needs a Conservation Pass.'),
        ('Winds', 'Mountain wave and chinooks are common.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
