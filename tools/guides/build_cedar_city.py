"""Generate docs/cedar-city/index.html: Cedar City, Cedar Breaks & the Utah Shakespeare Festival (KCDC).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Cedar Breaks National Monument (NPS) pages; the Utah Shakespeare
Festival's own site and its community partners page (lodging names, addresses, phones); Big Yellow Inn and Milt's Stage Stop own sites;
Visit Cedar City's downtown restaurant guide and Visit Utah's restaurant article (restaurants, addresses). Not verified, so left out:
2027 festival dates and plays, hotel rates and distances to the airport, restaurant hours other than Milt's, and the FBO's own page.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'cedar-city', 'name': 'Cedar City, Cedar Breaks & the Shakespeare Festival', 'state': 'Utah', 'number': 387, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KCDC', 'nm': 1674, 'flight_time': '~11 hr 25 <small>min</small>', 'style': 'Car needed',
    'place': 'Cedar City, Utah',
    'description': 'A southwest Utah weekend: land at Cedar City Regional with an 8,653-ft runway and 24-hour self-serve avgas, then see a play at the Utah Shakespeare Festival, drive up to Cedar Breaks and walk historic Main Street.',
    'lede': 'Theater downtown, red-rock cliffs up the mountain.',
    'intro': 'Cedar City Regional (KCDC) is an untowered airport at 5,622 ft with an 8,653-ft runway, 100LL and Jet A, and one FBO. The town hosts the Utah Shakespeare Festival, has a walkable historic downtown, and sits below Cedar Breaks National Monument and Brian Head, with Zion’s Kolob Canyons entrance within a short drive.',
    'pills': ['Scenic views', 'Dining', 'History'],
    'flight': {
        'title': 'A long runway at altitude, with one FBO.',
        'intro': 'KCDC has no control tower. Runway 2/20 is 8,653 by 150 ft of grooved asphalt, with PAPIs, and runway 8/26 is 4,822 by 60 ft. Field elevation is 5,622 ft, so density altitude matters. CTAF/UNICOM is 123.0 and the ASOS is 119.025. AirNav lists 100LL and Jet A, with 100LL self-serve by credit card 24 hours. The FAA data was effective December 24, 2026.',
        'fbo': ['GateOne Cedar City (formerly Sphere One)', 'Airport management, fuel and ground handling, per AirNav · CTAF 123.0', '435-586-4504', 'https://www.airnav.com/airport/KCDC'],
        'notes': ['AirNav lists the FBO attended in daylight hours, with after-hours service at 435-586-4504. Airport manager: 435-867-9408.',
                  'AirNav remarks recommend circling over the airport for altitude before departing eastbound, because terrain rises fast and density altitude is high; turbulence is likely near the mountains and passes.',
                  'AirNav lists a left-hand pattern for runway 2 and a right-hand pattern for runway 20 for non-helicopter traffic, and says general aviation aircraft are not permitted on the airline ramp.',
                  'Fuel prices, courtesy cars and hours change often; call the FBO.'],
        'around_title': 'You will want a car.',
        'around': 'The airport is about 2 miles northwest of town. Cedar Breaks, Brian Head, Kolob Canyons and Zion are all drives, and the Cedar Breaks road is closed by snow part of the year. Ask the FBO about a courtesy car, a rental car, or a taxi or ride share. Downtown, a Main Street and Center Street stroll is walkable once you are there.',
    },
    'stay': {
        'title': 'Downtown inns and the festival’s partner hotels.',
        'intro': 'Big Yellow Inn is checked against its own site. The hotels are the Utah Shakespeare Festival’s lodging partners, with addresses and phones from its community partners page. Confirm rates and parking before you book.',
        'cards': [
            ('Bed & breakfast · Near Main Street', 'Big Yellow Inn', 'At 234 South 300 West, 435-586-0960. Its site lists 12 rooms with private baths, a full breakfast and eight fireplaces, one block from the Shakespeare Festival, with Historic Main Street and dining within walking distance.', 'https://www.bigyellowinn.com/'),
            ('Downtown · Hampton', 'Hampton Inn & Suites Cedar City', 'At 60 S Main St, (435) 691-6100. The festival’s partner page puts it in the center of downtown’s Historic District, a couple of blocks from the festival, with an indoor pool and fitness center.', 'https://www.bard.org/community-partners/'),
            ('Near downtown · Best Western', 'Best Western Plus Cedar City', 'At 50 W 200 N, (435) 586-1234. The festival’s partner page lists complimentary breakfast, an outdoor fire pit and a fitness center, minutes from the festival grounds.', 'https://www.bard.org/community-partners/'),
            ('Off I-15 · Marriott', 'Courtyard by Marriott Cedar City', 'At 1294 S Interstate Dr, 435-867-7300. Per the festival’s partner page: a bistro, a heated indoor pool and whirlpool, a 24-hour fitness center and fire pits. It is farther from downtown than the first three.', 'https://www.bard.org/community-partners/'),
            ('Plan more', 'Visit Cedar City', 'The local tourism site lists hotels, inns, lodges and vacation rentals. We have not verified other properties.', 'https://www.visitcedarcity.com/'),
        ],
    },
    'eat': {
        'title': 'Downtown on Main and University, and a log cabin in the canyon.',
        'intro': 'Downtown restaurants fill before festival shows, so book or eat early. Check hours before you go.',
        'cards': [
            ('Wood-fired pizza · Downtown', 'Centro Woodfired Pizzeria', 'At 50 W University Blvd (listings also show Center St), per Visit Cedar City, which calls it a favorite for locals and visitors and notes large portions.', 'https://www.centropizzeria.com/'),
            ('Craft kitchen · Downtown', 'The Pub Craft Kitchen', 'At 86 W University Blvd (also listed as Center St). Formerly The Pastry Pub, established in 1999 and renamed after new ownership in 2021; burgers, pasta, salads and handcrafted cocktails, per Visit Cedar City and Visit Utah.', 'https://www.thepubcedarcity.com/'),
            ('Café · Main Street', 'The French Spot Cafe', 'At 18 S Main St. Visit Cedar City and Visit Utah list French pastries, croissants, macarons and coffee, from a pastry chef trained in Lyon.', 'https://www.thefrenchspotcafe.com/'),
            ('Steak and seafood · Canyon', 'Milt’s Stage Stop', 'A log-cabin steakhouse since 1956, about a 10-minute drive from Cedar City, 435-586-9344. Its site lists steaks, prime rib, seafood and a salad bar, open daily 5 to 9 p.m.', 'https://www.miltsstagestop.com/'),
            ('Plan more', 'Downtown restaurants', 'Visit Cedar City’s downtown guide also lists coffee, Mexican food and dessert spots.', 'https://visitcedarcity.com/downtown-restaurants'),
        ],
    },
    'explore': {
        'title': 'Theater, Cedar Breaks and downtown.',
        'intro': 'The festival and the monument are both seasonal, so check dates first.',
        'items': [
            ('Utah Shakespeare Festival', 'A professional theatre at Southern Utah University. The festival’s site shows a summer-to-fall calendar of plays, ticket line 800-752-9849 (800-PLAYTIX), and activities such as the Greenshow and backstage tours. The dates and plays we saw on its site may be a past season, so check the current schedule before you plan around a show.', 'https://www.bard.org/', 'Utah Shakespeare Festival'),
            ('Cedar Breaks National Monument', 'A high-elevation amphitheater of red cliffs above Cedar City. The park says it is open year-round but access varies: Highway 148 through the monument closes for snow, on average from mid-November to mid-May, and snow typically lasts into late May or early June. A standard entrance pass is $15 to $25 (the park does not take cash). Park phone: (435) 986-7120. Big Yellow Inn’s site puts Cedar Breaks and Brian Head about 40 minutes from town.', 'https://www.nps.gov/cebr/planyourvisit/conditions.htm', 'National Park Service'),
            ('Historic downtown', 'Main Street and University Boulevard have the restaurants, cafés and shops listed above, within walking distance of the inns.', 'https://www.visitcedarcity.com/', 'Visit Cedar City'),
            ('Zion’s Kolob Canyons and beyond', 'Big Yellow Inn’s site says Cedar City is about 20 minutes from the Kolob Canyons entrance to Zion National Park, an hour from the main Zion Canyon entrance and about 90 minutes from Bryce Canyon. Confirm drive times and road conditions.', 'https://www.bigyellowinn.com/', 'Big Yellow Inn'),
        ],
    },
    'events': {
        'url': 'https://www.bard.org/', 'button': 'See the festival calendar',
        'cards': [
            ('Summer to fall', 'Utah Shakespeare Festival', 'Plays run in a summer-to-fall season; check the festival’s calendar and book rooms and tickets early.'),
            ('Mid-May to mid-November', 'Cedar Breaks road', 'Highway 148 through the monument is typically open from mid-May to mid-November, depending on snow.'),
            ('Winter', 'Brian Head skiing', 'Brian Head is the nearby ski resort; winter flying means ice and snow, so check conditions.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Cedar City weekend. No bookings or availability confirmed; check dates and hours first.',
        'days': [
            ('SATURDAY', 'Fly in and walk downtown', [
                ('Morning', 'Land at KCDC, fuel and pick up a car.'),
                ('Midday', 'Lunch on Main Street at the French Spot or Centro.'),
                ('Afternoon', 'Check in, then drive up to Cedar Breaks if the road is open.'),
                ('Evening', 'Dinner, then a play at the festival in season.')]),
            ('SUNDAY', 'Canyon dinner or Kolob, then home', [
                ('Morning', 'Breakfast at the inn, then Kolob Canyons or more downtown.'),
                ('Afternoon', 'Fuel, circle for altitude and fly home.')]),
        ],
    },
    'know': [
        ('Density altitude', 'The field is at 5,622 ft; AirNav recommends circling for altitude before departing eastbound.'),
        ('Seasonal roads', 'Highway 148 through Cedar Breaks closes for snow, on average mid-November to mid-May.'),
        ('Car needed', 'Cedar Breaks, Brian Head and Zion’s Kolob Canyons are all drives from the airport.'),
        ('Book early', 'Rooms and downtown tables fill in festival season.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Theater and scenery · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
