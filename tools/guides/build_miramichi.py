"""Generate docs/miramichi/index.html: Miramichi & the Salmon River (CYCH).

Facts checked Dec 30, 2026 from: airport directories (airport), the airport commission and Google listings. Canada Flight Supplement data was not available to us.
Hotel and restaurant ratings, addresses and phones come from Google Places listings (Dec 2026). Not verified, so left out: fuel prices, courtesy cars, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {'slug': 'miramichi',
 'name': 'Miramichi & the Salmon River',
 'state': 'New Brunswick',
 'number': 494,
 'reviewed': 'December 29, 2026',
 'researched': 'December 29, 2026',
 'airport': 'CYCH',
 'nm': 1007,
 'flight_time': '~6 hr 51 <small>min</small>',
 'style': 'Car needed',
 'place': 'Miramichi, New Brunswick',
 'description': 'A river city famous for Atlantic salmon fishing, with a riverside park, a national historic island and a Mi’kmaq heritage park, '
                'from a 10,006-ft runway.',
 'lede': 'Salmon rivers and a very long runway.',
 'intro': 'Miramichi is a river city in northeastern New Brunswick, long known for Atlantic salmon fishing on the Miramichi River. It has a '
          'waterfront park, a hotel on the river, Irish pubs, a national historic site on an island and a Mi’kmaq heritage park nearby. The airport '
          '(CYCH) has a 10,006-ft runway, much longer than the town needs. Canada is an international flight, so read the border box first.',
 'pills': ['History', 'Outdoors', 'Dining'],
 'flight': {'title': 'A 10,006-ft runway with Irving fuel.',
            'intro': 'CYCH is at about 110 ft with no control tower. Directories list a runway 09/27 of about 10,006 x 150 ft, asphalt, with older '
                     'runways closed or used only by gliders. Irving is the fuel brand, with an airport phone of 506-778-1031 on SkyVector; the '
                     'airport commission says fuelling is done by a technician on a schedule that varies. The commission’s website lists ground '
                     'handling such as towing, de-icing and ground power. Confirm runway data, frequencies and hours in the Canada Flight Supplement '
                     'and NOTAMs; directory data for Canadian fields is not always complete or correct. We did not verify fuel prices or fees.',
            'fbo': ['Miramichi Airport Commission',
                    'Runs the airport and ground services; phone per SkyVector',
                    '506-778-1031',
                    'https://www.miramichiairport.com/'],
            'notes': ['One directory says CYCH is not an airport of entry, and others say customs is not confirmed, so from the U.S. clear Canadian '
                      'customs first at an airport of entry, such as Fredericton (CYFC).',
                      'Fuelling is scheduled; call ahead before you rely on fuel.',
                      'No tower; use CTAF and check NOTAMs.'],
            'around_title': 'You will want a car.',
            'around': 'We did not find a rental car desk or taxi we could confirm at the airport; arrange a car or a ride ahead. The riverfront and '
                      'downtown are a short drive.'},
 'stay': {'title': 'Where to stay near Miramichi.',
          'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
          'cards': [('Our pick · 4.4 stars',
                     'Rodd Miramichi River',
                     'A riverside hotel. Google lists it at 4.4 stars from about 815 reviews. 506-773-3111.',
                     None),
                    ('Hotel · 4.3 stars',
                     'Ramada by Wyndham Miramichi',
                     'Google lists it at 4.3 stars from about 268 reviews. 506-627-1999.',
                     'https://www.wyndhamhotels.com/'),
                    ('Hotel · 4.3 stars',
                     'Travelodge by Wyndham Miramichi',
                     'Google lists it at 4.3 stars from about 302 reviews. 506-622-0302.',
                     'https://www.wyndhamhotels.com/'),
                    ('Hotel · 4.2 stars',
                     'Days Inn by Wyndham Miramichi',
                     'Google lists it at 4.2 stars from about 391 reviews. 506-300-7868.',
                     'https://www.wyndhamhotels.com/')]},
 'eat': {'title': 'Irish pubs, a grill and a bistro.',
         'intro': 'These have the best Google ratings among Miramichi restaurants with a large number of reviews (December 2026). We did not verify '
                  'hours, so check before you go.',
         'cards': [('Grill · 4.5 stars',
                    'Mike’s Bar and Grill',
                    'Google lists it at 4.5 stars from about 862 reviews. 506-622-7752.',
                    'http://www.mikesbargrill.com/'),
                   ('Irish pub · 4.5 stars',
                    'O’Donaghue’s Irish Pub',
                    'Google lists it at 4.5 stars from about 814 reviews. 506-773-7004.',
                    'http://www.odonaghues.com/'),
                   ('Bistro · 4.5 stars',
                    'Namaste Bistro',
                    'Google lists it at 4.5 stars from about 494 reviews. 506-773-3131.',
                    'http://www.namastebistro.ca/'),
                   ('Pub · 4.5 stars',
                    'Hennessy’s',
                    'Google lists it at 4.5 stars from about 217 reviews. 506-836-2710.',
                    'http://www.hennessyspub.ca/')]},
 'explore': {'title': 'A salmon river, an island and a heritage park.',
             'intro': 'We did not verify hours, seasons or licences, so check before you go.',
             'items': [('Miramichi River',
                        'Known for Atlantic salmon fishing; a fishing licence and local rules apply, so check with the province.',
                        'https://www.google.com/maps/search/?api=1&query=Miramichi%20River%20New%20Brunswick',
                        'Map'),
                       ('Beaubears Island National Historic Site',
                        'A river island with a shipbuilding and Acadian history; check Parks Canada for access.',
                        'https://www.google.com/maps/search/?api=1&query=Beaubears%20Island%20National%20Historic%20Site%20Miramichi',
                        'Parks Canada'),
                       ('Metepenagiag Heritage Park',
                        'A Mi’kmaq heritage park near Red Bank; check the season.',
                        'https://www.google.com/maps/search/?api=1&query=Metepenagiag%20Heritage%20Park',
                        'Map'),
                       ('Ritchie Wharf Park',
                        'A waterfront park with a boardwalk and lighthouse on the river.',
                        'https://www.google.com/maps/search/?api=1&query=Ritchie%20Wharf%20Miramichi',
                        'Map')]},
 'events': {'url': 'https://www.tourismnewbrunswick.ca/',
            'button': 'See Tourism New Brunswick',
            'cards': [('Summer', 'Salmon season', 'Salmon fishing and most sites are in summer; check the dates.'),
                      ('Fall', 'Foliage', 'Fall colours along the river.'),
                      ('Winter', 'Cold season', 'Winters are cold and snowy; plan for de-icing.')]},
 'itinerary': {'intro': 'A sample Miramichi weekend. Nothing is booked and no hours are confirmed.',
               'days': [('SATURDAY',
                         'The river',
                         [('Morning', 'Clear customs at Fredericton, fly on and pick up a car.'),
                          ('Afternoon', 'Ritchie Wharf Park and the riverfront.'),
                          ('Evening', 'Dinner at O’Donaghue’s.')]),
                        ('SUNDAY',
                         'History and home',
                         [('Morning', 'Metepenagiag Heritage Park or Beaubears Island.'),
                          ('Afternoon', 'Return, fuel up, call CANPASS and fly home.')])]},
 'know': [('International', 'Land first at a Canadian airport of entry, then fly on.'),
          ('Fuel', 'Fuelling is scheduled; call ahead.'),
          ('Licence', 'Fishing needs a licence.'),
          ('Car', 'You need a car.')]}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Salmon rivers and a very long runway · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
