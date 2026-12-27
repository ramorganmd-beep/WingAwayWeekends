"""Generate docs/lake-charles/index.html: Lake Charles & the Creole Nature Trail (KLCH).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); Visit Lake Charles and Creole Nature Trail sites (sections and events
listed); Explore Louisiana as reported in search results (byway length). Hotel and restaurant ratings, addresses and phones come from Google Places
listings (Dec 2026). Not verified, so left out: Freeman's hours and services, museum hours and admission, restaurant hours, event dates.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'lake-charles', 'name': 'Lake Charles & the Creole Nature Trail', 'state': 'Louisiana', 'number': 398, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KLCH', 'nm': 758, 'flight_time': '~5 hr 10 <small>min</small>', 'style': 'Car needed',
    'place': 'Lake Charles, Louisiana',
    'description': 'Seafood on the lakefront, casino resorts and the Creole Nature Trail, a scenic byway through marsh, beach and bird country: fly into Lake Charles Regional, a towered airport with a 6,500-ft runway and a Freeman FBO.',
    'lede': 'Lakefront seafood, casinos and a marsh-and-beach byway.',
    'intro': 'Lake Charles sits in southwest Louisiana near the Texas line, about 760 nm from Myrtle Beach. Lake Charles Regional (KLCH) is a towered airport five miles south of town, with a 6,500-ft runway and Freeman Jet Center on the field. The local visitors bureau lists casino resorts, a lakefront, museums, Mardi Gras and the Creole Nature Trail, a byway through beaches and bayous that is a favorite with birders.',
    'pills': ['Outdoors', 'Dining', 'Scenic views'],
    'flight': {
        'title': 'A towered airport at sea level.',
        'intro': 'KLCH has a control tower: tower 120.7 and ground 121.8, both listed 0600 to 2200, with ATIS 118.75 and approach 119.35. Field elevation is 14.5 ft. Runway 15/33 is 6,500 by 150 ft of grooved concrete and runway 5/23 is 5,200 by 100 ft of asphalt. AirNav lists 100LL and Jet A-1+, and attendance 0500 to 2230. The FAA data was effective December 24, 2026.',
        'fbo': ['Freeman Jet Center', 'Full-service FBO, per AirNav · UNICOM 122.95', '337-478-7722', 'https://www.airnav.com/airport/KLCH'],
        'notes': ['AirNav’s remarks note birds on and near the airport and a tower blind spot on taxiway J.',
                  'When the tower is closed, AirNav says to contact Houston Center for clearance delivery.',
                  'The airport manager’s office is 337-477-6051.',
                  'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify hours or services.'],
        'around_title': 'You will want a car.',
        'around': 'The casino resorts, the lakefront and the Creole Nature Trail are each a drive from the airport. Ask Freeman about a courtesy car, or plan on a rental car or a ride share.',
    },
    'stay': {
        'title': 'Casino resorts and a hotel near Sulphur.',
        'intro': 'Ratings and addresses are from Google listings in December 2026; confirm rates and availability, especially around Mardi Gras and holiday weekends.',
        'cards': [
            ('Casino resort · 4.3 stars', 'Golden Nugget Lake Charles', '2550 Golden Nugget Blvd, 844-777-4653. Google lists it at 4.3 stars from about 23,680 reviews.', 'https://www.goldennugget.com/lake-charles/'),
            ('Casino resort · 4.3 stars', 'L’Auberge Casino Resort Lake Charles', '777 Ave L’Auberge, 337-395-7777. Google lists it at 4.3 stars from about 16,930 reviews.', None),
            ('Near Sulphur · 4.6 stars', 'La Quinta Inn & Suites by Wyndham Sulphur', '400 Arena Rd, Sulphur, 337-287-9674. Google lists it at 4.6 stars from about 265 reviews.', None),
            ('Wyndham · 4.2 stars', 'Wingate by Wyndham Lake Charles Casino Area', '1731 W Prien Lake Rd, 337-502-5112. Google lists it at 4.2 stars from about 916 reviews.', None),
        ],
    },
    'eat': {
        'title': 'Lakefront seafood, po’boys and craft beer.',
        'intro': 'These have the best Google ratings among Lake Charles restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Seafood · 4.6 stars', 'Steamboat Bill’s on the Lake', '1004 N Lakeshore Dr, 337-494-1070. Google lists it at 4.6 stars from about 8,910 reviews.', 'https://www.steamboatbills.com/'),
            ('Po’boys · 4.8 stars', 'Buffi’s Peaux Boys', '345 Broad St, 337-602-6949. Google lists it at 4.8 stars from about 1,430 reviews.', 'https://buffispeauxboys.com/'),
            ('Brewery · 4.6 stars', 'Crying Eagle Brewing Company - Lakefront', '911 N Lakeshore Dr, 337-915-0547. Google lists it at 4.6 stars from about 587 reviews.', 'https://www.cryingeagle.com/'),
            ('Downtown · 4.5 stars', 'Restaurant Calla', '1400 Market St, 337-329-8079. Google lists it at 4.5 stars from about 404 reviews.', 'https://www.restaurantcalla.com/'),
        ],
    },
    'explore': {
        'title': 'The Creole Nature Trail, the lakefront and downtown.',
        'intro': 'Sights are from the Lake Charles visitors bureau and Creole Nature Trail sites. We did not verify hours or admission, so check before you go.',
        'items': [
            ('The Creole Nature Trail All-American Road', 'Explore Louisiana, as reported in search results, calls it a 180-mile scenic byway through beaches and bayous, and the Creole Nature Trail site lists beaches and shelling, birding, crabbing, fishing, refuges and sanctuaries along the way. Check the Cameron ferry status and fuel stops before you drive it.', 'https://www.creolenaturetrail.org/', 'Creole Nature Trail'),
            ('The lakefront and downtown', 'Visit Lake Charles lists a lakefront, a downtown, galleries, museums and a historic guide. Steamboat Bill’s and Crying Eagle are both on North Lakeshore Drive.', 'https://www.visitlakecharles.org/', 'Visit Lake Charles'),
            ('Imperial Calcasieu Museum', 'A third-party listing gives the address as 204 W Sallier St and the phone as 337-439-3797. We could not confirm its hours or admission; call before you go.', 'https://www.visitlakecharles.org/', 'Visit Lake Charles'),
            ('Mardi Gras', 'Southwest Louisiana celebrates Mardi Gras with parades and events, listed by the Creole Nature Trail site. Book early for the season.', 'https://www.creolenaturetrail.org/', 'Creole Nature Trail'),
        ],
    },
    'events': {
        'url': 'https://www.visitlakecharles.org/', 'button': 'See Lake Charles events',
        'cards': [
            ('Winter to spring', 'Mardi Gras', 'Southwest Louisiana’s Mardi Gras season; check parade dates.'),
            ('Fall to spring', 'Birding', 'The Creole Nature Trail site lists birding itineraries; migration seasons vary.'),
            ('Year round', 'Casinos and the lakefront', 'Casino resorts and lakefront restaurants are open year round.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Lake Charles weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and eat by the lake', [
                ('Morning', 'Land at KLCH, fuel at Freeman, pick up a car.'),
                ('Afternoon', 'The lakefront and downtown.'),
                ('Evening', 'Dinner at Steamboat Bill’s on the Lake.')]),
            ('SUNDAY', 'The Creole Nature Trail', [
                ('Morning', 'A drive along the Creole Nature Trail; check the Cameron ferry first.'),
                ('Afternoon', 'Fuel up and fly home.')]),
        ],
    },
    'know': [
        ('Towered airport', 'Tower hours are listed 0600 to 2200; check NOTAMs.'),
        ('Birds', 'AirNav notes birds on and near the airport.'),
        ('Check the ferry', 'The Creole Nature Trail site lists Cameron ferry status.'),
        ('Car needed', 'Casinos, the lakefront and the byway are each a drive apart.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Food and the outdoors · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
