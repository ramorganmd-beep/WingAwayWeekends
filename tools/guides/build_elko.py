"""Generate docs/elko/index.html: Elko, the Ruby Mountains & Basque Dining (KEKO).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Western Folklife Center's own site (address, Gathering dates);
Elko Convention & Visitors Authority (museums, lodging); BLM (California Trail Center hours, admission, phone); Odeh's and Shutters own sites;
Travel Nevada (Star Hotel hours). Ratings, addresses and phones for the hotels and restaurants come from Google Places listings (Dec 2026).
Not verified, so left out: Northeastern Nevada Museum hours, Mountain West Aviation's own hours, courtesy cars, drive times.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'elko', 'name': 'Elko, the Ruby Mountains & Basque Dining', 'state': 'Nevada', 'number': 391, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KEKO', 'nm': 1799, 'flight_time': '~12 hr 15 <small>min</small>', 'style': 'Car needed',
    'place': 'Elko, Nevada',
    'description': 'Fly into Elko, Nevada, for the Ruby Mountains and Lamoille Canyon, a family-style Basque dinner, the California Trail center and a downtown that still feels like the West. A 7,454-ft runway, an FBO and 100LL available 24/7.',
    'lede': 'Mountains, Basque dinners and the old California Trail.',
    'intro': 'Elko sits in the high desert of northeastern Nevada along Interstate 80, anchored by the Ruby Mountains. Its airport (KEKO) is one mile west of town, with a 7,454-ft runway and an FBO. The visitors authority lists hiking and wildflowers in Lamoille Canyon, heli-skiing in winter, a downtown mural walk, Basque dining and the rodeo, plus the California Trail Interpretive Center just west of town.',
    'pills': ['Outdoors', 'Scenic views', 'Dining'],
    'flight': {
        'title': 'A long runway, cold winters and an easy FBO.',
        'intro': 'KEKO has no control tower, and the field is at 5,140 ft. Runway 6/24 is 7,454 by 150 ft of grooved asphalt, with a MALSR on 24 and runway 24 designated the calm-wind runway; runway 12/30 is 3,015 by 60 ft. CTAF/UNICOM is 123.0 and the ASOS is 119.275. AirNav lists 100LL and Jet A, with 100LL available 24/7, and attendance 0500 to 2100. The FAA data was effective December 24, 2026.',
        'fbo': ['Mountain West Aviation', '815 Murray Way · 6 a.m. to 6 p.m. daily, after-hours call-outs at 775-934-4964 · UNICOM 122.7', '775-738-7123', None],
        'notes': ['AirNav lists this as a cold-temperature airport: apply altitude corrections at or below minus 25 C.',
                  'AirNav remarks mention bird activity near the airport from March through September.',
                  'The airport manager’s office is 775-777-7194.',
                  'Mountain West’s ForeFlight listing (Dec 2026) calls it the only full-service FBO at Elko Regional. It lists plane-side Jet A and 100LL service plus 100LL self-service, Wi-Fi, an Enterprise rental desk and a flight school. Ramp fees may be waived with a minimum fuel purchase, depending on aircraft size and landing weight. Call for current fuel prices.'],
        'around_title': 'You will want a car.',
        'around': 'Elko is spread along Idaho Street and Interstate 80, and the Ruby Mountains are a drive from town. The Western Folklife Center’s own visitor page lists Enterprise (775-738-2899), Hertz (775-738-3147) and Avis (775-738-4426) in Elko; confirm availability, especially during the Gathering.',
    },
    'stay': {
        'title': 'Highly rated chain hotels and one independent.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability, because Gathering week fills up.',
        'cards': [
            ('Marriott · 4.5 stars', 'TownePlace Suites by Marriott Elko', '2625 E Jennings Way, 775-738-9900. Google lists it at 4.5 stars from about 545 reviews. The visitors authority describes a 24-hour front desk, pool, gym and suites.', 'https://www.marriott.com/en-us/hotels/ekots-towneplace-suites-elko/overview/'),
            ('Hilton · 4.4 stars', 'Hampton Inn Elko', '674 Cimarron Way, 775-777-8181. Google lists it at 4.4 stars from about 720 reviews; the visitors authority calls it centrally located to the airport, shops and restaurants.', 'https://www.hilton.com/en/hotels/ekoelhx-hampton-elko/'),
            ('Hilton · 4.4 stars', 'Home2 Suites by Hilton Elko', '2572 E Jennings Way, 775-234-5354. Google lists it at 4.4 stars from about 427 reviews.', 'https://www.hilton.com/en/hotels/ekojwht-home2-suites-elko/'),
            ('Independent · 4.3 stars', 'Shutters Hotel Elko', '3650 Idaho St, 775-777-1200. Google lists it at 4.3 stars from about 593 reviews. Its own site says it was formerly a Hilton Garden Inn, and the visitors authority notes the Ruby Restaurant.', 'https://www.shuttershotelelko.com/'),
        ],
    },
    'eat': {
        'title': 'Basque family-style, breakfast and lunch, Mediterranean and Italian.',
        'intro': 'These four have the best Google ratings among Elko restaurants with a large number of reviews (December 2026). Confirm hours before you go.',
        'cards': [
            ('Basque · 4.6 stars', 'The Star Hotel Basque Dining', '246 W Silver St, 775-738-9925. A Basque family-style restaurant that opened in 1910, rated 4.6 from about 1,930 reviews. Travel Nevada lists Monday to Saturday, 11 a.m. to 9:30 p.m., closed Sundays and major holidays. It is a restaurant, not lodging.', 'http://www.elkostarhotel.com/'),
            ('Breakfast and lunch · 4.7 stars', 'McAdoo’s', '382 5th St, 775-777-2299. Google lists it at 4.7 stars from about 627 reviews. Open 7 a.m. to 3 p.m., per the owner’s check; confirm the days before you go.', None),
            ('Mediterranean · 4.7 stars', 'Odeh’s Mediterranean Restaurant', '282 11th St, 775-777-0847. Its site lists 11 a.m. to 9 p.m., Monday to Saturday, and closed Sundays. Google lists it at 4.7 stars from about 1,080 reviews.', 'https://odehsmediterraneanrestaurant.com/'),
            ('Italian · 4.5 stars', 'Luciano’s', '351 Silver St, 775-777-1808. Google lists it at 4.5 stars from about 766 reviews. Its site has the menu and reservation details.', 'http://www.lucianosnv.com/'),
        ],
    },
    'explore': {
        'title': 'The Ruby Mountains, the California Trail and a Western downtown.',
        'intro': 'Activities and museums are listed by the Elko Convention & Visitors Authority. Hours and road conditions change by season, so check before you go.',
        'items': [
            ('Ruby Mountains and Lamoille Canyon', 'The visitors authority describes the Ruby Mountains as the area’s anchor, with alpine hiking, wildflowers in Lamoille Canyon, scenic drives and winter sports including heli-skiing. Roads and conditions vary by season, so check before you drive up.', 'https://exploreelko.com/things-to-do/', 'Elko visitors authority'),
            ('California Trail Interpretive Center', 'At 1 Interpretive Center Way, Exit 292 on I-80, about 8 miles west of Elko. BLM lists it open Wednesday to Sunday, 8:30 a.m. to 5 p.m., with free admission, and closed Thanksgiving, Christmas and New Year’s Day; older notices show other schedules, so call 775-738-1849 to confirm.', 'https://www.blm.gov/visit/california-trail-center', 'BLM'),
            ('Downtown Elko', 'The visitors authority mentions a downtown mural walk, and the Star Hotel and the museums are all in the same few blocks. We did not verify the mural route, so ask at the visitors authority.', 'https://exploreelko.com/things-to-do/', 'Elko visitors authority'),
            ('Northeastern Nevada Museum', 'At 1515 Idaho St, with settler artifacts, a wildlife gallery and mastodon bones from nearby Spring Creek, per the visitors authority. We did not verify its hours.', 'https://exploreelko.com/things-to-do/museums/', 'Elko visitors authority'),
            ('Cowboy Arts & Gear Museum', 'At 542 Commercial St, in the old G.S. Garcia saddle shop, with leather stamping classes and silver engraving demonstrations. We did not verify its hours.', 'https://exploreelko.com/things-to-do/museums/', 'Elko visitors authority'),
            ('Western Folklife Center', 'At 501 Railroad St in the historic Pioneer Hotel building, with a gift shop and gallery. It also hosts the National Cowboy Poetry Gathering, listed for January 25 to 30, 2027; book lodging early if you go then.', 'https://www.westernfolklife.org/', 'Western Folklife Center'),
        ],
    },
    'events': {
        'url': 'https://exploreelko.com/', 'button': 'See Elko events',
        'cards': [
            ('Summer', 'Ruby Mountains wildflowers', 'The visitors authority describes wildflowers in Lamoille Canyon.'),
            ('Winter', 'Heli-skiing and cold weather', 'Elko is a cold-temperature airport; check weather and altitude corrections.'),
            ('January 25 to 30, 2027', 'National Cowboy Poetry Gathering', 'Listed by the Western Folklife Center. Book hotels and a rental car early.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Elko weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and dine Basque', [
                ('Morning', 'Land at KEKO and pick up a rental car.'),
                ('Afternoon', 'Downtown: the Northeastern Nevada Museum and the Western Folklife Center.'),
                ('Evening', 'Family-style dinner at The Star Hotel, Monday to Saturday.')]),
            ('SUNDAY', 'The California Trail and home', [
                ('Morning', 'The California Trail Interpretive Center, open Wednesday to Sunday, about 8 miles west on I-80, or a drive toward the Rubies if the weather is good.'),
                ('Afternoon', 'Fuel at Mountain West and fly home.')]),
        ],
    },
    'know': [
        ('Cold weather', 'AirNav marks KEKO a cold-temperature airport; apply altitude corrections.'),
        ('High field', 'The field is at 5,140 ft; summer density altitude matters.'),
        ('Busy weeks', 'Lodging fills for events such as the January Gathering; book early.'),
        ('Car needed', 'Elko, the Trail Center and the Rubies are all a drive apart.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Cowboy culture · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
