"""Generate docs/gros-morne/index.html: Gros Morne National Park, via Deer Lake (CYDF, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'gros-morne', 'name': 'Gros Morne National Park', 'state': 'Newfoundland and Labrador', 'number': 337, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYDF', 'nm': 1335, 'flight_time': '~9 hr 05 <small>min</small>', 'style': 'Rental car',
    'place': 'Rocky Harbour, Newfoundland and Labrador',
    'description': 'A UNESCO World Heritage park of fjords and mountains on Newfoundland’s west coast: the boat tour of Western Brook Pond, the orange rock of the Tablelands, and friendly fishing villages with excellent small inns.',
    'lede': 'Fjords, the Tablelands and fishing villages.',
    'intro': 'Gros Morne National Park, a UNESCO World Heritage Site on Newfoundland’s west coast, is one of the most spectacular parks in Canada. Take the boat up Western Brook Pond, a freshwater fjord between 600-m cliffs; walk on the Tablelands, a piece of the Earth’s mantle pushed to the surface; and stay in villages like Rocky Harbour, Norris Point and Woody Point. Deer Lake (CYDF), an airport of entry with a long runway, is about 45 minutes away by car.',
    'pills': ['Outdoors', 'Scenic views', 'Hiking'],
    'flight': {
        'title': 'A long runway at the park gateway.',
        'intro': 'CYDF has one paved, lighted runway, 7/25, about 8,000 ft long, close to sea level. Customs is available on a seasonal schedule; confirm hours with CBSA and the airport (709-635-3601). Sources disagree on 100LL, so call ahead before you count on avgas.',
        'fbo': ['Deer Lake Regional Airport', '1 Airport Rd, Deer Lake, NL', '709-635-3601', 'https://deerlakeairport.com/'],
        'notes': ['Call ahead about avgas, parking and customs hours.',
                  'The Long Range Mountains bring low cloud and strong winds; check conditions carefully.',
                  'Newfoundland is a long way over water and wilderness: plan fuel and survival gear.'],
        'around_title': 'Rent a car at the airport.',
        'around': 'Enterprise, Budget, Avis, National and Hertz are at the airport. Rocky Harbour and Norris Point are about 45 minutes to an hour north; the Tablelands about an hour.',
    },
    'stay': {
        'title': 'Small inns in fishing villages.',
        'intro': 'Rooms are limited; book early for summer.',
        'cards': [
            ('Inn · Rocky Harbour', 'Augustus Jane Inn', 'A highly rated inn in Rocky Harbour.', 'https://www.augustusjaneinn.com/'),
            ('Inn · Norris Point', 'The Tides Inn', 'A small inn above the harbour at Norris Point.', 'https://www.thetidesinn.ca/'),
        ],
    },
    'eat': {
        'title': 'Cod, moose and partridgeberry pie.',
        'intro': 'Most places are seasonal; call ahead outside summer.',
        'cards': [
            ('Dinner · Norris Point', 'The Black Spruce', 'A highly rated restaurant with views over Bonne Bay.', 'https://www.theblackspruce.ca/'),
            ('Casual · Rocky Harbour', 'Buoy & Arrow', 'A restaurant and suites on the harbour.', 'https://buoyandarrow.com/'),
            ('Café · Rocky Harbour', 'Java Jack’s', 'A café and gallery, popular for lunch.', 'https://javajacks.ca/'),
        ],
    },
    'explore': {
        'title': 'Fjords, mantle rock and mountains.',
        'intro': 'Book the Western Brook Pond boat ahead in summer.',
        'items': [
            ('Gros Morne National Park', 'Western Brook Pond’s boat tour through the fjord, the Tablelands, the Gros Morne Mountain hike and coastal trails.', 'https://parks.canada.ca/pn-np/nl/grosmorne', 'Parks Canada'),
            ('Guided adventures', 'Kayaking, hiking and boat trips with local guides.', 'https://www.outeastadventures.com/', 'Out East Adventures'),
        ],
    },
    'events': {
        'url': 'https://www.newfoundlandlabrador.com/', 'button': 'See Newfoundland & Labrador tourism',
        'cards': [
            ('June to September', 'Main season', 'The boat tours run and the inns are open.'),
            ('Late September', 'Fall colours', 'Quieter trails and autumn colour.'),
            ('Winter', 'Backcountry skiing', 'Snowy and remote; many places close.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive on the west coast', [
                ('Afternoon', 'Land at CYDF, subject to weather and your actual flight plan, and drive to Rocky Harbour.'),
                ('Evening', 'Dinner at The Black Spruce.')]),
            ('SATURDAY', 'Western Brook Pond', [
                ('Morning', 'The boat tour up Western Brook Pond.'),
                ('Afternoon', 'The Tablelands trail.'),
                ('Evening', 'Dinner in Rocky Harbour.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'A coastal walk.'),
                ('Afternoon', 'Drive back to CYDF and fly home.')]),
        ],
    },
    'know': [
        ('Avgas', 'Sources disagree; call ahead.'),
        ('Customs', 'Seasonal hours; confirm with CBSA and the airport.'),
        ('Time zone', 'Newfoundland time is 30 minutes ahead of Atlantic time.'),
        ('Seasonal', 'Boat tours, inns and restaurants are mostly June to September.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
