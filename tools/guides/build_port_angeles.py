"""Generate docs/port-angeles/index.html: Port Angeles & Olympic National Park, Washington, via KCLM and the harbor seaplane base (W66)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'port-angeles', 'name': 'Port Angeles & Olympic National Park', 'state': 'Washington', 'number': 351,
    'reviewed': 'December 6, 2026', 'researched': 'December 6, 2026',
    'airport': 'KCLM', 'nm': 2164, 'flight_time': '~14 hr 41 <small>min</small>', 'style': 'Rental car',
    'place': 'Port Angeles, Washington',
    'description': 'The harbor town at the doorstep of Olympic National Park: Hurricane Ridge, Lake Crescent, the ferry to Victoria, B.C., and a public seaplane base in the harbor where floatplanes can park on the beach by the hotel.',
    'lede': 'Mountains, rain forest and the sea, from one harbor.',
    'intro': 'Port Angeles sits on the Strait of Juan de Fuca with the Olympic Mountains right behind it. In one weekend you can drive up to Hurricane Ridge, swim or paddle in glass-clear Lake Crescent, and take the ferry across to Victoria, British Columbia. The airport is on the west side of town, and floatplanes can land in the harbor itself and tie up downtown.',
    'pills': ['National park', 'Harbor town', 'Seaplane base'],
    'flight': {
        'title': 'A port airport, and a harbor for floats.',
        'intro': 'KCLM, William R. Fairchild International, is a non-towered Port of Port Angeles airport with a 6,347-ft main runway and a shorter 3,255-ft runway, about 3 miles from downtown.',
        'fbo': ['Citizen Air (formerly Rite Bros. Aviation)', 'Fairchild International Airport, Port Angeles, WA', '360-452-6226', 'https://portofpa.com/air/william-r-fairchild-intl-airport-clm/'],
        'notes': ['100LL and Jet A are listed, self-serve and full-serve. The Port has offered a free first night of parking with a fuel purchase; ask when you call. No live fuel price is shown.',
                  'Pacific Northwest weather: marine layer and low ceilings much of the year, mountain obscuration over the Olympics, and clear, dry summers. About 2,160 nm from Myrtle Beach: two long days each way with several fuel stops. Plan a week.'],
        'around_title': 'A car for the park.',
        'around': 'Rent a car for Hurricane Ridge and Lake Crescent. Downtown, the waterfront trail and the Victoria ferry are walkable from the harbor hotels.',
        'water': {
            'base': ('Port Angeles Seaplane Base (W66)', 'Port Angeles Harbor, Port Angeles, WA · Port of Port Angeles 360-417-3437', '360-417-3437'),
            'lanes': '11W/29W, 3,200 ft in the harbor. No fuel listed; fuel at KCLM.',
            'notes': ['FAA remarks list parking on the beach next to the hotel, or at the seaplane docks in the marina. Call the Port to confirm space.',
                      'Watch for ferries, ships and boats in the harbor, and for wind and chop on the strait in the afternoon.']},
    },
    'stay': {
        'title': 'Harbor views or a lodge on the lake.',
        'intro': 'Summer books early, especially at Lake Crescent. Rates need travel dates.',
        'cards': [
            ('On the harbor · Walk to the ferry', 'Red Lion Hotel Port Angeles Harbor', 'Right on the waterfront by the harbor beach, a short walk to the Victoria ferry.', 'https://www.sonesta.com/hotels/waange-red-lion-hotel-port-angeles-harbor'),
            ('In town · Quiet', 'Olympic Lodge by Ayres', 'A comfortable lodge-style hotel on the east side of town, toward the park.', 'https://www.olympiclodge.com/'),
            ('In the park · Historic', 'Lake Crescent Lodge', 'A 1915 lodge on Lake Crescent, about 20 miles west. Open in the warmer months.', gmap('Lake Crescent Lodge Olympic National Park'), 'Map'),
        ],
    },
    'eat': {
        'title': 'Northwest seafood, downtown.',
        'intro': 'Try local Dungeness crab while you’re here.',
        'cards': [
            ('Dinner · Waterfront', 'Kokopelli Grill', 'Northwest seafood with a Southwest touch, downtown near the water.', 'https://www.kokopelli-grill.com/'),
            ('Dinner · Gastropub', 'Next Door Gastropub', 'Burgers, local beer and a lively room on First Street.', 'https://nextdoorgastropub.com/'),
            ('Dinner · Italian', 'Bella Italia', 'A long-time downtown Italian restaurant with a good wine list.', gmap('Bella Italia Port Angeles WA'), 'Map'),
        ],
    },
    'explore': {
        'title': 'Ridge, lake and a ferry to Canada.',
        'intro': 'Check park road status before you drive; snow and repairs can close roads.',
        'items': [
            ('Hurricane Ridge', 'A road climbs about 5,000 ft from town to meadows with views across the Olympics. Go early in summer.', 'https://www.nps.gov/olym/planyourvisit/visiting-hurricane-ridge.htm', 'Hurricane Ridge'),
            ('Lake Crescent & Marymere Falls', 'A deep, clear glacial lake and an easy walk through old forest to a 90-ft waterfall.', 'https://www.nps.gov/olym/planyourvisit/visiting-lake-crescent.htm', 'Lake Crescent'),
            ('Ferry to Victoria, B.C.', 'The Black Ball Ferry’s Coho crosses the strait to Victoria’s Inner Harbour in about 90 minutes. Passports required.', 'https://www.cohoferry.com/', 'Coho ferry'),
            ('Olympic Discovery Trail', 'A paved waterfront path along the harbor and Ediz Hook, good for an evening walk or bike ride.', gmap('Olympic Discovery Trail Port Angeles waterfront'), 'Map'),
        ],
    },
    'events': {
        'url': 'https://olympicpeninsula.org/', 'button': 'Browse Olympic Peninsula events',
        'cards': [
            ('July to September', 'Dry season', 'The clearest weather for flying and for the ridge.'),
            ('October', 'Dungeness Crab & Seafood Festival', 'A downtown seafood festival on the waterfront; check this year’s dates.'),
            ('Winter', 'Snow on the ridge', 'Hurricane Ridge road access is limited in winter.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample Olympic weekend. This is a two-day flight each way; plan a week. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KCLM, or in the harbor on floats, subject to weather and your actual flight plan.'),
                ('Afternoon', 'A walk on the waterfront trail.'),
                ('Evening', 'Dinner at Kokopelli Grill.')]),
            ('DAY 2', 'The park', [
                ('Morning', 'Hurricane Ridge early, before clouds build.'),
                ('Afternoon', 'Lake Crescent and the walk to Marymere Falls.'),
                ('Evening', 'Dinner at Lake Crescent Lodge or back in town.')]),
            ('DAY 3', 'Victoria', [
                ('All day', 'The Coho ferry to Victoria and back (passport).')]),
            ('DAY 4', 'Home', [
                ('Fly home', 'Wait for the marine layer to lift.')]),
        ],
    },
    'know': [
        ('Very long flight', 'About 2,160 nm from Myrtle Beach: two long days each way.'),
        ('Passports', 'For the Victoria ferry.'),
        ('Park roads', 'Check Hurricane Ridge road status and hours before you go.'),
        ('Best season', 'July to September.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
