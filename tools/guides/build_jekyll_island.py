"""Generate docs/jekyll-island/index.html: Jekyll Island, Georgia, via Jekyll Island Airport (09J). Suggested by Ken, a COPA member."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'jekyll-island', 'name': 'Jekyll Island', 'state': 'Georgia', 'number': 344, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': '09J', 'nm': 201, 'flight_time': '~1 hr 35 <small>min</small>', 'style': 'Golf cart from the airport, no car needed',
    'place': 'Jekyll Island, Georgia',
    'description': 'Land on the island itself: Jekyll Island’s own airstrip is about a mile from the Gilded Age Jekyll Island Club, with bike paths to Driftwood Beach, the Georgia Sea Turtle Center and the historic district. A weekend with no rental car.',
    'lede': 'Land on the island. Leave the car behind.',
    'intro': 'Jekyll Island was the winter retreat of the Rockefellers, Morgans and Pulitzers, and the state of Georgia has kept most of it wild: maritime forest, salt marsh, quiet beaches and more than 20 miles of bike paths. What makes it special for pilots is its own small airport, 09J, about a mile down Riverview Drive from the Jekyll Island Club and its historic district. Rent a golf cart right at the airport, drive it to the beach, and spend the weekend without a car. (Our Golden Isles guide covers St. Simons and Sea Island, a short flight north.)',
    'pills': ['History', 'Beach', 'Bike-friendly'],
    'flight': {
        'title': 'A small island strip a mile from the Club.',
        'intro': '09J (Jekyll Island Airport) has one paved runway, 18/36, about 3,700 ft by 75 ft, with medium-intensity runway lights and PAPIs. It’s non-towered (CTAF 123.05) and attended roughly 9 a.m. to 4 p.m. Self-serve 100LL is listed by most sources, but one pilot report says no fuel; call ahead. St. Simons (KSSI), with a full-service FBO, is about 10 nm north if you need more runway or services.',
        'fbo': ['Jekyll Island Airport', '500 Riverview Dr, Jekyll Island, GA', '912-635-9330', 'https://www.jekyllisland.com/'],
        'notes': ['Confirm fuel and overnight parking or tie-downs before you go.',
                  'Coastal Georgia brings summer afternoon thunderstorms and occasional sea fog; fly in the morning.',
                  'Mind your takeoff performance on a warm day; the runway is about 3,700 ft.'],
        'around_title': 'A golf cart from the airport.',
        'around': 'The airport building doubles as a golf-cart rental desk, so you can drive a cart from the ramp to the beach, the historic district and the Club, about a mile south on Riverview Drive. Pilots report short rentals (about $20 for two hours) and longer ones; call 912-635-9330 for current rates and hours, since the desk is staffed roughly 9 to 4. Bikes are another option: Jekyll Wheels at the Club and Beachside Bike Rentals in the Beach Village, on more than 20 miles of paved paths.',
    },
    'stay': {
        'title': 'Gilded Age rooms or the beach.',
        'intro': 'Spring, fall and holiday weekends book up early.',
        'cards': [
            ('Historic district · Since 1887', 'Jekyll Island Club Resort', 'The millionaires’ winter clubhouse, now a resort in the historic district, about a mile from the airport.', 'https://www.jekyllclub.com/'),
            ('Oceanfront · Boutique', 'Jekyll Ocean Club', 'A smaller oceanfront hotel from the same owners as the Club.', 'https://www.jekyllclub.com/stay/jekyll-ocean-club/'),
        ],
    },
    'eat': {
        'title': 'On the river, in the village.',
        'intro': 'Reserve dinner on weekends.',
        'cards': [
            ('Friday dinner · On the pier', 'The Wharf', 'Seafood on the Jekyll River pier at the Club, at sunset.', 'https://www.jekyllclub.com/dine/the-wharf/'),
            ('Saturday dinner · Italian', 'Tribuzio’s Grille', 'A well-reviewed Italian restaurant a short bike ride from the historic district.', 'https://tribuziosgrille.com/'),
            ('Dinner · North end', 'Coastal Cucina', 'A highly rated restaurant on the island’s north end.', 'https://coastalcucina.com/'),
        ],
    },
    'explore': {
        'title': 'Bikes, beaches and millionaires’ cottages.',
        'intro': 'Everything is on the bike paths.',
        'items': [
            ('Historic district', 'The Jekyll Island Club and the “cottages” of America’s Gilded Age families, with guided tram tours.', 'https://www.jekyllisland.com/', 'Jekyll Island'),
            ('Driftwood Beach', 'Bleached, fallen trees on the sand at the north end, best at sunrise.', 'https://www.jekyllisland.com/', 'Jekyll Island'),
            ('Georgia Sea Turtle Center', 'A working sea turtle hospital you can visit.', 'https://www.jekyllisland.com/activities/georgia-sea-turtle-center/', 'Turtle Center'),
            ('Bike the island', 'More than 20 miles of paved paths through forest, marsh and along the beach.', 'https://www.jekyllisland.com/activities/biking/', 'Jekyll Island'),
        ],
    },
    'events': {
        'url': 'https://www.jekyllisland.com/', 'button': 'See Jekyll Island events',
        'cards': [
            ('March to May', 'Best biking weather', 'Mild days and the azaleas in bloom.'),
            ('May to October', 'Sea turtle season', 'Turtles nest on the beaches; follow the lighting rules.'),
            ('November & December', 'Holidays in the historic district', 'The Club and the cottages decorated for the season.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend with no car. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Land on the island', [
                ('Afternoon', 'Land at 09J, subject to weather and your actual flight plan, pick up a golf cart at the airport and drive a mile to the Club.'),
                ('Evening', 'Sunset dinner at The Wharf.')]),
            ('SATURDAY', 'Bikes and beaches', [
                ('Morning', 'Golf cart or bike to Driftwood Beach for sunrise.'),
                ('Midday', 'The Georgia Sea Turtle Center.'),
                ('Afternoon', 'A tram tour of the historic district.'),
                ('Evening', 'Dinner at Tribuzio’s Grille.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'One more ride along the beach path.'),
                ('Midday', 'Fly home before the afternoon storms.')]),
        ],
    },
    'know': [
        ('Fuel', 'Self-serve 100LL is listed but not certain; call 912-635-9330. KSSI is 10 nm north.'),
        ('No car needed', 'Rent a golf cart at the airport (call ahead for rates and hours), or use bikes. Cars pay a daily island fee.'),
        ('Sea turtles', 'May to October, keep beach lights off at night.'),
        ('Thanks', 'This guide, and the golf-cart tip, came from Ken, a COPA member.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
