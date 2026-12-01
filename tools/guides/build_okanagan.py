"""Generate docs/okanagan/index.html: Penticton & the Okanagan wine country (CYYF)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'okanagan', 'name': 'Penticton & Okanagan Wine Country', 'state': 'British Columbia', 'number': 342, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYYF', 'nm': 2020, 'flight_time': '~13 hr 44 <small>min</small>', 'style': 'Rental car or tour',
    'place': 'Penticton, British Columbia',
    'description': 'Canada’s warmest wine country: the Naramata Bench’s lakeside wineries, two beaches in town, the Kettle Valley Rail Trail, and a regional airport five minutes from downtown Penticton.',
    'lede': 'Lakeside wineries in Canada’s desert.',
    'intro': 'The Okanagan Valley is Canada’s best-known wine region, a warm, dry valley of lakes, orchards and vineyards in southern British Columbia. Penticton sits between Okanagan Lake and Skaha Lake, with a beach on each. Just north, the Naramata Bench has dozens of wineries on the slopes above the lake, many within a short drive or bike ride of each other along the Kettle Valley Rail Trail. Penticton Regional (CYYF) is right at the south edge of town.',
    'pills': ['Wine', 'Beach', 'Lake'],
    'flight': {
        'title': 'A regional airport at the edge of town.',
        'intro': 'CYYF has a paved, lighted runway, 16/34, about 6,000 ft long, at 1,129 ft elevation. 100LL and Jet A-1 are listed through Executive Flight Centre. Transport Canada says customs is available with advance notice; confirm before flying in from the U.S.',
        'fbo': ['Penticton Regional Airport', '3000 Airport Rd, Penticton, BC', '250-770-4422', 'https://yyf.penticton.ca/'],
        'notes': ['The airport sits in a narrow valley among high terrain; follow the published procedures and brief the approach.',
                  'Summer afternoons are hot; compute density altitude. Wildfire smoke can lower visibility in late summer.',
                  'Call ahead for fuel hours and customs notice.'],
        'around_title': 'Rent a car, or book a wine tour.',
        'around': 'Budget has a counter at the airport and Enterprise is in town. Downtown and the Okanagan Lake beach are about 10 minutes away; the Naramata Bench about 15. Book a wine tour or driver if you’ll be tasting.',
    },
    'stay': {
        'title': 'On the lake, or among the vines.',
        'intro': 'Summer and harvest weekends book up.',
        'cards': [
            ('Lakefront · Penticton', 'Penticton Lakeside Resort', 'On Okanagan Lake at the north end of downtown.', 'https://www.pentictonlakesideresort.com/'),
            ('Winery inn · Naramata', 'Therapy Vineyards & Inn', 'A small inn at a winery on the Naramata Bench.', 'https://www.therapyvineyards.com/'),
        ],
    },
    'eat': {
        'title': 'Wine-country cooking.',
        'intro': 'Reserve winery restaurants in summer.',
        'cards': [
            ('Dinner · Downtown', 'The Forest', 'A well-reviewed restaurant downtown.', 'https://theforestpenticton.com/'),
            ('Lakeside · Penticton', 'Salty’s Beach House', 'A long-time favourite by the lake.', 'https://saltysbeachhouse.com/'),
        ],
    },
    'explore': {
        'title': 'Wineries, beaches and a rail trail.',
        'intro': 'Don’t drink and drive; book a tour or bike.',
        'items': [
            ('Naramata Bench wineries', 'Dozens of wineries above Okanagan Lake, such as JoieFarm and Township 7.', 'https://www.joiefarm.com/', 'JoieFarm'),
            ('Kettle Valley Rail Trail', 'A former railway turned bike and walking trail through the vineyards above the lake.', 'https://www.visitpenticton.com/', 'Visit Penticton'),
            ('Two beaches', 'Okanagan Beach downtown and Skaha Beach to the south, and floating the channel between them in summer.', 'https://www.visitpenticton.com/', 'Visit Penticton'),
        ],
    },
    'events': {
        'url': 'https://www.visitpenticton.com/', 'button': 'See Visit Penticton',
        'cards': [
            ('May to June', 'Spring tastings', 'Wineries open for the season; mild weather.'),
            ('July to August', 'Beach season', 'Hot days and the channel float; watch for wildfire smoke.'),
            ('September to October', 'Harvest', 'Crush season and fall wine festivals.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive in wine country', [
                ('Afternoon', 'Land at CYYF, subject to weather and your actual flight plan, and check in by the lake.'),
                ('Evening', 'Dinner downtown.')]),
            ('SATURDAY', 'The Naramata Bench', [
                ('Day', 'A wine tour or bike ride along the Kettle Valley Rail Trail.'),
                ('Evening', 'Sunset on Okanagan Beach.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'A swim at Skaha Beach.'),
                ('Midday', 'Fly home before the afternoon heat.')]),
        ],
    },
    'know': [
        ('Mountain valley', 'Brief the approach; terrain is close on both sides.'),
        ('Heat & smoke', 'Compute density altitude; check wildfire smoke in late summer.'),
        ('Customs', 'Available with advance notice; confirm before flying in.'),
        ('Pilot in command', 'Book a driver or tour for tastings.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
