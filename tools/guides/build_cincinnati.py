"""Generate docs/cincinnati/index.html: Cincinnati from Lunken Field (KLUK).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Cincinnati Museum Center, National Underground Railroad Freedom Center
and Findlay Market's own visit pages; city/news reports on the Lunken terminal redevelopment. Not verified, so left out: named hotels and
restaurants beyond those below, rental car or courtesy car details, FBO websites (one listed domain is parked), Reds and zoo schedules.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'cincinnati', 'name': 'Cincinnati', 'state': 'Ohio', 'number': 384, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KLUK', 'nm': 420, 'flight_time': '~2 hr 51 <small>min</small>', 'style': 'Car needed',
    'place': 'Cincinnati, Ohio',
    'description': 'A city weekend by Ohio River: land at Lunken Field, a towered airport about three miles from downtown Cincinnati, then see Union Terminal and the Cincinnati Museum Center, the National Underground Railroad Freedom Center and Findlay Market.',
    'lede': 'A towered city airport about three miles from downtown.',
    'intro': 'Lunken Field (KLUK) is a towered city airport about three miles southeast of Cincinnati, with a 6,101-ft runway, 100LL and Jet A, and two FBOs. From it you can reach Union Terminal, home of the Cincinnati Museum Center, the National Underground Railroad Freedom Center on the riverfront and the historic Findlay Market, without the airline traffic of the big airport.',
    'pills': ['History', 'City', 'Museums'],
    'flight': {
        'title': 'A city airport close to downtown.',
        'intro': 'KLUK has a control tower and two runways: 3/21, 6,101 by 150 ft of grooved asphalt in excellent condition, and 7/25, 5,127 by 100 ft in fair condition. Field elevation is 482 ft. AirNav lists 100LL and Jet A and a landing fee. AirNav lists tower and ground hours of 0700 to 2300 local, with a CTAF of 118.7 when the tower is closed. The data was effective December 24, 2026.',
        'fbos': [['ASRI / Waypoint Aviation', 'Lunken Field, Cincinnati, OH', '513-740-8990', 'https://www.airnav.com/airport/KLUK'],
                 ['Signature Aviation', 'Lunken Field, Cincinnati, OH', '513-871-8600', 'https://www.airnav.com/airport/KLUK']],
        'notes': ['AirNav lists fuel, parking and hangars at both, and a passenger terminal and lounge at Signature. Prices change, so we do not list them.',
                  'The first FBO’s AirNav listing says it has operated from a new location since 2024, offers its signature Graeter’s Ice Cream and was opening a new hangar in late 2026.',
                  'AirNav lists a landing fee. Ask the FBO what it is for your aircraft.',
                  'AirNav remarks mention deer and birds on and near the airport, so brief the arrival and departure.'],
        'around_title': 'A car makes the weekend easy.',
        'around': 'Downtown Cincinnati is about three miles from the field, according to AirNav. Ask the FBO about a courtesy car, and about a rental car, taxi or ride share. We could not confirm any of these.',
    },
    'stay': {
        'title': 'An art hotel, the riverfront or the campus.',
        'intro': 'Two of these are downtown; the Graduate is on the University of Cincinnati campus, about three miles north of downtown, per a venue listing. The Lunken terminal is being rebuilt as a hotel, which the city expects to finish by the end of 2027, so do not count on it yet. Confirm rates and parking.',
        'cards': [
            ('Art hotel · Downtown', '21c Museum Hotel Cincinnati', 'A museum hotel at 609 Walnut St, (513) 578-6600, in the historic Metropole building. Its site says the contemporary art museum inside is open round the clock and free.', 'https://www.21cmuseumhotels.com/cincinnati/'),
            ('Riverfront · The Banks', 'AC Hotel by Marriott Cincinnati at The Banks', 'An AC Hotel at 135 Joe Nuxhall Way, per Marriott’s listing, on the riverfront near the Freedom Center. Marriott’s own page would not load for us, so confirm amenities, parking and rates there.', 'https://www.marriott.com/en-us/hotels/cvgbc-ac-hotel-cincinnati-at-the-banks/overview/'),
            ('University of Cincinnati · Hilton', 'Graduate Cincinnati', 'A Graduate by Hilton at 151 Goodman Dr on the University of Cincinnati campus, per Hilton’s listing. It is not downtown, so check the drive from your plans. Its own page blocked us, so confirm details there.', 'https://www.hilton.com/en/hotels/cvggcgu-graduate-cincinnati/'),
            ('Plan your stay', 'Visit Cincinnati', 'The local tourism site lists hotels, neighborhoods, restaurants and events. We have not verified specific properties.', 'https://www.visitcincy.com/'),
            ('Coming', 'Lunken terminal hotel', 'The city says the former terminal will become a hotel and restaurant. The terminal is closed now; check the city’s announcement for news.', 'https://www.cincinnati-oh.gov/cityofcincinnati/news/city-leaders-break-ground-on-lunken-terminal-renovation-project/'),
        ],
    },
    'eat': {
        'title': 'Fine dining, brewpubs, Findlay Market and museum food.',
        'intro': 'Hours change, so check before you go.',
        'cards': [
            ('Dinner · Downtown', 'Boca', 'A restaurant at 114 E 6th St, 513-542-2022. Its site lists lunch Monday to Friday 11 to 2 and dinner nightly, to 9 Monday to Thursday and Sunday, to 10 Friday and Saturday. Reservations are on its site; hours change around holidays.', 'https://www.bocacincinnati.com/'),
            ('Dinner · Italian', 'Sotto', 'Rustic Italian at 118 E 6th St, (513) 822-5154. Its site lists lunch Monday to Friday 11 to 2 and dinner from 4 p.m. nightly. Reserve ahead.', 'https://www.sottocincinnati.com/'),
            ('Fine dining · Steakhouse', 'Jeff Ruby’s Steakhouse', 'At 505 Vine St, 513-784-1200. Its site lists dine-in hours from 5 p.m. most nights (4 p.m. Sunday, 4:30 Saturday). Some older listings still show a former Walnut Street address, so use Vine St.', 'https://www.jeffruby.com/locations/cincinnati/'),
            ('Brewpub · The Banks', 'Cincinnati Lager House', 'The riverfront brewery-restaurant near The Banks and Great American Ball Park, formerly the Moerlein Lager House, renamed in 2026 according to a local newspaper. We could not open its own site, so confirm hours and what it brews now.', 'https://americanisraelite.com/143334-2/'),
            ('Brewpub · Over-the-Rhine', 'Mellotone Beer Project', 'A brewpub in a renovated church at 1429 Race St, a block from Washington Park, with a restaurant, a lower-level bar and an indoor beer garden, per news reports when it opened in November 2024. Hours at opening were dinner only and closed Mondays; confirm current hours.', 'https://www.fox19.com/2024/11/21/take-look-otrs-newest-elevated-brewpub/'),
            ('Market · Over-the-Rhine', 'Findlay Market', 'A public market at 1801 Race St in Over-the-Rhine. Its site lists hours of Tuesday to Friday 9 a.m. to 6 p.m., Saturday 8 to 6 and Sunday 10 to 4, closed Monday, with a farmers market on Saturday and Sunday mornings.', 'https://www.findlaymarket.org/visit/'),
            ('Lunch · At Union Terminal', 'Cincinnati Museum Center cafés', 'The museum lists food from 11 a.m. to 3 p.m., with a main café on the concourse level and a coffee cart. Vendors keep different hours and take cards only.', 'https://www.cincymuseum.org/visit/'),
            ('Treat · At the airport', 'Graeter’s Ice Cream', 'One FBO’s AirNav listing says it serves its signature Graeter’s Ice Cream. Ask when you call.', 'https://www.airnav.com/airport/KLUK'),
        ],
    },
    'explore': {
        'title': 'Art Deco, history, contemporary art and a market.',
        'intro': 'Four good stops within a short drive of each other.',
        'items': [
            ('Cincinnati Museum Center at Union Terminal', 'A 1930s Art Deco railway station, at 1301 Western Ave, that houses several museums and an OMNIMAX theater. Its site lists daily hours of 10 a.m. to 5 p.m., closed Thanksgiving and Christmas, with short hours on December 24.', 'https://www.cincymuseum.org/visit/', 'Cincinnati Museum Center'),
            ('National Underground Railroad Freedom Center', 'A museum on the riverfront at 50 East Freedom Way, open Wednesday to Sunday 10 a.m. to 5 p.m. and closed Monday and Tuesday. Its site listed adult tickets at $21.50 and suggests planning three to four hours.', 'https://freedomcenter.org/visit/', 'National Underground Railroad Freedom Center'),
            ('21c Museum, downtown', 'The contemporary art museum inside the 21c hotel at 609 Walnut St. Its site says it is open round the clock and free of charge, with rotating exhibitions and permanent installations.', 'https://www.21cmuseumhotels.com/cincinnati/museum/', '21c Museum Hotel Cincinnati'),
            ('Findlay Market', 'The public market at 1801 Race St. Its site lists streetcar stops nearby and paid parking, and the market is closed Mondays.', 'https://www.findlaymarket.org/visit/', 'Findlay Market'),
        ],
    },
    'events': {
        'url': 'https://www.visitcincy.com/', 'button': 'See what’s on in Cincinnati',
        'cards': [
            ('Year-round', 'Museum days', 'The Museum Center and Freedom Center are indoor options in any weather.'),
            ('Weekends', 'Findlay Market', 'The market is busiest Saturday and Sunday mornings, when the farmers market runs.'),
            ('Winter', 'Check the weather', 'Winter can mean ice and low ceilings in the Ohio Valley; keep an alternate plan.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample city weekend. No bookings or availability confirmed; check hours first.',
        'days': [
            ('SATURDAY', 'Fly in and see Union Terminal', [
                ('Morning', 'Land at KLUK, fuel and pick up a car.'),
                ('Midday', 'Findlay Market for lunch, then Union Terminal.'),
                ('Afternoon', 'The Cincinnati Museum Center, with the OMNIMAX if you like.'),
                ('Evening', 'Dinner near your hotel.')]),
            ('SUNDAY', 'The riverfront and home', [
                ('Morning', 'The Freedom Center (open Wednesday to Sunday).'),
                ('Afternoon', 'Fuel and fly home.')]),
        ],
    },
    'know': [
        ('Landing fee', 'AirNav lists a landing fee at Lunken; ask the FBO.'),
        ('Tower hours', 'Tower and ground are listed 0700 to 2300; check NOTAMs and the CTAF when the tower is closed.'),
        ('Terminal closed', 'The old terminal is under redevelopment, so lean on the FBOs for facilities.'),
        ('Closed days', 'The Freedom Center is closed Monday and Tuesday; Findlay Market is closed Monday.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · City weekend · One or two nights').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>One or two nights ')
    open(sys.argv[1], 'w').write(t)
