"""Generate docs/shreveport/index.html: Shreveport–Bossier City (KSHV).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Sci-Port's own site (hours, admission, phone); Shreveport-Bossier tourism
site (festival and casino names). Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026).
Not verified, so left out: Signature's own hours, festival dates, museum hours other than Sci-Port, courtesy cars, drive times.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'shreveport', 'name': 'Shreveport–Bossier City', 'state': 'Louisiana', 'number': 395, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KSHV', 'nm': 753, 'flight_time': '~5 hr 05 <small>min</small>', 'style': 'Car needed',
    'place': 'Shreveport, Louisiana',
    'description': 'A Red River weekend in northwest Louisiana: Sci-Port, riverfront casinos, Creole and seafood dinners and a towered airport with an 8,348-ft runway and a full-service FBO.',
    'lede': 'Red River dinners, a science center and a big runway.',
    'intro': 'Shreveport and its twin city Bossier City sit on the Red River in northwest Louisiana, about 750 nm from Myrtle Beach. Shreveport Regional (KSHV) is a towered airport four miles southwest of town, with an 8,348-ft runway and Signature Aviation on the field. The visitors bureau lists casinos, museums, a byway and a calendar of festivals, and the restaurants below have some of the best Google ratings in town.',
    'pills': ['Dining', 'History', 'Aviation museums'],
    'flight': {
        'title': 'A big towered airport with one FBO.',
        'intro': 'KSHV has a control tower: tower 121.4, ground 121.175, ATIS 128.45 and approach 119.9. Field elevation is 258 ft. Runway 14/32 is 8,348 by 200 ft of grooved asphalt and runway 6/24 is 7,003 by 150 ft. AirNav lists 100LL and Jet A, attendance continuous, and a landing fee only for commercial traffic. The FAA data was effective December 24, 2026.',
        'fbo': ['Signature Aviation', 'Full-service FBO, per AirNav', '318-524-8461', 'https://www.airnav.com/airport/KSHV'],
        'notes': ['AirNav’s remarks note bird activity near the airport and an airport notification service for arrivals; call 318-635-7873 or 800-973-2867 if you need it outside weekday business hours.',
                  'Call Signature about fuel prices, ramp fees, hours and courtesy cars; we did not verify its hours or services.'],
        'around_title': 'You will want a car.',
        'around': 'Downtown Shreveport and the Bossier City casinos are on opposite sides of the Red River from each other and from the airport. Ask Signature about a courtesy car, or plan on a rental car or a ride share.',
    },
    'stay': {
        'title': 'A downtown boutique hotel, casino resorts and an airport option.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
        'cards': [
            ('Downtown · 4.3 stars', 'The Remington Suite Hotel & Spa', '220 Travis St, 318-425-5000. Google lists it at 4.3 stars from about 545 reviews.', 'http://www.remingtonsuite.com/'),
            ('Near the airport · 4.4 stars', 'Clarion Pointe Shreveport Airport', '5204 Monkhouse Dr, 318-216-1762. Google lists it at 4.4 stars from about 176 reviews.', None),
            ('Casino resort · 4.2 stars', 'Horseshoe Bossier City', '711 Horseshoe Blvd, Bossier City, 800-895-0711. Google lists it at 4.2 stars from about 10,560 reviews.', 'https://www.caesars.com/horseshoe-bossier-city'),
            ('Casino resort · 4.2 stars', 'Margaritaville Resort Casino', '777 Margaritaville Way, Bossier City, 855-346-2489. Google lists it at 4.2 stars from about 14,260 reviews.', 'http://www.margaritavillebossiercity.com/'),
        ],
    },
    'eat': {
        'title': 'Seafood, Creole and a fine grill.',
        'intro': 'These have the best Google ratings among Shreveport–Bossier restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Creole · 4.8 stars', 'Papion’s Creole Bistreaux', '500 Texas St, Shreveport, 318-670-7724. Google lists it at 4.8 stars from about 520 reviews.', None),
            ('Seafood · 4.8 stars', 'The Port Seafood & Oyster Bar', 'Inside Horseshoe Bossier City, 711 Horseshoe Blvd, 800-895-0711. Google lists it at 4.8 stars from about 2,070 reviews.', 'https://www.caesars.com/horseshoe-bossier-city'),
            ('Fine grill · 4.6 stars', 'Gibbons Fine Grill', '1714 E 70th St, Shreveport, 318-848-7071. Google lists it at 4.6 stars from about 3,650 reviews.', 'https://www.gibbonsgrill.com/'),
            ('Lakeshore · 4.5 stars', 'Orlandeaux’s Café', '5301 S Lakeshore Dr, Shreveport, 318-688-7777. Google lists it at 4.5 stars from about 4,010 reviews.', 'https://orlandeauxs.com/'),
        ],
    },
    'explore': {
        'title': 'Sci-Port, the riverfront and the festivals.',
        'intro': 'Sci-Port’s hours are from its own site; the rest are from the Shreveport-Bossier visitors bureau, so check before you go.',
        'items': [
            ('Sci-Port Discovery Center', 'At 820 Clyde Fant Pkwy, 318-424-3466. Its site lists Wednesday to Friday 10 a.m. to 4 p.m., Saturday 9 to 5 and Sunday noon to 5, closed Monday and Tuesday, with holidays and special events able to change the schedule. General admission is $15 for ages 13 and up and $12 for ages 3 to 12, including the children’s museum, the planetarium and the permanent galleries.', 'https://sci-port.org/visitor-info/', 'Sci-Port'),
            ('Museums, galleries and historic places', 'The Shreveport-Bossier visitors bureau lists museums, galleries, historic places, a scenic byway called the Boom or Bust Byway and free things to do. We did not verify individual hours, so start with its listings.', 'https://www.visitshreveportbossier.org/things-to-do/', 'Shreveport-Bossier visitors bureau'),
            ('Riverfront casinos', 'The visitors bureau lists casinos on both sides of the Red River, including Horseshoe, Margaritaville, Sam’s Town, Boomtown and Bally’s. Casinos are 21 and over, and we did not verify amenities.', 'https://www.visitshreveportbossier.org/', 'Shreveport-Bossier visitors bureau'),
            ('Festivals', 'The visitors bureau’s calendar lists annual events such as Mudbug Madness, the Red River Revel and the State Fair of Louisiana. We did not verify 2027 dates.', 'https://www.visitshreveportbossier.org/', 'Shreveport-Bossier visitors bureau'),
        ],
    },
    'events': {
        'url': 'https://www.visitshreveportbossier.org/', 'button': 'See Shreveport-Bossier events',
        'cards': [
            ('Year round', 'Sci-Port', 'Open Wednesday to Sunday; check holidays.'),
            ('Spring to fall', 'Festivals', 'The visitors bureau lists Mudbug Madness, the Red River Revel and more; dates not verified.'),
            ('Fall', 'State Fair of Louisiana', 'Listed by the visitors bureau; confirm dates before you plan.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Shreveport weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and see the river', [
                ('Morning', 'Land at KSHV, fuel at Signature, pick up a car.'),
                ('Afternoon', 'Sci-Port, open until 5 on Saturday.'),
                ('Evening', 'Dinner at Papion’s Creole Bistreaux.')]),
            ('SUNDAY', 'Seafood and home', [
                ('Morning', 'Brunch, then a walk along the riverfront.'),
                ('Afternoon', 'Fuel up and fly home.')]),
        ],
    },
    'know': [
        ('Towered airport', 'Check NOTAMs and tower hours.'),
        ('Bird activity', 'AirNav notes bird activity near the airport.'),
        ('Two cities', 'Shreveport and Bossier City are on opposite sides of the Red River.'),
        ('Car needed', 'The riverfront, casinos and restaurants are spread out.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Food and the river · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
