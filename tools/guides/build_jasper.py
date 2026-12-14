"""Generate docs/jasper/index.html: Jasper National Park via the Jasper-Hinton airport (CEC4)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'jasper', 'name': 'Jasper', 'state': 'Alberta', 'number': 367,
    'reviewed': 'December 14, 2026', 'researched': 'December 14, 2026',
    'airport': 'CEC4', 'nm': 2024, 'flight_time': '~13 hr 45 <small>min</small>', 'style': 'Taxi or car; Jasper is about an hour away',
    'place': 'Jasper, Alberta',
    'description': 'The quieter, wilder end of the Canadian Rockies: Maligne Lake and Spirit Island, the Jasper SkyTram, the Icefields Parkway, Miette Hot Springs, dark skies and elk on the lawn at Jasper Park Lodge.',
    'lede': 'Big mountains and big lakes, at the north end of the Rockies.',
    'intro': 'Jasper National Park is the largest park in the Canadian Rockies, and it feels less crowded than Banff to the south. The small town of Jasper sits in a wide valley ringed by peaks, with elk wandering through. From here you can cruise Maligne Lake to Spirit Island, ride the SkyTram up Whistlers Mountain, soak at Miette Hot Springs, and drive the Icefields Parkway toward the Columbia Icefield. A 2024 wildfire burned part of the town and the park; rebuilding continues, most of the park has reopened, and a few sites stay closed, so check what’s open before you go.',
    'pills': ['Mountains', 'Lakes', 'National park'],
    'flight': {
        'title': 'A paved runway an hour from town.',
        'intro': 'CEC4, Hinton/Jasper-Hinton, has one asphalt runway, 02/20, 4,510 ft by 100 ft, with displaced thresholds and VASIs, at 4,006 ft elevation. The ATF is 123.35, with automated weather on 122.55. The field is run by Yellowhead County and isn’t staffed. Jet A-1 is listed from a private supplier (1-888-778-8765), but no 100LL; a call-out charge may apply.',
        'fbo': ['Jasper-Hinton Airport', 'Yellowhead County · unstaffed', '780-865-4474', 'https://yhcounty.ca/doing-business/airports/'],
        'notes': ['No avgas is listed here. In a piston airplane, arrive with enough fuel for your next leg, or plan a fuel stop.',
                  'This is not an airport of entry. From the U.S., clear Canadian customs first, for example at Calgary/Springbank (CYBW).',
                  'High elevation and mountain weather: compute density altitude and leave room for cloud in the valleys.',
                  'The Jasper airstrip (CYJA) inside the park is turf, about 4,000 ft, open to private aircraft only with a Parks Canada permit (780-852-6114), with no fuel and no winter maintenance. Watch for elk.'],
        'around_title': 'Taxi to town, then rent.',
        'around': 'Jasper is about an hour west of the airport on Highway 16, through the park gate. There’s no rental desk confirmed at the field: book a taxi ahead (MM Taxi in Jasper, 780-777-5482, or Lady D Taxi in Hinton, 780-315-9333), then pick up a car in Jasper from Avis or National at the train station. A Parks Canada pass is required in the park.',
    },
    'stay': {
        'title': 'A lakeside lodge, or a room in town.',
        'intro': 'Summer books up early. Rates need travel dates.',
        'cards': [
            ('Our pick · On Lac Beauvert', 'Fairmont Jasper Park Lodge', 'The classic lodge on a lake just outside town, with cabins, a golf course and elk on the grounds. 780-852-3301.', 'https://www.fairmont.com/en/hotels/jasper/fairmont-jasper-park-lodge.html'),
            ('Lakeside · Pyramid Lake', 'Pyramid Lake Lodge', 'Rooms on Pyramid Lake, about 10 minutes from town, with canoes and paddleboards. 1-800-541-9779.', 'https://www.pursuit.com/stays/pyramid-lake-lodge/'),
            ('In town', 'Chateau Jasper', 'A hotel a short walk from Jasper’s main streets. 1-800-468-8068.', 'https://www.pursuit.com/stays/chateau-jasper/'),
        ],
    },
    'eat': {
        'title': 'Bistros and a brewpub on the main street.',
        'intro': 'Jasper’s restaurants are along Connaught Drive and Patricia Street.',
        'cards': [
            ('Dinner · Patricia Street', 'Mad Grizzly bistro.bar', 'A popular bistro in town.', gmap('Mad Grizzly bistro.bar Jasper')),
            ('Dinner · Connaught Drive', 'The Maligne Range', 'A well-reviewed restaurant on the main street.', 'https://themalignerange.com/'),
            ('Lunch or dinner · Connaught Drive', 'Jasper Brewing Company', 'A brewpub with its own beer, across from the train station.', 'https://jasperbrewingco.ca/'),
            ('Near the airport · Hinton', 'The Blend Kitchen + Bar', 'A good meal in Hinton before or after the drive.', 'https://www.theblendkitchenandbar.com/'),
        ],
    },
    'explore': {
        'title': 'A lake cruise, a tram and the Icefields Parkway.',
        'intro': 'Many attractions are seasonal, roughly May to October. Check Parks Canada for closures before you go.',
        'items': [
            ('Maligne Lake cruise', 'A boat trip to Spirit Island, one of the park’s best-known views.', 'https://www.pursuit.com/experiences/maligne-lake-cruise/', 'Cruise'),
            ('Jasper SkyTram', 'An aerial tram up Whistlers Mountain, with trails at the top; it reopened in 2025.', 'https://www.pursuit.com/experiences/jasper-skytram/', 'SkyTram'),
            ('Icefields Parkway', 'Athabasca Falls is about 30 minutes south; the Columbia Icefield and its Skywalk are about 90 minutes.', 'https://www.pursuit.com/experiences/columbia-icefield/', 'Skywalk'),
            ('Miette Hot Springs', 'The hottest springs in the Rockies, up a side road between the airport and town.', 'https://parks.canada.ca/pn-np/ab/jasper/sources-miette-springs', 'Parks Canada'),
            ('Dark skies', 'Jasper is a dark-sky preserve; the planetarium at the Park Lodge runs telescope tours.', 'http://www.jasperplanetarium.com/', 'Planetarium'),
            ('What’s open', 'Parks Canada’s list of open and closed sites; Maligne Canyon and Cavell Road were listed closed for 2026.', 'https://parks.canada.ca/pn-np/ab/jasper/visit/ouvert-fermee-open-closed', 'Parks Canada'),
        ],
    },
    'events': {
        'url': 'https://www.jasper.travel/', 'button': 'See Tourism Jasper',
        'cards': [
            ('June–September', 'Summer season', 'Lake cruises, the SkyTram and the high roads are open.'),
            ('September–October', 'Fall', 'Elk rut and golden aspens; fewer crowds.'),
            ('October', 'Dark Sky Festival', 'Jasper’s annual festival of stargazing and talks.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CEC4, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Taxi to Jasper, pick up the car, and stop at Miette Hot Springs if there’s time.'),
                ('Evening', 'Dinner at the Mad Grizzly.')]),
            ('DAY 2', 'Lakes and peaks', [
                ('Morning', 'The Maligne Lake cruise to Spirit Island.'),
                ('Afternoon', 'The SkyTram, or Athabasca Falls on the Icefields Parkway.'),
                ('Evening', 'Dinner at the brewpub, then the stars.')]),
            ('DAY 3', 'Fly on', [
                ('Morning', 'Back to the airport early, before the mountain afternoon builds.'),
                ('Fly', 'On to the next stop, with fuel planned.')]),
        ],
    },
    'know': [
        ('Fuel', 'Jet A-1 only listed: plan your avgas.'),
        ('Customs', 'Not an airport of entry.'),
        ('Ground', 'Book a taxi; rent a car in Jasper.'),
        ('Park', 'A Parks Canada pass is required.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
