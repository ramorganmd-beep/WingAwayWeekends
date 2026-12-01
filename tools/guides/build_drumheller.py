"""Generate docs/drumheller/index.html: Drumheller & the Badlands, Alberta (CEG4)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'drumheller', 'name': 'Drumheller & the Badlands', 'state': 'Alberta', 'number': 335, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CEG4', 'nm': 1807, 'flight_time': '~12 hr 17 <small>min</small>', 'style': 'Taxi or rental car',
    'place': 'Drumheller, Alberta',
    'description': 'The dinosaur capital of the world: the Royal Tyrrell Museum, hoodoos and canyons of the Alberta Badlands, and a small-town airport with 24-hour self-serve avgas, an easy hop from Calgary.',
    'lede': 'Dinosaurs, hoodoos and the Badlands.',
    'intro': 'Drumheller sits in a deep valley carved into the prairie, surrounded by the striped hills, canyons and hoodoos of the Alberta Badlands. It’s one of the richest dinosaur fossil areas in the world, and the Royal Tyrrell Museum is among the best dinosaur museums anywhere. Add the Willow Creek hoodoos, Horseshoe Canyon and a classic saloon in a near-ghost town, and it’s a great weekend for families. Drumheller Municipal (CEG4) has a paved, lighted runway and self-serve avgas.',
    'pills': ['Dinosaurs', 'Outdoors', 'Families'],
    'flight': {
        'title': 'Self-serve avgas, any time.',
        'intro': 'CEG4 has one paved, lighted runway, 16/34, about 3,500 ft long, at 2,597 ft elevation. 100LL is self-serve 24/7 by credit card. It isn’t listed as an airport of entry; from the U.S., clear customs first at Calgary International (CYYC), about 53 nm southwest.',
        'fbo': ['Drumheller Municipal Airport', 'Drumheller, AB', '403-321-3124', 'https://drumheller.ca/live/town-services/airport'],
        'notes': ['Check your runway numbers at 3,500 ft and 2,600 ft elevation, especially in summer heat.',
                  'Prairie thunderstorms build on summer afternoons; fly in the morning.',
                  'Reports on a courtesy car differ; call ahead to arrange a ride.'],
        'around_title': 'Call ahead for a ride.',
        'around': 'The airport is a few minutes from town and the Royal Tyrrell Museum is about 10 minutes away. Call the airport about a courtesy car or arrange a taxi; a rental car helps for the hoodoos and Horseshoe Canyon.',
    },
    'stay': {
        'title': 'A small inn or a family hotel.',
        'intro': 'Summer weekends are busy with families.',
        'cards': [
            ('Inn · Downtown', 'Heartwood Inn', 'A highly rated small inn and spa in town.', 'https://www.heartwoodinn.com/'),
            ('Family hotel', 'Canalta Jurassic', 'A dinosaur-themed family hotel with a pool.', 'https://canaltahotels.com/hotels/canalta-drumheller/'),
        ],
    },
    'eat': {
        'title': 'Prairie comfort food.',
        'intro': 'Casual and friendly.',
        'cards': [
            ('Grill · Drumheller', 'Happy Belly Grill & Bar', 'A popular, highly rated grill in town.', 'https://happybellygrillbar.com/'),
            ('Taphouse · Downtown', 'Vintage Tap House', 'Craft beer and pub food downtown.', 'https://vintagetaphouse.com/'),
            ('Saloon · Wayne', 'Last Chance Saloon', 'A historic saloon in the near-ghost town of Wayne, across 11 bridges in 6 km.', 'https://visitlastchancesaloon.com/'),
        ],
    },
    'explore': {
        'title': 'Fossils and hoodoos.',
        'intro': 'Bring water and sun protection in summer.',
        'items': [
            ('Royal Tyrrell Museum', 'One of the world’s great dinosaur museums, with more than 40 mounted skeletons and fossil programs.', 'https://www.tyrrellmuseum.com/', 'Royal Tyrrell Museum'),
            ('Willow Creek Hoodoos', 'Mushroom-shaped rock pillars along the Hoodoo Trail, southeast of town.', 'https://www.willowcreekhoodoos.com/', 'Willow Creek Hoodoos'),
            ('Horseshoe Canyon', 'A dramatic badlands canyon with trails, about 20 minutes southwest.', 'https://www.travelalberta.com/', 'Travel Alberta'),
        ],
    },
    'events': {
        'url': 'https://www.travelalberta.com/', 'button': 'See Travel Alberta',
        'cards': [
            ('May to September', 'Main season', 'Museum programs, hikes and hoodoos; hot summer afternoons.'),
            ('Fall', 'Quiet & golden', 'Cooler days and fewer crowds.'),
            ('Winter', 'Museum days', 'The museum stays open on reduced hours; cold, snowy flying.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample one- or two-night trip. No bookings or availability confirmed.',
        'days': [
            ('SATURDAY', 'Dinosaurs', [
                ('Morning', 'Land at CEG4, subject to weather and your actual flight plan, and top up with self-serve avgas.'),
                ('Midday', 'The Royal Tyrrell Museum.'),
                ('Evening', 'Dinner at Happy Belly.')]),
            ('SUNDAY', 'Badlands', [
                ('Morning', 'The Willow Creek hoodoos and Horseshoe Canyon.'),
                ('Midday', 'Lunch at the Last Chance Saloon, then fly home.')]),
        ],
    },
    'know': [
        ('Self-serve fuel', '100LL is self-serve 24/7 by credit card.'),
        ('Customs', 'From the U.S., clear first at Calgary International (CYYC).'),
        ('Heat & storms', 'Summer afternoons bring heat and thunderstorms; fly early.'),
        ('Families', 'One of Canada’s best weekends for dinosaur-loving kids.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
