"""Generate docs/frisco-mckinney/index.html: Frisco, Plano & McKinney (KTKI). DRAFT.

Facts checked Dec 31, 2026 from AirNav and Google listings. Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices where noted, courtesy cars, attraction hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'frisco-mckinney',
 'name': 'Frisco, Plano & McKinney',
 'state': 'Texas',
 'number': 513,
 'reviewed': 'January 1, 2027',
 'researched': 'January 1, 2027',
 'airport': 'KTKI',
 'nm': 884,
 'flight_time': '~6 hr 1 <small>min</small>',
 'style': 'Car needed',
 'place': 'McKinney, Texas',
 'description': 'Frisco, Plano and McKinney from McKinney National (KTKI): Historic Downtown McKinney, The Star, Toyota Stadium, PGA Frisco and '
                'Legacy West dining.',
 'lede': "A historic square, big resorts and Frisco's sports venues north of Dallas.",
 'intro': 'McKinney National Airport (KTKI) is listed by AirNav as 32 miles north of Dallas, which puts it close to Historic Downtown McKinney and '
          'within a drive of Frisco and Plano. It has a 7,000-ft runway and a tower. It is a good fit for the McKinney square, the Omni resorts in '
          'Frisco and the restaurants at Legacy West. For Uptown and the Arts District use Addison (KADS, main Dallas guide).',
 'pills': ['History', 'Family', 'Dining'],
 'flight': {'title': 'A towered field with a 7,000-foot runway.',
            'intro': 'KTKI has a 7,002 x 150 ft runway (18/36) at about 589 ft elevation; AirNav notes the actual length does not match the '
                     'published value, so check the current Chart Supplement. McKinney Tower is 118.825 and Ground 121.875, both listed 0600-2200, '
                     "with ATIS 119.925 and UNICOM 122.95. AirNav lists McKinney Air Center as the FBO; the FBO's own AirNav text advertises no "
                     'landing fees and U.S. Customs. We did not verify fuel prices, fees, crew cars or hours: call ahead.',
            'fbo': ['McKinney Air Center',
                    '972-547-3401 · UNICOM 122.95',
                    'Also listed on the same line: 972-984-1200',
                    'https://www.airnav.com/airport/KTKI'],
            'notes': ['KTKI sits near the edge of the Dallas Class B: brief the airspace.',
                      'Tower hours are listed 0600-2200: confirm and know the CTAF procedures.',
                      'For Uptown and the Arts District use KADS (main Dallas guide).'],
            'around_title': 'You will want a car.',
            'around': 'AirNav lists the airport 32 miles north of Dallas. Historic Downtown McKinney is close by car; Frisco and Plano are a longer '
                      'drive. We did not verify courtesy cars or rental desks, so ask the FBO.'},
 'stay': {'title': 'Where to stay in Frisco, Plano and McKinney.',
          'intro': 'The Omni resorts are in Frisco; the Grand Hotel is on the McKinney square. Ratings and addresses are from Google listings in '
                   'December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.7 stars',
                     'Omni PGA Frisco Resort & Spa',
                     '4341 PGA Pkwy, Frisco. Google lists it at 4.7 stars from about 1,247 reviews. 469-305-4500.',
                     'https://www.omnihotels.com/hotels/pga-frisco'),
                    ('Hotel · 4.6 stars',
                     'Omni Frisco Hotel at The Star',
                     '11 Cowboys Way, Frisco. Google lists it at 4.6 stars from about 2,128 reviews. 469-287-0000.',
                     'https://www.omnihotels.com/hotels/frisco'),
                    ('Historic · 4.6 stars',
                     'The Grand Hotel',
                     '114 W Louisiana St, McKinney. Google lists it at 4.6 stars from about 494 reviews. 214-726-9250.',
                     'https://www.grandhotelmckinney.com/'),
                    ('Hotel · 4.6 stars',
                     'Renaissance Dallas at Plano Legacy West Hotel',
                     '6007 Legacy Dr, Plano. Google lists it at 4.6 stars from about 1,691 reviews. 469-925-1800.',
                     'https://www.marriott.com/en-us/hotels/dalbp-renaissance-dallas-at-plano-legacy-west-hotel/overview/')]},
 'eat': {'title': 'Barbecue, Italian and a chophouse on the square.',
         'intro': 'Frisco and McKinney restaurants with the best Google ratings. These have the best Google ratings among restaurants with a good '
                  'number of reviews (January 2027). We did not verify hours, so check before you go.',
         'cards': [('Barbecue · 4.8 stars',
                    'Hutchins BBQ',
                    '9225 Preston Rd, Frisco. Google lists it at 4.8 stars from about 15,394 reviews. 972-377-2046.',
                    'https://hutchinsbbq.com/'),
                   ('Italian · 4.8 stars',
                    'Salute Italian Restaurant Frisco',
                    '5480 FM 423 #100, Frisco. Google lists it at 4.8 stars from about 2,269 reviews. 214-407-7402.',
                    'http://saluteitalianfrisco.com/'),
                   ('Restaurant · 4.7 stars',
                    'Harvest at the Masonic',
                    '215 N Kentucky St, McKinney. Google lists it at 4.7 stars from about 2,043 reviews. 214-726-0251.',
                    'https://www.harvesttx.com/'),
                   ('Steakhouse · 4.7 stars',
                    "Rick's Chophouse",
                    '107 N Kentucky St, McKinney. Google lists it at 4.7 stars from about 2,311 reviews. 214-726-9251.',
                    'http://rickschophouse.com/')]},
 'explore': {'title': 'A historic square, a nature museum and a soccer stadium.',
             'intro': 'We did not verify hours or tickets, so check before you go.',
             'items': [('Historic Downtown McKinney',
                        '111 N Tennessee St; shops, restaurants and the courthouse square. Google lists it at 4.8 stars from about 1,448 reviews.',
                        'http://www.downtownmckinney.com/',
                        'Historic Downtown McKinney'),
                       ('Heard Natural Science Museum & Wildlife Sanctuary',
                        '1 Nature Pl, McKinney; Google lists it at 4.6 stars from about 1,114 reviews.',
                        'http://www.heardmuseum.org/',
                        'Heard Museum'),
                       ('Toyota Stadium',
                        '9200 World Cup Way, Frisco, home stadium of FC Dallas; Google lists it at 4.6 stars from about 4,183 reviews. Check the '
                        'match calendar.',
                        'http://www.fcdallas.com/',
                        'Toyota Stadium'),
                       ('Stonebriar Centre',
                        '2601 Preston Rd, Frisco, a large shopping mall; Google lists it at 4.5 stars from about 15,584 reviews.',
                        'https://www.shopstonebriar.com/en.html',
                        'Stonebriar Centre')]},
 'events': {'url': 'http://www.downtownmckinney.com/',
            'button': 'See Historic Downtown McKinney',
            'cards': [('Spring and fall', 'Square and patios', 'The most comfortable seasons for the McKinney square.'),
                      ('Summer', 'Heat', 'Plan indoor stops in the afternoon.'),
                      ('Year round', 'Shopping and dining', 'Frisco and Legacy West have plenty of indoor options.')]},
 'itinerary': {'intro': 'A sample McKinney and Frisco weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'McKinney',
                         [('Morning', 'Fly in to KTKI and take a car to the McKinney square.'),
                          ('Afternoon', 'Shops on the square and the Heard Museum.'),
                          ('Evening', 'Dinner at Harvest at the Masonic.')]),
                        ('SUNDAY', 'Frisco', [('Morning', 'Barbecue at Hutchins, then The Star or Stonebriar.'), ('Afternoon', 'Fly home.')])]},
 'know': [('Airport', 'KTKI is listed 32 miles north of Dallas.'),
          ('Car', 'Car needed.'),
          ('Airspace', 'Near the edge of the Dallas Class B: brief it.'),
          ('Other guide', 'For Uptown and the Arts District see the main Dallas guide.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · The McKinney square and Frisco · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
