"""Generate docs/tofino/index.html: Tofino & Pacific Rim, Vancouver Island (CYAZ, not an airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'tofino', 'name': 'Tofino & Pacific Rim', 'state': 'British Columbia', 'number': 326, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYAZ', 'nm': 2255, 'flight_time': '~15 hr 20 <small>min</small>', 'style': 'Rental car or taxi',
    'place': 'Tofino, British Columbia',
    'description': 'Canada’s surf town at the end of the road on Vancouver Island’s wild west coast: long sandy beaches, old-growth rainforest, whale watching, storm watching in winter, and some of the best food in British Columbia.',
    'lede': 'Surf, rainforest and storms off the open Pacific.',
    'intro': 'Tofino sits at the tip of a peninsula on Vancouver Island’s west coast, facing the open Pacific. Between the town and the airport lie the long sandy beaches of Pacific Rim National Park Reserve, backed by old-growth rainforest. Come for surfing, whale and bear watching, hot springs by boat, storm watching in winter and a food scene far bigger than the town. Tofino–Long Beach Airport (CYAZ) is about 10 nm south of town, with three long runways.',
    'pills': ['Beach', 'Whales & surf', 'Storm watching'],
    'flight': {
        'title': 'Three long runways by the beach.',
        'intro': 'CYAZ has three 5,000-ft concrete runways (7/25, 11/29 and 16/34) close to sea level, about 10 nm southeast of Tofino. Fuel (100LL and Jet A-1) is listed; confirm before you count on it. It is <b>not an airport of entry</b>: from the U.S., clear customs first at Victoria (CYYJ).',
        'fbo': ['Tofino–Long Beach Airport', '188 Airport Rd, Tofino, BC', '250-725-3751', 'https://www.tofinoairport.com/'],
        'notes': ['The west coast of Vancouver Island is known for fog and low cloud, especially on summer mornings; have an alternate such as Port Alberni or Nanaimo, and check the GFA and local reports.',
                  'Winter brings big Pacific storms with strong, gusty winds; that’s the storm-watching season, but plan your flights around it.',
                  'Terrain rises quickly inland from the coast; plan your routing over the island’s mountains with care.',
                  'Coming from the U.S.? See the Flying to Canada checklist below.'],
        'around_title': 'Rent a car or take a taxi.',
        'around': 'Budget has a rental counter at the airport. Tofino is about 20 minutes north by road and the beaches are along the way; taxis and shuttles such as Tiki Cab (250-266-1521) also serve the area. In town, water taxis go to Meares Island and the hot springs.',
    },
    'stay': {
        'title': 'On the beach, or in town on the harbour.',
        'intro': 'Book early for summer and the winter storm season.',
        'cards': [
            ('Luxury · Chesterman Beach', 'Wickaninnish Inn', 'The famous storm-watching inn on the rocks at Chesterman Beach, with floor-to-ceiling ocean views and The Pointe restaurant.', 'https://www.wickinn.com/'),
            ('Beach resort · Cox Bay', 'Pacific Sands Beach Resort', 'Suites and villas right on Cox Bay, one of the area’s best surf beaches.', 'https://www.pacificsands.com/'),
            ('Retro & fun · Near town', 'Hotel Zed', 'A playful, colourful hotel with bikes, games and a disco room, a few minutes from town.', 'https://www.hotelzed.com/'),
            ('Harbour · In town', 'Tofino Resort + Marina', 'Waterfront rooms on the harbour in town, with Shelter restaurant and an adventure centre for tours.', 'https://tofinoresortandmarina.com/'),
        ],
    },
    'eat': {
        'title': 'Wild salmon, foraged greens and great coffee.',
        'intro': 'Reserve dinner, especially in summer.',
        'cards': [
            ('Dinner · Harbour', 'Shelter', 'A Tofino institution for local seafood and West Coast cooking, by the harbour.', 'https://www.shelterrestaurant.com/'),
            ('Dinner · In town', 'Wolf in the Fog', 'Creative West Coast dishes upstairs above the harbour; reserve well ahead.', 'https://www.wolfinthefog.com/'),
            ('Classic · Campbell Street', 'The Schooner', 'A longtime favourite in town for seafood and brunch.', 'https://www.schoonerrestaurant.ca/'),
        ],
    },
    'explore': {
        'title': 'Beaches, whales and rainforest.',
        'intro': 'Book boat tours ahead; they depend on the weather.',
        'items': [
            ('Pacific Rim National Park Reserve', 'Long Beach and its neighbours stretch for miles between Tofino and Ucluelet, with rainforest trails just inland. A park pass is required.', 'https://parks.canada.ca/pn-np/bc/pacificrim', 'Parks Canada'),
            ('Whale and bear watching', 'Grey and humpback whales offshore, and black bears foraging on the shoreline at low tide. The Whale Centre runs tours from town.', 'https://www.tofinowhalecentre.com/', 'The Whale Centre'),
            ('Learn to surf', 'Cox Bay and Chesterman Beach have gentle waves for beginners, with wetsuits all year. Surf Sister is one of several schools in town.', 'https://www.surfsister.com/', 'Surf Sister'),
            ('Storm watching', 'From November to February, big Pacific storms roll in; watch them from the beach or from a window at the Wickaninnish Inn.', 'https://www.wickinn.com/', 'Wickaninnish Inn'),
        ],
    },
    'events': {
        'url': 'https://parks.canada.ca/pn-np/bc/pacificrim', 'button': 'See Pacific Rim on Parks Canada',
        'cards': [
            ('March to April', 'Grey whale migration', 'Thousands of grey whales pass the coast on their way north.'),
            ('Summer', 'Beach season', 'The busiest, sunniest months; morning fog is common.'),
            ('November to February', 'Storm season', 'Wild surf and wind; a cozy time for the inns, a careful time for flying.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive on the coast', [
                ('Midday', 'Land at CYAZ, subject to weather and your actual flight plan, and pick up the rental car.'),
                ('Afternoon', 'A walk on Long Beach on the way into town.'),
                ('Evening', 'Dinner at Shelter or Wolf in the Fog.')]),
            ('SATURDAY', 'Whales & waves', [
                ('Morning', 'A whale or bear watching tour from town.'),
                ('Afternoon', 'A surf lesson at Cox Bay, or the Rainforest Trail.'),
                ('Evening', 'Sunset at Chesterman Beach.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'Coffee and a last beach walk.'),
                ('Midday', 'Fly home after any morning fog lifts.')]),
        ],
    },
    'know': [
        ('Fog', 'Coastal fog and low cloud are common, especially summer mornings; plan an alternate.'),
        ('Not an airport of entry', 'From the U.S., clear Canadian customs first at Victoria (CYYJ).'),
        ('Park pass', 'You need a Parks Canada pass to stop at the beaches in Pacific Rim.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
