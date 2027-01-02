"""Generate docs/long-island/index.html: Long Island & Stella Maris, Bahamas (MYLS: fuel, customs as listed by AirNav).

Facts checked Dec 23, 2026 from: Stella Maris Resort Club's own site; bahamas.com (Long Island, Dean's Blue Hole, Cape Santa Maria
listing, 20th Long Island Fly-In release, Dec 9, 2025); AirNav for the airport. Not verified, so left out: rental car companies,
a third restaurant, Flying Fish Marina, Cape Santa Maria's own site (404), 2027 fly-in and regatta dates.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'long-island', 'name': 'Long Island & Stella Maris', 'state': 'Bahamas', 'number': 380, 'reviewed': 'December 23, 2026',
    'researched': 'December 23, 2026',
    'airport': 'MYLS', 'nm': 636, 'flight_time': '~4 hr 20 <small>min</small>', 'style': 'Resort & island drives',
    'place': 'Stella Maris, Long Island, The Bahamas',
    'description': 'A long, quiet Out Island in the southern Bahamas: Stella Maris’ pink sand and reef diving, Cape Santa Maria’s four-mile beach, Hamilton’s Cave and Dean’s Blue Hole, reached from a 4,000-ft strip with fuel.',
    'lede': 'Pink sand, reef diving and Dean’s Blue Hole, from a strip with fuel.',
    'intro': 'Long Island is a long, narrow Out Island in the southern Bahamas, with quiet beaches on its western shore, pink sand and natural pools on the Atlantic side, the largest cave system in the Bahamas and Dean’s Blue Hole, which the Bahamas Ministry of Tourism puts at 663 feet deep. Stella Maris Airport (MYLS) at the north end has a 4,019-ft runway and, per AirNav, fuel and customs, which, if confirmed, lets you arrive, refuel and clear customs in one stop. Check customs and fuel with Bahamas Customs and the FBO before you count on them. Before you go, read our <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist and our <a href="../bahamas-in-winter/">winter guide</a>.',
    'pills': ['International', 'Beach', 'Outdoors'],
    'flight': {
        'title': 'A short runway, with fuel and customs listed.',
        'intro': 'MYLS has one paved runway, about 4,019 ft long and 75 ft wide, with edge lights for emergency use only. AirNav lists customs and immigration here from 1200 to 2359 Zulu (about 7 a.m. to 7 p.m. local, depending on daylight time) and 100LL and Jet A from Hawkline Aviation. AirNav warns that its data for foreign airports may be incomplete, so call Hawkline and confirm with Bahamas Customs before you plan to clear in and buy fuel here.',
        'fbo': ['Hawkline Aviation (Stella Maris Airport)', 'Stella Maris, Long Island', '242-338-2006', 'https://www.airnav.com/airport/MYLS'],
        'notes': ['Confirm that you can clear customs here for your arrival day and time. If not, clear at an airport of entry such as Exuma International (MYEF) or Nassau first.',
                  'Fuel (100LL and Jet A, per AirNav) is full-serve; prices change, so ask Hawkline when you call. Have cash or confirm cards.',
                  'The runway is 4,019 ft by 75 ft: check your landing and takeoff numbers, the wind and your weight. Edge lights are for emergencies, so plan a daylight arrival and departure.',
                  'Deadman’s Cay (MYLD), 45 minutes south by road, has a rough first part of one runway and no listed fuel, so use MYLS.'],
        'around_title': 'Taxis at the airport; ask about a car.',
        'around': 'Stella Maris Resort is about half a mile from the airport, and its site says taxis are generally at the airport. Long Island is long, so for Dean’s Blue Hole, Hamilton’s Cave and Clarence Town ask your hotel to arrange a driver or a rental car; we could not confirm specific rental companies.',
    },
    'stay': {
        'title': 'Two resorts, two coasts.',
        'intro': 'Choices are limited; book early in winter and spring, and ask each place about airport pickup and a car.',
        'cards': [
            ('Resort · Stella Maris', 'Stella Maris Resort Club', 'An out-island-style resort on the Atlantic side, with hotel rooms, cottages and villas, a marina with local dive operators, and Moonshine Beach Bar & Grill. About half a mile from the airport.', 'https://www.stellamarisresort.com/hotel-rooms/'),
            ('Beach resort · Cape Santa Maria', 'Cape Santa Maria Beach Resort', 'On Cape Santa Maria Beach, a four-mile stretch of white sand on the western shore. Bahamas.com lists a fishing guide, water sports and a snorkeling cruise. Ask about transfers from the airport.', 'https://www.bahamas.com/hotels/cape-santa-maria-beach-resort'),
        ],
    },
    'eat': {
        'title': 'Beach bar and resort dining.',
        'intro': 'Dining is mostly at the resorts. Call ahead, and book dinner at the resort where you stay.',
        'cards': [
            ('Beach bar & grill · Atlantic shore', 'Moonshine Beach Bar & Grill', 'The beach bar at Stella Maris Resort on the Atlantic shore. The resort also serves breakfast, a packed lunch and dinner, or can deliver.', 'https://www.stellamarisresort.com/dining-entertainment/'),
            ('Resort dining · Cape Santa Maria', 'Cape Santa Maria Beach Resort & Club House', 'Bahamian cooking at the resort’s clubhouse on the beach, per its Bahamas.com listing.', 'https://www.bahamas.com/hotels/cape-santa-maria-beach-resort'),
        ],
    },
    'explore': {
        'title': 'A blue hole, a cave, two churches and the beach.',
        'intro': 'The island is long, so pick one end per day, and go with local advice for anything in the water.',
        'items': [
            ('Dean’s Blue Hole', 'Bahamas.com describes it as 663 feet deep and the site of the annual free-diving competition. It is also a beautiful place just to look at from the shore. It is near Clarence Town, a long drive south of Stella Maris.', 'https://www.bahamas.com/natural-wonders/deans-blue-hole', 'Bahamas.com'),
            ('Hamilton’s Cave', 'The largest cave system in the Bahamas, with passages 50 feet wide, according to Bahamas.com, and believed to have been home to the Lucayan people about 500 A.D.', 'https://www.bahamas.com/island/long-island', 'Bahamas.com'),
            ('Clarence Town’s twin churches', 'Two twin-towered churches credited to Father Jerome Hawes, one built when he was an Anglican priest and one after he became Roman Catholic.', 'https://www.bahamas.com/island/long-island', 'Bahamas.com'),
            ('Cape Santa Maria Beach', 'Calm, quiet white sand on the western shore, with snorkeling. Columbus Point at the northern tip has a monument on a hill with views, per Bahamas.com.', 'https://www.bahamas.com/island/long-island', 'Bahamas.com'),
            ('Diving from Stella Maris', 'Reefs and coral heads in 30 to 60 feet of water about a 30-minute boat ride out, the wreck of the M.V. Comberbach and the wall at Conception Island, with local operators taking small groups.', 'https://www.stellamarisresort.com/scuba-diving/', 'Stella Maris Resort'),
        ],
    },
    'events': {
        'url': 'https://www.bahamas.com/island/long-island', 'button': 'See Long Island on Bahamas.com',
        'cards': [
            ('Winter & spring', 'Best season', 'Cooler, drier weather and the main travel season; expect cold fronts and book early.'),
            ('Late year', 'Long Island Fly-In', 'The ministry hosted the 20th annual fly-in at Stella Maris in late 2025, with nearly 40 aircraft. We found no 2027 date; watch Bahamas.com.'),
            ('June', 'Long Island Regatta', 'Bahamas.com lists the regatta in June, with crowds of 500 or more. Confirm the dates; none are listed for 2027.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed; customs, fuel and weather come first.',
        'days': [
            ('FRIDAY', 'Fly in and settle', [
                ('Before', 'File your flight plan and eAPIS (then wait for CBP departure clearance), submit your Bahamas declaration, and call Hawkline about fuel and customs.'),
                ('Midday', 'Land at Stella Maris (MYLS), clear customs if confirmed, or clear first at another airport of entry, and refuel.'),
                ('Afternoon', 'Taxi to your resort and walk the beach.'),
                ('Evening', 'Dinner at your resort.')]),
            ('SATURDAY', 'Island day', [
                ('Morning', 'Arrange a driver or car: Hamilton’s Cave and Clarence Town’s twin churches.'),
                ('Midday', 'Dean’s Blue Hole, to look or, with local advice, to swim.'),
                ('Afternoon', 'Cape Santa Maria Beach or a dive with a Stella Maris operator.'),
                ('Evening', 'Dinner and a drink at the beach bar.')]),
            ('SUNDAY', 'Home through U.S. customs', [
                ('Morning', 'Refuel at Hawkline, then fly to a Bahamas airport of entry to clear out if needed. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.'),
                ('Midday', 'Fly home to a U.S. airport of entry.')]),
        ],
    },
    'know': [
        ('Customs and fuel', 'AirNav lists both at Stella Maris; confirm with Bahamas Customs and Hawkline (242-338-2006) before you rely on them.'),
        ('Short runway', 'About 4,019 ft and 75 ft wide, with edge lights for emergency use only: check your numbers, daylight only.'),
        ('Hurricane season', 'June to November: watch the tropics and have a plan to fly home early.'),
        ('Paperwork both ways', 'Passports, eAPIS, flight plans, radio licenses, the CBP decal and life jackets. See <a href="../flying-to-the-bahamas/">Flying to the Bahamas</a>.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
