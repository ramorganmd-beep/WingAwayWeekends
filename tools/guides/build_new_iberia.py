"""Generate docs/new-iberia/index.html: New Iberia & Avery Island (KARA).

Facts checked Dec 28, 2026 from: AirNav (FAA data effective Dec 24, 2026); the TABASCO site (Avery Island hours, admission, phone, closures);
Shadows-on-the-Teche's site as reported in search results (hours, address, phone; admission not verified). Hotel and restaurant ratings, addresses
and phones come from Google Places listings (Dec 2026). Not verified, so left out: Freeman's hours and services, Shadows admission, restaurant hours.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'new-iberia', 'name': 'New Iberia & Avery Island', 'state': 'Louisiana', 'number': 397, 'reviewed': 'December 28, 2026',
    'researched': 'December 28, 2026',
    'airport': 'KARA', 'nm': 695, 'flight_time': '~4 hr 45 <small>min</small>', 'style': 'Car needed',
    'place': 'New Iberia, Louisiana',
    'description': 'Hot sauce, gardens and a Bayou Teche house: fly into Acadiana Regional, tour the TABASCO factory and Jungle Gardens on Avery Island, see Shadows-on-the-Teche and eat Cajun in New Iberia, with an 8,002-ft runway and a full-service FBO.',
    'lede': 'Hot sauce, a Teche plantation house and Cajun dinners.',
    'intro': 'New Iberia sits on Bayou Teche in the heart of Cajun Louisiana, about 700 nm from Myrtle Beach. Acadiana Regional (KARA) is a towered airport four miles northwest of town, with an 8,002-ft runway and Freeman Jet Center on the field. Avery Island, home of TABASCO, is a short drive away, and the restaurants below have some of the best Google ratings in town.',
    'pills': ['History', 'Dining', 'Outdoors'],
    'flight': {
        'title': 'A long runway, a tower and a Freeman FBO.',
        'intro': 'KARA has a control tower: Acadiana Tower 125.0 and ground 121.7 (listed 0600 to 2100), with Lafayette Approach on 121.1. Field elevation is 24 ft. The single runway, 17/35, is 8,002 by 200 ft of grooved concrete. AirNav lists attendance 0700 to 2100, limited weekday fire and rescue coverage, and notes that customs is available. The FAA data was effective December 24, 2026.',
        'fbo': ['Freeman Jet Center - Acadiana', 'Full-service FBO, customs available, per AirNav', '337-367-1401', 'https://www.airnav.com/airport/KARA'],
        'notes': ['AirNav’s remarks note intensive helicopter training, a rotor-wing movement area between the runway and the seaway, and bird activity; keep a good lookout.',
                  'AirNav says to contact the airport manager for designated ramp space for public use; the manager’s office is (337) 365-7202.',
                  'For customs, AirNav says to call CBP at 1-877-227-5511 and email the airport authority seven days before arrival.',
                  'Call the FBO about fuel prices, ramp fees, hours and courtesy cars; we did not verify hours or services.'],
        'around_title': 'You will want a car.',
        'around': 'New Iberia, Avery Island and the restaurants are each a drive from the airport. Ask Freeman about a courtesy car, or plan on a rental car or a ride share.',
    },
    'stay': {
        'title': 'Two highly rated hotels near the highway.',
        'intro': 'New Iberia has few large hotels. Ratings and addresses are from Google listings in December 2026; confirm rates and availability.',
        'cards': [
            ('Choice · 4.5 stars', 'Comfort Inn & Suites New Iberia - Avery Island', '611A Queen City Dr, 337-321-6000. Google lists it at 4.5 stars from about 192 reviews.', 'https://www.choicehotels.com/louisiana/new-iberia'),
            ('IHG · 4.3 stars', 'Holiday Inn Express & Suites New Iberia - Avery Island', '318 West Hwy 90 Frontage Rd, 337-408-2700. Google lists it at 4.3 stars from about 433 reviews.', None),
            ('Plan more', 'Visit Iberia', 'For bed and breakfasts and historic inns, start with the parish tourism site; we have not verified individual properties.', 'https://iberiatravel.com/'),
        ],
    },
    'eat': {
        'title': 'Creole, Cajun and a garden cafe.',
        'intro': 'These have the best Google ratings among New Iberia restaurants with a large number of reviews (December 2026). We did not verify hours, so check before you go.',
        'cards': [
            ('Creole · 4.7 stars', 'Bon Creole', '1409 E St Peter St, 337-367-6181. Google lists it at 4.7 stars from about 1,540 reviews.', 'http://bon-creole.com/'),
            ('Cafe · 4.7 stars', 'Cafe Jefferson', '5505 Rip Van Winkle Rd, 337-359-8525. Google lists it at 4.7 stars from about 461 reviews; the address is at Rip Van Winkle Gardens on Jefferson Island.', 'https://www.ripvanwinklegardens.com/dine'),
            ('Seafood and Chinese · 4.7 stars', 'Jane’s Seafood & Chinese Restaurant', '1201 Jane St, 337-365-5412. Google lists it at 4.7 stars from about 1,530 reviews.', 'https://janesseafood.com/'),
            ('Cafe · 4.7 stars', 'Zeus', '900 E Admiral Doyle Dr, Ste F, 337-357-0429. Google lists it at 4.7 stars from about 235 reviews.', 'https://zeuscafe.com/locations/new-iberia-express/'),
        ],
    },
    'explore': {
        'title': 'TABASCO, the gardens and a Teche house.',
        'intro': 'Hours and rates are from each site as of December 2026; check before you go.',
        'items': [
            ('Avery Island: the TABASCO factory and Jungle Gardens', 'The TABASCO site lists daily hours of 9 a.m. to 4 p.m., with admission of $15.50 for adults, $13.95 for seniors and veterans and $12.50 for children, and free for ages 4 and under. It does not accept cash, and reservations are recommended; phone (337) 373-6139. It closes on New Year’s Eve, New Year’s Day, Easter Sunday, the Fourth of July, Labor Day, Thanksgiving, Christmas Eve and Christmas Day.', 'https://www.tabasco.com/visit-avery-island/tabasco-tour', 'TABASCO'),
            ('Shadows-on-the-Teche', 'At 320 E. Main St, New Iberia, (337) 369-6446. As reported on its site, it is open Thursday to Saturday, 10 a.m. to 4 p.m., with guided tours at 10:30, 11:30 and 2, and it closes on Thanksgiving, Christmas Eve, Christmas Day, New Year’s Eve and New Year’s Day. We did not verify current admission; call to confirm availability.', 'https://www.shadowsontheteche.org/hours-admission', 'Shadows-on-the-Teche'),
            ('Rip Van Winkle Gardens', 'Cafe Jefferson is at Rip Van Winkle Gardens on Jefferson Island, which also has gardens and a historic house. We did not verify its hours or admission.', 'https://www.ripvanwinklegardens.com/', 'Rip Van Winkle Gardens'),
            ('Bayou Teche', 'New Iberia sits on Bayou Teche; the parish tourism site lists tours, trails and events.', 'https://iberiatravel.com/', 'Visit Iberia'),
        ],
    },
    'events': {
        'url': 'https://iberiatravel.com/', 'button': 'See Iberia events',
        'cards': [
            ('Year round', 'Avery Island', 'Open daily except the listed holidays; reserve ahead for fan experiences.'),
            ('Thursday to Saturday', 'Shadows-on-the-Teche', 'Tours run on three days a week.'),
            ('Fall', 'Sugar cane season', 'The Louisiana Sugar Cane Festival is a New Iberia tradition; confirm dates.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample New Iberia weekend. No bookings or hours confirmed; check before you go.',
        'days': [
            ('SATURDAY', 'Fly in and see Avery Island', [
                ('Morning', 'Land at KARA, fuel at Freeman, pick up a car.'),
                ('Midday', 'The TABASCO factory and Jungle Gardens, open 9 to 4.'),
                ('Evening', 'Dinner at Bon Creole.')]),
            ('SUNDAY', 'The Teche and home', [
                ('Morning', 'A stroll in downtown New Iberia; Shadows-on-the-Teche is open Thursday to Saturday, so it fits a Friday or Saturday visit better.'),
                ('Afternoon', 'Fuel up and fly home.')]),
        ],
    },
    'know': [
        ('Towered airport', 'Ground control is listed 0600 to 2100; check NOTAMs for tower hours.'),
        ('Helicopter traffic', 'AirNav notes intensive helicopter training.'),
        ('Cash not accepted', 'TABASCO says it does not currently accept cash.'),
        ('Car needed', 'Avery Island and the restaurants are each a drive from the field.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · History and Cajun food · A weekend').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>A weekend ')
    open(sys.argv[1], 'w').write(t)
