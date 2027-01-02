"""Generate docs/valley-forge-main-line/index.html: Valley Forge & the Main Line: Battlefield, Arboretum & Bryn Athyn (KLOM). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'valley-forge-main-line',
 'name': 'Valley Forge & the Main Line: Battlefield, Arboretum & Bryn Athyn',
 'state': 'Pennsylvania',
 'number': 542,
 'reviewed': 'January 2, 2027',
 'researched': 'January 2, 2027',
 'airport': 'KLOM',
 'nm': 426,
 'flight_time': '~2 hr 54 <small>min</small>',
 'style': 'Car needed',
 'place': 'Blue Bell, Pennsylvania',
 'description': 'Valley Forge National Historical Park, Morris Arboretum and the Main Line from Wings Field (KLOM) in Blue Bell, a small untowered '
                'field northwest of Philadelphia.',
 'lede': 'A Revolutionary War encampment and leafy suburbs, northwest of the city.',
 'intro': 'Wings Field (KLOM) is a privately owned, untowered field in Blue Bell with one 3,700-foot runway and one FBO, about 14 miles northwest of '
          'Center City by our straight-line estimate. Valley Forge is about 10 miles to the southwest by the same estimate. The time shown is a '
          'great-circle estimate at 147 knots, about 426 nm.',
 'pills': ['History', 'Gardens', 'Outdoors'],
 'flight': {'title': 'A small untowered field with a short runway.',
            'intro': 'KLOM has one runway, 6/24 (3,700 x 75 ft), at about 302 ft elevation, with a CTAF of 123.0 and AWOS-3 on 118.925. flyADVANCED '
                     'Aviation Group (215-646-0400) is the listed FBO and airport manager. AirNav lists noise abatement on both runway ends (no '
                     'turns after takeoff before 1,000 ft AGL) and prior permission required for aircraft over 12,500 lb. With a 3,700-foot runway, '
                     'check performance before you go; Northeast Philadelphia (KPNE) has a tower and a 7,000-foot runway if you want more room. We '
                     'did not verify fees, crew cars or hours: call ahead.',
            'fbo': ['flyADVANCED Aviation Group', 'Listed on AirNav', '215-646-0400', 'https://www.airnav.com/airport/KLOM'],
            'notes': ['Runway 6/24 is 3,700 x 75 ft: check takeoff and landing performance.',
                      'AirNav lists noise abatement: no turns after takeoff before 1,000 ft AGL.',
                      'The airport is privately owned, with prior permission required for aircraft over 12,500 lb.',
                      'The airport sits under Philadelphia Class B airspace; brief the arrival.'],
            'around_title': 'You will want a car.',
            'around': 'Valley Forge, the Arboretum and the Main Line are a drive from Blue Bell, and traffic can be heavy. We did not verify '
                      'courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay near Blue Bell and the Main Line.',
          'intro': 'A farm hotel next to the airport, and inns on the Main Line. Ratings and addresses are from Google listings in December 2026; '
                   'confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'The Inn at Villanova University',
                     '601 County Line Rd, Wayne. Google lists it at 4.6 stars from about 362 reviews. 610-519-8000.',
                     'https://theinnatvillanova.com/'),
                    ('Blue Bell · 4.5 stars',
                     'Normandy Farm Hotel & Conference Center',
                     '1401 Morris Rd, Blue Bell. Google lists it at 4.5 stars from about 2,185 reviews. 215-616-8500.',
                     'http://www.normandyfarm.com/'),
                    ('Wayne · 4.5 stars',
                     'Wayne Hotel',
                     '139 E Lancaster Ave, Wayne. Google lists it at 4.5 stars from about 238 reviews. 610-687-5000.',
                     'https://waynehotel.com/')]},
 'eat': {'title': 'Conshohocken, Wayne and the Main Line.',
         'intro': 'Restaurants with the best Google ratings near the route. These have the best Google ratings among restaurants with a good number '
                  'of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Conshohocken · 4.8 stars',
                    'Coyote Crossing',
                    '800 Spring Mill Ave, Conshohocken. Google lists it at 4.8 stars from about 7,353 reviews. 610-825-3000.',
                    'https://coyotecrossing.com/'),
                   ('Wayne · 4.7 stars',
                    "The Goat's Beard",
                    '103 N Wayne Ave, Wayne. Google lists it at 4.7 stars from about 1,451 reviews. 484-584-4979.',
                    'http://www.thegoatsbeardphilly.com/'),
                   ('Wayne · 4.6 stars',
                    "Teresa's Cafe and Next Door",
                    '124 N Wayne Ave, Wayne. Google lists it at 4.6 stars from about 970 reviews. 610-293-9909.',
                    'http://teresas-cafe.com/'),
                   ('Conshohocken · 4.6 stars',
                    'The StoneRose Restaurant',
                    '822 Fayette St, Conshohocken. Google lists it at 4.6 stars from about 931 reviews. 484-532-7300.',
                    'https://thestoneroserestaurant.com/')]},
 'explore': {'title': 'A winter camp, a garden and a cathedral.',
             'intro': 'We did not verify hours, tickets or seasonal schedules, so check before you go.',
             'items': [('Valley Forge National Historical Park',
                        '1400 N Outer Line Dr, King of Prussia; Google lists it at 4.8 stars from about 8,910 reviews.',
                        'https://www.nps.gov/vafo/index.htm',
                        'Valley Forge'),
                       ('Morris Arboretum & Gardens',
                        '100 E Northwestern Ave; Google lists it at 4.8 stars from about 3,027 reviews.',
                        'http://www.morrisarboretum.org/',
                        'Morris Arboretum'),
                       ('Bryn Athyn Cathedral',
                        '900 Cathedral Rd, Bryn Athyn; Google lists it at 4.5 stars from about 285 reviews.',
                        'https://brynathynchurch.org/bryn-athyn-cathedral/',
                        'Bryn Athyn Cathedral'),
                       ('Barnes Foundation',
                        '2025 Benjamin Franklin Pkwy, in the city; Google lists it at 4.7 stars from about 4,822 reviews.',
                        'https://www.barnesfoundation.org/',
                        'Barnes Foundation')]},
 'events': {'url': 'https://www.nps.gov/vafo/index.htm',
            'button': 'See Valley Forge park',
            'cards': [('Spring and fall', 'Comfortable', 'Good touring weather at the park (not verified).'),
                      ('Summer', 'Hot and humid', 'Go early; afternoon storms are possible (not verified).'),
                      ('Year round', 'Gardens', 'The Arboretum is a good choice in spring and fall (not verified).')]},
 'itinerary': {'intro': 'A sample Valley Forge weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Valley Forge',
                         [('Morning', 'Fly in to KLOM and drive to Valley Forge National Historical Park.'),
                          ('Afternoon', 'Conshohocken for lunch and a walk.'),
                          ('Evening', 'Dinner in Wayne.')]),
                        ('SUNDAY',
                         'Gardens',
                         [('Morning', 'Morris Arboretum.'), ('Afternoon', 'Bryn Athyn Cathedral, then back to Blue Bell before you fly home.')])]},
 'know': [('Airport', 'KLOM is untowered with a 3,700-ft runway and noise abatement.'),
          ('Car', 'Car needed.'),
          ('Other guides', 'See Philadelphia, Bucks County and Brandywine Valley.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Valley Forge, gardens and the Main Line · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
