"""Generate docs/muskoka/index.html: Muskoka Lakes, Ontario (CYQA, listed as an airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'muskoka', 'name': 'Muskoka Lakes', 'state': 'Ontario', 'number': 329, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYQA', 'nm': 674, 'flight_time': '~4 hr 35 <small>min</small>', 'style': 'Rental car or taxi',
    'place': 'Gravenhurst, Ontario',
    'description': 'Ontario’s cottage country, a short hop north of Toronto: grand old lake resorts, a steamship cruise from Gravenhurst, craft breweries, and Algonquin Park’s lakes and moose within a drive.',
    'lede': 'Cottage country, steamships and lake resorts.',
    'intro': 'Muskoka is Ontario’s classic cottage country: hundreds of lakes of granite and pine about 80 nm north of Toronto, ringed by grand old resorts, boathouses and summer towns. Ride a restored steamship from the Muskoka Wharf in Gravenhurst, stay at a historic lake resort, eat and drink in Gravenhurst and Bracebridge, and, if you have a day, drive to the lakes and moose of Algonquin Park. Muskoka Airport (CYQA) is just outside Gravenhurst, with a long paved runway and fuel.',
    'pills': ['Lake', 'Stays', 'Dining'],
    'flight': {
        'title': 'A long lighted runway and fuel.',
        'intro': 'CYQA has a paved, lighted runway, 18/36, about 6,000 ft long, plus a shorter grass runway, 9/27, at 925 ft elevation. 100LL and Jet A-1 are listed. It is listed as an airport of entry for small general aviation aircraft; confirm customs hours and notice in the Canada Flight Supplement before you fly in from the U.S.',
        'fbo': ['Muskoka Airport', '1011 Airport Rd, Gravenhurst, ON', '705-687-2194', 'https://www.muskoka.on.ca/en/airport/airport.aspx'],
        'notes': ['Confirm fuel and customs hours before you go.',
                  'Lake-effect snow and low cloud are common in winter; summer brings thunderstorms.',
                  'From Toronto City (CYTZ) it’s about 80 nm, an easy hop.'],
        'around_title': 'Rent a car or take a taxi.',
        'around': 'Gravenhurst and the Muskoka Wharf are about 10 minutes from the airport; Bracebridge about 15. Enterprise is in Bracebridge, and Muskoka Taxi (705-687-2111) serves the area. The lake resorts are 30 to 45 minutes away, so a car helps.',
    },
    'stay': {
        'title': 'Historic lake resorts.',
        'intro': 'Summer weekends book up early.',
        'cards': [
            ('Historic resort · Lake Rosseau', 'Windermere House', 'A landmark white-and-red resort on Lake Rosseau, dating back to the 1800s.', 'https://www.windermerehouse.com/'),
            ('Luxury · Lake Rosseau', 'JW Marriott The Rosseau', 'A full-service lake resort with a spa, pools and golf nearby.', 'https://www.marriott.com/en-us/hotels/yqajw-jw-marriott-the-rosseau-muskoka-resort-and-spa/overview/'),
            ('Lake inn · Lake Joseph', 'Sherwood Inn', 'A classic inn and cottages on Lake Joseph, with a well-reviewed dining room.', 'https://www.sherwoodinn.ca/'),
        ],
    },
    'eat': {
        'title': 'Lakeside dinners and craft beer.',
        'intro': 'Hours are shorter outside summer; call ahead.',
        'cards': [
            ('Dinner · Gravenhurst', 'Lamorna', 'A small, highly rated restaurant in Gravenhurst.', 'https://www.restaurantlamorna.com/'),
            ('Classic · Bracebridge', 'The Old Station', 'A popular restaurant in a former train station in Bracebridge.', 'https://www.theoldstation.ca/'),
            ('Brewery · Gravenhurst', 'Sawdust City Brewing', 'A friendly craft brewery and taproom in Gravenhurst.', 'https://www.sawdustcitybrewing.com/'),
        ],
    },
    'explore': {
        'title': 'Steamships, wharf and wilderness.',
        'intro': 'Summer and fall are the best times; many attractions close in winter.',
        'items': [
            ('Muskoka Steamships', 'Cruise the lakes from the Muskoka Wharf in Gravenhurst on restored steamships, including the RMS Segwun.', 'https://realmuskoka.com/', 'Muskoka Steamships'),
            ('Gravenhurst Muskoka Wharf', 'A boardwalk, shops and the steamship dock on Lake Muskoka.', 'https://realmuskoka.com/', 'Muskoka Steamships'),
            ('Algonquin Provincial Park', 'About 90 minutes east by road: lakes, canoe routes, hiking and moose along Highway 60.', 'https://www.ontarioparks.ca/park/algonquin', 'Ontario Parks'),
        ],
    },
    'events': {
        'url': 'https://realmuskoka.com/', 'button': 'See the steamship schedule',
        'cards': [
            ('June to August', 'Cottage season', 'Lakes, boats and patios; the busiest time.'),
            ('Late September to October', 'Fall colours', 'Some of Ontario’s best colour; book early.'),
            ('Winter', 'Quiet & snowy', 'Cross-country skiing and snowshoeing; many seasonal places close.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive in cottage country', [
                ('Afternoon', 'Land at CYQA, subject to weather and your actual flight plan, and drive to your lake resort.'),
                ('Evening', 'Dinner on the dock.')]),
            ('SATURDAY', 'On the lakes', [
                ('Morning', 'A steamship cruise from the Muskoka Wharf.'),
                ('Afternoon', 'Sawdust City Brewing and a walk on the wharf.'),
                ('Evening', 'Dinner at Lamorna.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'A paddle or swim at the resort.'),
                ('Midday', 'Fly home.')]),
        ],
    },
    'know': [
        ('Fuel', '100LL and Jet A-1 are listed at CYQA; confirm before you go.'),
        ('Customs', 'Listed as an airport of entry for small aircraft; check hours in the CFS.'),
        ('Seasonal', 'Steamships and many restaurants are seasonal; check dates outside summer.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
