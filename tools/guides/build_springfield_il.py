"""Generate docs/springfield-il/index.html: Springfield & Lincoln's Illinois (KSPI).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); the Abraham Lincoln Presidential Library and Museum's own site
(address, phone, hours, closures); NPS Lincoln Home pages (visitor center, free tour tickets, address); Carpenter Street Hotel, Obed & Isaac's,
Saputo's, Charlie Parker's Diner and Cozy Dog Drive In own sites; search listings for the DoubleTree and Inn at 835 (their own pages would not
open) and the Cozy Dog phone. Not verified, so left out: museum admission price, Lincoln Tomb and Old State Capitol hours, hotel phones and rates.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'springfield-il', 'name': 'Springfield & Lincoln’s Illinois', 'state': 'Illinois', 'number': 388, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KSPI', 'nm': 635, 'flight_time': '~4 hr 20 <small>min</small>', 'style': 'Car needed',
    'place': 'Springfield, Illinois',
    'description': 'A Lincoln history weekend: land at Abraham Lincoln Capital Airport, a towered Class C field with 8,000-ft runways, then visit the presidential library and museum, the Lincoln Home and a horseshoe sandwich.',
    'lede': 'Lincoln’s home, a presidential museum and a horseshoe.',
    'intro': 'Springfield is Abraham Lincoln’s home town, and Abraham Lincoln Capital Airport (KSPI) sits about 3 miles northwest of it with two long runways, a control tower and fuel. The Abraham Lincoln Presidential Library and Museum is downtown, and the Lincoln Home National Historic Site offers free tours, with free tour tickets. The food is a local story too: the Springfield horseshoe, and the original corn dog on a stick at the Cozy Dog Drive In.',
    'pills': ['History', 'Dining'],
    'flight': {
        'title': 'A towered Class C airport with two long runways.',
        'intro': 'KSPI has runway 4/22 at 8,001 by 150 ft of grooved concrete and runway 13/31 at 7,399 by 150 ft of grooved asphalt. Field elevation is 598 ft. AirNav lists 100LL and Jet A. The tower is listed 0600 to 2200 (121.3), ground is 121.9, ATIS 127.65 and St. Louis Approach 126.15; the airport is in Class C airspace. The FAA data was effective December 24, 2026.',
        'fbo': ['Stellar Aviation of Springfield', 'Fuel, parking, hangars, passenger terminal and maintenance, per AirNav · ASRI 131.425', '217-523-5080', 'https://www.airnav.com/airport/KSPI'],
        'notes': ['AirNav remarks say general aviation access to and parking on the airline ramp is prohibited. Park at the FBO.',
                  'When the tower is closed AirNav says the airport uses CTAF 121.3; runway lights are activated by CTAF. Check the Chart Supplement and NOTAMs for current hours.',
                  'Airport manager: 217-788-1080. AirNav lists no landing fee for general aviation, but confirm with the airport and the FBO.',
                  'Courtesy cars, rental cars and fuel prices change; call the FBO before you land.'],
        'around_title': 'You will want a car, at least for the airport leg.',
        'around': 'Downtown Springfield is about 3 miles southeast of the airport (Carpenter Street Hotel’s site says its hotel is 4 miles away). Ask Stellar about a courtesy car, a rental car or a taxi or ride share. Once downtown, the library and museum (212 N 6th St), the Lincoln Home (508 S 8th St) and several restaurants are all within the downtown area; check a map for walking distances.',
    },
    'stay': {
        'title': 'Downtown hotels, within reach of the Lincoln sites.',
        'intro': 'Carpenter Street Hotel is checked against its own site. The DoubleTree and the Inn at 835 are from travel listings because their own pages would not open. Confirm location, rates and parking before you book.',
        'cards': [
            ('Boutique · Downtown', 'Carpenter Street Hotel', 'At 525 N 6th St, 217-789-9100. Its site says it is about 1 mile from the Illinois State Capitol and 4 miles from the airport, near the Lincoln Home National Historic Site, with complimentary hot breakfast and a refrigerator and microwave in every room.', 'https://carpenterstreethotel.com/'),
            ('Hilton · Downtown', 'President Abraham Lincoln Springfield, a DoubleTree by Hilton', 'Listed at 701 E Adams St, which Hilton’s page and travel listings describe as downtown and a short walk from the presidential museum and library. Confirm details with the hotel.', 'https://www.hilton.com/en/hotels/spiasdt-president-abraham-lincoln-springfield/'),
            ('Boutique · Downtown', 'Inn at 835', 'A boutique hotel listed at 835 S 2nd St, about 0.3 mile from the presidential library per Expedia. Confirm the address and details with the hotel.', 'https://www.visitspringfieldillinois.com/'),
            ('Plan more', 'Visit Springfield', 'The local tourism site lists hotels, bed and breakfasts and rentals. We have not verified other properties.', 'https://www.visitspringfieldillinois.com/'),
        ],
    },
    'eat': {
        'title': 'A horseshoe, a corn dog and downtown Italian.',
        'intro': 'The Springfield horseshoe is the local dish: meat on toast, fries and cheese sauce. Check hours before you go.',
        'cards': [
            ('Diner · Horseshoe', 'Charlie Parker’s Diner', 'At 700 North St, 217-241-2104. Its site lists 7 a.m. to 2 p.m. Monday to Saturday and Sunday. It is known for horseshoes, per local guides.', 'http://charlieparkersdiner.com/'),
            ('Drive-in · Route 66', 'Cozy Dog Drive In', 'At 2935 S 6th St, 217-525-1992 per listings, where its site says the Cozy Dog is still located. It is billed as the home of the hot dog on a stick, open since the late 1940s.', 'https://www.cozydogdrivein.com/'),
            ('Brewery · Downtown', 'Obed & Isaac’s Restaurant and Brewery', 'At 500 S 6th St, (217) 522-3123. Its site lists a beer garden, bocce and brewery tours. It is a downtown brewery with a horseshoe on the menu, per local guides.', 'https://www.obedandisaacs.com/'),
            ('Italian · Downtown', 'Saputo’s', 'Listed at 801 E Monroe St, (217) 544-2523. Its site calls it Springfield’s first family of Italian cooking, founded in 1948 per listings.', 'https://www.saputos.com/'),
        ],
    },
    'explore': {
        'title': 'Lincoln’s museum, his home and his tomb.',
        'intro': 'The library and museum and the Lincoln Home are the two anchors. Give each a half day at most.',
        'items': [
            ('Abraham Lincoln Presidential Library and Museum', 'At 212 N 6th St, 217-558-8844. Its site lists the museum open 9 a.m. to 5 p.m. daily, with last tickets sold at 4 p.m., and closed on New Year’s Day, Thanksgiving and Christmas. The library reading room at 112 N 6th St is open weekdays, 9 to 4:30, and closed on state and federal holidays. Admission prices were not shown on the page we read; check the site before you go.', 'https://presidentlincoln.illinois.gov/', 'Presidential Library and Museum'),
            ('Lincoln Home National Historic Site', 'At 508 S 8th St, 217-492-4241. The visitor center is open 9 a.m. to 5 p.m. The NPS says there is no fee to visit or tour the home, but the only way inside is a guided tour with a free ticket, which you get at the visitor center on the day of your visit. The park does not take cash.', 'https://www.nps.gov/liho/planyourvisit/hours.htm', 'National Park Service'),
            ('Lincoln’s Tomb', 'Lincoln’s tomb and monument are at Oak Ridge Cemetery, north of downtown, which is where our photo was taken. We did not verify hours or access, so check before you go.', 'https://www.visitspringfieldillinois.com/', 'Visit Springfield'),
        ],
    },
    'events': {
        'url': 'https://presidentlincoln.illinois.gov/', 'button': 'Plan your museum visit',
        'cards': [
            ('Daily', 'Museum open daily', 'The Lincoln museum lists 9 a.m. to 5 p.m. daily, with last tickets at 4 p.m.'),
            ('Day of visit', 'Lincoln Home tickets', 'Free tickets for Lincoln Home tours are available at the visitor center on the day of your visit; arrive early in busy seasons.'),
            ('Winter', 'Ice and snow', 'Illinois winters can bring ice and snow; check the forecast before you fly.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Springfield weekend. No bookings or availability confirmed; check hours first.',
        'days': [
            ('SATURDAY', 'Fly in and visit the Lincoln sites', [
                ('Morning', 'Land at KSPI, fuel at Stellar and pick up a car.'),
                ('Midday', 'Pick up free Lincoln Home tour tickets at the visitor center, then lunch.'),
                ('Afternoon', 'The Presidential Library and Museum; last tickets at 4 p.m.'),
                ('Evening', 'Dinner downtown at Saputo’s or Obed & Isaac’s.')]),
            ('SUNDAY', 'A horseshoe and home', [
                ('Morning', 'Breakfast at Charlie Parker’s Diner, then Oak Ridge Cemetery.'),
                ('Afternoon', 'A Cozy Dog on the way to the airport, then fly home.')]),
        ],
    },
    'know': [
        ('Class C airspace', 'KSPI is in Class C airspace with a tower listed 0600 to 2200.'),
        ('Airline ramp', 'General aviation parking on the airline ramp is prohibited; use the FBO.'),
        ('Free tickets', 'Lincoln Home tour tickets are free but must be picked up at the visitor center on the day.'),
        ('Car helpful', 'The airport is about 3 to 4 miles from downtown hotels.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
