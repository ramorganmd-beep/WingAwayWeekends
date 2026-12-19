"""Generate docs/pembroke/index.html: Pembroke, Ontario (CYTA), for Ottawa River whitewater rafting and the Ottawa Valley."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'pembroke', 'name': 'Pembroke & the Ottawa River', 'state': 'Ontario', 'number': 365,
    'reviewed': 'December 14, 2026', 'researched': 'December 14, 2026',
    'airport': 'CYTA', 'nm': 736, 'flight_time': '~5 hr 9 <small>min</small>', 'style': 'Rental car; rafting resorts 40 minutes away',
    'place': 'Pembroke, Ontario',
    'description': 'An Ottawa Valley river town and the whitewater just downstream: a day rafting the Ottawa River’s Class III to V rapids with Wilderness Tours or OWL Rafting, a riverside cabin, a lakeside brewpub, fly fishing and the Bonnechere Caves.',
    'lede': 'Big whitewater, a short drive from the runway.',
    'intro': 'Pembroke is a small city on the Ottawa River, at the upper end of the Ottawa Valley. About 40 minutes downstream, near Beachburg and Foresters Falls, the river splits around islands and drops through some of the best-known whitewater in eastern North America, with rapids rated Class III to V. Two family companies have run rafting trips here for more than 40 years, with gentler family floats as well as the big rapids. Add a riverside cabin, a brewpub on Muskrat Lake, a fly-fishing guide and the Bonnechere Caves, and it’s an active weekend after a few days of cities and lakes.',
    'pills': ['Rafting', 'River', 'Fishing'],
    'flight': {
        'title': 'A long runway next to a military base.',
        'intro': 'CYTA, Pembroke, has one runway, 17/35, at 5,000 ft by 100 ft, asphalt, with a 2-bar VASI at each end, at 532 ft elevation. It’s certified, with UNICOM on 122.8 at limited hours (other times, traffic on 122.8). There are no instrument approaches. 100LL and Jet A-1 are listed 11–21Z Monday to Friday and 13–21Z on weekends and holidays; a call-out charge may apply outside those hours, and a landing fee is listed.',
        'fbo': ['Pembroke & Area Airport', 'Pembroke & Area Airport Commission · UNICOM 122.8', '855-539-3019', ''],
        'notes': ['Garrison Petawawa is just north of the field. Petawawa advisory is on 126.4, 13–2130Z on weekdays; brief the military airspace before you go.',
                  'Customs here is listed for military flights only. From the U.S., clear Canadian customs first at an airport of entry such as Ottawa (CYOW). From Ottawa or Maniwaki, it’s a domestic flight of about 60 nm.',
                  'Going home, clear U.S. customs at a U.S. airport of entry such as Ogdensburg (KOGS), about 105 nm, or Watertown (KART), about 125 nm. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                  'The terminal lists a phone and food at limited hours. Plan to bring your own lunch for the ramp.',
                  'Summer thunderstorms; fog on the river on cool mornings; long, cold winters.'],
        'around_title': 'Rent a car for the river.',
        'around': 'Enterprise has an office in Pembroke (613-635-7368); ask about delivery to the airport. Downtown Pembroke is about 10 minutes from the field, and the rafting companies near Beachburg and Foresters Falls are about 40 minutes by car. Rafting packages may include transport from the resort to the river, so check when you book.',
    },
    'stay': {
        'title': 'A cabin on the river, or a hotel in town.',
        'intro': 'Stay at a rafting resort to wake up by the water. Rates need travel dates.',
        'cards': [
            ('Our pick · On the river', 'Wilderness Tours', 'The river’s original rafting company, since 1975, with cabins, cottages, glamping tents and campsites on its riverside property. 1-888-723-8669.', 'https://wildernesstours.com/'),
            ('Rafting resort · Family-run', 'OWL Rafting', 'A family-owned rafting company since 1981 at Foresters Falls, with simple cabins on site. Its 2027 season runs May 22 to September 6. 1-800-461-7238.', 'https://owlrafting.com/'),
            ('Small inn · Beachburg', 'The Whitewater Inn', 'A small, top-rated inn in Beachburg, close to the rafting companies. 613-582-7011.', 'https://whitewaterinn-beachburg.com/'),
        ],
    },
    'eat': {
        'title': 'Downtown Pembroke and a brewpub on the lake.',
        'intro': 'Pembroke’s best restaurants are on Pembroke Street West. Reserve on summer weekends.',
        'cards': [
            ('Dinner · Downtown', 'The Butcher’s Wife', 'A well-reviewed downtown restaurant on Pembroke Street West.', 'https://thebutcherswifepembroke.com/'),
            ('Dinner · Downtown', 'SOPA', 'One of the town’s top-rated restaurants, on Pembroke Street West.', 'https://sopasavoyfare.ca/'),
            ('Lunch or dinner · Downtown', 'The Courtyard Bistro', 'A popular bistro downtown.', 'http://www.thecourtyardbistro.ca/'),
            ('Breakfast · Downtown', 'The Nook Creperie', 'Sweet and savoury crêpes, a favourite for breakfast.', 'http://nookcreperie.ca/'),
            ('After the river · Cobden', 'Whitewater Brewing Company', 'A lakeside brewpub in Cobden, on Muskrat Lake, about 25 minutes south of Pembroke.', 'https://whitewaterbeer.ca/'),
        ],
    },
    'explore': {
        'title': 'Rapids, caves and a fly-fishing guide.',
        'intro': 'Give the river a full day; it’s the reason to come.',
        'items': [
            ('Whitewater rafting', 'Class III to V rapids on the Ottawa River, with big-water trips (usually age 12 and up) and calmer family trips from about age 5. Both companies run day trips from about late May to early September; check age and weight limits when you book.', 'https://owlrafting.com/', 'OWL Rafting'),
            ('Wilderness Tours', 'Rafting, tubing, family fishing and other river trips from a riverside base near Beachburg; the 2027 season opens May 1.', 'https://wildernesstours.com/', 'Wilderness Tours'),
            ('Fly fishing', 'Algonquin Fly Fishing runs guided trips on the area’s rivers and lakes. Ontario fishing needs a licence.', gmap('Algonquin Fly Fishing Premium Guide Service Pembroke'), 'Map'),
            ('Bonnechere Caves', 'Guided tours of a limestone cave system near Eganville, about 45 minutes from Pembroke.', 'http://www.bonnecherecaves.com/', 'Caves'),
            ('Pembroke waterfront', 'The marina and riverside paths on the Ottawa River, with sunset views.', gmap('Pembroke Marina Ontario'), 'Map'),
            ('Algonquin Park', 'A long day trip by car to the park’s east gate, about 90 minutes or more away. Aircraft can’t land in the park.', 'https://www.algonquinpark.on.ca/', 'Algonquin Park'),
        ],
    },
    'events': {
        'url': 'https://ottawavalley.travel/', 'button': 'Browse Ottawa Valley events',
        'cards': [
            ('May–June', 'High water', 'The biggest, wildest rapids of the year, with cold water.'),
            ('July–August', 'Warm-water season', 'The easiest time for families and first-time rafters.'),
            ('September', 'Quieter river', 'Fewer crowds and early fall colour before the season ends.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYTA, after customs at Ottawa if you’re coming from the U.S., subject to weather and your actual flight plan.'),
                ('Afternoon', 'Pick up the rental car and check in by the river.'),
                ('Evening', 'Dinner downtown at The Butcher’s Wife.')]),
            ('DAY 2', 'River day', [
                ('Morning', 'Rafting with Wilderness Tours or OWL Rafting.'),
                ('Afternoon', 'More river, or a calmer float for the family.'),
                ('Evening', 'Beer and dinner at Whitewater Brewing on Muskrat Lake.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Crêpes at The Nook, then the Bonnechere Caves if there’s time.'),
                ('Fly', 'Clear U.S. customs at Ogdensburg or Watertown on the way home. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Customs', 'Military only here: clear at Ottawa first.'),
        ('Car', 'Rent from Enterprise in Pembroke.'),
        ('Season', 'Rafting runs about late May to early September.'),
        ('Airspace', 'Garrison Petawawa is next door.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
