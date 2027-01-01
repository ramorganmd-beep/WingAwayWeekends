"""Generate docs/gwinnett-suwanee/index.html: Gwinnett: Suwanee & Lawrenceville (KLZU). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'gwinnett-suwanee',
 'name': 'Gwinnett: Suwanee & Lawrenceville',
 'state': 'Georgia',
 'number': 511,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KLZU',
 'nm': 252,
 'flight_time': '~1 hr 43 <small>min</small>',
 'style': 'Car needed',
 'place': 'Lawrenceville, Georgia',
 'description': 'Suwanee, Duluth and Lawrenceville from Gwinnett County-Briscoe Field (KLZU): parks, a walkable town center and some of the metro '
                "area's best restaurants.",
 'lede': 'Parks, a town center and big restaurants northeast of Atlanta.',
 'intro': 'Gwinnett County–Briscoe Field (KLZU) is two miles northeast of Lawrenceville, in the fast-growing northeast suburbs. It is a good fit for '
          "Suwanee's Town Center, Duluth's downtown and restaurants, and the parks and outdoor activities around Buford. It has a 6,001-ft runway "
          'and a tower. For Buckhead and Midtown use DeKalb-Peachtree (KPDK), our main Atlanta guide.',
 'pills': ['Parks', 'Dining', 'Family'],
 'flight': {'title': 'A towered field with a 6,001-foot runway.',
            'intro': 'KLZU has a 6,001 x 100 ft runway at about 1,061 ft elevation, with ATIS 132.275, CTAF 124.1 and UNICOM 123.05. FBOs listed: '
                     'Aircraft Specialists Jet Center and Equinoxx Aviation Services. We did not verify fuel prices, fees, crew cars or hours: call '
                     'ahead.',
            'fbo': ['Aircraft Specialists Jet Center',
                    '770-277-9000',
                    'Also listed: Equinoxx Aviation Services 770-962-9092',
                    'https://www.airnav.com/airport/KLZU'],
            'notes': ['Brief the Atlanta Class B and the nearby airspace.',
                      'Confirm tower hours and the CTAF procedures.',
                      'For Buckhead and Midtown use KPDK (main Atlanta guide).'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport two miles northeast of Lawrenceville. Suwanee, Duluth and Buford are short drives; we did not verify '
                      'courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay near Lawrenceville.',
          'intro': 'Most of these are along the I-85 and Sugarloaf Parkway corridor. Ratings and addresses are from Google listings in December '
                   '2026; confirm rates and availability.',
          'cards': [('Our pick · 4.5 stars',
                     'Hampton Inn Lawrenceville Duluth',
                     '6010 Sugarloaf Pkwy. Google lists it at 4.5 stars from about 1,191 reviews. 678-407-0018.',
                     'https://www.hilton.com/en/hotels/atldmhx-hampton-lawrenceville-duluth/'),
                    ('Hotel · 4.5 stars',
                     'Homewood Suites by Hilton Lawrenceville Duluth',
                     '1775 N Brown Rd. Google lists it at 4.5 stars from about 991 reviews. 770-277-1243.',
                     'https://www.hilton.com/en/hotels/atlhwhw-homewood-suites-lawrenceville-duluth/'),
                    ('Hotel · 4.4 stars',
                     'Tru by Hilton Lawrenceville Atlanta I-85 Sugarloaf',
                     '2050 N Brown Rd. Google lists it at 4.4 stars from about 821 reviews. 770-624-2950.',
                     'https://www.hilton.com/en/hotels/atllwru-tru-lawrenceville-atlanta-i-85-sugarloaf/'),
                    ('Hotel · 4.4 stars',
                     'Aloft Lawrenceville Sugarloaf',
                     '2110 N Brown Rd NW. Google lists it at 4.4 stars from about 321 reviews. 770-299-1255.',
                     'https://www.marriott.com/en-us/hotels/atlau-aloft-lawrenceville-sugarloaf/overview/')]},
 'eat': {'title': 'Steak, Italian and Town Center dining.',
         'intro': 'These have the best Google ratings among restaurants in Duluth and Suwanee with a good number of reviews. These have the best '
                  'Google ratings among restaurants with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Steakhouse · 4.9 stars',
                    "Frankie's The Steakhouse",
                    '6500 Sugarloaf Pkwy Fl 3, Duluth. Google lists it at 4.9 stars from about 7,452 reviews. 678-395-6447.',
                    'http://frankiesthesteakhouse.com/'),
                   ('Italian · 4.8 stars',
                    "Luciano's Ristorante Italiano",
                    '6555 Sugarloaf Pkwy #309, Duluth. Google lists it at 4.8 stars from about 11,623 reviews. 770-255-1727.',
                    'https://lucianositaly.com/'),
                   ('Restaurant · 4.8 stars',
                    'Suwanee Social',
                    '350 Town Center Ave #100, Suwanee. Google lists it at 4.8 stars from about 1,412 reviews. 470-655-7001.',
                    'https://thesuwaneesocial.com/'),
                   ('Restaurant · 4.8 stars',
                    'Bloom Room Social',
                    '350 Town Center Ave Ste 100A, Suwanee. Google lists it at 4.8 stars from about 2,346 reviews. 470-655-7002.',
                    'https://bloomroomsocial.com/')]},
 'explore': {'title': 'Town Center, trails and treetops.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('Suwanee Town Center Park',
                        '330 Town Center Ave; Google lists it at 4.8 stars from about 3,864 reviews.',
                        'http://www.suwanee.com/',
                        'Suwanee'),
                       ('Tribble Mill Park',
                        '2125 Tribble Mill Pkwy, Lawrenceville; Google lists it at 4.8 stars from about 3,227 reviews.',
                        'https://www.google.com/maps/search/?api=1&query=Tribble%20Mill%20Park%20Lawrenceville%20GA',
                        'Map'),
                       ('McDaniel Farm Park',
                        '3251 McDaniel Rd, Duluth; Google lists it at 4.8 stars from about 2,393 reviews.',
                        'https://www.google.com/maps/search/?api=1&query=McDaniel%20Farm%20Park%20Duluth%20GA',
                        'Map'),
                       ('Treetop Quest Gwinnett',
                        '2020 Clean Water Dr, Buford; Google lists it at 4.8 stars from about 627 reviews. Check the season and reservations.',
                        'http://www.treetopquest.com/gwinnett',
                        'Treetop Quest')]},
 'events': {'url': 'http://www.suwanee.com/',
            'button': 'See Suwanee',
            'cards': [('Spring and fall', 'Parks', 'The best seasons for the trails and outdoor stops.'),
                      ('Summer', 'Heat', 'Plan indoor stops in the afternoon.'),
                      ('Year round', 'Dining', 'Duluth and Suwanee have plenty of indoor restaurants.')]},
 'itinerary': {'intro': 'A sample Gwinnett weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Town Center',
                         [('Morning', 'Fly in to KLZU and take a car to Suwanee.'),
                          ('Afternoon', 'Town Center Park and a stroll.'),
                          ('Evening', 'Dinner at Suwanee Social or in Duluth.')]),
                        ('SUNDAY', 'Outdoors', [('Morning', 'Tribble Mill Park or Treetop Quest.'), ('Afternoon', 'Back to KLZU and fly home.')])]},
 'know': [('Airport', 'KLZU is two miles northeast of Lawrenceville.'),
          ('Car', 'Car needed.'),
          ('Airspace', 'Atlanta Class B nearby: brief it.'),
          ('Other guide', 'For Buckhead and Midtown see the main Atlanta guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Suwanee, Duluth and the northeast suburbs · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
