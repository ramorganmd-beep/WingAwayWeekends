"""Generate docs/ottawa/index.html: Ottawa, Ontario, via Ottawa Macdonald-Cartier (CYOW), with Rockcliffe (CYRO) as an option."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'ottawa', 'name': 'Ottawa', 'state': 'Ontario', 'number': 361,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'CYOW', 'nm': 715, 'flight_time': '~5 hr 1 <small>min</small>', 'style': 'Taxi to downtown; walk the core',
    'place': 'Ottawa, Ontario',
    'description': 'Canada’s capital on the Ottawa River: Parliament Hill, the Rideau Canal, the ByWard Market, the national museums and, at Rockcliffe, the Canada Aviation and Space Museum. A walkable city with grand hotels and good restaurants.',
    'lede': 'A capital on the river, and an aviation museum next to a runway.',
    'intro': 'Ottawa is a capital you can see on foot. Parliament Hill stands above the Ottawa River, the Rideau Canal runs through the middle of town to the locks below the Château Laurier, and the ByWard Market fills with restaurants and patios a few blocks away. The national museums are close by: the National Gallery, the Canadian War Museum and, across the river in Gatineau, the Canadian Museum of History. For pilots, the Canada Aviation and Space Museum sits beside Rockcliffe Airport, about 10 minutes from downtown.',
    'pills': ['History', 'Museums', 'Aviation'],
    'flight': {
        'title': 'Clear at the international airport, or Rockcliffe with CANPASS.',
        'intro': 'CYOW, Ottawa Macdonald-Cartier International, has three runways, the longest 14/32 at 10,005 ft, at 377 ft elevation, with a tower, ATIS and Class C airspace. It’s a full airport of entry: call your FBO on its private advisory frequency before landing and ask them to tell customs where you’ll park. The Canada Flight Supplement lists customs clearance at Apron II, 12–05Z, with one hour’s notice.',
        'fbo': ['Ottawa Flying Club (North Field)', '20 Lindbergh Private, Ottawa, ON · private advisory 123.35', '613-523-2142', 'http://ofc.ca/'],
        'notes': ['Other FBOs are listed on the South Field: Innotech/Execaire/Shell Aerocentre (123.0) and World Fuel Services/Skyservice/Air Elite (129.85, 613-739-3776). 100LL and Jet A-1 are listed; no live fuel price is shown.',
                  'Rockcliffe (CYRO), on the river about 10 minutes from downtown, has a 3,319-ft runway, 100LL with one hour’s notice and the aviation museum next door. It is listed for customs only for CANPASS permit holders (AOE/CAN); without CANPASS, clear at CYOW first. Rockcliffe Flying Club: 613-746-4425, cyro.ca.',
                  'About 715 nm from Myrtle Beach: plan one fuel stop, and a U.S. customs airport such as Ogdensburg or Watertown on the way home. See the Flying to Canada checklist below.',
                  'Long, cold winters, with snow from about December to March; summer thunderstorms.'],
        'around_title': 'A short taxi ride.',
        'around': 'Taxis and car rental are at the airport terminal; downtown is about 20 minutes away. From Rockcliffe, it’s about 10 minutes. Downtown Ottawa, Parliament Hill, the ByWard Market and most museums are within walking distance of each other, so you can skip the car.',
    },
    'stay': {
        'title': 'By the canal and the market.',
        'intro': 'Stay downtown and walk everywhere. Rates need travel dates.',
        'cards': [
            ('Our pick · Landmark', 'Fairmont Château Laurier', 'The 1912 limestone château beside Parliament Hill and the Rideau Canal locks.', 'https://www.fairmont.com/en/hotels/ottawa/fairmont-chateau-laurier.html'),
            ('ByWard Market · Modern', 'Andaz Ottawa ByWard Market', 'A modern hotel in the market, with a rooftop bar.', 'https://www.hyatt.com/andaz/en-US/yowaz-andaz-ottawa-byward-market'),
            ('Downtown · Classic', 'Lord Elgin Hotel', 'A long-running hotel on Elgin Street, across from Confederation Park.', 'https://lordelginhotel.ca/'),
        ],
    },
    'eat': {
        'title': 'A bank vault, a wine list and the market.',
        'intro': 'Reserve dinner on weekends and during festivals.',
        'cards': [
            ('Friday dinner · Downtown', 'Riviera', 'Creative Canadian food in a grand former bank on Sparks Street.', 'https://dineriviera.com/'),
            ('Saturday dinner · Fine dining', 'Beckta', 'One of Ottawa’s best-known restaurants, in a historic house on Elgin Street.', 'http://www.beckta.com/'),
            ('Dinner · ByWard Market', 'Sidedoor', 'Shared plates and tacos in the market.', 'http://sidedoorrestaurant.com/'),
            ('Dinner · ByWard Market', 'Lavender Grill', 'A popular, well-reviewed restaurant on Clarence Street.', 'http://www.lavendergrill.com/'),
        ],
    },
    'explore': {
        'title': 'Parliament, the canal and the national museums.',
        'intro': 'Pick two museums; save one morning for Parliament Hill.',
        'items': [
            ('Parliament Hill', 'Free guided tours of Parliament; the Centre Block is under long-term renovation, so tours use other buildings. Book ahead.', 'https://visit.parl.ca/', 'Parliament'),
            ('Canada Aviation and Space Museum', 'A large collection of civil and military aircraft at Rockcliffe, from bush planes to the Avro Arrow’s nose.', 'https://ingeniumcanada.org/aviation', 'Ingenium'),
            ('Rideau Canal', 'A UNESCO World Heritage Site: walk or bike the paths in summer, or skate the Skateway when it’s open in winter.', gmap('Rideau Canal Ottawa locks'), 'Map'),
            ('National Gallery of Canada', 'Canadian and world art in a glass building on Sussex Drive, with the giant spider sculpture outside.', 'https://www.gallery.ca/', 'Gallery'),
            ('Canadian War Museum', 'A moving, modern museum of Canada’s military history.', 'https://www.warmuseum.ca/', 'War Museum'),
            ('Canadian Museum of History', 'Across the river in Gatineau, with the Grand Hall of totem poles and views of Parliament.', 'https://www.historymuseum.ca/', 'Museum'),
        ],
    },
    'events': {
        'url': 'https://ottawatourism.ca/en', 'button': 'Browse Ottawa events',
        'cards': [
            ('May', 'Canadian Tulip Festival', 'Hundreds of thousands of tulips along the canal and Dow’s Lake.'),
            ('July 1', 'Canada Day', 'The country’s biggest party, centered on downtown. Very busy.'),
            ('February', 'Winterlude', 'Ice sculptures and skating on the canal, weather permitting.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample long weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYOW and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in and walk the canal locks to Parliament Hill.'),
                ('Evening', 'Dinner at Riviera.')]),
            ('DAY 2', 'Museums', [
                ('Morning', 'A Parliament tour.'),
                ('Afternoon', 'The National Gallery, then the ByWard Market.'),
                ('Evening', 'Dinner at Beckta.')]),
            ('DAY 3', 'Aviation day', [
                ('Morning', 'The Canada Aviation and Space Museum.'),
                ('Afternoon', 'The Canadian Museum of History across the river.'),
                ('Evening', 'Dinner in the market.')]),
            ('DAY 4', 'Home', [
                ('Before leaving', 'File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Fly home', 'Clear U.S. customs at Ogdensburg or Watertown, then continue south.')]),
        ],
    },
    'know': [
        ('Customs', 'CYOW is a full airport of entry; Rockcliffe is for CANPASS holders only.'),
        ('Walkable', 'Stay downtown and leave the car behind.'),
        ('Border', 'eAPIS out (wait for CBP departure clearance), CANPASS in, and before the flight home, U.S. arrival eAPIS and CBP permission to land at a U.S. airport of entry.'),
        ('Best season', 'May to October; February for Winterlude.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
