"""Generate docs/laramie/index.html: Laramie, the Territorial Prison & the Snowy Range (KLAR).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Wyoming State Parks pages as reported in search results (prison hours,
admission); Visit Laramie (sights list). Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026).
Not verified, so left out: Snowy Range Scenic Byway closure dates, Cowboy Aviation's own hours, restaurant hours, courtesy-car details, drive times.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'laramie', 'name': 'Laramie, the Territorial Prison & the Snowy Range', 'state': 'Wyoming', 'number': 392, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KLAR', 'nm': 1347, 'flight_time': '~9 hr 10 <small>min</small>', 'style': 'Car needed',
    'place': 'Laramie, Wyoming',
    'description': 'A high-plains weekend in Laramie, Wyoming: the Wyoming Territorial Prison, Vedauwoo’s rock formations, the Snowy Range, a historic downtown and a university town, with an 8,503-ft runway at 7,284 ft.',
    'lede': 'An old prison, granite rocks and the Snowy Range.',
    'intro': 'Laramie sits on the high plains of southeastern Wyoming at 7,200 feet, with the Snowy Range to the west and Vedauwoo’s rocks to the east. Laramie Regional (KLAR) is three miles west of town, with an 8,503-ft runway and Cowboy Aviation on the field. Visit Laramie lists the Wyoming Territorial Prison, a historic downtown with a mural tour, the University of Wyoming campus, Vedauwoo and the Snowy Range among the sights.',
    'pills': ['History', 'Outdoors', 'Scenic views'],
    'flight': {
        'title': 'A long runway at altitude, with a landing fee.',
        'intro': 'KLAR has no control tower, and the field is at 7,284 ft, so density altitude matters in summer. Runway 3/21 is 8,503 by 150 ft of grooved asphalt and runway 12/30 is 6,301 by 100 ft, with approach lights on 30. CTAF/UNICOM is 123.05 and the ASOS is 135.475. AirNav lists 100LL and Jet A, a landing fee, and attendance 0600 to 1900 from October to April and 0700 to 1900 from May to September. The FAA data was effective December 24, 2026.',
        'fbo': ['Cowboy Aviation', '555 General Brees Rd · 7 a.m. to 8 p.m. daily · UNICOM 123.05 · also airport management', '307-742-4164', 'https://flylaramie.com/'],
        'notes': ['AirNav lists a landing fee at the airport; ask Cowboy Aviation how it applies to your aircraft.',
                  'Denver Center provides approach and departure service on 125.9 (Cheyenne RCAG); AirNav says to contact Denver Center for clearance if you cannot reach it on the radio.',
                  'Winter weather and snow come early and stay late at 7,284 ft; check conditions before you launch.',
                  'Cowboy Aviation’s hours and address are from its ForeFlight listing (Dec 2026). AirNav lists courtesy transportation; call to ask what is available, and for current fuel prices.'],
        'around_title': 'You will want a car.',
        'around': 'The Territorial Prison is on Snowy Range Road, downtown is a few miles east, and Vedauwoo and the Snowy Range are farther out. AirNav lists courtesy transportation at Cowboy Aviation, but ask what is actually available; plan on a rental car or a taxi.',
    },
    'stay': {
        'title': 'Highly rated chain hotels.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability, especially during university events and summer.',
        'cards': [
            ('Hilton · 4.4 stars', 'Hampton Inn Laramie', '3715 Grand Ave, 307-742-0125. Google lists it at 4.4 stars from about 976 reviews.', 'https://www.hilton.com/en/hotels/larwyhx-hampton-laramie/'),
            ('Hilton · 4.4 stars', 'Hilton Garden Inn Laramie', '2229 Grand Ave, 307-745-5500. Google lists it at 4.4 stars from about 1,070 reviews.', 'https://www.hilton.com/en/hotels/larlagi-hilton-garden-inn-laramie/'),
            ('Wyndham · 4.4 stars', 'AmericInn by Wyndham Laramie', '4712 Grand Ave, 307-745-0777. Google lists it at 4.4 stars from about 915 reviews and describes it as near the University of Wyoming.', None),
            ('IHG · 4.3 stars', 'Holiday Inn Laramie', '204 N 30th St, 307-721-9000. Google lists it at 4.3 stars from about 747 reviews.', None),
        ],
    },
    'eat': {
        'title': 'The best-rated places in town.',
        'intro': 'These have the best Google ratings among Laramie restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Cafe · 4.8 stars', 'Sweet Melissa', '213 S 1st St, 307-742-9607. Google lists it at 4.8 stars from about 1,255 reviews.', 'http://www.sweetmelissacafe.com/'),
            ('Indian · 4.8 stars', 'Buffalo Indian Restaurant', '1502 S 3rd St, 307-460-2788. Google lists it at 4.8 stars from about 824 reviews.', 'https://buffaloindian.com/'),
            ('Cafe · 4.7 stars', 'J’s Prairie Rose Cafe', '410 S 2nd St, 307-745-8140. Google lists it at 4.7 stars from about 1,900 reviews.', 'https://jsprairierose.com/'),
            ('Sushi and ramen · 4.7 stars', 'Bejo Dua Sushi & Ramen', '213 Grand Ave, 307-460-3539. Google lists it at 4.7 stars from about 594 reviews.', 'https://www.bejodua.com/'),
        ],
    },
    'explore': {
        'title': 'A territorial prison, Vedauwoo and the Snowy Range.',
        'intro': 'Sights are from Visit Laramie’s list and Wyoming State Parks. Hours and road conditions change by season, so check before you go.',
        'items': [
            ('Wyoming Territorial Prison State Historic Site', 'At 975 Snowy Range Rd, 307-745-6161. As reported on the state parks site, winter hours (October to April) are Thursday to Saturday, 10 a.m. to 3 p.m., and summer hours are 9 a.m. to 4 p.m. daily, with adults $9, ages 12 to 17 $4.50 and 11 and under free. It closes Christmas Eve and Christmas Day, and its outdoor attractions close in winter. Confirm the current schedule before you go.', 'https://wyoparks.wyo.gov/index.php/places-to-go/wyoming-territorial-prison', 'Wyoming State Parks'),
            ('Vedauwoo', 'Visit Laramie lists Vedauwoo, between Laramie and Cheyenne, among its outdoor sights, with trails and rock formations. We did not verify trail conditions or fees; check before you go.', 'https://www.visitlaramie.org/things-to-do/', 'Visit Laramie'),
            ('The Snowy Range', 'Visit Laramie lists the Snowy Range Mountains for hiking, backpacking and snowmobiling. Mountain roads close seasonally, so check conditions before you drive up.', 'https://www.visitlaramie.org/things-to-do/', 'Visit Laramie'),
            ('Historic downtown and the university', 'Visit Laramie lists a historic downtown, a mural tour, a railroads tour and a University of Wyoming historic campus tour among its self-guided tours.', 'https://www.visitlaramie.org/things-to-do/', 'Visit Laramie'),
        ],
    },
    'events': {
        'url': 'https://www.visitlaramie.org/', 'button': 'See Laramie events',
        'cards': [
            ('Summer', 'Vedauwoo and the Snowy Range', 'Prime hiking season, but also the highest density altitude at the field.'),
            ('Winter', 'Snow and cold', 'Visit Laramie lists snowmobiling and snow biking; flying weather is the limit.'),
            ('Year round', 'University town', 'The University of Wyoming is in town; check its calendar for busy weekends.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Laramie weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and see the prison', [
                ('Morning', 'Land at KLAR, fuel at Cowboy Aviation, pick up a car.'),
                ('Afternoon', 'The Wyoming Territorial Prison; in winter it is open Thursday to Saturday.'),
                ('Evening', 'Dinner downtown.')]),
            ('SUNDAY', 'Out to the rocks', [
                ('Morning', 'Vedauwoo, or the Snowy Range if the road is open.'),
                ('Afternoon', 'Fuel up and fly home; watch density altitude.')]),
        ],
    },
    'know': [
        ('High field', 'KLAR is at 7,284 ft; density altitude matters.'),
        ('Landing fee', 'AirNav lists a landing fee; ask the FBO.'),
        ('Winter hours', 'The prison’s winter schedule is limited; check before you go.'),
        ('Car needed', 'The prison, downtown and the mountains are each a drive apart.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and the outdoors · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
