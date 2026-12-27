"""Generate docs/alton-grafton/index.html: Alton, Grafton & Eagle Season (KALN).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); St. Louis Regional Airport's own site; the Illinois DNR eagle watching page
(Eagle Days dates); Great Rivers & Routes Tourism Bureau (Eagle Ice Festival, shuttle tours, Aerie's Resort); Pere Marquette Lodge, Beall Mansion,
Old Bakery Beer Company and Fast Eddie's Bon Air own sites. Not verified, so left out: rates, drive times from the airport, other restaurants,
Alton museums, and whether any 2027 Eagle Days are already full.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'alton-grafton', 'name': 'Alton, Grafton & Eagle Season', 'state': 'Illinois', 'number': 389, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KALN', 'nm': 622, 'flight_time': '~4 hr 15 <small>min</small>', 'style': 'Car needed',
    'place': 'Alton, Illinois',
    'description': 'A winter Mississippi River weekend: fly into St. Louis Regional at East Alton, then drive the Great River Road to Alton and Grafton for bald eagle season, Eagle Days and a lodge in a state park.',
    'lede': 'Bald eagles on the Mississippi, January to March.',
    'intro': 'From late December through early March, hundreds of bald eagles winter along the Mississippi in the Alton and Grafton area, about 25 miles north of St. Louis. St. Louis Regional Airport (KALN) in East Alton is a towered field with an 8,099-ft runway and a full-service FBO, and it puts you on the Great River Road. Alton and Grafton host the Eagle Ice Festival and Eagle Days; Pere Marquette Lodge has rooms, a restaurant and a winery.',
    'pills': ['Outdoors', 'Scenic views', 'Wine'],
    'flight': {
        'title': 'A towered field with a long runway and one FBO.',
        'intro': 'KALN has runway 11/29 at 8,099 by 150 ft of grooved asphalt and runway 17/35 at 6,500 by 100 ft. Field elevation is 544 ft. AirNav lists 100LL and Jet A. The tower (126.0) and ground (120.2) are listed 0700 to 2200, ATIS and AWOS are 128.0, and the airport is 4 miles east of Alton. The FAA data was effective December 24, 2026.',
        'fbo': ['West Star Aviation', 'Fuel, parking, passenger terminal and maintenance, per AirNav', '618-259-3230', 'https://www.airnav.com/airport/KALN'],
        'notes': ['AirNav remarks warn of migratory bird activity near the airport from September through April, which covers eagle season, and of wildlife on and near the field.',
                  'AirNav also notes that the approach ends of runways 11 and 17 are closely aligned: verify your compass heading before departure.',
                  'The airport attendance is listed Monday to Thursday 0600 to 2300, Friday 0600 to 2100 and Saturday and Sunday 0700 to 2100. The airport manager’s number is 618-259-2531.',
                  'Courtesy cars, rental cars and fuel prices change often; call the FBO.'],
        'around_title': 'You will want a car.',
        'around': 'Alton is about 4 miles west of the airport, and Grafton and Pere Marquette State Park are farther up the Great River Road. The airport’s site says it is about thirty minutes from downtown St. Louis. Ask West Star about a courtesy car or a rental car, or a taxi or ride share.',
    },
    'stay': {
        'title': 'A state-park lodge, a mansion in Alton and a Grafton resort.',
        'intro': 'All three are checked against official sites or tourism pages. Eagle season is popular; book early and confirm rates.',
        'cards': [
            ('Lodge · Pere Marquette State Park', 'Pere Marquette Lodge', 'At 13653 Lodge Blvd, Grafton, (618) 786-2331. Its site lists lodge rooms and cabins, a restaurant open daily, a winery and a winter Eagle Package (dinner and breakfast with the room, on select days) in the January and February peak.', 'https://www.pmlodge.net/'),
            ('Bed & breakfast · Alton', 'Beall Mansion', 'At 407 E 12th St, Alton, 618-474-9100. An elegant bed and breakfast inn, per its site, with a neighboring extended-stay hotel and guest house.', 'https://www.beallmansion.com/'),
            ('Resort · Grafton', 'Aerie’s Resort', 'At 600 Timber Ridge Dr, Grafton, (618) 786-8439, per Great Rivers & Routes. Accommodations are by reservation; the resort has terrace dining and a winery that is open seasonally.', 'https://www.riversandroutes.com/directory/aeries-resort/'),
            ('Plan more', 'Great Rivers & Routes', 'The local tourism bureau lists hotels, bed and breakfasts and eagle-season lodging deals. We have not verified other properties.', 'https://www.riversandroutes.com/'),
        ],
    },
    'eat': {
        'title': 'Lodge dining, a brewery and a river-road bar.',
        'intro': 'Hours change in winter, so check before you go.',
        'cards': [
            ('Lodge dining · Grafton', 'Pere Marquette Lodge Restaurant', 'Home-style American cooking, open every day of the year, per its site: breakfast 8 to 10:45 a.m., lunch 11 to 4 and dinner 4 to 8, though some meals may be buffet only. (618) 786-2331.', 'https://www.pmlodge.net/restaurant'),
            ('Brewery · Alton', 'Old Bakery Beer Company', 'At 400 Landmarks Blvd, Alton, 618.463.1470. Its site lists organic beers and seasonal sandwiches, salads and soups, open Wednesday to Sunday (to 11 p.m., and to 1 a.m. on Friday and Saturday). Great Rivers & Routes mentions a seasonal Eagle Beer.', 'https://www.oldbakerybeer.com/'),
            ('Bar · Alton', 'Fast Eddie’s Bon Air', 'At 1530 E 4th St, Alton, (618) 462-5532. Its site says it opens at 11 a.m. daily and that you must be 21; it takes cash and cards.', 'https://www.fasteddiesbonair.com/'),
            ('Terrace · Grafton', 'Aerie’s Resort terrace', 'Great Rivers & Routes lists terrace dining at the resort from 11:30 a.m. to 7 p.m. and a seasonal winery. Confirm winter hours.', 'https://www.riversandroutes.com/directory/aeries-resort/'),
        ],
    },
    'explore': {
        'title': 'Eagles, the byway and a state park.',
        'intro': 'Eagle season runs from late December to early March. Dates below are for 2027, per the sources named; confirm before you plan around them.',
        'items': [
            ('Alton Eagle Ice Festival', 'Saturday, January 9, 2027, per the Illinois DNR and Great Rivers & Routes, 10 a.m. to 4 p.m., free, with eagle meet-and-greets, ice carving and music in downtown Alton, plus activities at the Audubon Center at Riverlands and the National Great Rivers Museum. Information: 618-465-6676.', 'https://www.riversandroutes.com/things-to-do/outdoors-and-recreation/eagle-watching/', 'Great Rivers & Routes'),
            ('Pere Marquette Bald Eagle Days', 'The Illinois DNR lists Eagle Days at Pere Marquette State Park on January 20, February 2 to 5 and 26, and March 5 and 12, 2027. Reservations are required (from November 15), programs begin at the visitor center at 8:30 a.m., and the day includes a video and a driving tour of eagle watching spots. Call 618-786-3323.', 'https://eagles.illinois.gov/eagle-watching.html', 'Illinois DNR'),
            ('Eagle watching shuttle tours', 'Great Rivers & Routes lists two-hour guided shuttle tours on January 9, 16, 23 and 30 and February 6, 13 and 20, starting at the Byway Discovery Center at Great Rivers Park. Tickets are $22.50 and must be bought online in advance; seating is limited.', 'https://www.riversandroutes.com/things-to-do/outdoors-and-recreation/eagle-watching/', 'Great Rivers & Routes'),
            ('Driving the byway', 'The Meeting of the Great Rivers National Scenic Byway runs from Alton to Grafton, with eagle watching spots including Clifton Terrace and Maple Island, per Great Rivers & Routes. Bring binoculars and warm layers.', 'https://www.riversandroutes.com/things-to-do/outdoors-and-recreation/eagle-watching/', 'Great Rivers & Routes'),
        ],
    },
    'events': {
        'url': 'https://eagles.illinois.gov/eagle-watching.html', 'button': 'See all eagle events',
        'cards': [
            ('Jan 9, 2027', 'Alton Eagle Ice Festival', 'A free festival in downtown Alton, 10 a.m. to 4 p.m., plus the first eagle shuttle tour date.'),
            ('Jan to Mar 2027', 'Pere Marquette Eagle Days', 'Reservations are required; see the dates in the explore section.'),
            ('Late Dec to early Mar', 'Eagle season', 'Eagles are in the region from late December through early March; January and February are the peak, per local guides.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample eagle weekend. No bookings or availability confirmed; check dates and reservations first.',
        'days': [
            ('SATURDAY', 'Fly in and watch eagles', [
                ('Morning', 'Land at KALN, fuel at West Star and pick up a car.'),
                ('Midday', 'The Alton Eagle Ice Festival or a byway drive, then lunch at Old Bakery Beer.'),
                ('Afternoon', 'Drive the Great River Road to Grafton and check in.'),
                ('Evening', 'Dinner at the lodge restaurant.')]),
            ('SUNDAY', 'Eagle Days or a shuttle tour', [
                ('Morning', 'An Eagle Days program at Pere Marquette, if you booked one, or a shuttle tour.'),
                ('Afternoon', 'Fuel, watch for birds near the field and fly home.')]),
        ],
    },
    'know': [
        ('Birds', 'AirNav warns of migratory bird activity near the airport from September through April.'),
        ('Reserve ahead', 'Pere Marquette Eagle Days require reservations, and shuttle tour tickets are online only.'),
        ('Winter weather', 'Check ice and snow forecasts; Illinois River valleys can be foggy.'),
        ('Car needed', 'Alton, Grafton and the viewing spots are each a drive from the airport.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Eagle season · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
