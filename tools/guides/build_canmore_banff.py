"""Generate docs/canmore-banff/index.html: Canmore & Banff, Rocky Mountains, via Springbank (CYBW)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'canmore-banff', 'name': 'Canmore & Banff', 'state': 'Alberta', 'number': 334, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYBW', 'nm': 1855, 'flight_time': '~12 hr 37 <small>min</small>', 'style': 'Rental car',
    'place': 'Canmore, Alberta',
    'description': 'The Canadian Rockies at their most famous: Banff’s hot springs, gondola and turquoise lakes, Lake Louise, and the friendlier mountain town of Canmore, from Calgary’s general aviation airport at Springbank.',
    'lede': 'Turquoise lakes and the Canadian Rockies.',
    'intro': 'Banff National Park is Canada’s first national park and one of the most beautiful places in the world: glacier-fed turquoise lakes, jagged peaks, hot springs and wildlife. Canmore, just outside the park gates, is a relaxed mountain town with its own good hotels and restaurants, and Banff is 20 minutes further. Lake Louise and Moraine Lake are about 45 minutes beyond. Fly into Springbank (CYBW), Calgary’s general aviation airport west of the city, and drive about an hour into the mountains.',
    'pills': ['Outdoors', 'Scenic views', 'Spa'],
    'flight': {
        'title': 'Calgary’s GA airport, an hour from the mountains.',
        'intro': 'CYBW has two paved, lighted runways: 17/35, about 5,000 ft, and 8/26, about 3,400 ft, at 3,940 ft elevation. Springbank Aero Services offers 100LL and Jet A-1. Sources disagree on customs at Springbank; from the U.S., plan to clear at Calgary International (CYYC) unless the Canada Flight Supplement says otherwise.',
        'fbo': ['Springbank Aero Services', '208A Avro Ln, Calgary, AB', '403-247-8833', 'https://www.ybw.ca/'],
        'notes': ['High elevation: compute density altitude, especially on summer afternoons.',
                  'Strong westerly winds and mountain wave are common near the Rockies; chinook winds can bring severe turbulence.',
                  'Banff’s small airstrip isn’t a practical option; this guide uses Springbank.',
                  'Calgary International (CYYC) Class C airspace is just east; brief your arrival.'],
        'around_title': 'Rent a car for the mountains.',
        'around': 'Arrange a rental car to meet you at Springbank, or pick one up at Calgary International. Canmore is about an hour west on the Trans-Canada Highway, Banff about 20 minutes further, and Lake Louise another 45 minutes. A Parks Canada pass is required to stop in Banff National Park.',
    },
    'stay': {
        'title': 'Canmore value, or Banff in the park.',
        'intro': 'Summer and ski season book up early.',
        'cards': [
            ('Spa hotel · Canmore', 'Everwild Canmore', 'A mountain hotel with a Nordic spa at the edge of town.', 'https://stayeverwild.com/canmore/'),
            ('Lodge · Canmore', 'Blackstone Mountain Lodge', 'Suites with kitchens and mountain views, near Spring Creek.', 'https://www.blackstonelodge.ca/'),
            ('Hotel · Banff Avenue', 'Elk + Avenue Hotel', 'A stylish hotel on Banff Avenue, with Farm & Fire downstairs.', 'https://www.pursuit.com/stays/elk-avenue-hotel/'),
        ],
    },
    'eat': {
        'title': 'Alberta beef and après.',
        'intro': 'Reserve dinner in Banff in summer.',
        'cards': [
            ('Dinner · Banff', 'Farm & Fire', 'Wood-fired cooking on Banff Avenue.', 'https://www.pursuit.com/dining/farm-and-fire/'),
            ('Brewpub · Banff', 'Three Bears Brewery', 'A big, lively brewery and restaurant in downtown Banff.', 'https://threebearsbanff.com/'),
            ('Local · Canmore', 'The Local', 'A friendly eatery and bar on Canmore’s main street.', 'https://www.thelocalcanmore.com/'),
        ],
    },
    'explore': {
        'title': 'Lakes, peaks and hot springs.',
        'intro': 'Start early in summer; parking at the lakes fills fast.',
        'items': [
            ('Banff National Park', 'Lake Louise, Moraine Lake, the Bow Valley Parkway and the Icefields Parkway beyond. Some roads use shuttles or reservations in summer; check before you go.', 'https://parks.canada.ca/pn-np/ab/banff', 'Parks Canada'),
            ('Banff Gondola', 'Ride to the top of Sulphur Mountain for views over six mountain ranges.', 'https://www.pursuit.com/experiences/banff-gondola/', 'Pursuit'),
            ('Banff Upper Hot Springs', 'A hot mineral pool with mountain views.', 'https://parks.canada.ca/pn-np/ab/banff/sources-banff-springs', 'Parks Canada'),
        ],
    },
    'events': {
        'url': 'https://www.banfflakelouise.com/', 'button': 'See Banff & Lake Louise tourism',
        'cards': [
            ('June to September', 'Lake season', 'The lakes are thawed and turquoise; the busiest months.'),
            ('Late September', 'Larch season', 'The golden larches on the high trails.'),
            ('December to April', 'Ski season', 'Sunshine Village, Lake Louise and Norquay; winter mountain flying needs care.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Into the mountains', [
                ('Afternoon', 'Land at CYBW, subject to weather and your actual flight plan, and drive to Canmore.'),
                ('Evening', 'Dinner in Canmore.')]),
            ('SATURDAY', 'Banff & the lakes', [
                ('Early', 'Lake Louise or Moraine Lake before the crowds (check shuttles).'),
                ('Afternoon', 'The Banff Gondola, then the hot springs.'),
                ('Evening', 'Dinner at Farm & Fire.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'A short hike above Canmore.'),
                ('Midday', 'Drive back to CYBW and fly before the afternoon winds.')]),
        ],
    },
    'know': [
        ('Density altitude', 'CYBW sits at 3,940 ft; compute your performance.'),
        ('Mountain winds', 'Chinooks and mountain wave can be severe; check the forecast carefully.'),
        ('Park pass', 'You need a Parks Canada pass to stop in Banff National Park.'),
        ('Customs', 'From the U.S., plan to clear at Calgary International (CYYC).'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
