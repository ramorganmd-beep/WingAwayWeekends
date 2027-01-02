"""Generate docs/lexington-concord/index.html: Lexington & Concord: Minute Man Park, Walden Pond & Orchard House (KBED). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'lexington-concord',
 'name': 'Lexington & Concord: Minute Man Park, Walden Pond & Orchard House',
 'state': 'Massachusetts',
 'number': 534,
 'reviewed': 'January 2, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KBED',
 'nm': 639,
 'flight_time': '~4 hr 21 <small>min</small>',
 'style': 'Car needed',
 'place': 'Concord, Massachusetts',
 'description': "Minute Man National Historical Park, Walden Pond and Louisa May Alcott's Orchard House from Hanscom Field (KBED), about 3 miles "
                'from Concord.',
 'lede': "Where the Revolution began, and Thoreau's pond.",
 'intro': 'Hanscom Field (KBED) sits between Lexington and Concord, about 3 miles from Concord in a straight line, which makes it a natural base for '
          'the Battle Road and Walden Pond. It is a towered field with a 7,011-foot runway and three FBOs, so see our Boston guide for the airport '
          'details. The time shown is a great-circle estimate at 147 knots, about 639 nm.',
 'pills': ['History', 'Outdoors', 'Museums'],
 'flight': {'title': 'Hanscom Field: the same airport as Boston.',
            'intro': 'KBED has runways 11/29 (7,011 x 150 ft) and 5/23 (5,107 x 150 ft). Hanscom Tower is 118.5, listed 0700-2300. Jet Aviation '
                     'Bedford (781-274-0030), Atlantic Aviation (978-341-8400) and Signature Aviation (781-274-0010) are the listed FBOs. AirNav '
                     'lists a landing fee (with a surcharge between 2300 and 0700) and voluntary noise abatement procedures. We did not verify fees, '
                     'crew cars or hours: call ahead.',
            'fbos': [['Atlantic Aviation', 'Listed on AirNav', '978-341-8400', 'https://www.airnav.com/airport/KBED'],
                     ['Jet Aviation Bedford', 'Listed on AirNav', '781-274-0030', 'https://www.airnav.com/airport/KBED'],
                     ['Signature Aviation', 'Listed on AirNav', '781-274-0010', 'https://www.airnav.com/airport/KBED']],
            'notes': ['Landing fee: AirNav says yes, with a surcharge between 2300 and 0700.',
                      'Tower hours are listed 0700-2300: confirm them for a late arrival.',
                      'The airport sits under Boston Class B airspace; brief the arrival.'],
            'around_title': 'You will want a car.',
            'around': 'Concord and Lexington are short drives from the airport (Concord is about 3 miles in a straight line). We did not verify '
                      'courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay near Concord.',
          'intro': 'An inn in Concord, a hotel in Lexington and Burlington hotels nearby. Ratings and addresses are from Google listings in December '
                   '2026; confirm rates and availability.',
          'cards': [('Our pick · 4.9 stars',
                     'The North Bridge Inn',
                     '21 Monument St, Concord. Google lists it at 4.9 stars from about 113 reviews. 978-371-0014.',
                     'http://www.northbridgeinn.com/'),
                    ('Burlington · 4.7 stars',
                     'Archer Hotel Burlington',
                     '18 3rd Ave, Burlington. Google lists it at 4.7 stars from about 915 reviews. 781-552-5800.',
                     'https://archerhotel.com/burlington'),
                    ('Lexington · 4.6 stars',
                     'Inn at Hastings Park',
                     '2027 Massachusetts Ave, Lexington. Google lists it at 4.6 stars from about 234 reviews. 781-301-6660.',
                     'http://innathastingspark.com/'),
                    ('Concord · 4.5 stars',
                     'Residence Inn by Marriott Boston Concord',
                     '320 Baker Avenue Extension, Concord. Google lists it at 4.5 stars from about 440 reviews. 978-341-0003.',
                     'https://www.marriott.com/en-us/hotels/bosrd-residence-inn-boston-concord/overview/')]},
 'eat': {'title': 'Bedford, Lexington and Concord restaurants.',
         'intro': 'Restaurants with the best Google ratings near Hanscom. These have the best Google ratings among restaurants with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Bedford · 4.9 stars',
                    "Eva's Little Kitchen - Bedford",
                    '200 Great Rd, Bedford. Google lists it at 4.9 stars from about 216 reviews. 781-620-4033.',
                    'http://www.evaslittlekitchen.com/'),
                   ('Lexington · 4.8 stars',
                    "Omar's Bistro",
                    '20 Waltham St, Lexington. Google lists it at 4.8 stars from about 116 reviews. 413-595-8270.',
                    'http://omarsbistro.com/'),
                   ('Concord · 4.6 stars',
                    "Fiorella's Cucina",
                    '24 Walden St, Concord. Google lists it at 4.6 stars from about 960 reviews. 978-341-9999.',
                    'https://www.fiorellas.com/'),
                   ('Bedford · 4.6 stars',
                    'Tashan',
                    '213 Burlington Rd, Bedford. Google lists it at 4.6 stars from about 1,342 reviews. 781-538-5100.',
                    'https://tashanbedford.com/')]},
 'explore': {'title': "A battle road, a pond and a writer's house.",
             'intro': 'We did not verify hours, tours or seasonal schedules, so check before you go.',
             'items': [('Minute Man National Historical Park',
                        'Lincoln, Lexington and Concord; Google lists it at 4.7 stars from about 3,342 reviews.',
                        'http://www.nps.gov/mima',
                        'Minute Man National Historical Park'),
                       ('Walden Pond State Reservation',
                        '915 Walden St, Concord; Google lists it at 4.6 stars from about 947 reviews.',
                        'https://www.mass.gov/locations/walden-pond-state-reservation',
                        'Walden Pond'),
                       ("Louisa May Alcott's Orchard House",
                        '399 Lexington Rd, Concord; Google lists it at 4.7 stars from about 1,343 reviews.',
                        'https://www.louisamayalcott.org/',
                        'Orchard House'),
                       ('Lexington Battle Green',
                        'Massachusetts Ave, Lexington; Google lists it at 4.7 stars from about 1,359 reviews.',
                        'http://lexingtonma.gov/',
                        'Lexington Battle Green')]},
 'events': {'url': 'https://www.nps.gov/mima/index.htm',
            'button': 'See Minute Man Park',
            'cards': [('April', "Patriots' Day", "Patriots' Day in April is the big Battle Road weekend; expect crowds (not verified)."),
                      ('Summer', 'Walden Pond', 'Popular swimming and walking; check access and parking limits.'),
                      ('Fall', 'Comfortable', 'Good touring weather; not verified.')]},
 'itinerary': {'intro': 'A sample Lexington and Concord weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Lexington and the Battle Road',
                         [('Morning', 'Fly in to KBED and visit the Lexington Battle Green.'),
                          ('Afternoon', 'Minute Man National Historical Park.'),
                          ('Evening', 'Dinner in Concord or Lexington.')]),
                        ('SUNDAY',
                         'Concord',
                         [('Morning', 'Orchard House and the North Bridge.'),
                          ('Afternoon', 'Walden Pond, then back to Hanscom before you fly home.')])]},
 'know': [('Airport', 'KBED: see the Boston guide for airport details.'),
          ('Car', 'Car needed.'),
          ('Other guides', 'See Boston and Salem & Cape Ann.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · The Battle Road and Walden Pond · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
