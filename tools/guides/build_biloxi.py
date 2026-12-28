"""Generate docs/biloxi/index.html: Biloxi & the Gulf Coast (KGPT).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Million Air phone from airport directories; the Ohr-O'Keefe Museum and the
Maritime & Seafood Industry Museum sites (hours, admission) as reported in search results. Hotel and restaurant ratings, addresses and phones come from
Google Places listings (Dec 2026). Not verified, so left out: Million Air hours and services, restaurant hours, courtesy cars, drive times, lighthouse hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'biloxi', 'name': 'Biloxi & the Gulf Coast', 'state': 'Mississippi', 'number': 400, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KGPT', 'nm': 552, 'flight_time': '~3 hr 45 <small>min</small>', 'style': 'Car needed',
    'place': 'Biloxi, Mississippi',
    'description': 'Oysters, beachfront casino resorts, two museums and the Gulf of Mexico: fly into Gulfport-Biloxi, a towered airport with a 9,002-ft runway and a Million Air FBO, about a quarter-hour drive from Biloxi.',
    'lede': 'Oysters, casino resorts and the Gulf of Mexico.',
    'intro': 'Biloxi is the heart of Mississippi’s Gulf Coast, about 550 nm from Myrtle Beach and a shorter flight than most of our Louisiana guides. Gulfport-Biloxi International (KGPT) is a towered airport with a 9,002-ft runway, an ILS and a Million Air FBO. The beachfront has casino resorts, and the Ohr-O’Keefe Museum and the Maritime & Seafood Industry Museum are in town.',
    'pills': ['Beach', 'Dining', 'Stays'],
    'flight': {
        'title': 'A big runway with a Million Air.',
        'intro': 'KGPT has a control tower: tower 123.7 and ground 120.4, both listed 0600 to 2300, with ATIS 119.45 and Gulfport Approach 124.6. Field elevation is about 19 ft. Runway 14/32 is 9,002 by 150 ft of asphalt and concrete, grooved, with an ILS at both ends; runway 18/36 is 4,935 by 150 ft of grooved asphalt. AirNav lists 100LL, Jet A and Jet A+, attendance continuous, and airframe and powerplant service. The FAA data was effective December 24, 2026.',
        'fbo': ['Million Air Gulfport-Biloxi', 'Full-service FBO, per airport directories', '228-701-0400', 'https://www.airnav.com/airport/KGPT'],
        'notes': ['AirNav notes low-flying fish-spotter aircraft along the shoreline between Pascagoula and Gulfport from sunrise to sunset.',
                  'The field has Air National Guard operations; AirNav says customs and immigration need 48-hour prior permission.',
                  'The airport authority’s number is 228-863-5951.',
                  'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify them.'],
        'around_title': 'You will want a car.',
        'around': 'Biloxi’s beachfront is about a quarter-hour drive east of the airport on the coast. Ask Million Air about a courtesy car, or plan on a rental car or a ride share.',
    },
    'stay': {
        'title': 'Beachfront casino resorts and a quieter option.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
        'cards': [
            ('Casino resort · 4.5 stars', 'Beau Rivage Resort & Casino', '875 Beach Blvd, 228-386-7111. Google lists it at 4.5 stars from about 26,570 reviews.', 'https://beaurivage.mgmresorts.com/'),
            ('Beach · 4.4 stars', 'South Beach Biloxi Hotel & Suites', '1735 Beach Blvd, 228-388-2627. Google lists it at 4.4 stars from about 1,110 reviews.', 'http://www.sbbiloxihotel.com/'),
            ('Hyatt · 4.3 stars', 'Hyatt Place Biloxi', '1150 Beach Blvd, 228-206-0950. Google lists it at 4.3 stars from about 1,410 reviews.', None),
            ('Casino resort · 4.3 stars', 'Hard Rock Hotel & Casino Biloxi', '777 Beach Blvd, 228-276-7625. Google lists it at 4.3 stars from about 21,900 reviews.', 'http://www.hrhcbiloxi.com/'),
        ],
    },
    'eat': {
        'title': 'Oysters, seafood and a beachfront classic.',
        'intro': 'These have the best Google ratings among Biloxi restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Oysters · 4.7 stars', 'Half Shell Oyster House', '125 Lameuse St, 228-432-5050. Google lists it at 4.7 stars from about 5,040 reviews.', 'http://halfshelloysterhouse.com/biloxi'),
            ('Local · 4.8 stars', 'One Thirty One on Lameuse', '131 Lameuse St, Unit B, 228-207-1689. Google lists it at 4.8 stars from about 1,100 reviews.', 'http://www.onethirtyonelameuse.com/'),
            ('Beachfront · 4.6 stars', 'White Pillars Restaurant and Lounge', '1696 Beach Blvd, 228-207-0885. Google lists it at 4.6 stars from about 860 reviews.', 'http://biloxiwhitepillars.com/'),
            ('Beach bar · 4.8 stars', 'Shaggy’s Biloxi Beach', '1763 Beach Blvd, 228-432-5005. Google lists it at 4.8 stars from about 36,430 reviews.', 'https://shaggys.com/'),
        ],
    },
    'explore': {
        'title': 'Art, seafood history and the beach.',
        'intro': 'Hours and rates are from each museum’s site as reported in December 2026; check before you go.',
        'items': [
            ('Ohr-O’Keefe Museum of Art', 'The museum’s site lists Tuesday to Saturday, 10 a.m. to 5 p.m., last admission 4:15, closed Sunday and some holidays. Adults $12, seniors 60 and over $10, students 6 to 17 $6, under 6 free.', 'https://georgeohr.org/visit/', 'Ohr-O’Keefe'),
            ('Maritime & Seafood Industry Museum', 'At 115 First Street. The museum’s site lists Monday to Saturday 9 to 4:30 and Sunday noon to 4, though another listing says it is closed on Sundays from December through February. Adults $10, seniors $8, students 5 to 15 $6, under 5 free.', 'https://www.maritimemuseum.org/', 'Maritime museum'),
            ('The beach and the casinos', 'Highway 90 follows the Gulf beachfront, with the casino resorts above. Casinos are 21 and over.', 'https://www.biloxi.ms.us/visitor-info/', 'City of Biloxi visitor info'),
            ('Biloxi Lighthouse', 'A coastal landmark listed on the area’s attractions pass; we did not verify its hours or admission.', 'https://www.biloxi.ms.us/visitor-info/', 'City of Biloxi visitor info'),
        ],
    },
    'events': {
        'url': 'https://www.biloxi.ms.us/visitor-info/', 'button': 'See Biloxi visitor info',
        'cards': [
            ('Year round', 'Museums and beach', 'The museums are open year round; check each one’s holidays.'),
            ('Late spring to fall', 'Beach weather', 'Warm water and long days; storms are likely in hurricane season.'),
            ('Winter', 'Mild escape', 'Milder than Myrtle Beach, though some beachfront spots keep short hours.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Biloxi weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and eat oysters', [
                ('Morning', 'Land at KGPT, fuel at Million Air, drive east to Biloxi.'),
                ('Afternoon', 'The Ohr-O’Keefe Museum, open until 5 on Saturday.'),
                ('Evening', 'Dinner at Half Shell Oyster House.')]),
            ('SUNDAY', 'The beach and home', [
                ('Morning', 'A walk on the beach, then the Maritime & Seafood Industry Museum.'),
                ('Afternoon', 'Fuel up and fly home.')]),
        ],
    },
    'know': [
        ('Towered airport', 'Tower hours are listed 0600 to 2300; check NOTAMs.'),
        ('Fish spotters', 'Low-flying spotter aircraft work the shoreline by day.'),
        ('Customs', 'AirNav lists a 48-hour prior-permission requirement.'),
        ('Car needed', 'Biloxi is a drive from the airport.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Beach and seafood · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
