"""Generate docs/boise/index.html: Boise & the Greenbelt (KBOI).

Facts checked Dec 29, 2026 from: AirNav (FAA data effective Dec 24, 2026); FBO phones from airport directories and the CBP fact sheet.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'boise',
 'name': 'Boise & the Greenbelt',
 'state': 'Idaho',
 'number': 449,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'KBOI',
 'nm': 1830,
 'flight_time': '~12 hr 27 <small>min</small>',
 'style': 'Car needed',
 'place': 'Boise, Idaho',
 'description': 'Idaho’s capital, with a walkable downtown, a Basque quarter and a river greenbelt, from a towered field with two 10,000-ft class '
                'runways and two FBOs.',
 'lede': 'A walkable capital with a Basque quarter and a river path.',
 'intro': 'Boise is Idaho’s capital and largest city, set along the Boise River at the foot of the Rocky Mountain foothills. Downtown has '
          'restaurants, a Basque block, a riverside greenbelt and a historic penitentiary. Boise Airport (KBOI) is a towered airline field about '
          'three miles south of town, with general aviation FBOs on the field.',
 'pills': ['Dining', 'History', 'Outdoors'],
 'flight': {'title': 'A towered field with two long runways and two FBOs on site.',
            'intro': 'KBOI has a control tower, with D-ATIS and ASOS on 123.9. Field elevation is about 2,872 ft. Runway 10L/28R is 10,000 by 150 ft '
                     'and 10R/28L is 9,763 by 150 ft, both grooved asphalt. AirNav lists 100LL and Jet A, major airframe service and continuous '
                     'attendance. Helicopter operations are noted near runway 10R/28L. The FAA data was effective December 24, 2026.',
            'fbo': ['Jackson Jet Center',
                    '3815 Rickenbacker St, per airport directories',
                    '208-383-3300',
                    'https://www.airnav.com/airport/KBOI/JACKSON_JET_CENTER'],
            'notes': ['Western Aircraft is the other FBO on the field; its own site lists 208-338-1833 for reservations.',
                      'AirNav lists customs service during published hours or with prior notice; call the CBP Boise general aviation office at '
                      '208-972-8730 well before an international arrival.',
                      'Phone numbers differ among sources; call to confirm fuel, ramp fees and hangar space. We did not verify them.'],
            'around_title': 'You will want a car.',
            'around': 'Downtown is a short drive from the field. Ask the FBO about a crew car, or plan on a rental car or a ride share.'},
 'stay': {'title': 'Where to stay near Boise.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Boutique · 4.8 stars',
                     'Hotel Renegade',
                     '1110 W Grove St, 208-776-1110. Google lists it at 4.8 stars from about 353 reviews.',
                     'https://www.hotelrenegade.com/'),
                    ('Downtown · 4.8 stars',
                     'The Avery Hotel',
                     '1010 W Main St, 208-990-1010. Google lists it at 4.8 stars from about 533 reviews.',
                     'https://theaveryboise.com/'),
                    ('Suites · 4.6 stars',
                     'Oxford Suites Boise',
                     '1426 S Entertainment Ave, 208-322-8000. Google lists it at 4.6 stars from about 2,160 reviews.',
                     'https://www.oxfordsuitesboise.com/'),
                    ('Hampton · 4.5 stars',
                     'Hampton Inn & Suites Boise-Downtown',
                     '495 S Capitol Blvd, 208-331-1900. Google lists it at 4.5 stars from about 1,525 reviews.',
                     None)]},
 'eat': {'title': 'Downtown dining within a few blocks.',
         'intro': 'These have the best Google ratings among Boise restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Restaurant · 4.7 stars',
                    'Stardust',
                    '1002 W Main St, 208-514-2232. Google lists it at 4.7 stars from about 1,930 reviews.',
                    'http://stardustboise.com/'),
                   ('Restaurant · 4.7 stars',
                    'The Wylder',
                    '501 W Broad St, 208-209-3837. Google lists it at 4.7 stars from about 1,880 reviews.',
                    'https://www.thewylderboise.com/'),
                   ('Steakhouse · 4.7 stars',
                    'Chandlers Prime Steaks & Fine Seafood',
                    '981 W Grove St, 208-383-4300. Google lists it at 4.7 stars from about 2,420 reviews.',
                    'http://chandlersboise.com/'),
                   ('Restaurant · 4.6 stars',
                    'Percy',
                    '400 S 4th St, 208-202-1200. Google lists it at 4.6 stars from about 675 reviews.',
                    'http://www.percyrestaurant.com/')]},
 'explore': {'title': 'A Basque block, a river path and a historic prison.',
             'intro': 'We did not verify hours, so check before you go.',
             'items': [('Basque Block',
                        'A Grove Street block with the Basque Museum and Cultural Center; Boise has a large Basque community.',
                        'https://visitidaho.org/',
                        'Visit Idaho'),
                       ('Boise River Greenbelt',
                        'A long path for walking and cycling along the river through parks and downtown.',
                        'https://visitboise.com/',
                        'Visit Boise'),
                       ('Old Idaho Penitentiary',
                        'A historic prison in east Boise that held inmates from 1872 to 1973; check tour hours.',
                        'https://visitboise.com/',
                        'Visit Boise')]},
 'events': {'url': 'https://visitboise.com/',
            'button': 'See Visit Boise',
            'cards': [('Summer', 'River floating and festivals', 'Summer is warm and dry; the river is busy.'),
                      ('Fall', 'Mild days', 'Fall is a good time for the greenbelt.'),
                      ('Winter', 'Cold and inversions', 'Winter inversions can bring low ceilings; check forecasts.')]},
 'itinerary': {'intro': 'A sample Boise weekend. No bookings or hours confirmed; check before you go.',
               'days': [('SATURDAY',
                         'Downtown on foot',
                         [('Morning', 'Land at KBOI, fuel up, get downtown.'),
                          ('Afternoon', 'Basque Block and the Greenbelt.'),
                          ('Evening', 'Dinner at Stardust.')]),
                        ('SUNDAY', 'History and home', [('Morning', 'Old Idaho Penitentiary.'), ('Afternoon', 'Fuel up and fly home.')])]},
 'know': [('Towered', 'Class C airspace; expect to work with the tower and approach.'),
          ('Winter', 'Inversions can trap low cloud and haze; check forecasts.'),
          ('Customs', 'Customs is available during published hours or with prior notice.'),
          ('Helicopters', 'Helicopter operations are noted near runway 10R/28L.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · A walkable capital with a Basque quarter and a river path · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
