"""Generate docs/halifax/index.html: Halifax & Peggy's Cove, Nova Scotia (CYHZ, airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'halifax', 'name': 'Halifax & Peggy’s Cove', 'state': 'Nova Scotia', 'number': 375,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'CYHZ', 'nm': 980, 'flight_time': '~6 hr 51 <small>min</small>', 'style': 'Rental car; downtown is walkable',
    'place': 'Halifax, Nova Scotia',
    'description': 'Atlantic Canada’s capital city: a harbourfront boardwalk, a hilltop fortress with a noon gun, Pier 21 and the Maritime Museum, lobster and craft beer, and the famous lighthouse at Peggy’s Cove, from a major airport of entry.',
    'lede': 'A harbour city, a fortress and the most famous lighthouse in Canada.',
    'intro': 'Halifax is the biggest city in Atlantic Canada and one of the easiest to enjoy on foot. A boardwalk runs for miles along the working harbour, past wharf restaurants, museums and the ferry to Dartmouth. Above downtown, the star-shaped Citadel still fires its noon gun. Pier 21, where a million immigrants first set foot in Canada, and the Maritime Museum of the Atlantic, with its Titanic and Halifax Explosion galleries, are both on the waterfront. Drive 45 minutes and you’re at Peggy’s Cove, a tiny fishing village of granite rocks and a red-and-white lighthouse. Halifax Stanfield is a large airline airport, so plan for fees and a 30-minute drive, but customs, fuel and rental cars are all there.',
    'pills': ['City', 'Coast', 'Seafood'],
    'flight': {
        'title': 'A big airline airport with FBOs and customs.',
        'intro': 'CYHZ, Halifax Stanfield International, sits at about 477 ft, northeast of the city. Runway 05/23 is 10,500 ft by 200 ft and runway 14/32 is 7,700 ft by 200 ft, with a control tower (118.4) and airline traffic. 100LL and Jet A-1 are listed. Expect landing, parking and FBO fees; ask your FBO before you go. Confirm everything in the Canada Flight Supplement and NOTAMs.',
        'fbo': ['Gateway Facilities', 'FBO at CYHZ · 645 Pratt and Whitney Dr · 129.1 · listed 24 hours with crew cars in ForeFlight', '902-873-1900', 'http://yhzgateway.com/'],
        'notes': ['Phones confirmed against a ForeFlight FBO listing in December 2026. Prices change, so we do not list them.',
                  'CYHZ is listed as an airport of entry. Call CANPASS at 1-888-226-7277 before you go and confirm the current hours and notice.',
                  'Going home, clear U.S. customs at Bangor (KBGR), about 226 nm, or Presque Isle (KPQI), about 219 nm. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                  'Fog is common on the Nova Scotia coast, especially in late spring and early summer. Have a plan B and a spare day.'],
        'around_title': 'Rent a car at the terminal.',
        'around': 'The main rental companies have counters in the terminal. Downtown Halifax is about 30 to 35 minutes by car, and Peggy’s Cove about 45 minutes beyond downtown. Downtown is walkable once you’re there; park the car at the hotel.',
    },
    'stay': {
        'title': 'On the waterfront, or in a heritage inn.',
        'intro': 'Summer weekends book early. Rates need travel dates.',
        'cards': [
            ('Our pick · Waterfront', 'Muir, a Luxury Collection Hotel', 'A new luxury hotel on a wharf at Queen’s Marque, right on the harbour. 902-407-6847.', 'https://www.marriott.com/en-us/hotels/yhzlc-muir-a-luxury-collection-hotel-halifax/overview/'),
            ('Downtown', 'The Prince George Hotel', 'A well-run downtown hotel between the Citadel and the harbour. 1-800-565-1567.', 'https://www.princegeorgehotel.com/'),
            ('Heritage inn', 'The Halliburton', 'A small hotel in three heritage townhouses, a short walk from the waterfront. 902-420-0658.', 'http://www.thehalliburton.com/'),
        ],
    },
    'eat': {
        'title': 'Lobster on the wharf, and a lively north end.',
        'intro': 'Reserve dinners on summer weekends, especially on the waterfront.',
        'cards': [
            ('Dinner · Waterfront', 'The Bicycle Thief', 'One of the city’s most popular restaurants, on the harbour boardwalk. 902-425-7993.', 'http://bicyclethief.ca/'),
            ('Seafood · Waterfront', 'McKelvie’s', 'A long-running seafood restaurant downtown. 902-421-6161.', 'http://mckelvies.com/'),
            ('Dinner · Waterfront', 'Drift', 'The restaurant at Muir, with Nova Scotia seafood. 902-407-6042.', 'https://www.drifthalifax.com/'),
            ('Dinner · North End', 'The Bonfire', 'A small, very highly rated restaurant on Robie Street. 902-474-3076.', 'https://bonfirehalifax.com/'),
            ('Beer · Seaport', 'Garrison Brewing', 'A local brewery and hall next to Pier 21 and the farmers’ market. 902-406-2174.', 'http://www.garrisonbrewing.com/'),
            ('Lunch · Peggy’s Cove', 'The Sou’Wester', 'A restaurant and gift shop beside the lighthouse. 902-823-2561.', 'http://www.peggys-cove.com/'),
        ],
    },
    'explore': {
        'title': 'A fortress, two museums and a lighthouse.',
        'intro': 'Walk the waterfront first; most of the city’s sights are on it or just above it.',
        'items': [
            ('Halifax Citadel', 'A star-shaped hilltop fort run by Parks Canada, with costumed soldiers and the noon gun.', 'https://parks.canada.ca/lhn-nhs/ns/halifax', 'Parks Canada'),
            ('Pier 21', 'The Canadian Museum of Immigration, in the ocean terminal where about a million immigrants arrived.', 'http://www.pier21.ca/', 'Pier 21'),
            ('Maritime Museum of the Atlantic', 'Ships, shipwrecks, the Titanic and the 1917 Halifax Explosion, on the waterfront.', 'https://maritimemuseum.novascotia.ca/', 'Maritime Museum'),
            ('Peggy’s Cove', 'A fishing village on bare granite with a famous lighthouse, about 45 minutes from downtown. Stay off the dark, wet rocks: the waves here are dangerous.', 'http://nslps.com/', 'Lighthouse society'),
            ('Halifax Public Gardens', 'Victorian gardens downtown, open in the warmer months.', 'http://www.halifaxpublicgardens.ca/', 'Public Gardens'),
            ('Seaport Farmers’ Market', 'A long-running market on the waterfront by Pier 21, best on weekend mornings.', 'http://halifaxfarmersmarket.com/', 'Market'),
        ],
    },
    'events': {
        'url': 'https://discoverhalifaxns.com/', 'button': 'See Discover Halifax',
        'cards': [
            ('June to September', 'Waterfront season', 'Patios, boat tours and the Public Gardens in bloom.'),
            ('Late spring', 'Fog season', 'The coast can stay fogged in for days; keep a spare day.'),
            ('Fall', 'Colour and quiet', 'Cooler days and fewer crowds through October.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Halifax', [
                ('Arrival', 'Land at CYHZ and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in downtown and walk the harbour boardwalk.'),
                ('Evening', 'Dinner at The Bicycle Thief.')]),
            ('DAY 2', 'City and coast', [
                ('Morning', 'The Citadel for the noon gun, then Pier 21.'),
                ('Afternoon', 'Drive to Peggy’s Cove; lunch at the Sou’Wester.'),
                ('Evening', 'Beer at Garrison, dinner in the North End.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'The Seaport Farmers’ Market, then back to CYHZ.'),
                ('Fly', 'Clear U.S. customs at Bangor or Presque Isle. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Customs', 'CYHZ is an airport of entry; call CANPASS ahead.'),
        ('Fees', 'A large airline airport: expect landing and FBO fees.'),
        ('Fog', 'Coastal fog is common in late spring and summer.'),
        ('Time zone', 'Atlantic time, an hour ahead of Eastern.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
