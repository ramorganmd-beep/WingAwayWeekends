"""Generate docs/cheyenne/index.html: Cheyenne, Frontier Days & the Old West (KCYS).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Visit Cheyenne (Frontier Days 2027 dates); the Old West Museum's and the
Cheyenne Depot Museum's own sites (hours, rates, phones). Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026).
Legend AeroServe details are from its ForeFlight listing (Dec 2026). Not verified, so left out: restaurant hours, drive times.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'cheyenne', 'name': 'Cheyenne, Frontier Days & the Old West', 'state': 'Wyoming', 'number': 393, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KCYS', 'nm': 1307, 'flight_time': '~8 hr 55 <small>min</small>', 'style': 'Car needed',
    'place': 'Cheyenne, Wyoming',
    'description': 'A towered, easy-to-reach Wyoming weekend: the Cheyenne Frontier Days Old West Museum, the 1886 Union Pacific Depot, the State Capitol and, in late July, the world’s largest outdoor rodeo, with a 9,270-ft runway and an FBO on the field.',
    'lede': 'Cowboys, trains and a capital city, with a big runway.',
    'intro': 'Cheyenne is Wyoming’s capital, a railroad town on the high plains. Cheyenne Regional (KCYS) is a towered Class D airport one mile north of town, with a 9,270-ft concrete runway and Legend AeroServe on the field. The Cheyenne Frontier Days Old West Museum and the Cheyenne Depot Museum are both open year round, and Cheyenne Frontier Days returns July 23 to August 1, 2027, per Visit Cheyenne.',
    'pills': ['History', 'Dining', 'Aviation museums'],
    'flight': {
        'title': 'A towered field with room to spare.',
        'intro': 'KCYS has a control tower: tower 118.7, ground 121.9, approach and departure 124.55, all listed 0600 to 2200, with ATIS 134.425. Field elevation is 6,160 ft. Runway 9/27 is 9,270 by 150 ft of grooved concrete with a MALSR on 27, and runway 13/31 is 6,690 by 150 ft. AirNav lists 100LL, Jet A and Jet A-1, after-hours fuel by calling 307-634-7079, a tiedown fee and no landing fee. The FAA data was effective December 24, 2026.',
        'fbo': ['Legend AeroServe', '3913 Evans Ave · 6 a.m. to 10 p.m. daily · after-hours fuel by phone', '307-634-7079', 'https://www.airnav.com/airport/KCYS'],
        'notes': ['AirNav’s remarks tell pilots to avoid F.E. Warren Air Force Base at all times; it is close to Cheyenne.',
                  'KCYS is also home to the Wyoming Air National Guard. AirNav notes that parking on the military ramp needs prior permission.',
                  'Expect heavy fly-in traffic and high demand for parking around Frontier Days; call the FBO early.',
                  'Legend AeroServe’s ForeFlight listing (Dec 2026) shows Avfuel contract fuel, GPU and air start, Type I and IV deicing up to a Boeing 737, a heated hangar, tiedowns, lavatory service, airstairs, baggage handling, charter, an executive conference room, crew cars, and Hertz, Avis and Enterprise rentals. It says facility fees are waived with a fuel purchase and the GPU is discounted with fuel. Call for current fuel prices.'],
        'around_title': 'You will want a car.',
        'around': 'Downtown Cheyenne and the museums are a few miles south of the airport. Legend AeroServe lists crew cars and on-site Hertz, Avis and Enterprise rentals; ask about availability, especially during Frontier Days.',
    },
    'stay': {
        'title': 'Highly rated chain hotels, plus a big resort.',
        'intro': 'Ratings and addresses are from Google listings in December 2026. Frontier Days fills the whole town, so book early if you go in July.',
        'cards': [
            ('Choice · 4.5 stars', 'Comfort Inn & Suites', '201 W Fox Farm Rd, 307-514-6051. Google lists it at 4.5 stars from about 918 reviews.', 'https://www.choicehotels.com/wyoming/cheyenne'),
            ('Best Western · 4.4 stars', 'Best Western Plus Frontier Inn', '8101 Hutchins Dr, 307-638-8891. Google lists it at 4.4 stars from about 1,190 reviews.', None),
            ('Resort · 4.2 stars', 'Little America Hotel & Resort', '2800 W Lincolnway, 307-775-8400. Google lists it at 4.2 stars from about 4,420 reviews.', 'https://cheyenne.littleamerica.com/'),
            ('Marriott · 4.2 stars', 'Fairfield by Marriott Inn & Suites Cheyenne Southwest/Downtown Area', '1820 W Lincolnway, 307-634-0401. Google lists it at 4.2 stars from about 684 reviews.', None),
        ],
    },
    'eat': {
        'title': 'Brewery, Indian, Italian and a downtown favorite.',
        'intro': 'These have the best Google ratings among Cheyenne restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Indian · 4.8 stars', 'Spice Zone Indian Restaurant', '600 W 19th St, 307-514-0147. Google lists it at 4.8 stars from about 410 reviews.', 'https://spicezonewy.com/'),
            ('Brewery · 4.8 stars', 'Blue Raven Brewery', '209 E 18th St, 307-369-1978. Google lists it at 4.8 stars from about 261 reviews.', 'http://www.blueravenbrewery.com/'),
            ('Italian · 4.7 stars', 'L’Osteria Mondello', '1507 Stillwater Ave, Ste D, 307-778-6068. Google lists it as Sicilian and New York Italian, rated 4.7 stars from about 1,060 reviews.', None),
            ('Downtown · 4.6 stars', '2 Doors Down', '118 E 17th St, 307-634-6008. Google lists it at 4.6 stars from about 3,130 reviews.', 'http://www.2doorsdown.net/'),
        ],
    },
    'explore': {
        'title': 'The Old West Museum, the Depot and Frontier Days.',
        'intro': 'Hours and rates are from each museum’s own site in December 2026; check before you go.',
        'items': [
            ('Cheyenne Frontier Days Old West Museum', 'Open daily, 9 a.m. to 5 p.m., with extended hours of 8 a.m. to 7 p.m. during Frontier Days. General admission is $15, ages 12 to 17 are $10, and children 11 and under are free. Phone (307) 778-7290.', 'https://www.oldwestmuseum.org/', 'Old West Museum'),
            ('Cheyenne Depot Museum', 'At 121 West 15th St, 307-632-3905, in the 1886 Union Pacific depot, a National Historic Landmark. Hours are Monday to Friday 9 to 5, Saturday 9 to 3 and Sunday 11 to 3, with extended hours during Frontier Days. It closes Christmas Eve, Christmas Day, New Year’s Eve and New Year’s Day. Admission is $10 for adults, $9 for ages 60 and over, military and AAA, $5 for ages 13 to 18, and free for ages 12 and under.', 'https://www.cheyennedepotmuseum.org/', 'Cheyenne Depot Museum'),
            ('Cheyenne Frontier Days', 'Visit Cheyenne lists the 131st Cheyenne Frontier Days for July 23 to August 1, 2027: the world’s largest outdoor rodeo and Western celebration, with parades, free pancake breakfasts and carnival food. Book lodging, a car and FBO parking early; the Frontier Nights concerts are ticketed separately.', 'https://www.cheyenne.org/events/cheyenne-frontier-days/', 'Visit Cheyenne'),
            ('Downtown and the Capitol', 'Downtown Cheyenne, the Wyoming State Capitol and the depot are all within a few blocks. We did not verify Capitol tour hours; check before you go.', 'https://www.cheyenne.org/', 'Visit Cheyenne'),
        ],
    },
    'events': {
        'url': 'https://www.cheyenne.org/events/cheyenne-frontier-days/', 'button': 'See Frontier Days',
        'cards': [
            ('July 23 to August 1, 2027', 'Cheyenne Frontier Days', 'Per Visit Cheyenne. Expect crowds, high prices and full hotels.'),
            ('Year round', 'Museums', 'The Old West Museum and the Depot are open all year.'),
            ('Winter', 'Cold and wind', 'Cheyenne is windy; check the winds and your crosswind limits.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Cheyenne weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and see the depot', [
                ('Morning', 'Land at KCYS, fuel at Legend AeroServe, pick up a car.'),
                ('Afternoon', 'The Cheyenne Depot Museum, open Saturday 9 to 3.'),
                ('Evening', 'Dinner downtown.')]),
            ('SUNDAY', 'The Old West', [
                ('Morning', 'The Old West Museum, open daily.'),
                ('Afternoon', 'Fuel up and fly home.')]),
        ],
    },
    'know': [
        ('Towered airport', 'Tower hours are 0600 to 2200; check NOTAMs and plan around them.'),
        ('Frontier Days', 'July 23 to August 1, 2027: book early and expect crowds.'),
        ('F.E. Warren AFB', 'AirNav says to avoid the base at all times.'),
        ('Car needed', 'Downtown and the museums are a few miles from the field.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and rodeo · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
