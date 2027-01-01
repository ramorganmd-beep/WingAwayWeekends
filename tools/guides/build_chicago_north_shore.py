"""Generate docs/chicago-north-shore/index.html: Lake Forest, Highland Park & the North Shore (KUGN). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'chicago-north-shore',
 'name': 'Lake Forest, Highland Park & the North Shore',
 'state': 'Illinois',
 'number': 519,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KUGN',
 'nm': 673,
 'flight_time': '~4 hr 35 <small>min</small>',
 'style': 'Car needed',
 'place': 'Waukegan, Illinois',
 'description': 'Lake Forest, Highland Park and the North Shore from Waukegan National (KUGN): Deer Path Inn, Ravinia, the Botanic Garden and the '
                'Lake Michigan shore.',
 'lede': 'Lakeside towns and a big garden north of Chicago.',
 'intro': 'Waukegan National Airport (KUGN) is listed 35 miles north of the Chicago central business district. It is closest to Lake Forest, Lake '
          'Bluff and Waukegan, and within a drive of Highland Park and Ravinia. For Evanston, Wilmette and the Chicago Botanic Garden, Chicago '
          'Executive (KPWK, main Chicago guide) is closer: AirNav lists it about 18 nm south of Waukegan.',
 'pills': ['Parks', 'Dining', 'Family'],
 'flight': {'title': 'A towered field with a 6,001-foot runway.',
            'intro': 'KUGN has a 6,001 x 150 ft runway (5/23) and a 3,750 x 75 ft runway (14/32) at about 728 ft elevation. Waukegan Tower is 120.05 '
                     'and Ground 121.65, both listed 0600-2000 on AirNav, with ATIS 132.4. The tower is operated by contract. North Shore Jet Center '
                     'is the listed FBO. We did not verify fuel prices, fees, crew cars or hours: call ahead.',
            'fbo': ['North Shore Jet Center', '847-847-5311', 'Listed on AirNav; UNICOM not shown', 'https://www.airnav.com/airport/KUGN'],
            'notes': ['Tower hours are listed 0600-2000: confirm them and the CTAF procedures for evening arrivals.',
                      'The field is under the Chicago Class B shelf area: brief the airspace.',
                      'For Evanston, Wilmette and the Botanic Garden use KPWK (main Chicago guide).'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 35 miles north of the Chicago central business district. Lake Forest is a short drive south; '
                      'Highland Park is further. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay on the North Shore.',
          'intro': 'Lake Forest is the closest base to the airport. Ratings and addresses are from Google listings in December 2026; confirm rates '
                   'and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Deer Path Inn',
                     '255 E Illinois Rd, Lake Forest. Google lists it at 4.7 stars from about 1,052 reviews. 847-234-2280.',
                     'https://www.thedeerpathinn.com/'),
                    ('Hotel · 4.6 stars',
                     'The Forester Hotel, part of Unscripted by Hyatt',
                     '200 N Field Dr, Lake Forest. Google lists it at 4.6 stars from about 228 reviews. 847-582-6400.',
                     'https://www.hyatt.com/unscripted-by-hyatt/en-US/chizf-the-forester-hotel'),
                    ('Hotel · 4.5 stars',
                     'Residence Inn by Marriott Chicago Lake Forest/Mettawa',
                     '26325 Riverwoods Blvd, Mettawa. Google lists it at 4.5 stars from about 487 reviews. 847-615-2701.',
                     'https://www.marriott.com/en-us/hotels/chilk-residence-inn-chicago-lake-forest-mettawa/overview/'),
                    ('Resort · 4.4 stars',
                     'Lincolnshire Marriott Resort',
                     'Ten Marriott Dr, Lincolnshire. Google lists it at 4.4 stars from about 2,392 reviews. 847-634-0100.',
                     'https://www.marriott.com/en-us/hotels/chiln-lincolnshire-marriott-resort/overview/')]},
 'eat': {'title': 'Persian, Italian and steak.',
         'intro': 'Lake Forest and Highland Park area restaurants with the best Google ratings. These have the best Google ratings among restaurants '
                  'with a good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Persian · 4.9 stars',
                    'Noon O Kabab of Highwood',
                    '244 Green Bay Rd, Highwood. Google lists it at 4.9 stars from about 1,546 reviews. 847-780-8412.',
                    'https://order.toasttab.com/online/noon-o-kabob-3-242-green-bay-rd'),
                   ('Restaurant · 4.8 stars',
                    'Cafe Dacha',
                    '675 Central Ave, Highland Park. Google lists it at 4.8 stars from about 377 reviews. 224-400-3767.',
                    'https://www.cafedacha.com/'),
                   ('Italian · 4.7 stars',
                    "Francesca's",
                    '293 E Illinois Rd, Lake Forest. Google lists it at 4.7 stars from about 969 reviews. 847-735-9235.',
                    'http://www.miafrancesca.com/'),
                   ('Steakhouse · 4.7 stars',
                    'Sophia Steak Lake Forest',
                    '181 E Laurel Ave. Google lists it at 4.7 stars from about 459 reviews. 847-920-7002.',
                    'http://sophiasteak.com/')]},
 'explore': {'title': 'A garden, a music venue and the lakeshore.',
             'intro': 'We did not verify hours, tickets or event dates, so check before you go.',
             'items': [('Chicago Botanic Garden',
                        '1000 Lake Cook Rd, Glencoe; Google lists it at 4.8 stars from about 8,814 reviews. About 25 miles south of Waukegan; closer '
                        'to KPWK.',
                        'https://www.chicagobotanic.org/',
                        'Chicago Botanic Garden'),
                       ('Ravinia Festival',
                        '200 Ravinia Park Rd, Highland Park, an outdoor music venue; Google lists it at 4.6 stars from about 2,929 reviews. Check '
                        'the season calendar.',
                        'http://www.ravinia.org/',
                        'Ravinia Festival'),
                       ('Baháʼí House of Worship',
                        '100 Linden Ave, Wilmette; Google lists it at 4.8 stars from about 4,607 reviews.',
                        'https://www.bahai.us/bahai-temple-welcome/bahai-temple/',
                        'Bahai House of Worship'),
                       ('Illinois Beach State Park',
                        '1 Lake Front Dr, Zion, with Lake Michigan beaches and dunes; Google lists it at 4.5 stars from about 4,926 reviews.',
                        'https://dnr.illinois.gov/parks/park.adelinejaygeo-karisillinoisbeach.html',
                        'Illinois Beach State Park')]},
 'events': {'url': 'http://www.ravinia.org/',
            'button': 'See the Ravinia calendar',
            'cards': [('Summer', 'Ravinia season', 'Outdoor concerts run in summer; check the calendar.'),
                      ('Spring and fall', 'Gardens', 'The Botanic Garden is popular in spring and fall.'),
                      ('Winter', 'Cold', 'Plan indoor stops; Lake Forest restaurants and shops stay open.')]},
 'itinerary': {'intro': 'A sample North Shore weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Lake Forest',
                         [('Morning', 'Fly in to KUGN and take a car to Lake Forest.'),
                          ('Afternoon', 'Market Square and the lakeshore.'),
                          ('Evening', "Dinner at Francesca's or Deer Path Inn.")]),
                        ('SUNDAY',
                         'Highland Park and the lake',
                         [('Morning', 'Highwood and Highland Park.'), ('Afternoon', 'Illinois Beach State Park before you fly home.')])]},
 'know': [('Airport', 'KUGN is listed 35 miles north of the Chicago central business district.'),
          ('Tower', 'Listed 0600-2000: confirm.'),
          ('Car', 'Car needed.'),
          ('Other guide', 'For Evanston and the Botanic Garden see the main Chicago guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Lakeside towns and gardens · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
