"""Generate docs/mont-tremblant/index.html: Mont-Tremblant, Laurentians (CYFJ, airport of entry, 24-hr PPR)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'mont-tremblant', 'name': 'Mont-Tremblant', 'state': 'Québec', 'number': 327, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYFJ', 'nm': 784, 'flight_time': '~5 hr 20 <small>min</small>', 'style': 'Rental car or taxi',
    'place': 'Mont-Tremblant, Québec',
    'description': 'A colourful car-free ski village at the foot of the highest peak in the Laurentians: skiing in winter, golf, lakes and cycling the rest of the year, a Nordic spa on the river, and French-Canadian food and après.',
    'lede': 'A Québec ski village for every season.',
    'intro': 'Mont-Tremblant is a lively, car-free resort village of colourful buildings at the base of the highest peak in the Laurentians, about 90 minutes northwest of Montréal by road. In winter it’s one of eastern North America’s top ski resorts; the rest of the year it’s golf, lakes, cycling the P’tit Train du Nord trail and a riverside Nordic spa. Mont-Tremblant International (CYFJ), at La Macaza, is an airport of entry with a long paved runway, about 25 minutes north of the village.',
    'pills': ['Skiing', 'Golf', 'Spa'],
    'flight': {
        'title': 'An airport of entry: call ahead first.',
        'intro': 'CYFJ has one paved, lighted runway, 2/20, about 5,600 ft long, at 827 ft elevation. The airport asks for prior permission at least 24 hours ahead. Customs is available 8 a.m. to 8 p.m. local time; international arrivals must register in advance and pay a customs recovery fee (listed at $195 CAD per arrival). Jet A is available by truck; avgas (100LL) is supplied through the on-field flight school, so confirm before you count on it.',
        'fbo': ['Mont-Tremblant International Airport', '150 Chem. Roger-Hébert, La Macaza, QC', '819-275-9099', 'https://www.aeroport-tremblant.ca/'],
        'notes': ['Request prior permission at least 24 hours ahead, and confirm customs hours and fees if you’re coming from the U.S.',
                  'The Laurentians are hilly; watch for icing, snow and low ceilings in winter.',
                  'There is a smaller strip in the town of Mont-Tremblant itself; this guide uses the international airport at La Macaza.'],
        'around_title': 'Rent a car or book a shuttle.',
        'around': 'The village is about 25 minutes south of the airport by road. Arrange a rental car or a taxi ahead, such as Taxi Tremblant (819-808-8294); Enterprise has offices in the area. In the village you won’t need a car.',
    },
    'stay': {
        'title': 'Slopeside in the village.',
        'intro': 'Book early for ski season and fall colours.',
        'cards': [
            ('Luxury · Slopeside', 'Fairmont Tremblant', 'Ski-in, ski-out at the top of the village, with a spa and pools.', 'https://www.fairmont.com/tremblant/'),
            ('Village · Lakeside', 'Ermitage du Lac', 'Suites by Lac Miroir, a short walk to the gondola.', 'https://www.lessuitestremblant.com/fr/hotels-condos/ermitage-du-lac/'),
            ('Village · Central', 'Le Westin Tremblant', 'In the heart of the pedestrian village, with Léo Boire + Manger.', 'https://www.marriott.com/en-us/hotels/ymywi-le-westin-tremblant/overview/'),
        ],
    },
    'eat': {
        'title': 'Brasseries, bistros and après.',
        'intro': 'Reserve dinner on weekends and holidays.',
        'cards': [
            ('Dinner · Town', 'sEb L’artisan culinaire', 'Creative, highly rated cooking in the town of Mont-Tremblant, a short drive from the village.', 'https://www.seblartisanculinaire.com/'),
            ('Dinner · Lac Tremblant', 'La Petite Cachée', 'French cooking in a cozy house near the lake.', 'https://www.petitecachee.com/'),
            ('Brewpub · Village', 'La Diable Microbrasserie', 'The village’s lively microbrewery for burgers, sausages and house beer.', 'https://www.microladiable.com/'),
        ],
    },
    'explore': {
        'title': 'Slopes, spa and trails.',
        'intro': 'Most of it is a walk or a short drive from the village.',
        'items': [
            ('Tremblant resort', 'Skiing and snowboarding in winter; the gondola, hiking and mountain biking in summer and fall.', 'https://www.tremblant.ca/', 'Tremblant'),
            ('Scandinave Spa', 'A Nordic spa of hot pools, saunas and cold plunges by the Diable River.', 'https://www.scandinave.com/mont-tremblant/', 'Scandinave'),
            ('P’tit Train du Nord', 'A former railway turned into a long, gentle bike and walking trail (and ski trail in winter) through the Laurentians.', 'https://ptittraindunord.com/', 'P’tit Train du Nord'),
        ],
    },
    'events': {
        'url': 'https://www.tremblant.ca/', 'button': 'See what’s on at Tremblant',
        'cards': [
            ('December to April', 'Ski season', 'The village’s busiest season; book early for holidays.'),
            ('Late September to October', 'Fall colours', 'The Laurentians turn red and gold; great hiking and golf weather.'),
            ('Summer', 'Lakes & golf', 'Swimming, paddling, golf and festivals in the village.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; prior permission at CYFJ comes first.',
        'days': [
            ('FRIDAY', 'Arrive in the Laurentians', [
                ('Before', 'Request prior permission at CYFJ at least 24 hours ahead.'),
                ('Afternoon', 'Land at CYFJ, subject to weather and your actual flight plan, and drive to the village.'),
                ('Evening', 'Après and dinner at La Diable.')]),
            ('SATURDAY', 'Mountain day', [
                ('Morning', 'Skiing, or the gondola and a hike in summer.'),
                ('Afternoon', 'Scandinave Spa by the river.'),
                ('Evening', 'Dinner at sEb or La Petite Cachée.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'A ride or walk on the P’tit Train du Nord.'),
                ('Midday', 'Fly home before any afternoon weather.')]),
        ],
    },
    'know': [
        ('Prior permission', 'CYFJ asks for at least 24 hours’ notice.'),
        ('Customs fee', 'From the U.S., expect a customs recovery fee (listed at $195 CAD) and limited customs hours.'),
        ('Avgas', 'Supplied through the on-field flight school; confirm before you go.'),
        ('Language', 'French is the first language here; English is widely spoken in the village.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
