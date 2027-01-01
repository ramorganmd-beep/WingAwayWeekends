"""Generate docs/arlington-grand-prairie/index.html: Arlington & Grand Prairie (KGKY). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'arlington-grand-prairie',
 'name': 'Arlington & Grand Prairie',
 'state': 'Texas',
 'number': 514,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KGKY',
 'nm': 914,
 'flight_time': '~6 hr 13 <small>min</small>',
 'style': 'Car needed',
 'place': 'Arlington, Texas',
 'description': 'Arlington and Grand Prairie from Arlington Municipal (KGKY): AT&T Stadium, Globe Life Field, Texas Live! and Six Flags Over Texas.',
 'lede': 'Stadiums, a ballpark and a theme park, minutes from the runway.',
 'intro': 'Arlington Municipal Airport (KGKY) is about four miles south of Arlington. Its FBO says it is minutes from Globe Life Field and AT&T '
          'Stadium, and the entertainment district, Texas Live! and Six Flags Over Texas are in the same area. It has a 6,080-ft concrete runway and '
          'a tower. For Uptown and the Arts District use Addison (KADS, main Dallas guide); for Fort Worth see our Fort Worth guide.',
 'pills': ['Family', 'Sports', 'Dining'],
 'flight': {'title': 'A towered field with a 6,080-foot runway.',
            'intro': 'KGKY has a 6,080 x 100 ft concrete runway (16/34) at about 628 ft elevation. Arlington Tower is 128.625 and Ground 121.875, '
                     'both listed 0700-2100, with an ASOS on 127.375. AirNav lists Arlington Air Center as the FBO. We did not verify fuel prices, '
                     'fees, crew cars or hours: call ahead, especially on game days.',
            'fbo': ['Arlington Air Center', '817-557-0350', 'Listed on AirNav; UNICOM not shown', 'https://www.airnav.com/airport/KGKY'],
            'notes': ['KGKY is in the Dallas-Fort Worth Class B: brief the airspace.',
                      'Tower hours are listed 0700-2100, shorter than at the bigger fields: confirm and plan your arrival time.',
                      'Check for temporary flight restrictions on game days at the stadiums.'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport about four miles south of Arlington. The stadiums and Six Flags are a short drive; we did not verify '
                      'courtesy cars, rental desks or event parking, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Arlington.',
          'intro': 'Most of these are in the Entertainment District, near the stadiums. Ratings and addresses are from Google listings in December '
                   '2026; confirm rates and availability.',
          'cards': [('Our pick · 4.8 stars',
                     'Drury Plaza Hotel Dallas Arlington',
                     '101 W Road to Six Flags St. Google lists it at 4.8 stars from about 613 reviews. 817-261-2100.',
                     'https://www.druryhotels.com/locations/dallas-tx/drury-plaza-hotel-dallas-arlington'),
                    ('Boutique · 4.7 stars',
                     'The Sanford House Inn & Spa',
                     '506 N Center St. Google lists it at 4.7 stars from about 627 reviews. 817-861-2129.',
                     'http://www.thesanfordhouse.com/'),
                    ('Hotel · 4.6 stars',
                     'Live! by Loews - Arlington, Texas',
                     '1600 E Randol Mill Rd. Google lists it at 4.6 stars from about 2,481 reviews. 682-277-4911.',
                     'https://www.loewshotels.com/live-by-loews-arlington-texas'),
                    ('Hotel · 4.5 stars',
                     'Loews Arlington Hotel & Convention Center',
                     '888 Nolan Ryan Expy. Google lists it at 4.5 stars from about 1,689 reviews. 682-318-2810.',
                     'https://www.loewshotels.com/arlington-hotel')]},
 'eat': {'title': 'Downtown Arlington restaurants.',
         'intro': 'Arlington restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good number of '
                  'reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Restaurant · 4.8 stars',
                    'Rodeo & Rye',
                    '213 E Front St. Google lists it at 4.8 stars from about 772 reviews. 682-270-0254.',
                    'https://www.rodeoandrye.com/'),
                   ('Restaurant · 4.7 stars',
                    'Cafe Americana',
                    '403 E Main St. Google lists it at 4.7 stars from about 567 reviews. 682-270-0041.',
                    'http://cafeamericanatx.com/'),
                   ('Restaurant · 4.7 stars',
                    'Restaurant506',
                    '506 N Center St, at The Sanford House. Google lists it at 4.7 stars from about 476 reviews. 817-801-5541.',
                    'https://www.thesanfordhouse.com/restaurant506/'),
                   ('Breakfast and lunch · 4.7 stars',
                    "Huckleberry's Breakfast & Lunch",
                    '209 N Pecan St Ste 101. Google lists it at 4.7 stars from about 1,519 reviews. 817-557-0098.',
                    'https://huckleberrys.com/')]},
 'explore': {'title': 'Two stadiums, an entertainment district and a theme park.',
             'intro': 'We did not verify hours, tickets or event dates, so check before you go.',
             'items': [('Globe Life Field',
                        "734 Stadium Dr E, the Texas Rangers' ballpark; Google lists it at 4.7 stars from about 13,942 reviews. Check the game "
                        'calendar.',
                        'https://www.mlb.com/rangers/ballpark/globe-life-field',
                        'Globe Life Field'),
                       ('AT&T Stadium',
                        '1 AT&T Way, home of the Dallas Cowboys; Google lists it at 4.6 stars from about 263 reviews for the tour listing. Check '
                        'tours and event dates.',
                        'https://www.attstadium.com/tours',
                        'AT&T Stadium tours'),
                       ('Texas Live!',
                        '1650 E Randol Mill Rd, a dining and entertainment complex by the ballpark; Google lists it at 4.6 stars from about 13,247 '
                        'reviews.',
                        'https://texas-live.com/',
                        'Texas Live!'),
                       ('Six Flags Over Texas',
                        'A theme park in Arlington; Google lists it at 4.3 stars from about 40,495 reviews. Check the season and hours.',
                        'https://www.sixflags.com/overtexas',
                        'Six Flags Over Texas')]},
 'events': {'url': 'https://www.mlb.com/rangers/ballpark/globe-life-field',
            'button': 'See Globe Life Field',
            'cards': [('Baseball season', 'Rangers games', 'Check the schedule before you book: game days are busy.'),
                      ('Fall', 'Football', 'Cowboys games at AT&T Stadium draw big crowds and flight restrictions may apply.'),
                      ('Year round', 'Indoor stops', 'Texas Live! and the stadium tours work in any weather.')]},
 'itinerary': {'intro': 'A sample Arlington weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'Stadium district',
                         [('Morning', 'Fly in to KGKY and take a car to the Entertainment District.'),
                          ('Afternoon', 'AT&T Stadium tour or Six Flags.'),
                          ('Evening', 'Dinner at Texas Live! or Rodeo & Rye.')]),
                        ('SUNDAY',
                         'Downtown Arlington',
                         [('Morning', "Breakfast at Huckleberry's."), ('Afternoon', 'Globe Life Field tour or a game if one is scheduled.')])]},
 'know': [('Airport', 'KGKY is about four miles south of Arlington.'),
          ('Car', 'Car needed.'),
          ('Airspace', 'DFW Class B: brief it.'),
          ('Game days', 'Check TFRs and event traffic.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Stadiums and a theme park · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
