"""Generate docs/maniwaki/index.html: Maniwaki, Quebec (CYMW), as a two-stop weekend with customs at Ottawa (CYOW)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'maniwaki', 'name': 'Maniwaki', 'state': 'Québec', 'number': 364,
    'reviewed': 'December 14, 2026', 'researched': 'December 14, 2026',
    'airport': 'CYMW', 'nm': 768, 'flight_time': '~5 hr 22 <small>min</small>', 'style': 'Customs at Ottawa, then a 25-minute hop north',
    'place': 'Maniwaki, Québec',
    'description': 'A two-stop summer weekend: clear customs and spend a night in Ottawa, then hop 59 nm north to Maniwaki, a river town in the lake country of the Gatineau Valley, for a riverside hotel, hiking at Mont Morissette, Lac Blue Sea, golf and fishing.',
    'lede': 'A night in the capital, then the lakes.',
    'intro': 'Maniwaki sits where the Désert River meets the Gatineau, about 90 minutes by road north of Ottawa and 25 minutes by air. Around it is the Vallée-de-la-Gatineau: lakes, forest, small villages and very few crowds. Maniwaki has no customs, so this is a two-stop weekend. Clear customs at Ottawa and spend a night in the capital, then fly north for a riverside hotel, a hike above Lac Blue Sea, a round of golf or a day on the water.',
    'pills': ['Lakes', 'Hiking', 'Fishing'],
    'flight': {
        'title': 'Customs at Ottawa first, then Maniwaki.',
        'intro': 'CYMW, Maniwaki, has one runway, 03/21, at 4,921 ft by 150 ft, asphalt, with low-intensity approach lights, at 659 ft elevation. Traffic is on 122.8 (UNICOM at limited hours), and Québec Radio is on 123.475. There are no instrument approaches, so plan on VFR. Maniwaki is not an airport of entry: land at Ottawa (CYOW) first and clear customs there (see our Ottawa guide), then fly the 59 nm north as a domestic flight.',
        'fbo': ['Maniwaki Airport (Régie intermunicipale)', 'Maniwaki Airport, Messines area, QC · ATF 122.8', '819-441-4567', ''],
        'notes': ['The operator is listed as attended 13–22Z from May to September. At other times, 1 hour’s notice and a call-out charge apply. 100LL and Jet A-1 are listed from the Town of Maniwaki; confirm fuel when you call.',
                  'Winter maintenance is limited, with delays for snow removal. This is a May-to-September trip.',
                  'Leaving Canada, no Canadian customs stop is needed; clear U.S. customs at a U.S. airport of entry such as Ogdensburg (KOGS), about 100 nm south, or Watertown (KART). File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                  'Extend the trip on the way home: the Thousand Islands, by Watertown, for boat tours, castles and St. Lawrence fishing (see our Thousand Islands guide), or Mont-Tremblant, a 51-nm domestic hop east, for hiking and lakes.',
                  'Summer thunderstorms; fog on lakes and rivers on cool mornings.'],
        'around_title': 'Arrange your ride before you go.',
        'around': 'Maniwaki is about 15 minutes north of the airport by road. We found no rental-car office or taxi company in town, so ask your hotel about a pickup, or the airport operator for local options, before you fly. Car dealers in Maniwaki may rent vehicles; call ahead. In town, the hotels and restaurants are close together; for Lac Blue Sea, Mont Morissette and the golf course you’ll need a car or a ride.',
    },
    'stay': {
        'title': 'On the river in Maniwaki.',
        'intro': 'Two well-reviewed hotels in town. For the Ottawa night, see our Ottawa guide. Rates need travel dates.',
        'cards': [
            ('Our pick · On the water', 'Château Logue', 'A riverside hotel with about 50 rooms, many with river views, an indoor pool, a spa and Le Bistro 1887 with a terrace over the water. 819-449-4848.', 'https://www.chateaulogue.com/'),
            ('In town · Pool and pub', 'Auberge du Draveur', 'A large inn on Rue Principale with an indoor pool, two spas and the popular Le Rabaska pub. 819-449-7022.', 'https://aubergedraveur.com/'),
        ],
    },
    'eat': {
        'title': 'A riverside bistro and a lively pub.',
        'intro': 'Menus are in French and English in most places; call ahead for hours, which change with the season.',
        'cards': [
            ('Dinner · Lively', 'Resto Pub Le Rabaska', 'The town’s best-reviewed pub, at the Auberge du Draveur, with singers on weekend nights.', 'https://restolerabaska.ca/'),
            ('Dinner · On the water', 'Le Bistro 1887', 'The bistro at Château Logue, with a terrace looking over the river. 819-306-4848.', 'https://www.chateaulogue.com/index.php/restaurant'),
            ('Lunch or dinner · Downtown', 'Resto Le Notre-Dame', 'A well-reviewed local restaurant on Rue Notre-Dame.', 'https://www.facebook.com/Restonotredame'),
        ],
    },
    'explore': {
        'title': 'Lakes, a lookout hike and the river.',
        'intro': 'Pick one big outing a day and leave room for the water.',
        'items': [
            ('Parc régional du Mont Morissette', 'Hiking trails with views over the lake country, near Lac Blue Sea, about 25 minutes from Maniwaki.', 'http://www.bluesea.ca/index.php/communaute/mont-morissette', 'Park'),
            ('Lac Blue Sea', 'A clear lake ringed by cottages, for swimming and paddling. Visiting boats must stop at the boat-washing station.', gmap('Lac Blue Sea Quebec'), 'Map'),
            ('Gatineau and Désert rivers', 'Paddling and fishing where the two rivers meet in town. Fishing in Québec needs a provincial sport-fishing licence.', gmap('Rivière Désert Maniwaki'), 'Map'),
            ('Club de Golf Algonquin', 'A golf course in Messines, near the airport.', 'http://www.golfalgonquin.ca/', 'Golf'),
            ('The Vallée-de-la-Gatineau', 'Trails, lakes, equipment rentals and villages around Maniwaki, from the regional tourism office.', 'https://tourismeoutaouais.com/en/blog/discover-vallee-de-la-gatineau', 'Tourisme Outaouais'),
            ('Ottawa', 'Your first night: Parliament Hill, the Rideau Canal and the Canada Aviation and Space Museum.', 'https://wingawayweekends.com/ottawa/', 'Ottawa guide'),
        ],
    },
    'events': {
        'url': 'https://tourismeoutaouais.com/en/', 'button': 'Browse Outaouais events',
        'cards': [
            ('June–August', 'Lake season', 'Warm water, long evenings and the airport attended every day.'),
            ('Late September', 'Fall colour', 'Red maples over the lakes. The airport is attended through September.'),
            ('Winter', 'Snowmobile country', 'Popular by road, but limited runway maintenance makes it a poor time to fly in.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample long weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Ottawa', [
                ('Arrival', 'Land at CYOW and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Walk the canal locks to Parliament Hill.'),
                ('Evening', 'Dinner in the ByWard Market; stay in Ottawa.')]),
            ('DAY 2', 'Hop to Maniwaki', [
                ('Morning', 'Fly the 59 nm north to CYMW, with your ride arranged.'),
                ('Afternoon', 'Check in at Château Logue and walk the river.'),
                ('Evening', 'Dinner and music at Le Rabaska.')]),
            ('DAY 3', 'Lakes', [
                ('Morning', 'Hike Mont Morissette.'),
                ('Afternoon', 'Swim or paddle at Lac Blue Sea, or golf at Algonquin.'),
                ('Evening', 'Dinner on the terrace at Le Bistro 1887.')]),
            ('DAY 4', 'Home or onward', [
                ('Before leaving', 'File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Fly', 'Clear U.S. customs at Ogdensburg or Watertown. Stay a night in the Thousand Islands, or continue home.')]),
        ],
    },
    'know': [
        ('Customs', 'None at Maniwaki: clear at Ottawa first.'),
        ('Ride', 'No taxi or rental confirmed in town; arrange a pickup.'),
        ('Airport hours', 'Attended May to September; call-out fee otherwise.'),
        ('Best season', 'June to September.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
