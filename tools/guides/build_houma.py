"""Generate docs/houma/index.html: Houma & the Bayou Swamps (KHUM).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Explore Houma, the local visitors bureau (swamp tour operators, phones,
visitor center); the USS Kidd museum's site (ship in drydock in Houma). Hotel and restaurant ratings, addresses and phones come from Google Places
listings (Dec 2026). Not verified, so left out: tour prices and schedules, FBO hours and services, Southdown Plantation hours, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'houma', 'name': 'Houma & the Bayou Swamps', 'state': 'Louisiana', 'number': 396, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KHUM', 'nm': 648, 'flight_time': '~4 hr 25 <small>min</small>', 'style': 'Car needed',
    'place': 'Houma, Louisiana',
    'description': 'Swamp and marsh boat tours, Cajun cooking and the bayous of Terrebonne Parish: fly into Houma-Terrebonne, a towered airport with a 6,509-ft runway and two FBOs, and be on the water in the morning.',
    'lede': 'Swamp tours, Cajun cooking and bayou country.',
    'intro': 'Houma sits in Louisiana’s Bayou Country, southwest of New Orleans, about 650 nm from Myrtle Beach. Houma-Terrebonne (KHUM) is a towered airport three miles southeast of town, with a 6,509-ft runway and two FBOs. Explore Houma, the local visitors bureau, lists swamp and marsh boat tours, plantations, museums and trails, and the Cajun restaurants below have some of the best Google ratings in town.',
    'pills': ['Outdoors', 'Dining', 'History'],
    'flight': {
        'title': 'A busy helicopter airport at sea level.',
        'intro': 'KHUM has a control tower: tower 125.3 and ground 123.875, both listed 0600 to 1900, with ATIS and AWOS 120.25. Field elevation is 8.5 ft. Runway 18/36 is 6,509 by 150 ft of grooved concrete and runway 12/30 is 4,999 by 185 ft of concrete. AirNav lists 100LL and Jet A. The FAA data was effective December 24, 2026.',
        'fbos': [
            ['Apex Jet Center', 'Private family-owned FBO, per AirNav · ASRI 131.325', '985-851-5737', 'https://www.airnav.com/airport/KHUM'],
            ['Simon Aviation Services', 'Fuel, ground handling, hangars and GPU, per AirNav', '985-466-1113', 'https://www.airnav.com/airport/KHUM'],
        ],
        'notes': ['AirNav’s remarks warn of extensive helicopter operations south through west of the airport, and of numerous birds below 500 ft about 2.8 nm south-southwest of runway 36; avoidance is advised.',
                  'When the tower is closed, AirNav says to contact New Orleans Approach on 118.9 for clearance.',
                  'AirNav says to contact the airport manager for designated ramp space for public use; the manager’s office is 985-872-4646.',
                  'Call each FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify hours or services.'],
        'around_title': 'You will want a car.',
        'around': 'Houma, the tour docks and the restaurants are spread around the parish. Ask an FBO about a courtesy car, or plan on a rental car or a ride share.',
    },
    'stay': {
        'title': 'Highly rated chain hotels.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
        'cards': [
            ('Marriott · 4.4 stars', 'Courtyard by Marriott Houma', '142 Library Dr, 985-223-8996. Google lists it at 4.4 stars from about 709 reviews.', None),
            ('IHG · 4.4 stars', 'Holiday Inn Houma', '1800 Martin Luther King Blvd, 985-601-4500. Google lists it at 4.4 stars from about 394 reviews.', None),
            ('Best Western · 4.4 stars', 'Best Western Houma Inn', '117 Linda Ann Ave, Gray, 985-580-4300. Google lists it at 4.4 stars from about 466 reviews.', None),
            ('Hilton · 4.3 stars', 'Homewood Suites by Hilton Houma', '142 Citiplace Dr, 985-262-0145. Google lists it at 4.3 stars from about 442 reviews.', None),
        ],
    },
    'eat': {
        'title': 'Cajun cooking, seafood and barbecue.',
        'intro': 'These have the best Google ratings among Houma restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Cajun · 4.5 stars', 'Boudreau & Thibodeau’s Cajun Cookin’', '5602 W Main St, 985-872-4711. Google lists it at 4.5 stars from about 2,620 reviews.', 'http://www.bntcajuncookin.com/'),
            ('Seafood · 4.5 stars', 'Off The Hook', '1236 St Charles St, 985-868-4438. Google lists it at 4.5 stars from about 1,030 reviews.', 'https://www.othook.com/'),
            ('Cajun · 4.5 stars', 'Bayou Delight Restaurant', '4038 Bayou Black Dr, 985-876-4879. Google lists it as Cajun, rated 4.5 stars from about 490 reviews.', 'https://bayoudelight1.wixsite.com/bayou-delight-re'),
            ('Barbecue · 4.5 stars', 'Big Mike’s BBQ Smokehouse', '3034 Barrow St, 985-876-4477. Google lists it at 4.5 stars from about 1,400 reviews.', 'http://www.bigmikesbbqsh.com/'),
        ],
    },
    'explore': {
        'title': 'Boats into the swamp and marsh, and the plantation country.',
        'intro': 'Tour operators and phones are from Explore Houma, the local visitors bureau. We did not verify prices or schedules, so call to book.',
        'items': [
            ('A Cajun Man’s Swamp Tours and Adventures', 'Explore Houma says Captain Billy Gaston runs tours through scenic bayous to see birds, turtles and alligators, on a covered 49-passenger vessel. Phone (985) 868-4625.', 'https://cajunmanadventures.com', 'Cajun Man’s Swamp Tours'),
            ('Annie Miller’s Son’s Marsh and Swamp Tours', 'Explore Houma lists marsh and swamp tours with local guides, with wildlife, Cajun history and the bayous. Phone (985) 868-4758.', 'https://explorehouma.com/do/', 'Explore Houma'),
            ('Explore Houma visitor center', 'At 114 Tourist Drive, Gray, (985) 868-2732, for maps and advice on tours, plantations, museums and trails.', 'https://explorehouma.com/', 'Explore Houma'),
            ('The USS Kidd', 'The USS Kidd Veterans Museum’s site said the ship was in Houma for drydock repairs when we checked; ask whether it is visible or back in Baton Rouge before you go.', 'https://www.usskidd.com/', 'USS Kidd Veterans Museum'),
        ],
    },
    'events': {
        'url': 'https://explorehouma.com/', 'button': 'See Houma events',
        'cards': [
            ('Winter and spring', 'Mardi Gras and crawfish', 'Explore Houma lists Mardi Gras and a Bayou Country Crawfish Trail; check dates.'),
            ('Year round', 'Swamp tours', 'Tours run through much of the year; call to ask about winter schedules.'),
            ('Summer', 'Heat and storms', 'Gulf storms and heat are likely; check the forecast.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Houma weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and take a boat', [
                ('Morning', 'Land at KHUM, fuel at an FBO, pick up a car.'),
                ('Midday', 'A swamp or marsh tour, booked ahead.'),
                ('Evening', 'Cajun dinner at Boudreau & Thibodeau’s.')]),
            ('SUNDAY', 'Bayou country and home', [
                ('Morning', 'The Explore Houma visitor center, then a plantation or museum if time allows.'),
                ('Afternoon', 'Fuel up and fly home; watch for helicopters.')]),
        ],
    },
    'know': [
        ('Helicopter traffic', 'AirNav warns of extensive helicopter operations near the field.'),
        ('Birds', 'AirNav warns of numerous birds to the south-southwest; avoidance advised.'),
        ('Tower hours', 'The tower is listed 0600 to 1900; plan arrivals accordingly.'),
        ('Car needed', 'Tours, restaurants and hotels are spread across the parish.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Swamps and Cajun food · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
