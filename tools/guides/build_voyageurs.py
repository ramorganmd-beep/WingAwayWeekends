"""Generate docs/voyageurs/index.html: International Falls & Voyageurs National Park, Minnesota, via KINL and 09I."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'voyageurs', 'name': 'Voyageurs National Park', 'state': 'Minnesota', 'number': 348,
    'reviewed': 'December 6, 2026', 'researched': 'December 6, 2026',
    'airport': 'KINL', 'nm': 1104, 'flight_time': '~7 hr 37 <small>min</small>', 'style': 'Rental car, boat or floats',
    'place': 'International Falls, Minnesota',
    'description': 'A water park in the North Woods: fly to International Falls, at the edge of Voyageurs National Park on Rainy Lake, or land on the Rainy River seaplane base with customs. Boat tours to the 1913 Kettle Falls Hotel, lake lodges and houseboats.',
    'lede': 'A national park you explore by water.',
    'intro': 'Voyageurs National Park is mostly lakes: Rainy, Kabetogama and Namakan, with hundreds of islands along the Canadian border. There are almost no roads into it, so you see it by boat, or from the air. International Falls, the town at its western edge, has a long-runway airport with customs and a seaplane base on the Rainy River. Stay at a lodge on Rainy Lake, take the park boat to the historic Kettle Falls Hotel, and watch for eagles, loons and the northern lights.',
    'pills': ['National park', 'Lakes', 'Seaplane country'],
    'flight': {
        'title': 'Long runway, customs and a river base.',
        'intro': 'KINL, Falls International (Einarson Field), is a non-towered field with a 7,400-ft main runway and a customs port. Einarson Flying Service, a family business, is the FBO and manages the airport.',
        'fbo': ['Einarson Flying Service', 'Falls International Airport, International Falls, MN', '218-283-4461'],
        'notes': ['100LL and Jet A are listed. Call ahead for hours, hangar space and after-hours service. No live fuel price is shown.',
                  'Border-lakes weather: morning fog, fast summer storms, wildfire smoke some summers and long, very cold winters. Ice covers the lakes from about November to May.',
                  'About 1,100 nm from Myrtle Beach: a long day with two fuel stops. Plan four or more nights, or overnight on the way.'],
        'around_title': 'Car to the lake, then a boat.',
        'around': 'Arrange a rental car ahead (ask the FBO) for the 12-mile drive to the Rainy Lake Visitor Center and the lodges. In the park, travel is by tour boat, water taxi, rental boat or houseboat.',
        'water': {
            'base': ('International Falls Seaplane Base (09I)', 'Rainy River, International Falls, MN · manager 218-283-4461', '218-283-4461'),
            'lanes': '05W/23W and 08W/26W, each 5,000 × 1,000 ft on the Rainy River. 100LL is listed.',
            'notes': ['Customs: contact Princeton FSS on 123.6 fifteen minutes before arrival and call U.S. Customs at 218-283-2541 before takeoff. Advisory information is on 122.8 from Falls International, 2 miles southwest. (FAA chart supplement remarks.) Flying in from Canada? File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                      'Watch for a 105-ft lookout tower north of the base on the Canadian side. FAA remarks give a pattern altitude of 600 ft AGL and ask pilots to keep 500 ft of separation from Falls International traffic.',
                      'Crane Lake (CDD), Scott’s Seaplane Base at the park’s southeastern edge, is open May to September with 100LL and mogas and automated customs (218-993-2341).',
                      'Floatplanes may land on many of the park’s lakes under park rules; check the current Voyageurs aircraft regulations before you go.']},
    },
    'stay': {
        'title': 'A lodge on the lake.',
        'intro': 'Summer is short; book early. Rates need travel dates.',
        'cards': [
            ('Inside the park · By boat only', 'Kettle Falls Hotel', 'A restored 1913 hotel deep in the park, reached only by water. Ask about its boat shuttle and minimum stay.', 'https://www.kettlefallshotel.com/'),
            ('Rainy Lake · Lodge', 'Thunderbird Lodge', 'A long-time lodge on Rainy Lake near the park, with rooms, cabins and a dining room.', gmap('Thunderbird Lodge Rainy Lake International Falls MN'), 'Map'),
            ('Rainy Lake · Lodge & cabins', 'Island View Lodge', 'Rooms and cabins with a dining room over the water, near the Rainy Lake Visitor Center.', gmap('Island View Lodge International Falls MN'), 'Map'),
            ('On the water · Houseboat', 'Rainy Lake Houseboats', 'Live aboard for a few nights and anchor off the park’s islands. Training is provided.', 'https://www.rainylakehouseboats.com/'),
        ],
    },
    'eat': {
        'title': 'Walleye and a view.',
        'intro': 'Lodge dining rooms are the best bet near the lake.',
        'cards': [
            ('Dinner · Lakeside', 'The Boathouse', 'Walleye and a patio over Rainy Lake.', gmap('The Boathouse International Falls MN'), 'Map'),
            ('Dinner · Over the water', 'Island View Lodge dining room', 'The lodge’s own dining room, over Rainy Lake.', gmap('Island View Lodge International Falls MN'), 'Map'),
            ('Coffee · In town', 'Coffee Landing Café', 'Coffee and breakfast in International Falls before the drive to the lake.', gmap('Coffee Landing Cafe International Falls MN'), 'Map'),
            ('Local guide', 'More places to eat', 'Cafés, bars and supper spots around Rainy Lake.', 'https://rainylake.org/things-to-do/dining/', 'Rainy Lake visitor guide'),
        ],
    },
    'explore': {
        'title': 'Islands, rock gardens and a border hotel.',
        'intro': 'Reserve park boat tours on Recreation.gov; space is limited.',
        'items': [
            ('Park boat tours', 'Ranger-led tours leave the Rainy Lake, Kabetogama and Ash River visitor centers in summer, including the Grand Tour and a cruise to Kettle Falls.', 'https://www.nps.gov/voya/planyourvisit/guided-tours.htm', 'Voyageurs boat tours'),
            ('Kettle Falls', 'A historic hotel and a dam where, oddly, you look south into Canada.', 'https://www.nps.gov/voya/planyourvisit/kettle-falls.htm', 'Kettle Falls'),
            ('Rainy Lake Visitor Center', 'Exhibits, short trails and the starting point for most tours.', 'https://www.nps.gov/voya/index.htm', 'Voyageurs National Park'),
            ('Koochiching Museums', 'Local history and the Bronko Nagurski Museum, honoring the football legend from International Falls.', 'https://www.koochichingmuseums.org/', 'Koochiching Museums'),
        ],
    },
    'events': {
        'url': 'https://rainylake.org/', 'button': 'Browse Rainy Lake events',
        'cards': [
            ('Mid-May to September', 'Boat season', 'Park tours, houseboats and lodges open.'),
            ('Late August to October', 'Northern lights', 'Darker nights and a good chance of auroras on clear nights.'),
            ('Winter', 'Icebox of the Nation', 'Ice roads, snowshoes and serious cold. For experienced winter pilots only.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample lake weekend. This is a long flight; plan four or more nights. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KINL, or at 09I on floats, subject to weather, your fuel stops and your actual flight plan.'),
                ('Afternoon', 'Drive out to the lodge on Rainy Lake.'),
                ('Evening', 'Walleye at The Boathouse.')]),
            ('DAY 2', 'Into the park', [
                ('Morning', 'A park boat tour from the Rainy Lake Visitor Center.'),
                ('Afternoon', 'Paddle or fish from the lodge.'),
                ('Night', 'Watch for the northern lights.')]),
            ('DAY 3', 'Kettle Falls', [
                ('All day', 'The Kettle Falls cruise, with lunch at the hotel.')]),
            ('DAY 4', 'Home', [
                ('Morning', 'Koochiching Museums in town.'),
                ('Fly home', 'Morning fog lifts by mid-morning; storms build in the afternoon.')]),
        ],
    },
    'know': [
        ('Book in this order', 'Lodge or houseboat, then a rental car and park boat tours.'),
        ('Long flight', 'About 1,100 nm. Plan two fuel stops and four nights.'),
        ('Border', 'Customs at KINL and 09I. Don’t cross into Canadian water without clearing.'),
        ('Best season', 'June to September.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
