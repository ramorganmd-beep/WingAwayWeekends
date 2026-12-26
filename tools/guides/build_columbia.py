"""Generate docs/columbia/index.html: Columbia & Sonora, California (O22), a fly-in day trip to Columbia State Historic Park.

Facts checked Dec 25, 2026 from: Columbia State Historic Park page on parks.ca.gov (hours, free admission, listed businesses, hotel phone,
reservation note); AirNav for the airport (FAA information effective Dec 24, 2026). Lodging added Dec 26 from each place’s own site (Chicken Ranch, McCaffrey House). Not verified, so left out: overnight availability at the
City Hotel and Fallon Hotel (not renting rooms), any Sonora hotel or restaurant, the county's own airport page (blocked), fuel prices, 2027 event dates.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'columbia', 'name': 'Columbia & Sonora', 'state': 'California', 'number': 381, 'reviewed': 'December 25, 2026',
    'researched': 'December 25, 2026',
    'airport': 'O22', 'nm': 2019, 'flight_time': '~13 hr 42 <small>min</small>', 'style': 'Car needed',
    'place': 'Columbia, California',
    'description': 'A Gold Rush town you can fly to: land at Columbia Airport, a mile from Columbia State Historic Park, with free admission, restored Main Street buildings, a theater, stagecoach rides and lunch in a saloon.',
    'lede': 'A Gold Rush town, a mile from the runway.',
    'intro': 'Columbia is a restored Gold Rush town in the Sierra foothills, which the state park calls the “gem of the southern mines.” Columbia State Historic Park is free to enter, and its Main Street has restored buildings, a theater, a coffee and sweets saloon, a restaurant and stagecoach rides. Columbia Airport (O22) is about a mile southwest of the town, with a 4,673-ft paved runway and 100LL and Jet A, so it makes an easy fly-in lunch and stroll. Sonora, the nearest larger town, is about three miles south of the park. The park’s historic hotels are attractions rather than places to stay, but a casino resort and a mountain inn nearby have rooms for a longer trip.',
    'pills': ['History', 'Dining', 'Free park'],
    'flight': {
        'title': 'A county airport with fuel, a mile from town.',
        'intro': 'O22 has a 4,673-ft by 75-ft asphalt runway 17/35 and a 2,607-ft turf strip, 11/29, at 2,121 ft elevation. Bald Eagle Aviation sells 100LL and Jet A, and AirNav lists a courtesy car and a rental car. AirNav also notes a landing fee, so ask when you call. There is no tower: CTAF and UNICOM are 122.975, and AWOS-3 is on 124.65. AirNav data was effective December 24, 2026.',
        'fbo': ['Bald Eagle Aviation (Columbia Airport)', 'Columbia, CA', '209-533-4616', 'https://www.airnav.com/airport/O22'],
        'notes': ['Call Bald Eagle Aviation before you go to ask about fuel, the landing fee and the courtesy car. Fuel prices change, so we do not list them.',
                  'Runway 17/35 has runway-end safety areas shorter than standard (AirNav). Check your landing and takeoff numbers, especially on hot afternoons at 2,121 ft.',
                  'AirNav lists the turf strip, 11/29, in good condition, but check NOTAMs for closures before you plan to use it.',
                  'Our fly-to-lunch notes say to avoid flying over the state park northeast of the field, and that CAL FIRE air tankers operate here in fire season, with variable winds near the midpoint of runway 17/35. Check NOTAMs and listen on the CTAF.',
                  'The county’s own airport page would not load for us, so confirm anything critical with the FBO or Tuolumne County.'],
        'around_title': 'About a mile to town: ask about the courtesy car.',
        'around': 'The park is about a mile northeast of the airport. We could not confirm a taxi or rideshare service, so ask Bald Eagle about the courtesy car or the rental car AirNav lists. Sonora is about three miles south of the park.',
    },
    'stay': {
        'title': 'A casino resort or a mountain inn.',
        'intro': 'Columbia’s historic City Hotel and Fallon Hotel are visitor attractions and are not currently renting rooms, so stay nearby. You will want a car for either of these; ask Bald Eagle about the courtesy car or the rental car AirNav lists. Distances are driving times from each place’s own site, so confirm them for your route.',
        'cards': [
            ('Resort · Jamestown', 'Chicken Ranch Casino Resort', 'A casino resort in the Sierra foothills at 9100 People of the Mountain Rd, Jamestown, with suites such as a 450 sq ft one-bedroom, and four restaurants and bars. Gambling is 21 and over, the resort is smoke-free, and only service animals are allowed. Hotel reservations: 888-682-3089.', 'https://www.chickenranchcasino.com/stay'),
            ('Bed & breakfast · Twain Harte', 'McCaffrey House Bed & Breakfast Inn', 'A three-story mountain lodge in Twain Harte at about 4,000 ft, with gourmet breakfast, a wine reception, free Wi-Fi, an electric car charger and a pet-friendly policy. The inn gives Columbia as about 20 minutes away by car. Phone 209-586-0757.', 'https://www.mccaffreyhouse.com/'),
        ],
    },
    'eat': {
        'title': 'Lunch in a Gold Rush saloon.',
        'intro': 'The state park lists these businesses on Main Street. Most merchants are open 10 a.m. to 5 p.m.; call for the hours of a restaurant or saloon.',
        'cards': [
            ('Restaurant · Main Street', 'Bella Union Restaurant and Parlor', 'A restaurant listed by the state park among Columbia’s Main Street businesses.', 'https://www.parks.ca.gov/?page_id=552'),
            ('Saloon · Main Street', 'St. Charles Saloon', 'A food and beverage stop listed by the state park.', 'https://www.parks.ca.gov/?page_id=552'),
            ('Coffee & sweets', 'Brown’s Coffee House and Sweets Saloon', 'A coffee house and sweets shop listed by the state park.', 'https://www.parks.ca.gov/?page_id=552'),
            ('Resort dining · Jamestown', 'Chicken Ranch Casino Resort restaurants', 'TWLV Kitchen & Bar, the (209) Sports Bar + Kitchen, Perch Rooftop Dining and Wahlburgers, listed on the resort’s site. Check hours before you go.', 'https://www.chickenranchcasino.com/dining'),
        ],
    },
    'explore': {
        'title': 'Main Street, a theater and a stagecoach.',
        'intro': 'The park is free to enter, so spend the day on foot.',
        'items': [
            ('Columbia State Historic Park', 'A Gold Rush town the state calls the “gem of the southern mines,” with restored buildings, including the Wells Fargo & Co. Express office on Main Street. Admission and day use are free; exhibits are open daily, 10 to 4 from October through April and 10 to 5 from May through September, and are closed on Thanksgiving and Christmas Day. Dogs are allowed, but not in the historic buildings.', 'https://www.parks.ca.gov/?page_id=552', 'California State Parks'),
            ('City Hotel & Fallon Hotel', 'Two of the park’s historic hotels. Their rooms are not currently for rent, so treat them as places to see rather than to sleep; call the park at 209-588-9128 about tours and what is open.', 'https://www.parks.ca.gov/?page_id=552', 'California State Parks'),
            ('Fallon Theater', 'A theater inside the park, listed by the state park. Check its schedule for a show.', 'https://www.parks.ca.gov/?page_id=552', 'California State Parks'),
            ('Stagecoach rides', 'Columbia Stage Line and Stable offers stagecoach rides and equestrian tours, as listed by the state park. Call ahead for times and prices.', 'https://www.parks.ca.gov/?page_id=552', 'California State Parks'),
            ('Sonora', 'The nearest larger town, about three miles south of the park. We have not verified specific restaurants or attractions there.', 'https://www.parks.ca.gov/?page_id=552', 'California State Parks'),
        ],
    },
    'events': {
        'url': 'https://www.parks.ca.gov/?page_id=552', 'button': 'See the state park page',
        'cards': [
            ('Daily', 'Open daily', 'Exhibits are open 10 to 4 from October through April and 10 to 5 from May through September. Closed Thanksgiving and Christmas Day. Phone 209-588-9128.'),
            ('Winter', 'Shorter days', 'Hours are shorter from October through April, so plan to land by late morning.'),
            ('Summer', 'Hot afternoons', 'Foothill afternoons get hot, which hurts takeoff performance: plan an earlier departure.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample fly-in day, easy to stretch to a night. No lodging, tours or availability confirmed; check the hours and the FBO first.',
        'days': [
            ('MORNING', 'Fly in', [
                ('Before', 'Call Bald Eagle Aviation about fuel, the landing fee and the courtesy car, and check NOTAMs.'),
                ('Mid-morning', 'Land at Columbia (O22) and get to town.'),
                ('Late morning', 'Walk Main Street and the restored buildings.')]),
            ('AFTERNOON', 'Lunch & stagecoach', [
                ('Lunch', 'Bella Union or the St. Charles Saloon, then sweets at Brown’s.'),
                ('Afternoon', 'A stagecoach ride, or a show at the Fallon Theater if one is playing.'),
                ('Depart', 'Refuel and fly home, ahead of the afternoon heat in summer.')]),
        ],
    },
    'know': [
        ('Lodging', 'Chicken Ranch Casino Resort and McCaffrey House have rooms listed on their own sites. The historic hotels in the park are not currently renting rooms. Book ahead and confirm rates.'),
        ('Airport', 'One 4,673-ft asphalt runway, no tower, a landing fee and a courtesy car, per AirNav; confirm with the FBO.'),
        ('Park hours', 'Exhibits open daily at 10; they close at 4 from October through April and 5 from May through September.'),
        ('Pilot in command', 'Enjoy the saloon, but save any beer or wine until after the flight home.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Fly-in day trip or one night').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A day or one night ')
    open(sys.argv[1], 'w').write(t)
