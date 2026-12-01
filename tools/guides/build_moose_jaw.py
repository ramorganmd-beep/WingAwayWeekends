"""Generate docs/moose-jaw/index.html: Moose Jaw, Saskatchewan (CJS4, municipal airport)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'moose-jaw', 'name': 'Moose Jaw: Tunnels & Mineral Spa', 'state': 'Saskatchewan', 'number': 339, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CJS4', 'nm': 1530, 'flight_time': '~10 hr 24 <small>min</small>', 'style': 'Taxi or rental car',
    'place': 'Moose Jaw, Saskatchewan',
    'description': 'A prairie city with a past: tours of the tunnels under Main Street tied to Prohibition-era bootlegging legends, a geothermal mineral spa downtown, and the home of Canada’s Snowbirds aerobatic team.',
    'lede': 'Bootleggers’ tunnels and a hot mineral pool.',
    'intro': 'Moose Jaw is a friendly prairie city with a colourful history. Guided tours of the Tunnels of Moose Jaw tell the stories of Chinese immigrants and Prohibition-era bootleggers, with legends of Al Capone, in passages beneath downtown. Afterward, soak in the hot geothermal mineral pool at Temple Gardens. The city is also home to 15 Wing, base of the Snowbirds, Canada’s famous aerobatic team. Moose Jaw Municipal (CJS4) is a quiet paved field east of town.',
    'pills': ['History', 'Spa', 'Aviation'],
    'flight': {
        'title': 'The municipal field, not the air force base.',
        'intro': 'CJS4 (Moose Jaw Municipal) has one paved runway, 13/31, about 4,000 ft long, at 1,896 ft elevation. Fuel is not confirmed; call ahead. The larger airport, CYMJ, is military (15 Wing) and not for general aviation. CJS4 isn’t listed as an airport of entry; from the U.S., clear customs first at Regina (CYQR).',
        'fbo': ['Moose Jaw Municipal Airport', 'Hwy 301 N, Moose Jaw, SK', 'Check the CFS for contact details', 'https://moosejaw.ca/airport/'],
        'notes': ['Stay clear of the military control zone around CYMJ (15 Wing) unless cleared; check NOTAMs for Snowbirds practice.',
                  'Prairie thunderstorms build on summer afternoons.',
                  'Arrange a ride ahead; the field is a few miles east of town.'],
        'around_title': 'Arrange a ride.',
        'around': 'Downtown is about 15 minutes away. Arrange a taxi or a rental car ahead; downtown, the tunnels, the spa and restaurants are all walkable.',
    },
    'stay': {
        'title': 'A spa hotel downtown.',
        'intro': 'Easy to book outside summer weekends.',
        'cards': [
            ('Spa hotel · Downtown', 'Temple Gardens Hotel & Spa', 'The geothermal mineral pool and spa, steps from Main Street and the tunnels.', 'https://templegardenshotel.com/'),
        ],
    },
    'eat': {
        'title': 'Prairie comfort food.',
        'intro': 'Casual and friendly.',
        'cards': [
            ('Café · River Street', 'Rosie’s on River Street', 'A very popular, highly rated spot downtown.', 'https://www.rosiesonriver.com/'),
        ],
    },
    'explore': {
        'title': 'Tunnels, a spa and prairie history.',
        'intro': 'Book tunnel tours ahead in summer.',
        'items': [
            ('Tunnels of Moose Jaw', 'Two guided, theatrical tours beneath downtown: one on Chinese immigrants’ history, one on Prohibition-era bootleggers.', 'https://www.tunnelsofmoosejaw.com/', 'Tunnels of Moose Jaw'),
            ('Temple Gardens mineral pool', 'A hot geothermal mineral pool, indoors and on the rooftop.', 'https://templegardenshotel.com/', 'Temple Gardens'),
            ('Western Development Museum', 'Prairie transportation history, including aircraft.', 'https://wdm.ca/moose-jaw/', 'WDM'),
        ],
    },
    'events': {
        'url': 'https://www.tourismsaskatchewan.com/', 'button': 'See Tourism Saskatchewan',
        'cards': [
            ('Summer', 'Snowbirds season', 'The Snowbirds tour across North America; check for local shows.'),
            ('Year-round', 'Spa & tunnels', 'Both run all year, a good winter weekend.'),
            ('Winter', 'Cold & clear', 'Very cold; preheat and plan for short days.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample one- or two-night trip. No bookings or availability confirmed.',
        'days': [
            ('SATURDAY', 'Tunnels and spa', [
                ('Morning', 'Land at CJS4, subject to weather and your actual flight plan.'),
                ('Midday', 'Lunch at Rosie’s, then a tunnel tour.'),
                ('Evening', 'A soak in the mineral pool.')]),
            ('SUNDAY', 'Museum and home', [
                ('Morning', 'The Western Development Museum.'),
                ('Midday', 'Fly home before afternoon storms.')]),
        ],
    },
    'know': [
        ('Right airport', 'Use Moose Jaw Municipal (CJS4), not the military base (CYMJ).'),
        ('Fuel', 'Not confirmed at CJS4; call ahead.'),
        ('Customs', 'From the U.S., clear first at Regina (CYQR).'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
