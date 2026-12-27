"""Generate docs/baton-rouge/index.html: Baton Rouge & the Capitol City (KBTR).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); the USS Kidd museum's and the Louisiana Art & Science Museum's own sites;
Louisiana's Old State Capitol site (admission, address, phone); state tourism listings (Capitol observation deck). Hotel and restaurant ratings,
addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: FBO hours and services, Old State Capitol hours,
restaurant hours, courtesy cars, drive times.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'baton-rouge', 'name': 'Baton Rouge & the Capitol City', 'state': 'Louisiana', 'number': 394, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KBTR', 'nm': 649, 'flight_time': '~4 hr 25 <small>min</small>', 'style': 'Car needed',
    'place': 'Baton Rouge, Louisiana',
    'description': 'A capital-city weekend on the Mississippi: the USS Kidd museum, the Old State Capitol, an art and science museum and Creole dinners, with a towered airport, a 7,500-ft runway and three FBOs.',
    'lede': 'A battleship museum, an old capitol and Creole dinners.',
    'intro': 'Baton Rouge sits on the Mississippi, about 650 nm from Myrtle Beach, a long afternoon in a Cirrus. Baton Rouge Metropolitan (KBTR) is a towered airport four miles north of downtown, with a 7,500-ft runway and three FBOs. Downtown has the USS Kidd Veterans Museum, the Louisiana Art & Science Museum and Louisiana’s Old State Capitol, and the restaurants below are within a short drive.',
    'pills': ['History', 'Dining', 'Aviation museums'],
    'flight': {
        'title': 'A towered airport with three FBOs.',
        'intro': 'KBTR has a control tower: Ryan Tower 118.45 and ground 121.9, both listed 0500 to 0000, ATIS 125.2 and Baton Rouge Approach 120.3. Field elevation is 70 ft. Runway 4/22 is 7,500 by 150 ft of grooved concrete and runway 13/31 is 7,005 by 150 ft of grooved asphalt. AirNav lists 100LL and Jet A, and notes an engineered material arresting system at the departure end of runway 13. The FAA data was effective December 24, 2026.',
        'fbos': [
            ['Signature Aviation', 'Full-service FBO, per AirNav', '225-356-1401', 'https://www.airnav.com/airport/KBTR'],
            ['Velocity BTR', 'Pilot lounge with a snooze room, per its AirNav listing · ASRI 131.775', '225-355-9052', 'https://www.airnav.com/airport/KBTR'],
            ['Williams Jet Center', 'Near the commercial terminal, per its AirNav listing', '225-235-3661', 'https://www.airnav.com/airport/KBTR'],
        ],
        'notes': ['When the tower is closed, AirNav says to use 121.9 to contact the airport fire and rescue crew for an emergency.',
                  'Call each FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify their hours or services.'],
        'around_title': 'You will want a car.',
        'around': 'Downtown Baton Rouge is about four miles south of the airport, and the restaurants and museums are spread across town. Ask an FBO about a courtesy car, or plan on a rental car or a ride share.',
    },
    'stay': {
        'title': 'Highly rated hotels, downtown and out by the airport.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability, especially on LSU home weekends.',
        'cards': [
            ('Drury · 4.5 stars', 'Drury Inn & Suites Baton Rouge', '7939 Essen Park Ave, 225-766-2022. Google lists it at 4.5 stars from about 1,620 reviews.', 'https://www.druryhotels.com/locations/baton-rouge-la'),
            ('Downtown · 4.4 stars', 'Hampton Inn & Suites Baton Rouge Downtown', '462 Lafayette St, 225-382-2100. Google lists it at 4.4 stars from about 994 reviews.', None),
            ('Casino resort · 4.2 stars', 'L’Auberge Casino & Hotel Baton Rouge', '777 L’Auberge Ave, 225-215-7777. Google lists it at 4.2 stars from about 7,620 reviews.', None),
            ('IHG · 4.2 stars', 'Crowne Plaza Executive Center Baton Rouge', '4728 Constitution Ave, 225-925-2244. Google lists it at 4.2 stars from about 1,840 reviews.', None),
        ],
    },
    'eat': {
        'title': 'Creole, comfort food and a downtown dinner.',
        'intro': 'These have the best Google ratings among Baton Rouge restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Plate and pie · 4.7 stars', 'Elsie’s Plate & Pie', '3145 Government St, 225-636-5157. Google lists it at 4.7 stars from about 3,780 reviews.', 'https://www.elsiespies.com/'),
            ('Downtown · 4.6 stars', 'Cocha', '445 N 6th St, 225-615-8826. Google lists it at 4.6 stars from about 955 reviews.', 'http://www.cochabr.com/'),
            ('Creole · 4.6 stars', 'Cecelia Creole Bistro', '421 N 3rd St, Suite B, 225-615-7833. Google lists it at 4.6 stars from about 1,000 reviews.', 'https://www.ceceliabr.com/'),
            ('Local favorite · 4.5 stars', 'The Chimes', '3357 Highland Rd, 225-383-1754. Google lists it at 4.5 stars from about 3,700 reviews, near the LSU campus.', 'http://www.thechimes.com/'),
        ],
    },
    'explore': {
        'title': 'A battleship museum, an old capitol and a science museum.',
        'intro': 'Hours and rates are from each museum’s own site in December 2026; check before you go.',
        'items': [
            ('USS Kidd Veterans Museum', 'The museum’s site lists daily hours of 9:30 a.m. to 3:30 p.m., phone 225-342-1942. It says the ship is currently in Houma for drydock repairs and lists museum-only admission at $8, tax included. Check whether the ship is back before you go.', 'https://www.usskidd.com/', 'USS Kidd Veterans Museum'),
            ('Louisiana Art & Science Museum', 'Open Wednesday to Friday 10 a.m. to 3 p.m., Saturday 10 to 5 and Sunday 1 to 5, closed Monday and Tuesday and on listed holidays, phone 225-344-5272. Admission is $16 for adults and $13 for children 3 to 12 and seniors 65 and over, plus tax; the ticket includes the planetarium and changing exhibits.', 'https://www.lasm.org/visit/', 'LASM'),
            ('Louisiana’s Old State Capitol', 'At 100 North Blvd, (225) 342-0500, with free admission, per its own site. We could not read its hours, so call or check the site first.', 'https://louisianaoldstatecapitol.org/visit', 'Old State Capitol'),
            ('The State Capitol', 'State tourism listings describe an observation deck at the Capitol that was closed for renovations when we checked; confirm its status before you plan around it.', 'https://crt.la.gov/tourism/welcome-centers/state-capitol/index', 'Louisiana tourism'),
        ],
    },
    'events': {
        'url': 'https://www.visitbatonrouge.com/', 'button': 'See Baton Rouge events',
        'cards': [
            ('Year round', 'Museums', 'The Kidd museum and LASM are open all year; check each one’s holidays.'),
            ('Fall', 'LSU football weekends', 'Hotels and restaurants fill on home game weekends; book early.'),
            ('Spring', 'Mardi Gras season', 'The Carnival season runs before Lent; book early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Baton Rouge weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and see the river', [
                ('Morning', 'Land at KBTR, fuel at your FBO, pick up a car.'),
                ('Afternoon', 'The USS Kidd museum, then the Louisiana Art & Science Museum, open until 5 on Saturday.'),
                ('Evening', 'Dinner downtown at Cocha or Cecelia Creole Bistro.')]),
            ('SUNDAY', 'A capitol and home', [
                ('Morning', 'Breakfast, then the Old State Capitol.'),
                ('Afternoon', 'Fuel up and fly home.')]),
        ],
    },
    'know': [
        ('Three FBOs', 'Call each about fuel prices and ramp fees.'),
        ('Towered airport', 'Tower hours are 0500 to 0000; check NOTAMs.'),
        ('Kidd ship away', 'The ship was in drydock in Houma when we checked; the museum was open.'),
        ('Car needed', 'Downtown is about four miles from the airport.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and food · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
