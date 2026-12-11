"""Generate docs/new-bern/index.html: New Bern, North Carolina, via Coastal Carolina Regional (KEWN)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'new-bern', 'name': 'New Bern', 'state': 'North Carolina', 'number': 355,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'KEWN', 'nm': 125, 'flight_time': '~1 hr 5 <small>min</small>', 'style': 'Rental car or taxi; downtown is walkable',
    'place': 'New Bern, North Carolina',
    'description': 'North Carolina’s colonial capital, where the Neuse and Trent rivers meet: Tryon Palace and its gardens, the drugstore where Pepsi was born, riverfront hotels and a walkable downtown of brick sidewalks and old churches. About an hour from Myrtle Beach.',
    'lede': 'Two rivers, a palace and the first Pepsi.',
    'intro': 'New Bern is the second-oldest town in North Carolina and was its colonial capital. The downtown sits on a point between the Neuse and Trent rivers, with riverfront hotels, Union Point Park at the tip and blocks of 18th- and 19th-century houses. Tryon Palace, the rebuilt governor’s mansion, anchors the south end of town; the Birthplace of Pepsi is a few blocks away on Middle Street. Coastal Carolina Regional, a towered airport with a full-service FBO, is about 10 minutes from downtown.',
    'pills': ['History', 'Riverfront', 'Walkable'],
    'flight': {
        'title': 'A towered field ten minutes from town.',
        'intro': 'KEWN, Coastal Carolina Regional, has two runways: 4/22 at 6,452 ft by 150 ft and 14/32 at 4,001 ft by 150 ft, at 18 ft elevation. The tower operates part-time (listed 0600–2200 local, 124.25; ground 121.7); outside those hours it’s a CTAF airport. Cherry Point Approach (119.35) handles the area.',
        'fbo': ['Tidewater Air Services', 'Coastal Carolina Regional Airport, New Bern, NC', '252-633-1400'],
        'notes': ['Tidewater is a full-service FBO with 100LL and Jet A. No live fuel price is shown; call for prices and overnight parking.',
                  'Runway 22 has an EMAS (arresting material) bed past its departure end. KEWN has airline service; expect jets and military traffic from nearby Cherry Point and New River. Review the sectional for restricted areas and current NOTAMs.',
                  'Coastal weather: summer afternoon thunderstorms, morning fog in the cooler months, and hurricane season from June to November.'],
        'around_title': 'A short drive, then walk.',
        'around': 'Hertz has a desk at the terminal (252-200-0471). Downtown is about 10 minutes away; taxis and ride services are another option. Once you’re downtown, the hotels, restaurants, Tryon Palace and the waterfront are all within walking distance.',
    },
    'stay': {
        'title': 'On the river, in the middle of town.',
        'intro': 'The two riverfront hotels are a short walk from everything. Rates and availability need travel dates.',
        'cards': [
            ('Our pick · Riverfront boutique', 'Tryon Riverfront Inn', 'A Tapestry Collection by Hilton hotel on the Trent River at the foot of Craven Street, steps from downtown.', 'https://www.hilton.com/en/hotels/cltriup-tryon-riverfront-inn-new-bern/', 'Hilton'),
            ('Riverfront · Walk to everything', 'DoubleTree by Hilton New Bern Riverfront', 'A larger hotel on the Neuse at the end of Middle Street, next to Union Point Park.', 'https://www.hilton.com/en/hotels/ewnmsdt-doubletree-new-bern-riverfront/', 'Hilton'),
            ('Across the river · Marina', 'Bridgepointe Hotel & Marina', 'Across the Trent River bridge with views back to town and its own marina.', 'http://www.bridgepointe.com/'),
        ],
    },
    'eat': {
        'title': 'A pharmacy, a tavern and the river.',
        'intro': 'Downtown restaurants are close together. Reserve dinner on weekends.',
        'cards': [
            ('Friday dinner · Downtown', 'The Chelsea', 'A busy downtown restaurant at 335 Middle Street, in a building tied to Caleb Bradham, the pharmacist who created Pepsi.', 'https://www.thechelsea.com/'),
            ('Saturday dinner · Southern', 'Cypress Hall', 'Southern cooking in a handsome room on Middle Street.', 'http://cypresshallrestaurant.com/'),
            ('Dinner · Tavern', 'Morgan’s Tavern & Grill', 'A very popular tavern in an old brick building on Craven Street.', 'http://morganstavernnewbern.com/'),
            ('Dinner · On the water', 'Persimmons', 'Waterfront dining on the Trent River at the foot of Pollock Street.', 'http://persimmonsrestaurant.net/'),
            ('Breakfast · Bakery', 'Baker’s Kitchen', 'A downtown breakfast and lunch favorite with its own bakery.', 'http://bakerskitchennb.com/'),
            ('Brunch · Neighborhood', 'The Old Pinnix', 'A small, highly rated brunch spot a few blocks from downtown.', 'https://theoldpinnix.com/'),
        ],
    },
    'explore': {
        'title': 'Palace gardens and a soda fountain.',
        'intro': 'Give Tryon Palace half a day; the rest of town is an easy walk.',
        'items': [
            ('Tryon Palace', 'The rebuilt colonial governor’s palace, with costumed interpreters, historic houses and formal gardens on the Trent River.', 'https://www.tryonpalace.org/', 'Tryon Palace'),
            ('North Carolina History Center', 'Tryon Palace’s modern galleries next door, with exhibits on the region and the river. Lawson’s on the Creek, the café on site, is good for lunch.', 'https://www.tryonpalace.org/north-carolina-history-center', 'Tryon Palace'),
            ('Birthplace of Pepsi', 'A recreated soda fountain and gift shop where Caleb Bradham’s drugstore stood in the 1890s.', 'http://www.pepsistore.com/', 'Pepsi Store'),
            ('Union Point Park', 'The waterfront park at the tip of the point where the Neuse and Trent meet; best at sunset.', gmap('Union Point Park New Bern NC'), 'Map'),
            ('New Bern Battlefield Park', 'Trails through the site of the 1862 Civil War battle, on the south side of town.', 'https://newbernhistorical.org/battlefield-park/', 'Historical Society'),
            ('Ghosts of New Bern', 'An evening walking tour of downtown’s old streets and stories.', 'https://hauntednewbern.com/', 'Tours'),
        ],
    },
    'events': {
        'url': 'https://www.visitnewbern.com/', 'button': 'Browse New Bern events',
        'cards': [
            ('Spring', 'Garden season', 'Tryon Palace’s gardens at their best, and the azaleas around town.'),
            ('October', 'MumFest', 'A large downtown street festival, usually in early October. Lodging fills.'),
            ('December', 'Candlelight at Tryon Palace', 'Holiday evenings at the palace; check dates before you fly.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KEWN and pick up the rental car, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in on the river and walk to Union Point Park.'),
                ('Evening', 'Dinner at The Chelsea.')]),
            ('DAY 2', 'Palace day', [
                ('Morning', 'Breakfast at Baker’s Kitchen, then Tryon Palace and its gardens.'),
                ('Midday', 'Lunch at Lawson’s on the Creek.'),
                ('Afternoon', 'The Birthplace of Pepsi and a downtown walk.'),
                ('Evening', 'Dinner at Cypress Hall, or a ghost tour.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Brunch at The Old Pinnix.'),
                ('Fly home', 'About an hour back to the Grand Strand.')]),
        ],
    },
    'know': [
        ('Towered field', 'Part-time tower; CTAF after hours. Expect airline and military traffic.'),
        ('Walkable', 'Stay downtown and you can leave the car parked.'),
        ('MumFest', 'Early October weekends book up early.'),
        ('Best season', 'April to June and September to November.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
