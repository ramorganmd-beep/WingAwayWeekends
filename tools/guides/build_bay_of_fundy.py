"""Generate docs/bay-of-fundy/index.html: Hopewell Rocks & the Bay of Fundy, from Moncton (CYQM, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'bay-of-fundy', 'name': 'Bay of Fundy & Hopewell Rocks', 'state': 'New Brunswick', 'number': 333, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYQM', 'nm': 990, 'flight_time': '~6 hr 44 <small>min</small>', 'style': 'Rental car',
    'place': 'Moncton, New Brunswick',
    'description': 'The highest tides in the world: walk the ocean floor among the flowerpot rocks at Hopewell at low tide and kayak them at high tide, hike Fundy National Park, and eat well in Moncton.',
    'lede': 'Walk the ocean floor at low tide.',
    'intro': 'The Bay of Fundy has the highest tides in the world, rising and falling by as much as 15 m (about 50 ft) twice a day. At Hopewell Rocks you walk on the ocean floor among towering flowerpot-shaped rocks at low tide, and a few hours later you can kayak around their tops. Down the coast, Fundy National Park has waterfalls, forest trails and the fishing village of Alma. Fly into Greater Moncton (CYQM), an airport of entry about 35 minutes from Hopewell, and stay in Moncton or Alma.',
    'pills': ['Outdoors', 'Scenic views', 'Dining'],
    'flight': {
        'title': 'A big airport with customs.',
        'intro': 'CYQM has two long paved, lighted runways (about 10,000 and 8,000 ft) at 232 ft elevation, with a control tower. It is an airport of entry. 100LL availability is not confirmed in our sources; call ahead. The small Moncton/McEwen strip (CCG4, 3,000 ft paved) is another option for light aircraft.',
        'fbo': ['Greater Moncton Roméo LeBlanc International Airport', '777 Aviation Ave, Dieppe, NB', '506-856-5444', 'https://cyqm.ca/'],
        'notes': ['Call ahead for avgas, parking and GA handling.',
                  'Fog is common over the Bay of Fundy, especially in summer; check conditions on both ends.',
                  'Plan Hopewell around the tide table: you want low tide to walk the ocean floor.'],
        'around_title': 'Rent a car at the terminal.',
        'around': 'Avis, Budget, Enterprise, Hertz, National and others are in the terminal. Downtown Moncton is about 15 minutes away, Hopewell Rocks about 35 minutes, and Fundy National Park about an hour.',
    },
    'stay': {
        'title': 'Downtown Moncton, or by the park.',
        'intro': 'Alma is close to the park; Moncton has more choice.',
        'cards': [
            ('Boutique · Downtown Moncton', 'Maison Évangéline', 'A highly rated boutique hotel on Main Street.', 'https://staybower.com/'),
            ('Inn · Alma', 'Falcon Ridge Inn', 'A small inn above Alma, next to Fundy National Park.', 'https://www.falconridgeinn.nb.ca/'),
            ('Chalets · Fundy National Park', 'Fundy Highlands Motel & Chalets', 'Chalets with bay views at the edge of the park.', 'https://www.fundyhighlands.com/'),
        ],
    },
    'eat': {
        'title': 'Moncton’s best tables.',
        'intro': 'Reserve on weekends.',
        'cards': [
            ('Italian · Downtown', 'Gusto Italian Grill & Bar', 'A busy, highly rated Italian restaurant downtown.', 'https://gustoitaliangrill.ca/'),
            ('Peruvian · Downtown', 'Lima Peruvian Kitchen', 'A small, very highly rated Peruvian restaurant.', 'https://www.limaperuviankitchen.com/'),
            ('Greek · Main Street', 'Taverna Greek Resto Bar & Grill', 'Greek dishes and a lively room on Main Street.', 'https://www.tavernagrb.com/'),
        ],
    },
    'explore': {
        'title': 'Tides, rocks and waterfalls.',
        'intro': 'Check the tide table before you plan the day.',
        'items': [
            ('Hopewell Rocks', 'Walk among the flowerpot rocks at low tide, then see them surrounded by water at high tide. Seasonal: open roughly late spring to early fall.', 'https://www.nbparks.ca/en/parks/33/hopewell-rocks-provincial-park', 'Hopewell Rocks'),
            ('Fundy National Park', 'Forest trails, waterfalls, coastal lookouts and the village of Alma.', 'https://parks.canada.ca/pn-np/nb/fundy', 'Parks Canada'),
        ],
    },
    'events': {
        'url': 'https://parks.canada.ca/pn-np/nb/fundy', 'button': 'See Fundy National Park',
        'cards': [
            ('Late May to early October', 'Hopewell season', 'The park is open and the rocks are walkable at low tide.'),
            ('Summer', 'Fog & festivals', 'Warm days, frequent coastal fog.'),
            ('Fall', 'Colours', 'Fundy’s forests turn red and gold.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; plan around the tides.',
        'days': [
            ('FRIDAY', 'Arrive in Moncton', [
                ('Afternoon', 'Land at CYQM, subject to weather and your actual flight plan, and pick up a car.'),
                ('Evening', 'Dinner at Gusto or Lima downtown.')]),
            ('SATURDAY', 'Tides', [
                ('Low tide', 'Walk the ocean floor at Hopewell Rocks.'),
                ('Afternoon', 'Drive the coast to Fundy National Park and Alma.'),
                ('Evening', 'Seafood in Alma.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'A waterfall hike in the park.'),
                ('Afternoon', 'Back to CYQM and fly home.')]),
        ],
    },
    'know': [
        ('Tides', 'Plan Hopewell around low tide; the water returns fast.'),
        ('Seasonal', 'Hopewell Rocks is open roughly late spring to early fall.'),
        ('Avgas', 'Not confirmed at CYQM in our sources; call ahead.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
