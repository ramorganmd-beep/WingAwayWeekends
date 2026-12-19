"""Generate docs/kelowna/index.html: Kelowna, BC (CYLW)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'kelowna', 'name': 'Kelowna', 'state': 'British Columbia', 'number': 369,
    'reviewed': 'December 14, 2026', 'researched': 'December 14, 2026',
    'airport': 'CYLW', 'nm': 2026, 'flight_time': '~13 hr 45 <small>min</small>', 'style': 'Rental car; wineries and the lake',
    'place': 'Kelowna, British Columbia',
    'description': 'The Okanagan’s lake city: lakefront hotels, winery lunches above Okanagan Lake, a boat on the water, and a bike ride over the Kettle Valley Railway trestles in Myra Canyon, from an airport of entry with customs.',
    'lede': 'Wine country on a long, warm lake.',
    'intro': 'Kelowna is the biggest town in the Okanagan Valley, on the shore of 135-km-long Okanagan Lake. Summers are hot and dry, and vineyards climb the hills on both sides of the lake. Spend a day tasting at West Kelowna wineries like Quails’ Gate and Mission Hill, rent a boat on the lake, walk the downtown waterfront, and ride a bike over the wooden railway trestles in Myra Canyon. The airport has customs, so it also works as your first stop in Canada.',
    'pills': ['Wine', 'Lake', 'Biking'],
    'flight': {
        'title': 'A busy airport with customs.',
        'intro': 'CYLW, Kelowna International, is an airline airport with a control tower and one long paved runway, 16/34, at about 1,421 ft elevation. Executive Flight Centre runs the FBO, open about 6 am to 9 pm on weekdays, and 100LL and Jet A are listed. Kelowna is an airport of entry; ask the FBO where to park for customs. Light aircraft park in designated areas, and a nightly parking fee is listed.',
        'fbo': ['Executive Flight Centre', 'Kelowna FBO · 6197 Airport Way', '250-765-8155', 'https://www.efcaviation.ca/kelowna-fbo/'],
        'notes': ['Kelowna is an airport of entry. Call CANPASS at 1-888-226-7277 ahead of time, and confirm customs hours before you go.',
                  'Airline traffic: expect sequencing, and brief the tower and terminal procedures.',
                  'Hot summer afternoons: compute density altitude. Wildfire smoke is possible in late summer.',
                  'Going home, clear U.S. customs at Oroville (KOMK) or Wenatchee (KEAT). File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.'],
        'around_title': 'Rent a car at the terminal.',
        'around': 'Enterprise, Budget and other rental companies are at the terminal. Downtown and the waterfront are about 20 to 25 minutes south, and the West Kelowna wineries about 35 minutes across the bridge.',
    },
    'stay': {
        'title': 'On the lake, downtown or in the Mission.',
        'intro': 'Summer weekends fill up. Rates need travel dates.',
        'cards': [
            ('Our pick · Downtown waterfront', 'Delta Hotels Grand Okanagan Resort', 'A big lakefront resort at the edge of downtown, with a marina and pools. 250-763-4500.', 'https://www.marriott.com/en-us/hotels/ylwok-delta-hotels-grand-okanagan-resort/overview/'),
            ('Lakeside · Lower Mission', 'Manteo at Eldorado Resort', 'Rooms and villas on the lake south of downtown, with a beach and boat rentals next door. 250-860-1031.', 'https://www.manteo.com/'),
            ('Lakeside · Lower Mission', 'Hotel Eldorado', 'A smaller lakeside hotel with a boardwalk and marina. 250-763-7500.', gmap('Hotel Eldorado Kelowna')),
        ],
    },
    'eat': {
        'title': 'Winery terraces and a busy downtown.',
        'intro': 'Reserve winery lunches and dinners ahead in summer.',
        'cards': [
            ('Lunch or dinner · West Kelowna', 'Old Vines at Quails’ Gate', 'The winery restaurant at Quails’ Gate, with views over the lake. 250-769-2500.', 'https://www.quailsgate.com/old-vines-restaurant/'),
            ('Dinner · Downtown', 'Central Kitchen + Bar', 'A popular downtown restaurant on Ellis Street.', 'https://centralkelowna.com/'),
            ('Breakfast · Downtown', 'Sunny’s Modern Diner', 'A breakfast and brunch favourite on Bernard Avenue.', 'https://sunnysmoderndiner.com/'),
            ('Beer · Downtown', 'Red Bird Brewing', 'A well-liked brewery with a patio.', 'https://www.redbirdbrewing.com/'),
        ],
    },
    'explore': {
        'title': 'Wineries, the lake and the trestles.',
        'intro': 'Mix a winery day with a day on or by the water.',
        'items': [
            ('Quails’ Gate', 'Tastings and tours at a long-running West Kelowna winery.', 'https://www.quailsgate.com/', 'Winery'),
            ('Mission Hill Family Estate', 'A landmark winery with a bell tower, terrace dining and tours. 250-768-6400.', gmap('Mission Hill Family Estate Winery'), 'Map'),
            ('Summerhill Pyramid Winery', 'An organic winery known for its pyramid cellar, on the east side of the lake.', 'https://www.summerhill.bc.ca/', 'Winery'),
            ('Myra Canyon trestles', 'A flat stretch of the old Kettle Valley Railway over 18 wooden trestles; bring or rent a bike.', gmap('Myra Canyon Trestles'), 'Map'),
            ('Okanagan Lake', 'Rent a boat for the day at the Eldorado or downtown.', 'https://www.okanaganlakeboatrentals.com/', 'Boat rentals'),
            ('Penticton & Okanagan wine country', 'Our guide to the south end of the lake.', '../okanagan/', 'Guide'),
        ],
    },
    'events': {
        'url': 'https://www.tourismkelowna.com/', 'button': 'See Tourism Kelowna',
        'cards': [
            ('June–August', 'Lake season', 'Hot, dry days and warm water.'),
            ('Late September–October', 'Harvest', 'Crush season at the wineries, and cooler days.'),
            ('Fall', 'Okanagan Fall Wine Festival', 'Tastings and dinners across the valley.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYLW and clear customs if you’re coming from the U.S., subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in on the lake and walk the waterfront.'),
                ('Evening', 'Dinner downtown at Central.')]),
            ('DAY 2', 'Wine and water', [
                ('Morning', 'Ride the Myra Canyon trestles.'),
                ('Afternoon', 'Lunch at Old Vines and tastings in West Kelowna.'),
                ('Evening', 'A sunset boat on the lake.')]),
            ('DAY 3', 'Fly on', [
                ('Morning', 'Breakfast at Sunny’s.'),
                ('Fly', 'On to the next stop, or home via U.S. customs at Oroville or Wenatchee.')]),
        ],
    },
    'know': [
        ('Customs', 'Airport of entry with customs at the FBO.'),
        ('Car', 'Rentals at the terminal.'),
        ('Traffic', 'Airline airport with a tower.'),
        ('Summer', 'Hot afternoons; possible smoke.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
