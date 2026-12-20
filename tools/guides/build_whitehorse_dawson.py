"""Generate docs/whitehorse-dawson/index.html: Whitehorse & Dawson City, Yukon (CYXY and CYDA, airports of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'whitehorse-dawson', 'name': 'Whitehorse & Dawson City', 'state': 'Yukon', 'number': 378,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'CYXY', 'nm': 2685, 'flight_time': '~18 hr 47 <small>min</small>', 'style': 'Expedition: rental car in Whitehorse, then fly to Dawson',
    'place': 'Whitehorse, Yukon',
    'description': 'A once-in-a-lifetime flying trip to the Klondike: Whitehorse on the Yukon River, then a 230 nm hop north to Dawson City, the gold-rush town of boardwalks, can-can shows and a gold dredge, under the midnight sun.',
    'lede': 'The Klondike, under the midnight sun.',
    'intro': 'This is the big one: a summer expedition to the Yukon, where the Klondike Gold Rush of 1898 still shapes the towns. Whitehorse, the territorial capital, sits on the Yukon River with a riverside sternwheeler, a deep canyon a few minutes from downtown, a hot springs and good restaurants. From there it’s about 230 nm north to Dawson City, where false-fronted buildings line dirt streets and boardwalks, Diamond Tooth Gerties still runs can-can shows, and Parks Canada looks after a giant gold dredge. In June and July the sun barely sets. It’s a long, remote flight from anywhere in the Lower 48, so treat it as a week or more, not a weekend.',
    'pills': ['Adventure', 'Gold Rush', 'Midnight sun'],
    'flight': {
        'title': 'An expedition flight to two airports of entry.',
        'intro': 'CYXY, Whitehorse Erik Nielsen International, sits at about 2,317 ft above the city. Runway 14R/32L is 9,500 ft by 148 ft and runway 14L/32R is 6,597 ft by 98 ft. The tower is on 118.3 from 14–04Z; at other times 118.3 is a mandatory frequency. 100LL and Jet A-1 are listed. CYDA, Dawson City, is about 15 km east of town at 1,215 ft, with one asphalt runway, 03/21, 5,003 ft by 100 ft, and a radio service at limited hours (traffic 122.1 otherwise). Confirm everything in the Canada Flight Supplement and NOTAMs.',
        'fbo': ['Alkan Air', 'FBO at CYXY · 105 Lodestar Ln', '867-668-2107', 'http://alkanair.com/'],
        'notes': ['From the Southeast this is about 2,700 nm each way: several long days, with legs over remote, mountainous country and long distances between fuel. Carry survival gear, file flight plans, and consider a mountain-flying course first.',
                  'Whitehorse is listed as an airport of entry around the clock with 2 hours’ notice; Dawson City only in summer, about 1530–2330Z from May to September. From the Lower 48 you’ll usually clear Canadian customs long before the Yukon, at an airport of entry near the border. Call CANPASS at 1-888-226-7277.',
                  'At Dawson City, 100LL and Jet A-1 are listed on weekdays in summer, with call-out at other times and 24 hours’ notice. Call ahead.',
                  'Going home, the nearest U.S. airport of entry from Dawson is listed as Northway, Alaska (PAOR), about 99 nm west (confirm in advance that CBP can meet you there); for the Lower 48, airports such as Bellingham (KBLI) or Great Falls (KGTF) are 830 to 1,140 nm away. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                  'Summer brings wildfire smoke and thunderstorms; weather in the mountain passes changes fast.'],
        'around_title': 'A car in Whitehorse; walk in Dawson.',
        'around': 'Budget and Driving Force rent cars at Whitehorse airport; downtown is about 5 to 10 minutes away. In Dawson City, the airport is about 15 km from town and we found no rental car there, so arrange a taxi or ask your hotel. The town itself is small and walkable.',
    },
    'stay': {
        'title': 'Gold-rush hotels and a riverside capital.',
        'intro': 'Summer is short and busy; book early. Rates need travel dates.',
        'cards': [
            ('Our pick · Dawson City', 'Dawson Lodge', 'A very highly rated small hotel in the middle of town. 867-993-3332.', 'http://www.dawsonlodge.com/'),
            ('Dawson City', 'The Downtown Hotel', 'A historic-style hotel, home of the Sourdough Saloon. 867-993-5346.', 'https://www.coasthotels.com/the-downtown-a-coast-hotel'),
            ('Whitehorse · Downtown', 'Best Western Gold Rush Inn', 'A reliable downtown hotel. 867-668-4500.', 'https://www.bestwestern.com/en_US/book/hotel-rooms.62501.html'),
            ('Whitehorse · Airport', 'Airport Chalet', 'Simple rooms across the highway from the airport. 1-866-668-2166.', 'https://www.airportchalet.com/'),
        ],
    },
    'eat': {
        'title': 'Northern food and gold-rush saloons.',
        'intro': 'Many Dawson places are open only in summer.',
        'cards': [
            ('Dinner · Whitehorse', 'Tony’s Pasta & Seafood House', 'A popular downtown restaurant. 867-668-6440.', 'https://tonyspasta.ca/'),
            ('Dinner · Whitehorse', 'Belly of the Bison', 'A well-liked restaurant on Main Street. 867-334-7029.', 'https://bellyofthebison.ca/'),
            ('Beer · Whitehorse', 'Yukon Brewing', 'The territory’s best-known brewery, with a tasting room. 867-668-4183.', 'http://yukonbeer.com/'),
            ('Lunch or dinner · Dawson', 'Bonton & Company', 'A highly rated local favourite on Third Avenue. 867-993-4194.', 'http://www.bontonandco.ca/'),
            ('Dinner · Dawson', 'The Drunken Goat Taverna', 'A long-running Greek taverna. 867-993-5868.', gmap('The Drunken Goat Taverna Dawson City'), ),
        ],
    },
    'explore': {
        'title': 'Canyons, sternwheelers and gold.',
        'intro': 'Days are long in summer; you can explore late into the evening.',
        'items': [
            ('Miles Canyon', 'A basalt canyon on the Yukon River a few minutes from downtown Whitehorse, with a suspension footbridge and trails.', gmap('Miles Canyon Whitehorse'), 'Map'),
            ('S.S. Klondike', 'A restored sternwheeler on the riverbank in Whitehorse, run by Parks Canada; open in summer.', 'https://www.pc.gc.ca/en/lhn-nhs/yt/ssklondike', 'Parks Canada'),
            ('Yukon Transportation Museum', 'Next to Whitehorse airport, with bush planes, the Alaska Highway and a DC-3 weathervane.', 'https://goytm.ca/', 'Museum'),
            ('Eclipse Nordic Hot Springs', 'Hot pools about 30 minutes from Whitehorse. 867-456-8000.', 'https://eclipsenordichotsprings.ca/', 'Hot springs'),
            ('Dawson City', 'Parks Canada walking tours, Dredge No. 4 on Bonanza Creek, the view from the Midnight Dome, and the shows at Diamond Tooth Gerties in summer.', 'https://www.pc.gc.ca/Klondike', 'Klondike sites'),
            ('Travel Yukon', 'Ideas, events and road and fire information for the territory.', 'https://www.travelyukon.com/en', 'Travel Yukon'),
        ],
    },
    'events': {
        'url': 'https://www.travelyukon.com/en', 'button': 'See Travel Yukon',
        'cards': [
            ('June and July', 'Midnight sun', 'Almost 24 hours of daylight; the busiest season.'),
            ('August', 'Late summer', 'Discovery Day in Dawson City; fall colour starts late in the month.'),
            ('Winter', 'Northern lights', 'Aurora season, with deep cold. Not a trip for a light airplane.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample stay once you’ve arrived in the Yukon. Allow several travel days each way. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Whitehorse', [
                ('Arrival', 'Land at CYXY, subject to weather and your actual flight plan.'),
                ('Afternoon', 'The S.S. Klondike and the riverfront.'),
                ('Evening', 'Dinner downtown, then Miles Canyon in the long evening light.')]),
            ('DAY 2', 'To the Klondike', [
                ('Morning', 'The Yukon Transportation Museum, then fly about 230 nm north to Dawson City.'),
                ('Afternoon', 'A Parks Canada walking tour of town.'),
                ('Evening', 'Diamond Tooth Gerties.')]),
            ('DAY 3', 'Dawson City', [
                ('Morning', 'Dredge No. 4 on Bonanza Creek.'),
                ('Evening', 'Sunset, or close to it, from the Midnight Dome.'),
                ('Fly', 'Head home via Northway, Alaska, or south through British Columbia. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Expedition', 'About 2,700 nm each way: plan a week or more.'),
        ('Customs', 'Whitehorse 24 hours; Dawson summer only.'),
        ('Survival', 'Remote terrain: carry survival gear.'),
        ('Time zone', 'Yukon stays on UTC−7 all year.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
