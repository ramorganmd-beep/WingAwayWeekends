"""Generate docs/pensacola/index.html: Pensacola & the National Naval Aviation Museum (KPNS).

Facts checked Dec 27, 2026 (hotels added Dec 28 from Lily Hall's own site; Hilton page blocked) from: AirNav (FAA information effective Dec 24, 2026) for the airport; the National Naval Aviation Museum's own
plan-your-visit and FAQ pages (hours, free admission, base access, REAL ID); Pensacola International Airport's ground-transportation page;
Visit Pensacola's Hyatt Place listing; Joe Patti's Seafood's own site. Not verified, so left out: the Hyatt Place's own page (blocked),
other hotels, Blue Angels practice dates, Pensacola Beach and Gulf Islands National Seashore details, distance from the field to the museum.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'pensacola', 'name': 'Pensacola & the Naval Aviation Museum', 'state': 'Florida', 'number': 382, 'reviewed': 'December 27, 2026',
    'researched': 'December 27, 2026',
    'airport': 'KPNS', 'nm': 462, 'flight_time': '~3 hr 8 <small>min</small>', 'style': 'Rental car',
    'place': 'Pensacola, Florida',
    'description': 'A Gulf Coast aviation weekend: land at Pensacola International with two FBOs and fuel, then spend a free day at the National Naval Aviation Museum with more than 150 restored aircraft, flight simulators and a giant-screen theater.',
    'lede': 'Free admission, 150 restored aircraft and two FBOs.',
    'intro': 'The National Naval Aviation Museum on Naval Air Station Pensacola is free to enter and has more than 4,000 artifacts and over 150 restored Navy, Marine Corps and Coast Guard aircraft, plus flight simulators, a giant-screen theater and a café. Pensacola International (KPNS) is a towered airport with two 7,000-ft runways and 100LL and Jet A at two FBOs, so it is an easy fuel-and-museum stop on the Gulf Coast. The museum is on an active military base, so everyone 18 or older needs a REAL ID or a valid U.S. passport to get in, and base access is through the West Gate only.',
    'pills': ['Aviation museums', 'History', 'Free museum'],
    'flight': {
        'title': 'A big airport with two general aviation FBOs.',
        'intro': 'KPNS has a control tower and two runways: 17/35, 7,004 by 150 ft of grooved concrete, and 8/26, 7,000 by 150 ft of grooved asphalt, at 121 ft elevation. AirNav lists 100LL and Jet A at both FBOs, Innisfree Jet Center and Pensacola Aviation Center. AirNav data was effective December 24, 2026. Airline traffic is regular, so expect to be sequenced with jets.',
        'fbos': [['Innisfree Jet Center', 'Pensacola International Airport, Pensacola, FL', '850-436-4500', 'https://www.airnav.com/airport/KPNS'],
                 ['Pensacola Aviation Center', 'Pensacola International Airport, Pensacola, FL', '850-434-0636', 'https://www.airnav.com/airport/KPNS']],
        'notes': ['AirNav lists 100LL and Jet A at both. Prices change, so we do not list them.',
                  'Innisfree’s AirNav listing mentions special rates for pilots at the Hyatt Place at the airport. Ask about it when you book.',
                  'AirNav’s remarks mention birds on and near the airport and a black-hole illusion on the night approach to runway 26. Check NOTAMs and the preferred departure runway.',
                  'The Pensacola airport’s own general aviation page covers fly-in details. Confirm fees there or with the FBOs.'],
        'around_title': 'Rental car or taxi.',
        'around': 'Rental car counters are on the first level of the terminal at baggage claim, per the airport, and taxis and ride sharing serve the terminal. Ask your FBO about a courtesy or crew car; we could not confirm one. The museum is on Naval Air Station Pensacola, so allow time to reach the West Gate.',
    },
    'stay': {
        'title': 'Downtown boutique, a downtown Hilton or an airport hotel.',
        'intro': 'Two of these are downtown, a short drive from the museum gate; the Hyatt Place is by the airport. Book for your dates and confirm rates, parking and check-in rules.',
        'cards': [
            ('Boutique hotel · Old East Hill', 'Lily Hall', 'A 1928 church turned into a 13-room boutique hotel at 415 N. Alcaniz St, about half a mile from Palafox Street by its own count. Check-in is by text code and no one staffs the desk overnight: its site says guests must be 21 or older, only service animals are allowed, and there is no breakfast buffet. Text or call (850) 616-6153, 9 a.m. to 8 p.m.', 'https://lilyhall.com/'),
            ('Downtown · Hilton', 'Hilton Garden Inn Pensacola Downtown', 'A Hilton Garden Inn in downtown Pensacola, listed by travel sites at 8 South 9th Avenue. We could not read Hilton’s own page, so confirm the address, amenities, parking and rates there.', 'https://www.hilton.com/en/hotels/pnsdngi-hilton-garden-inn-pensacola-downtown'),
            ('Airport hotel · Uptown Pensacola', 'Hyatt Place Pensacola Airport', 'A short distance from the field, with an indoor lap pool, a 24-hour fitness center and Starbucks coffee, per Visit Pensacola’s listing. Innisfree Jet Center mentions special rates for its pilot guests.', 'https://www.visitpensacola.com/listing/hyatt-place-pensacola-airport/1029/'),
            ('Plan more', 'Visit Pensacola', 'The local tourism site lists hotels, beach rentals and restaurants. We have not verified specific beach lodging.', 'https://www.visitpensacola.com/'),
        ],
    },
    'eat': {
        'title': 'A museum café, a wood-fired dinner and the seafood market.',
        'intro': 'Hours change, so check before you go.',
        'cards': [
            ('Lunch · At the museum', 'Cubi Bar Café', 'An “authentic” bar-themed café inside the National Naval Aviation Museum, where the museum suggests you refuel for lunch.', 'https://navalaviationmuseum.org/plan-your-visit/'),
            ('Dinner · At Lily Hall', 'Brother Fox', 'The restaurant on the ground floor of Lily Hall, which its site says cooks over oak and coal in the evening and was named one of USA TODAY’s 47 Restaurants of the Year. Sister Hen is the bar and second spot in the same building. Check hours and book ahead.', 'https://lilyhall.com/'),
            ('Seafood · Downtown', 'Joe Patti’s Seafood', 'A famous seafood market on South A Street at Main Street. Its site lists hours from 8 a.m. to 6 p.m. daily, a deli, wine and craft beer shop, and a sushi counter on some days. Holiday hours differ.', 'https://www.joepattis.com/'),
        ],
    },
    'explore': {
        'title': 'The museum, and what to know before the gate.',
        'intro': 'Plan most of a day at the museum. Entry to the base is the part that needs planning.',
        'items': [
            ('National Naval Aviation Museum', 'Free admission, open daily 9 a.m. to 4 p.m., closed Thanksgiving, Christmas and New Year’s Day; the Hangar Bay One annex closes at 3:30. More than 150 restored aircraft, flight simulators, cockpit trainers, a giant digital screen theater and the Cubi Bar Café. It is at 1750 Radford Blvd on NAS Pensacola.', 'https://navalaviationmuseum.org/museum-faqs/', 'National Naval Aviation Museum'),
            ('Getting onto the base', 'Public access is from 9 a.m. to 3 p.m. through the West Gate at the south end of Blue Angel Parkway. U.S. citizens 18 or older need a REAL ID or a valid U.S. passport, and foreign nationals must be escorted by a U.S. citizen driving the same vehicle. The museum asks you to read its current guidance before you go.', 'https://navalaviationmuseum.org/plan-your-visit/', 'National Naval Aviation Museum'),
            ('Blue Angels practices', 'The museum says Blue Angels practices and autograph sessions are free. We did not verify the practice schedule, so check the museum’s Blue Angels page for dates.', 'https://navalaviationmuseum.org/plan-your-visit/', 'National Naval Aviation Museum'),
        ],
    },
    'events': {
        'url': 'https://navalaviationmuseum.org/plan-your-visit/', 'button': 'Plan your museum visit',
        'cards': [
            ('Daily', 'Open every day but three', 'Open 9 to 4 every day except Thanksgiving, Christmas and New Year’s Day. Admission is free.'),
            ('Spring to fall', 'Blue Angels practices', 'The museum lists free Blue Angels practices. Confirm the dates on its site; we did not verify a schedule.'),
            ('Year-round', 'Gulf Coast weather', 'Summer is hot and humid, with afternoon storms: fly in the morning.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample museum weekend. No bookings or availability confirmed; check base access and the hours first.',
        'days': [
            ('SATURDAY', 'Fly in and visit the museum', [
                ('Before', 'Check REAL ID or passport for everyone 18 or older, and call an FBO about fuel and parking.'),
                ('Morning', 'Land at KPNS, fuel and pick up a rental car.'),
                ('Midday', 'Drive to the West Gate and the museum; lunch at the Cubi Bar Café.'),
                ('Afternoon', 'Simulators, the theater and the aircraft hangars, then check in at your hotel.')]),
            ('SUNDAY', 'Downtown and home', [
                ('Morning', 'Joe Patti’s Seafood downtown, or more time at the museum.'),
                ('Afternoon', 'Fuel and fly home.')]),
        ],
    },
    'know': [
        ('Base access', 'The museum is on NAS Pensacola: REAL ID or a valid U.S. passport for everyone 18 or older; West Gate only, 9 to 3.'),
        ('Two FBOs', 'Innisfree Jet Center and Pensacola Aviation Center both sell 100LL and Jet A; call both.'),
        ('Airline traffic', 'A towered airline airport: brief the approach, the preferred departure runway and the birds.'),
        ('Free museum', 'Admission is free, but plan most of a day, and check for closures on three holidays.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
    t = open(sys.argv[1]).read().replace(' · Couples · Two nights', ' · Aviation museum · One or two nights').replace(' Couples Getaway |', ' |')
    t = t.replace('<span>WEEKEND STYLE</span><strong>Two nights ', '<span>VISIT</span><strong>One or two nights ')
    open(sys.argv[1], 'w').write(t)
