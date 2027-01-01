"""Generate docs/atlanta-downtown-westside/index.html: Atlanta: Downtown & Westside (KFTY). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'atlanta-downtown-westside',
 'name': 'Atlanta: Downtown & Westside',
 'state': 'Georgia',
 'number': 509,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KFTY',
 'nm': 279,
 'flight_time': '~1 hr 54 <small>min</small>',
 'style': 'Car needed',
 'place': 'Atlanta, Georgia',
 'description': 'Downtown Atlanta from Fulton County Airport–Brown Field (KFTY): the Georgia Aquarium, Centennial Olympic Park, civil rights sites '
                'and Westside restaurants.',
 'lede': 'Fly into Brown Field, about six miles west of downtown.',
 'intro': 'Fulton County Airport–Brown Field (KFTY) is about six miles west of Atlanta, so it is a good choice for the downtown attractions: the '
          'Georgia Aquarium, Centennial Olympic Park, the civil rights museums and the Westside restaurants. It has one 5,797-ft runway and two '
          'FBOs. For Buckhead and Midtown, use DeKalb-Peachtree (KPDK), covered in our main Atlanta guide.',
 'pills': ['History', 'Family', 'Dining'],
 'flight': {'title': 'A towered field with one runway and two FBOs.',
            'intro': 'KFTY has a single 5,797 x 100 ft runway (8/26) at about 841 ft elevation. It is towered, with ATIS 120.175 and UNICOM 122.95. '
                     'FBOs listed: Hill Aircraft & Leasing and Signature Aviation. We did not verify fuel prices, fees, crew cars or hours: call '
                     'ahead.',
            'fbo': ['Hill Aircraft & Leasing',
                    '404-691-3330 · UNICOM 122.95',
                    'Also listed: Signature Aviation 404-443-0231',
                    'https://www.airnav.com/airport/KFTY'],
            'notes': ['Brief the Atlanta Class B and the tower procedures before you launch.',
                      'One runway: check crosswinds before you commit.',
                      'For Buckhead, Midtown and Piedmont Park, KPDK is the closer choice.'],
            'around_title': 'Plan on a car or rideshare.',
            'around': 'AirNav lists the airport about six miles west of Atlanta. Downtown attractions are a short drive; we did not verify transit, '
                      'courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay downtown.',
          'intro': 'Most of these are walkable to the Aquarium and Centennial Olympic Park. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.6 stars',
                     'Signia by Hilton Atlanta Georgia World Congress Center',
                     '159 Northside Dr NW. Google lists it at 4.6 stars from about 4,877 reviews. 404-223-4414.',
                     'https://www.hilton.com/en/hotels/atlwcsa-signia-atlanta-georgia-world-congress-center/'),
                    ('Hotel · 4.3 stars',
                     'Hotel Indigo Atlanta Downtown',
                     'Google lists it at 4.3 stars from about 1,843 reviews. 404-523-7600.',
                     'https://www.ihg.com/hotels/us/en/atlanta/atlid/hoteldetail'),
                    ('Hotel · 4.2 stars',
                     'Hilton Garden Inn Atlanta Downtown',
                     '275 Baker St NW. Google lists it at 4.2 stars from about 3,131 reviews. 404-577-2001.',
                     'https://www.hilton.com/en/hotels/atldogi-hilton-garden-inn-atlanta-downtown/'),
                    ('Hotel · 4.2 stars',
                     'Embassy Suites by Hilton Atlanta at Centennial Olympic Park',
                     '267 Marietta St NW. Google lists it at 4.2 stars from about 4,073 reviews. 404-223-2300.',
                     'https://www.hilton.com/en/hotels/atleses-embassy-suites-atlanta-at-centennial-olympic-park/')]},
 'eat': {'title': 'Persian, Thai and new Southern cooking.',
         'intro': 'Westside and Midtown restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good '
                  'number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Persian · 4.9 stars',
                    'Yalda',
                    '980 Howell Mill Rd Ste 4. Google lists it at 4.9 stars from about 3,370 reviews. 404-549-3853.',
                    'https://www.yaldaatl.com/west-midtown'),
                   ('Thai · 4.9 stars',
                    'Pink Lotus Thai Restaurant',
                    '976 Brady Ave NW Ste 110. Google lists it at 4.9 stars from about 2,821 reviews. 470-346-2609.',
                    'https://www.pinklotusthai.com/'),
                   ('Restaurant · 4.8 stars',
                    'Cooks & Soldiers',
                    '691 14th St NW. Google lists it at 4.8 stars from about 2,994 reviews. 404-996-2623.',
                    'http://cooksandsoldiers.com/'),
                   ('Italian · 4.8 stars',
                    'Forza Storico',
                    '1198 Howell Mill Rd #020. Google lists it at 4.8 stars from about 4,003 reviews. 470-664-2166.',
                    'https://yhospitality.com/forza-storico')]},
 'explore': {'title': 'An aquarium, a park and civil rights history.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('Georgia Aquarium',
                        '225 Baker St NW; Google lists it at 4.7 stars from about 93,191 reviews.',
                        'https://www.georgiaaquarium.org/',
                        'Georgia Aquarium'),
                       ('Martin Luther King, Jr. National Historical Park',
                        '450 Auburn Ave NE; Google lists it at 4.8 stars from about 11,789 reviews. A National Park Service site.',
                        'https://www.nps.gov/malu/index.htm',
                        'MLK National Historical Park'),
                       ('National Center for Civil and Human Rights',
                        '100 Ivan Allen Jr Blvd NW; Google lists it at 4.8 stars from about 4,083 reviews.',
                        'http://www.civilandhumanrights.org/',
                        'Civil and Human Rights center'),
                       ('Centennial Olympic Park',
                        'Downtown park built for the 1996 Olympics; Google lists it at 4.6 stars from about 15,928 reviews.',
                        'https://www.gwcca.org/centennial-olympic-park',
                        'Centennial Olympic Park')]},
 'events': {'url': 'https://www.georgiaaquarium.org/',
            'button': 'See the Georgia Aquarium',
            'cards': [('Year round', 'Indoor attractions', 'The aquarium and museums work in any weather.'),
                      ('Spring and fall', 'Parks', 'Comfortable for Centennial Olympic Park and the BeltLine.'),
                      ('Summer', 'Heat', 'Plan indoor stops for afternoons.')]},
 'itinerary': {'intro': 'A sample downtown weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Aquarium and park',
                         [('Morning', 'Fly in to KFTY and get to downtown.'),
                          ('Afternoon', 'Georgia Aquarium and Centennial Olympic Park.'),
                          ('Evening', 'Dinner on the Westside at Yalda or Cooks & Soldiers.')]),
                        ('SUNDAY', 'History', [('Morning', 'Civil rights museum or the MLK park.'), ('Afternoon', 'Back to KFTY and fly home.')])]},
 'know': [('Airport', 'KFTY is about six miles west of Atlanta.'),
          ('Car', 'Car or rideshare needed.'),
          ('Airspace', 'Atlanta Class B: brief it.'),
          ('Other guide', 'For Buckhead and Midtown see the main Atlanta guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Downtown attractions and the Westside · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
