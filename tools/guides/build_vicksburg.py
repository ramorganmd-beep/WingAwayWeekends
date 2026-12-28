"""Generate docs/vicksburg/index.html: Vicksburg & the Civil War Park (KVKS).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); the National Park Service Vicksburg pages (hours, fees, USS Cairo); FBO phone from
several airport directories. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out:
FBO hours (sources disagree), fuel prices, courtesy cars, restaurant hours, drive times.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'vicksburg', 'name': 'Vicksburg & the Civil War Park', 'state': 'Mississippi', 'number': 399, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KVKS', 'nm': 610, 'flight_time': '~4 hr 10 <small>min</small>', 'style': 'Car needed',
    'place': 'Vicksburg, Mississippi',
    'description': 'A Mississippi River weekend: the Vicksburg National Military Park and the USS Cairo, bluff-top dining and a river-town downtown, from a 5,000-ft uncontrolled runway with fuel.',
    'lede': 'A Civil War battlefield, an ironclad and river-town dinners.',
    'intro': 'Vicksburg sits on the bluffs above the Mississippi, about 610 nm from Myrtle Beach. Vicksburg Municipal (KVKS) is a non-towered field south of town with a 5,000-ft runway and fuel. The Vicksburg National Military Park, with its tour road and the recovered ironclad USS Cairo, is the reason most people come, and downtown Washington Street has the restaurants below.',
    'pills': ['History', 'Dining', 'Scenic views'],
    'flight': {
        'title': 'A small non-towered field with fuel.',
        'intro': 'KVKS has no control tower; the CTAF and UNICOM are 122.8 and the AWOS-3 is on 118.85. Field elevation is about 100 ft. The single runway, 1/19, is 5,000 by 100 ft of asphalt in fair condition, with displaced thresholds of 299 ft on runway 1 and 471 ft on runway 19, a PAPI on both ends and medium-intensity lights. AirNav lists 100LL, Jet A and Jet A-1+, with 100LL available 24 hours by credit card. The FAA data was effective December 24, 2026.',
        'fbo': ['Vicksburg Municipal Airport FBO', 'Fuel and ground services; the phone is the one most airport directories list', '601-636-4925', 'https://www.airnav.com/airport/KVKS'],
        'notes': ['AirNav says attendance is Monday to Friday 0600 to 1700, with after-hours call-out at 601-218-5428 for a fee; sources disagree on exact FBO hours, so call ahead.',
                  'Instrument arrivals use GPS approaches to runway 1 or 19; for a clearance on the ground, AirNav says to call Memphis Center at 901-368-8453 or 8449.',
                  'Call the FBO about fuel prices, ramp fees and courtesy cars; we did not verify them.'],
        'around_title': 'You will want a car.',
        'around': 'The battlefield, downtown and the hotels are all a drive from the airport. Ask the FBO about a courtesy car, or plan on a rental car or a ride share.',
    },
    'stay': {
        'title': 'Highly rated chain hotels, and a riverboat casino.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
        'cards': [
            ('Hilton · 4.5 stars', 'Home2 Suites by Hilton Vicksburg', '40 Maxwell Dr, 601-429-9000. Google lists it at 4.5 stars from about 695 reviews.', 'https://www.hilton.com/en/hotels/vksvmht-home2-suites-vicksburg/'),
            ('IHG · 4.4 stars', 'Holiday Inn Express & Suites Vicksburg', '4330 S Frontage Rd, 601-634-8777. Google lists it at 4.4 stars from about 858 reviews.', None),
            ('Marriott · 4.3 stars', 'Courtyard by Marriott Vicksburg', '1 Underwood Dr, 601-636-8788. Google lists it at 4.3 stars from about 843 reviews.', None),
            ('Hilton · 4.2 stars', 'Hampton Inn & Suites Vicksburg', '3330 Clay St, 601-636-6100. Google lists it at 4.2 stars from about 1,240 reviews.', None),
        ],
    },
    'eat': {
        'title': 'River views, a rooftop bar and a local brewery.',
        'intro': 'These have the best Google ratings among Vicksburg restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Riverfront · 4.6 stars', 'Rusty’s Riverfront Grill', '901 Washington St, 601-638-2030. Google lists it at 4.6 stars from about 2,270 reviews.', 'https://rustysriverfrontgrill.com/'),
            ('Rooftop · 4.5 stars', '10 South Rooftop Bar & Grill', '1301 Washington St, 10th floor, 601-501-4600. Google lists it at 4.5 stars from about 2,220 reviews.', 'http://www.10southrooftop.com/'),
            ('Southern · 4.5 stars', 'Walnut Hills', '1214 Adams St, 601-638-4910. Google lists it at 4.5 stars from about 1,440 reviews.', 'http://www.walnuthillsms.com/'),
            ('Brewery · 4.5 stars', 'Key City Brewery & Eatery', '1311 Washington St, 601-501-7712. Google lists it at 4.5 stars from about 960 reviews.', 'https://keycitybeer.com/'),
        ],
    },
    'explore': {
        'title': 'The battlefield, the ironclad and the river.',
        'intro': 'Hours and fees are from the National Park Service pages in December 2026; check before you go, especially around holidays.',
        'items': [
            ('Vicksburg National Military Park', 'The park’s tour road is listed 8:30 a.m. to 5 p.m. daily, with the last vehicle entering at 4:40, and the grounds open sunrise to sunset. The park charges an entrance fee, with children under 16 exempt; the pass is valid for seven days and America the Beautiful passes are honored. The park says it does not take cash, so bring a card. It is closed on Thanksgiving, Christmas Day and New Year’s Day, and the hours page also lists a Christmas Eve closure.', 'https://www.nps.gov/vick/planyourvisit/hours.htm', 'NPS hours and fees'),
            ('The park visitor center', 'The park’s hours page lists the visitor center open Wednesday to Sunday, 8:30 a.m. to 4:30 p.m., a change from a seven-day schedule in October 2024. Check the page for current days.', 'https://www.nps.gov/vick/planyourvisit/visitctr.htm', 'Visitor center'),
            ('USS Cairo Museum', 'The recovered Union ironclad and its museum are listed open every day, 8:30 a.m. to 4:30 p.m., inside the park.', 'https://www.nps.gov/vick/planyourvisit/hours.htm', 'NPS hours'),
            ('Downtown Vicksburg', 'Washington Street and the riverfront have the restaurants above, shops and a view of the Mississippi.', 'https://www.visitvicksburg.com/', 'Visit Vicksburg'),
        ],
    },
    'events': {
        'url': 'https://www.visitvicksburg.com/', 'button': 'See Vicksburg events',
        'cards': [
            ('Year round', 'The park', 'Open daily on the tour road; check the visitor center days.'),
            ('Spring and fall', 'Best weather', 'Mild days make for the best battlefield touring.'),
            ('Summer', 'Heat', 'Summers are hot and humid; touring early is more comfortable.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Vicksburg weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'The battlefield', [
                ('Morning', 'Land at KVKS, fuel up, pick up a car, and start the park tour road at 8:30.'),
                ('Afternoon', 'The USS Cairo Museum.'),
                ('Evening', 'Dinner at Rusty’s Riverfront Grill.')]),
            ('SUNDAY', 'Downtown and home', [
                ('Morning', 'Breakfast and a walk on Washington Street.'),
                ('Afternoon', 'Fuel up and fly home.')]),
        ],
    },
    'know': [
        ('Non-towered', 'Use CTAF 122.8; check NOTAMs for the runway 19 displacement.'),
        ('After hours', 'Call-out service has a fee; AirNav lists 601-218-5428.'),
        ('Card at the park', 'The park says it does not accept cash.'),
        ('Car needed', 'The park and downtown are a drive from the field.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and the river · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
