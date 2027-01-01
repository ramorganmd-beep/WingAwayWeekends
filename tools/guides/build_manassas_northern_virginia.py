"""Generate docs/manassas-northern-virginia/index.html: Manassas, Alexandria & Northern Virginia (KHEF). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'manassas-northern-virginia',
 'name': 'Manassas, Alexandria & Northern Virginia',
 'state': 'Washington, DC area',
 'number': 527,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KHEF',
 'nm': 310,
 'flight_time': '~2 hr 7 <small>min</small>',
 'style': 'Car needed',
 'place': 'Manassas, Virginia',
 'description': 'Manassas National Battlefield, the Udvar-Hazy Center, Old Town Alexandria and Mount Vernon from Manassas Regional Airport (KHEF), a '
                'busy towered field with a 6,200-foot runway.',
 'lede': 'Battlefields, a huge aviation museum and Old Town Alexandria.',
 'intro': 'Manassas Regional Airport (KHEF) is a towered field about 28 miles west-southwest of Washington, with a 6,200-ft runway and a 24-hour '
          'FBO. It is a better fit than Gaithersburg if you want a longer runway and a tower, and a base for Manassas National Battlefield, the '
          'Udvar-Hazy Center, Old Town Alexandria and Mount Vernon. It is inside the DC SFRA, so see the SFRA section in our Washington, DC guide. '
          'It is a short flight from Myrtle Beach: the time shown is a great-circle estimate at 147 knots, about 310 nm.',
 'pills': ['Aviation museums', 'History', 'Family'],
 'flight': {'title': 'A towered field with a 6,200-foot runway.',
            'intro': 'KHEF has runway 16L/34R at 6,200 x 100 ft and 16R/34L at 3,715 x 75 ft, at about 192 ft elevation. Manassas Tower is 133.1 and '
                     'Ground 121.8, both listed 0630-2230, with ATIS 125.175 and clearance delivery 120.2. APP Jet Center (703-392-5387) is the '
                     'listed FBO and advertises full service open 24/7. AirNav lists ARFF index C and a 24-hour PPR for unscheduled air carrier '
                     'operations. We did not verify fuel prices, fees, crew cars or hours: call ahead.',
            'fbo': ['APP Jet Center', '703-392-5387', 'Advertises 24/7 service', 'https://www.airnav.com/airport/KHEF'],
            'notes': ['SFRA: KHEF is about 24 nm from the DCA VOR/DME by our calculation, so it is inside the DC SFRA. See <a '
                      'href="/washington-dc/#sfra">the SFRA section in our Washington, DC guide</a> before you go.',
                      'Tower hours are listed 0630-2230: confirm them for a late arrival.',
                      'The area is busy Potomac TRACON airspace: brief the arrival and your SFRA procedures.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 28 miles west-southwest of Washington. Old Town Manassas, the battlefield and Dulles-area '
                      'attractions are drives. Google lists a Virginia Railway Express station in Old Town Manassas, but we did not verify schedules '
                      'or a connection from the airport. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Northern Virginia.',
          'intro': 'Old Town Alexandria is the classic base; Haymarket is quieter and closer to the battlefield. Ratings and addresses are from '
                   'Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Inn at Evergreen',
                     '15890 Berkeley Dr, Haymarket. Google lists it at 4.8 stars from about 218 reviews. 703-743-4711.',
                     'https://innatevergreen.com/'),
                    ('Old Town · 4.6 stars',
                     'The Satire, Autograph Collection',
                     '625 First St, Alexandria. Google lists it at 4.6 stars from about 456 reviews. 703-650-0200.',
                     'https://www.marriott.com/en-us/hotels/waska-the-satire-autograph-collection/overview/'),
                    ('Old Town · 4.5 stars',
                     'Residence Inn by Marriott Alexandria Old Town/Duke Street',
                     '1456 Duke St, Alexandria. Google lists it at 4.5 stars from about 1,174 reviews. 703-548-5474.',
                     'https://www.marriott.com/en-us/hotels/wasdk-residence-inn-alexandria-old-town-duke-street/overview/'),
                    ('Old Town · 4.4 stars',
                     'The Westin Alexandria Old Town',
                     '400 Courthouse Square, Alexandria. Google lists it at 4.4 stars from about 1,851 reviews. 703-253-8600.',
                     'https://www.marriott.com/en-us/hotels/wasxw-the-westin-alexandria-old-town/overview/')]},
 'eat': {'title': 'Waterfront dining in Alexandria and local favorites in Manassas.',
         'intro': 'Restaurants with the best Google ratings in Alexandria and Manassas. These have the best Google ratings among restaurants with a '
                  'good number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Waterfront · 4.8 stars',
                    "Jula's on the Potomac",
                    '44 Canal Center Plaza, 4th Floor, Alexandria. Google lists it at 4.8 stars from about 3,960 reviews. 571-344-9100.',
                    'http://julasotp.com/'),
                   ('Old Town · 4.7 stars',
                    'Old House Cosmopolitan',
                    '1024 Cameron St, Alexandria. Google lists it at 4.7 stars from about 1,113 reviews. 703-717-9361.',
                    'http://www.oldhousecosmopolitan.com/'),
                   ('Manassas · 4.7 stars',
                    'The Black Sheep Restaurant',
                    '9935 Discovery Blvd, Manassas. Google lists it at 4.7 stars from about 2,680 reviews. 703-420-2028.',
                    'https://theblacksheeprestaurant.com/'),
                   ('Greek · 4.7 stars',
                    'Katerinas Greek Cuisine',
                    '9212 Center St, Manassas. Google lists it at 4.7 stars from about 1,973 reviews. 703-361-4976.',
                    'http://katerinasgreekcuisine.com/')]},
 'explore': {'title': 'A battlefield, an aviation museum, a plantation and an old waterfront.',
             'intro': 'We did not verify hours, tickets or timed-entry rules, so check before you go.',
             'items': [('Manassas National Battlefield Park',
                        '6511 Sudley Rd, Manassas; Google lists it at 4.7 stars from about 5,331 reviews.',
                        'http://www.nps.gov/mana/index.htm',
                        'Manassas National Battlefield Park'),
                       ('Steven F. Udvar-Hazy Center',
                        '14390 Air and Space Museum Pkwy, Chantilly, near Dulles; Google lists it at 4.9 stars from about 31,180 reviews.',
                        'https://airandspace.si.edu/visit/udvar-hazy-center',
                        'Udvar-Hazy Center'),
                       ("George Washington's Mount Vernon",
                        '3200 Mount Vernon Memorial Hwy; Google lists it at 4.7 stars from about 17,155 reviews.',
                        'https://www.mountvernon.org/',
                        'Mount Vernon'),
                       ('Torpedo Factory Art Center',
                        '105 N Union St, Old Town Alexandria; Google lists it at 4.6 stars from about 5,149 reviews.',
                        'https://www.torpedofactory.org/',
                        'Torpedo Factory Art Center')]},
 'events': {'url': 'https://www.nps.gov/mana/index.htm',
            'button': 'See the battlefield',
            'cards': [('Summer', 'Battlefield events', 'The National Park Service posts seasonal programs; check the calendar.'),
                      ('Fall', 'Comfortable', 'Fall is comfortable for walking; not verified.'),
                      ('Year round', 'Udvar-Hazy', 'The aviation museum is an indoor option any time.')]},
 'itinerary': {'intro': 'A sample Northern Virginia weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Manassas and Dulles',
                         [('Morning', 'Fly in to KHEF (after filing your DC SFRA flight plan) and visit Manassas National Battlefield.'),
                          ('Afternoon', 'The Udvar-Hazy Center.'),
                          ('Evening', 'Dinner in Old Town Manassas.')]),
                        ('SUNDAY',
                         'Alexandria',
                         [('Morning', 'Mount Vernon.'), ('Afternoon', 'Old Town Alexandria, then back to Manassas before you fly home.')])]},
 'know': [('Airport', 'KHEF is towered, with a 6,200-ft runway.'),
          ('SFRA', 'Inside the DC SFRA: see the Washington, DC guide.'),
          ('Car', 'Car needed.'),
          ('Other guides', 'See Washington, DC, Annapolis and Virginia Hunt Country.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Battlefields, a huge aviation museum and Old Town · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
