"""Generate docs/prince-edward-county/index.html: Prince Edward County, Ontario, via Tyendinaga (CPU6)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'prince-edward-county', 'name': 'Prince Edward County', 'state': 'Ontario', 'number': 343, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CPU6', 'nm': 633, 'flight_time': '~4 hr 18 <small>min</small>', 'style': 'Rental car',
    'place': 'Picton, Ontario',
    'description': 'Ontario’s wine-and-beach island on Lake Ontario: cool-climate wineries, the dunes of Sandbanks, small towns full of good restaurants, and the Drake Devonshire on the water, a short hop from Toronto.',
    'lede': 'Wineries, dunes and a lakeside inn.',
    'intro': 'Prince Edward County, “the County,” is a rural island in Lake Ontario that has become Ontario’s favourite weekend escape: dozens of cool-climate wineries, farm stands, the giant freshwater dunes and beaches of Sandbanks Provincial Park, and small towns such as Picton, Bloomfield and Wellington full of excellent restaurants. It’s about 100 nm from Toronto City. The handiest airport is Tyendinaga Mohawk (CPU6), just north across the Bay of Quinte.',
    'pills': ['Wine', 'Beach', 'Dining'],
    'flight': {
        'title': 'A paved strip across the Bay of Quinte.',
        'intro': 'CPU6 (Tyendinaga Mohawk) has a lighted, paved runway, 9/27, about 4,300 ft long, plus two shorter paved runways, at 260 ft elevation. Self-serve 100LL is listed by some sources but not others; confirm before you go. It isn’t listed as an airport of entry; from the U.S., clear customs first at an airport of entry such as Kingston (CYGK).',
        'fbo': ['Tyendinaga Mohawk Airport', 'Deseronto, ON', 'Check the CFS for contact details', 'https://www.visitthecounty.ca/'],
        'notes': ['Confirm fuel and parking before you go.',
                  'Lake Ontario brings haze and summer thunderstorms; CFB Trenton’s military airspace is to the west, so brief your route.',
                  'Arrange a rental car ahead; the County is spread out.'],
        'around_title': 'You’ll need a car.',
        'around': 'Picton is about 30 to 40 minutes south. Arrange a rental car to meet you, or pick one up in Belleville (Enterprise, Avis, Budget). Book a driver or wine tour for tastings.',
    },
    'stay': {
        'title': 'Inns on the water and in town.',
        'intro': 'Summer and fall weekends book up early.',
        'cards': [
            ('Lakeside inn · Wellington', 'Drake Devonshire', 'A stylish inn and restaurant on the water in Wellington.', 'https://thedrake.ca/drakedevonshire/'),
            ('Inn · Picton', 'Picton Harbour Inn', 'A well-reviewed inn by the harbour in Picton.', 'https://pictonharbourinn.com/'),
        ],
    },
    'eat': {
        'title': 'Farm-to-table and County wine.',
        'intro': 'Reserve dinner on weekends.',
        'cards': [
            ('Mexican · Wellington', 'La Condesa', 'A very popular, highly rated restaurant in Wellington.', 'https://www.lacondesarestaurant.com/'),
            ('Pub · Bloomfield', 'Bloomfield Public House', 'A friendly, highly rated pub in Bloomfield.', 'https://bloomfieldpublichouse.ca/'),
            ('Grill · Bloomfield', 'Flame + Smith', 'Wood-fired cooking in Bloomfield.', 'https://flameandsmith.com/'),
        ],
    },
    'explore': {
        'title': 'Wineries and dunes.',
        'intro': 'Book a driver for winery days.',
        'items': [
            ('Sandbanks Provincial Park', 'Huge freshwater dunes and long sandy beaches on Lake Ontario. Busy in summer; reserve day-use in peak season.', 'https://www.ontarioparks.ca/park/sandbanks', 'Ontario Parks'),
            ('County wineries', 'Dozens of cool-climate wineries, from Norman Hardie to Sandbanks Estate.', 'https://www.normanhardie.com/', 'Norman Hardie'),
            ('Small towns', 'Picton, Bloomfield and Wellington’s shops, galleries and cafés.', 'https://www.visitthecounty.ca/', 'Visit The County'),
        ],
    },
    'events': {
        'url': 'https://www.visitthecounty.ca/', 'button': 'See Visit The County',
        'cards': [
            ('June to August', 'Beach & winery season', 'Sandbanks and patios; the busiest time.'),
            ('September to October', 'Harvest & colours', 'Crush season and the County’s food festivals.'),
            ('Winter', 'Quiet season', 'Many wineries and restaurants close or shorten hours.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive in the County', [
                ('Afternoon', 'Land at CPU6, subject to weather and your actual flight plan, and drive south to Picton.'),
                ('Evening', 'Dinner at the Drake Devonshire.')]),
            ('SATURDAY', 'Wine and dunes', [
                ('Morning', 'Sandbanks dunes and beach.'),
                ('Afternoon', 'Winery visits with a driver.'),
                ('Evening', 'Dinner at La Condesa.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'Breakfast in Bloomfield and a farm stand.'),
                ('Midday', 'Fly home.')]),
        ],
    },
    'know': [
        ('Fuel', 'Sources disagree on self-serve 100LL at CPU6; call ahead.'),
        ('Customs', 'From the U.S., clear first at an airport of entry such as Kingston (CYGK).'),
        ('Pilot in command', 'Book a driver or tour for tastings.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
