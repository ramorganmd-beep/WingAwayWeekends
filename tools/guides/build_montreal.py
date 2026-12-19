"""Generate docs/montreal/index.html: Montreal, Quebec, via Montréal Metropolitan / St-Hubert (CYHU)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'montreal', 'name': 'Montreal', 'state': 'Quebec', 'number': 360,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'CYHU', 'nm': 755, 'flight_time': '~5 hr 17 <small>min</small>', 'style': 'Taxi or rental car; walk Old Montreal',
    'place': 'Montreal, Quebec',
    'description': 'A French-speaking city an easy flight from the Northeast: Old Montreal’s cobblestone streets and the Notre-Dame Basilica, bagels and smoked meat, Mount Royal’s lookouts, the Jean-Talon Market and some of North America’s best restaurants. Land at St-Hubert, across the river from downtown.',
    'lede': 'Cobblestones, croissants and a mountain in the middle.',
    'intro': 'Montreal feels like a trip to Europe without the ocean crossing. Old Montreal’s 18th- and 19th-century streets run down to the Old Port on the St. Lawrence, the Notre-Dame Basilica glows inside with blue and gold, and the city’s restaurants rank with any in North America. Climb Mount Royal for the view, eat a bagel from a wood-fired oven, and spend an afternoon in the Jean-Talon Market. The general aviation airport, Montréal Metropolitan at St-Hubert, is on the south shore, about 20 to 30 minutes from Old Montreal by car.',
    'pills': ['Food', 'History', 'City'],
    'flight': {
        'title': 'St-Hubert, across the river.',
        'intro': 'CYHU, Montréal Metropolitan Airport (St-Hubert), has three runways, the longest 06L/24R at about 7,800 ft by 150 ft, at 90 ft elevation. It’s towered, with a mandatory frequency when the tower is closed; listen to the ATIS and check the Canada Flight Supplement for current frequencies and hours. Landing fees apply. It is an airport of entry for small private aircraft (AOE/15), but customs is listed for weekdays only, 1330–0300Z Monday to Friday, except holidays.',
        'fbo': ['H-18 FBO', 'Montréal Metropolitan Airport, Longueuil, QC · private advisory 122.8', '450-468-4400'],
        'notes': ['Plan to arrive on a weekday: customs at St-Hubert isn’t listed on weekends or holidays. Leaving Canada on a Sunday is fine, since Canada has no outbound customs.',
                  'LUX FBO (514-312-1885) is another option. 100LL and Jet A-1 are listed; no live fuel price is shown. Ask the FBO about parking for the weekend, since the Canada Flight Supplement notes limits on extended parking.',
                  'About 755 nm from Myrtle Beach: plan one fuel stop, and a U.S. customs airport such as Plattsburgh or Burlington on the way home. See the Flying to Canada checklist below.',
                  'Busy Class C airspace around Montréal-Trudeau to the west. Winters are long and cold, with snow and ice from about December to March.'],
        'around_title': 'Cross the river, then walk.',
        'around': 'Taxis and car rental are listed at the airport; Enterprise has an office in St-Hubert (579-274-1004). Old Montreal is about 20 to 30 minutes over the Jacques-Cartier or Champlain bridge, depending on traffic. Once you’re downtown, walk, take the Métro or a taxi; parking is expensive, so many visitors skip the car.',
    },
    'stay': {
        'title': 'Old Montreal or downtown.',
        'intro': 'Stay in Old Montreal for cobblestones and the river; downtown for shopping and the museums. Rates need travel dates.',
        'cards': [
            ('Our pick · Old Port', 'Auberge du Vieux-Port', 'A boutique hotel in an old stone warehouse facing the Old Port, with a rooftop terrace in summer.', 'https://aubergeduvieuxport.com/'),
            ('Old Montreal · Boutique', 'Hotel Nelligan', 'A stylish hotel in 19th-century buildings on Rue St-Paul, steps from the basilica.', 'https://hotelnelligan.com/'),
            ('Downtown · Classic', 'The Ritz-Carlton Montreal', 'The grand 1912 hotel on Sherbrooke Street, near the Museum of Fine Arts.', 'https://www.ritzcarlton.com/en/hotels/yulrm-the-ritz-carlton-montreal/'),
        ],
    },
    'eat': {
        'title': 'Tasting menus and a bagel at midnight.',
        'intro': 'Reserve the dinners well ahead, especially on weekends.',
        'cards': [
            ('Friday dinner · Québécois', 'Toqué!', 'Chef Normand Laprise’s landmark restaurant, with tasting menus from Québec farms.', 'https://www.restaurant-toque.com/'),
            ('Saturday dinner · Old Montreal', 'Le Club Chasse et Pêche', 'A romantic, dark-wood dining room in Old Montreal.', 'http://www.leclubchasseetpeche.com/'),
            ('Dinner · Seafood', 'Garde Manger', 'Chef Chuck Hughes’s lively seafood restaurant in Old Montreal.', 'http://gardemanger.ca/'),
            ('Dinner · Little Burgundy', 'Joe Beef', 'A famous, old-school steak and seafood restaurant; book far ahead.', 'http://joebeef.com/'),
            ('Lunch · Smoked meat', 'Schwartz’s Deli', 'Montreal smoked meat since 1928. Expect a line.', 'https://www.schwartzsdeli.com/'),
            ('Breakfast · Bakery', 'Olive et Gourmando', 'A busy Old Montreal café for pastries and sandwiches.', 'http://oliveetgourmando.com/'),
        ],
    },
    'explore': {
        'title': 'A basilica, a market and the mountain.',
        'intro': 'Old Montreal is best on foot; take a taxi to the market and the mountain.',
        'items': [
            ('Notre-Dame Basilica', 'The 1820s basilica on Place d’Armes, with a deep-blue, gold-starred interior. The evening AURA light show is worth booking.', 'https://www.basiliquenotredame.ca/', 'Basilica'),
            ('Old Montreal and the Old Port', 'Cobblestone streets, Place Jacques-Cartier and the waterfront promenade along the St. Lawrence.', gmap('Old Port of Montreal'), 'Map'),
            ('Pointe-à-Callière', 'The archaeology and history museum, built over the site where Montreal was founded.', 'https://pacmusee.qc.ca/', 'Museum'),
            ('Mount Royal', 'Walk or take a taxi up to the Kondiaronk Belvedere for the view over downtown.', gmap('Kondiaronk Belvedere Montreal'), 'Map'),
            ('Jean-Talon Market', 'One of North America’s great open-air markets, in Little Italy. Combine it with a St-Viateur bagel in Mile End.', 'https://www.marchespublics-mtl.com/marches/jean-talon/', 'Market'),
            ('Montreal Museum of Fine Arts', 'Québec, Canadian and world art on Sherbrooke Street.', 'https://www.mbam.qc.ca/', 'MMFA'),
        ],
    },
    'events': {
        'url': 'https://www.mtl.org/en', 'button': 'Browse Montreal events',
        'cards': [
            ('June', 'Canadian Grand Prix', 'Formula 1 on Île Notre-Dame. Hotels sell out and prices jump.'),
            ('Late June to July', 'Festival season', 'The International Jazz Festival and Just for Laughs fill downtown.'),
            ('January to February', 'Winter festivals', 'Igloofest and Montréal en Lumière, for those who don’t mind the cold.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample long weekend; arrive on a weekday for customs. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYHU and clear customs (weekdays), subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in and walk Old Montreal.'),
                ('Evening', 'Dinner at Garde Manger.')]),
            ('DAY 2', 'Old Montreal', [
                ('Morning', 'Olive et Gourmando, then Pointe-à-Callière.'),
                ('Afternoon', 'The Old Port and the basilica.'),
                ('Evening', 'Dinner at Toqué!, then the AURA show.')]),
            ('DAY 3', 'Market and mountain', [
                ('Morning', 'Jean-Talon Market and a bagel in Mile End.'),
                ('Afternoon', 'Mount Royal and the lookout.'),
                ('Evening', 'Dinner at Le Club Chasse et Pêche.')]),
            ('DAY 4', 'Home', [
                ('Before leaving', 'File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Fly home', 'Clear U.S. customs at Plattsburgh or Burlington, then continue south.')]),
        ],
    },
    'know': [
        ('Weekday customs', 'St-Hubert customs is listed Monday to Friday only.'),
        ('French first', 'Signs and menus are in French; English is widely spoken downtown.'),
        ('Border', 'eAPIS out (wait for CBP departure clearance), CANPASS in, and before the flight home, U.S. arrival eAPIS and CBP permission to land at a U.S. airport of entry.'),
        ('Best season', 'May to October; December for the holidays.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
