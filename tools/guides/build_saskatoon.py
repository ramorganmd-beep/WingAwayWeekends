"""Generate docs/saskatoon/index.html: Saskatoon, Saskatchewan (CYXE, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'saskatoon', 'name': 'Saskatoon', 'state': 'Saskatchewan', 'number': 377,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'CYXE', 'nm': 1632, 'flight_time': '~11 hr 25 <small>min</small>', 'style': 'Rental car or taxi; downtown is 10 minutes away',
    'place': 'Saskatoon, Saskatchewan',
    'description': 'The Prairies’ river city: bridges and riverside trails on the South Saskatchewan, a Picasso collection at Remai Modern, bison and Indigenous history at Wanuskewin, a lively food and brewery scene, and an airport of entry ten minutes from downtown.',
    'lede': 'A river city of bridges, bison and a surprising food scene.',
    'intro': 'Saskatoon is built along the South Saskatchewan River, earning it the name City of Bridges, with a long riverside trail system running through the middle of the city. Downtown and the Broadway district are full of good restaurants and small breweries. On the riverbank, Remai Modern holds a large collection of Picasso linocuts, and just north of the city, Wanuskewin Heritage Park tells the story of the Northern Plains peoples, with a bison herd back on the land. The airport is an airport of entry ten minutes from downtown, and it makes an easy stop on the way to Waskesiu and Prince Albert National Park.',
    'pills': ['City', 'Food', 'History'],
    'flight': {
        'title': 'An airport of entry ten minutes from downtown.',
        'intro': 'CYXE, Saskatoon John G. Diefenbaker International, sits at about 1,653 ft. Runway 09/27 is 8,300 ft by 148 ft and runway 15/33 is 6,200 ft by 148 ft. The tower is on 118.3 during the day and evening; overnight, 118.3 becomes a mandatory frequency. ATIS is on 128.4. 100LL and Jet A-1 are listed. General aviation aircraft park on Apron II; the airline apron is off limits. Confirm everything in the Canada Flight Supplement and NOTAMs.',
        'fbo': ['Lockhart Aviation Services', 'FBO at CYXE · Hangar 9, Thayer Ave', '306-242-0088', 'https://yxe.lockhartaviation.com/'],
        'notes': ['Phones were checked against a ForeFlight FBO listing in December 2026: Lockhart (122.85, 0600–2200, call-out 306-242-0088) and Kreos (122.95, 0600–2200).',
                  'CYXE is listed as an airport of entry; in summer, customs is listed about 14–06Z. Call CANPASS at 1-888-226-7277 and confirm the current hours and notice before you go.',
                  'Going home, clear U.S. customs at Minot (KMOT), about 314 nm. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                  'This is a long trip from the Southeast, about 1,630 nm: plan an overnight each way.',
                  'Big summer thunderstorms build over the Prairies in the afternoon; winters are very cold.'],
        'around_title': 'Rent a car, or take a taxi downtown.',
        'around': 'Several rental companies have counters at the terminal. Downtown is about 10 minutes away, and the riverbank, Broadway and most restaurants are walkable from a downtown hotel. You’ll want a car for Wanuskewin, about 20 minutes north.',
    },
    'stay': {
        'title': 'By the river, downtown.',
        'intro': 'Rates need travel dates.',
        'cards': [
            ('Our pick · Riverside', 'The James Hotel', 'A small, highly rated hotel on Spadina Crescent, overlooking the river. 306-244-6446.', 'http://thejameshotel.ca/'),
            ('Downtown', 'Alt Hotel Saskatoon', 'A modern hotel near Remai Modern and the river. 639-398-0250.', 'https://www.germainhotels.com/en/alt-hotel/saskatoon'),
            ('Riverside', 'Park Town Hotel', 'A long-standing hotel on the riverbank at the north end of downtown. 306-244-5564.', 'http://www.parktownhotel.com/'),
        ],
    },
    'eat': {
        'title': 'Small restaurants and a lot of breweries.',
        'intro': 'Reserve the most popular places on weekends.',
        'cards': [
            ('Dinner · Riversdale', 'Bistro On B', 'A popular bistro just west of downtown. 306-665-0095.', 'https://www.bistroonb.com/'),
            ('Dinner · Riversdale', 'Loqui', 'A top-rated small restaurant on Avenue C. 306-955-8255.', 'http://www.loqui.ca/'),
            ('Dinner · Downtown', 'SULU', 'A very highly rated downtown restaurant. 306-986-3194.', 'https://www.suluyxe.ca/'),
            ('Dinner · Near the university', 'Filosophi', 'A long-time favourite, very highly rated. 306-956-7777.', 'http://www.filosophi.ca/'),
            ('Beer · Downtown', 'Shelter Brewing', 'A busy brewery and taproom downtown. 306-979-9249.', 'http://www.shelterbrewing.ca/'),
            ('Beer · Riversdale', '9 Mile Legacy Brewing', 'A small, top-rated local brewery. 306-373-2337.', 'http://www.9milelegacy.com/'),
        ],
    },
    'explore': {
        'title': 'The river, a Picasso collection and the bison.',
        'intro': 'Start with a walk along the river; everything else is close by.',
        'items': [
            ('Wanuskewin Heritage Park', 'A park and centre about Northern Plains Indigenous history, on a river valley with archaeological sites and a returning bison herd, about 20 minutes north.', 'http://www.wanuskewin.com/', 'Wanuskewin'),
            ('Remai Modern', 'Saskatoon’s modern art museum on the riverbank, known for its collection of Picasso linocuts.', 'https://remaimodern.org/', 'Remai Modern'),
            ('Meewasin Valley trails', 'Riverside paths through the middle of the city, great for walking, running and biking.', gmap('Meewasin Valley Trail Saskatoon'), 'Map'),
            ('Western Development Museum', 'An indoor 1910 prairie boomtown street, with farm machinery and old cars.', 'https://wdm.ca/saskatoon/', 'WDM'),
            ('Saskatoon Farmers’ Market', 'A year-round market, best on Saturday mornings.', 'http://www.saskatoonfarmersmarket.com/', 'Market'),
            ('Waskesiu', 'Prince Albert National Park’s lakeside resort village is a short flight or a 2.5-hour drive north. See our Waskesiu guide.', '../waskesiu/', 'Waskesiu guide'),
        ],
    },
    'events': {
        'url': 'https://www.tourismsaskatoon.com/', 'button': 'See Tourism Saskatoon',
        'cards': [
            ('June to August', 'Summer on the river', 'Long days, patios and festivals by the river.'),
            ('September', 'Harvest', 'Cool, clear days and fall colour in the river valley.'),
            ('Winter', 'Deep cold', 'Very cold, with good indoor museums and restaurants.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYXE and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in by the river and walk the Meewasin trail.'),
                ('Evening', 'Dinner at Bistro On B or Loqui.')]),
            ('DAY 2', 'City', [
                ('Morning', 'Wanuskewin and the bison.'),
                ('Afternoon', 'Remai Modern, then Broadway.'),
                ('Evening', 'Beer at Shelter Brewing, dinner at SULU.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'The farmers’ market on a Saturday, or the Western Development Museum.'),
                ('Fly', 'Clear U.S. customs at Minot. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Customs', 'CYXE is an airport of entry; call CANPASS ahead.'),
        ('Parking', 'GA parks on Apron II.'),
        ('Long trip', 'About 1,630 nm: plan an overnight each way.'),
        ('Time zone', 'Saskatchewan stays on Central Standard Time all year.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
