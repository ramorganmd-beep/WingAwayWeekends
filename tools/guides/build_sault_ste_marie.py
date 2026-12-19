"""Generate docs/sault-ste-marie/index.html: Sault Ste. Marie, Michigan, via KANJ and the St. Marys River seaplane base (MI8)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'sault-ste-marie', 'name': 'Sault Ste. Marie & the Soo Locks', 'state': 'Michigan', 'number': 350,
    'reviewed': 'December 6, 2026', 'researched': 'December 6, 2026',
    'airport': 'KANJ', 'nm': 808, 'flight_time': '~5 hr 38 <small>min</small>', 'style': 'Crew car, rental or walk',
    'place': 'Sault Ste. Marie, Michigan',
    'description': 'Watch 1,000-foot freighters rise and fall in the Soo Locks, ride a boat through them, tour a museum freighter, and take the Agawa Canyon train in Canada. Land at Sanderson Field, close to downtown, or on the St. Marys River.',
    'lede': 'Thousand-foot freighters, a few steps away.',
    'intro': 'Sault Ste. Marie, founded in 1668, is Michigan’s oldest city, on the rapids where Lake Superior drains toward Lake Huron. The Soo Locks lift the Great Lakes freighters 21 feet past the rapids, and you can stand at the rail and watch them go by. Ride a tour boat through the locks, tour the museum freighter Valley Camp, and cross the International Bridge for the Agawa Canyon train in Ontario.',
    'pills': ['Freighters', 'History', 'Border town'],
    'flight': {
        'title': 'Close to town, with Canada next door.',
        'intro': 'KANJ, Sault Ste. Marie Municipal (Sanderson Field), is a city airport with a single 5,234-ft runway. It lies under Sault Ste. Marie (Ontario) tower’s Class D airspace: contact Soo Tower on 118.8 before entering it.',
        'fbo': ['Sanderson Field FBO', 'Sault Ste. Marie Municipal Airport, Sault Ste. Marie, MI', '906-635-0252'],
        'notes': ['Self-serve fuel is available 24 hours by credit card; directories list 100LL and Jet A and crew cars. The FBO operator has changed in recent years, so call ahead. No live fuel price is shown.',
                  'U.S. Customs is available on request at 906-632-2631, with at least an hour’s notice. Flying in from Canada? File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules. Watch for deer and wildlife.',
                  'Upper Great Lakes weather: lake fog, gusty winds over open water, lake-effect snow and long winters. About 810 nm from Myrtle Beach: plan a fuel stop and three nights.'],
        'around_title': 'A short ride to the locks.',
        'around': 'Downtown and the locks are a few minutes away by car. Ask about a crew car or arrange a rental. Downtown, the locks, the boat tours and the Valley Camp are close together.',
        'water': {
            'base': ('Sault Ste. Marie Seaplane Base (MI8)', 'St. Marys River, Sault Ste. Marie, MI', '906-635-0252'),
            'lanes': '11W/29W and 15W/33W, each 7,000 × 300 ft; 16W/34W, 3,000 × 150 ft. No fuel listed.',
            'notes': ['Clearances are through Toronto Center on 132.65 (or London FIC, 866-541-4104). The river is the border and a busy shipping channel: stay clear of freighters and the lock approaches, and clear customs before you land if you come from Canada.',
                      'Call the city before you go about docking and overnight space.']},
    },
    'stay': {
        'title': 'Near the locks.',
        'intro': 'Engineers Day weekend in June books early. Rates need travel dates.',
        'cards': [
            ('Historic · On the locks', 'The Hotel Ojibway', 'A 1928 hotel on Portage Avenue overlooking the St. Marys River and the locks.', gmap('Hotel Ojibway 240 W Portage Ave Sault Ste Marie MI'), 'Map'),
            ('Casino resort', 'Kewadin Casino Hotel', 'A large hotel and casino on the east side of town, with several restaurants.', 'https://kewadin.com/'),
            ('Simple · Indoor pool', 'Hampton Inn Sault Ste. Marie', 'A reliable chain hotel a short drive from downtown.', gmap('Hampton Inn Sault Ste Marie MI'), 'Map'),
        ],
    },
    'eat': {
        'title': 'Whitefish and a view of the ships.',
        'intro': 'Try Lake Superior whitefish while you’re here.',
        'cards': [
            ('Dinner · Local favorite', 'Karl’s Cuisine, Winery & Brewery', 'A creative restaurant on Portage Avenue with its own wine and beer.', 'https://www.karlscuisine.com/'),
            ('Lunch · Across from the locks', 'Lockview Restaurant', 'Whitefish and fish and chips across Portage Avenue from the locks.', gmap('Lockview Restaurant Sault Ste Marie MI'), 'Map'),
            ('Drinks · Downtown', 'Soo Brewing Company', 'A downtown brewery that also makes wine as 1668 Winery.', 'https://www.soobrew.com/'),
        ],
    },
    'explore': {
        'title': 'Locks, a freighter and a canyon train.',
        'intro': 'The locks are open roughly late March to mid-January; check the shipping schedule.',
        'items': [
            ('Soo Locks Park & viewing platform', 'Free viewing platforms right beside the locks. Ask at the visitor center when the next freighter is due.', gmap('Soo Locks Park Sault Ste Marie MI'), 'Map'),
            ('Soo Locks Boat Tours', 'A two-hour cruise that takes you through the locks, rising and falling with the freighters.', 'https://www.soolocks.com/', 'Soo Locks Boat Tours'),
            ('Museum Ship Valley Camp', 'A 1917 lake freighter turned museum, with a lifeboat from the Edmund Fitzgerald.', 'https://www.saulthistoricsites.com/museum-ship-valley-camp/', 'Valley Camp'),
            ('Agawa Canyon Tour Train', 'A full-day train ride from Sault Ste. Marie, Ontario, into a wilderness canyon. Passports required; best in fall color.', 'https://agawatrain.com/', 'Agawa Canyon Tour Train'),
            ('Tahquamenon Falls', 'One of the largest waterfalls east of the Mississippi, about an hour’s drive west.', gmap('Tahquamenon Falls State Park MI'), 'Map'),
        ],
    },
    'events': {
        'url': 'https://saultstemarie.com/', 'button': 'Browse Sault Ste. Marie events',
        'cards': [
            ('Last Friday of June', 'Engineers Day', 'The one day each year when visitors can walk across the lock gates.'),
            ('June to August', 'Shipping season', 'Long evenings and steady freighter traffic.'),
            ('Mid-September to early October', 'Fall color', 'The best time for the Agawa Canyon train.', 'https://agawatrain.com/', 'Agawa Canyon Tour Train'),
        ],
    },
    'itinerary': {
        'intro': 'A sample freighter weekend. Plan three nights for the flight. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KANJ, subject to weather, your fuel stop and your actual flight plan.'),
                ('Afternoon', 'Watch a freighter lock through from the viewing platform.'),
                ('Evening', 'Dinner at Karl’s Cuisine.')]),
            ('DAY 2', 'Locks and ships', [
                ('Morning', 'Soo Locks Boat Tours.'),
                ('Afternoon', 'The Museum Ship Valley Camp and the Tower of History.'),
                ('Evening', 'Whitefish at Lockview, then the locks at night.')]),
            ('DAY 3', 'Canada or the falls', [
                ('All day', 'The Agawa Canyon train (passport), or a drive to Tahquamenon Falls.')]),
            ('DAY 4', 'Home', [
                ('Fly home', 'Lake fog often burns off by late morning.')]),
        ],
    },
    'know': [
        ('Class D', 'Call Soo Tower on 118.8 before entering its airspace.'),
        ('Passports', 'Needed for the Agawa train and any trip across the bridge.'),
        ('Locks season', 'Closed to shipping from mid-January to late March.'),
        ('Book early', 'For Engineers Day and fall color.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
