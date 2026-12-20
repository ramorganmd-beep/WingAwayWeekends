"""Generate docs/magdalen-islands/index.html: Îles de la Madeleine (Magdalen Islands), Québec (CYGR). No avgas."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'magdalen-islands', 'name': 'Magdalen Islands', 'state': 'Québec', 'number': 372,
    'reviewed': 'December 20, 2026', 'researched': 'December 20, 2026',
    'airport': 'CYGR', 'nm': 1132, 'flight_time': '~7 hr 55 <small>min</small>', 'style': 'Rental car at the airport; no avgas',
    'place': 'Îles de la Madeleine, Québec',
    'description': 'A chain of islands in the Gulf of St. Lawrence joined by sand dunes: red cliffs, long beaches, kitesurfing, smoked herring, local cheese and a microbrewery. Jet A-1 only, so bring fuel for the round trip.',
    'lede': 'Red cliffs and empty beaches in the middle of the Gulf.',
    'intro': 'The Magdalen Islands, or Îles de la Madeleine, sit in the Gulf of St. Lawrence, about 90 nm north of Prince Edward Island. Most of the main islands are joined by long sand dunes and one road, so you can drive the chain in an afternoon. Red sandstone cliffs, painted houses, steady wind and miles of beach make it a favourite for kitesurfers, cyclists and anyone who wants somewhere far away. The islands are mostly French-speaking, with an English-speaking community too, and they keep Atlantic time, an hour ahead of the rest of Québec. It’s a real adventure in a piston airplane: there’s no avgas, the crossing is over cold water, and fog is common, so plan the fuel and the weather carefully.',
    'pills': ['Beaches', 'Island', 'Adventure'],
    'flight': {
        'title': 'No avgas: arrive with fuel for the trip home.',
        'intro': 'CYGR, Îles-de-la-Madeleine, is on Havre-aux-Maisons at about 35 ft elevation. Runway 07/25 is 4,493 ft by 150 ft, asphalt, lit, with PAPI; runway 16/34 is 3,608 ft by 150 ft, asphalt and unlit. There is no tower: Madeleine Radio on 123.15 provides the flight service, with a mandatory frequency within 25 nm, and service is in French and English. Only Jet A-1 is listed, on weekdays during the day, with prior notice. Parking and terminal fees are listed. Confirm everything in the Canada Flight Supplement and NOTAMs.',
        'fbo': ['Îles-de-la-Madeleine Airport', 'Aéropro, airport operator · Madeleine Radio 123.15', '418-969-2180', ''],
        'notes': ['No 100LL. Fill up on the way, for example at Charlottetown (CYYG), about 88 nm south, and carry enough for the return leg plus reserves. Confirm avgas hours at your fuel stop before you rely on it.',
                  'Customs is listed here only on weekdays, about 1200–2030Z, with 15 hours’ notice through CANPASS (1-888-226-7277). On a weekend, or for a simpler plan, clear Canadian customs at Charlottetown or another airport of entry, then fly on.',
                  'Going home, the nearest U.S. airports of entry are in Maine: Presque Isle (KPQI) is about 205 nm and Bangor (KBGR) about 256 nm from Charlottetown, where you can refuel. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
                  'The crossing from PEI or Cape Breton is over cold water. Wear life jackets, carry a raft if you have one, file a flight plan and fly high enough to glide toward land where you can.',
                  'NAV CANADA has published a construction plan for the airport across 2026 and 2027, with runway and taxiway closures. Check NOTAMs for the 2027 phase before you plan the trip.',
                  'Fog and strong wind are common. Leave a spare day.'],
        'around_title': 'Rent a car at the airport.',
        'around': 'Agence de location des Îles (418-969-4000) and Leblanc location d’autos (418-969-9006) rent cars at the airport; book well ahead for summer. Cap-aux-Meules, the main town, is about 15 minutes away, and Havre-Aubert at the southern end about 35 minutes. Bikes are popular too, if the wind cooperates.',
    },
    'stay': {
        'title': 'An old convent, a hilltop hotel or a seaside inn.',
        'intro': 'Summer books up early; reserve rooms and cars together. Rates need travel dates.',
        'cards': [
            ('Our pick · Havre-aux-Maisons', 'Domaine du Vieux Couvent', 'Rooms in a former convent in Havre-aux-Maisons, close to the airport, with a well-liked restaurant. 418-969-2233.', 'http://www.domaineduvieuxcouvent.com/'),
            ('Small hotel · Top-rated', 'Petit hôtel de la Montagne', 'A small, very highly rated hotel. 438-816-9977.', 'http://petithoteldelamontagne.com/'),
            ('Hotel · Fatima', 'Château Madelinot', 'A larger hotel by the sea in Fatima, near Cap-aux-Meules. 418-782-1201.', 'http://www.hotelsaccents.com/'),
        ],
    },
    'eat': {
        'title': 'Seafood, smoked herring and island cheese.',
        'intro': 'Many places are seasonal; check hours before you go, and reserve dinner in summer.',
        'cards': [
            ('Dinner · Cap-aux-Meules', 'Quai 360', 'A top-rated seafood restaurant by the harbour. 418-986-7680.', 'http://www.quai360.com/'),
            ('Lunch or dinner · Cap-aux-Meules', 'Les Pas Perdus', 'A popular, casual café-bistro in town. 418-986-5151.', 'http://pasperdus.com/'),
            ('Smokehouse · Havre-Aubert', 'Le Fumoir d’Antan', 'A family smokehouse keeping the islands’ herring-smoking tradition, with tours and a shop. 418-969-4907.', 'http://www.fumoirdantan.com/'),
            ('Cheese · Havre-aux-Maisons', 'Fromagerie du Pied-De-Vent', 'The islands’ cheese maker, with a shop near the airport. 418-969-9292.', 'http://www.fromageriedupieddevent.com/'),
            ('Beer · Microbrewery', 'À l’abri de la Tempête', 'The islands’ microbrewery and pub. 418-986-5005.', 'http://alabridelatempete.com/'),
        ],
    },
    'explore': {
        'title': 'Cliffs, dunes and wind.',
        'intro': 'Drive the main road from end to end once, then pick your beach by the wind direction.',
        'items': [
            ('Red cliffs', 'The sandstone cliffs at Belle-Anse in Fatima, and along the coast at Havre-aux-Maisons, are best near sunset. Stay back from the crumbly edges.', gmap('Belle-Anse Fatima Îles de la Madeleine'), 'Map'),
            ('Beaches', 'Long, empty beaches line the dunes, including the Dune du Sud near the airport. The water is cool even in August.', gmap('Plage de la Dune du Sud Îles de la Madeleine'), 'Map'),
            ('La Grave', 'The old fishing quarter at Havre-Aubert, with shops, cafés and the islands’ sea museum nearby.', 'http://www.museedelamer-im.com/', 'Musée de la Mer'),
            ('Kitesurfing', 'Steady wind makes the islands a big kitesurfing spot. Plein Vent Les Îles is one of several schools with lessons for beginners.', 'https://www.pleinventlesiles.ca/', 'Plein Vent'),
            ('Smoked herring and cheese', 'Tour Le Fumoir d’Antan, then stop for cheese at Pied-De-Vent.', 'http://www.fumoirdantan.com/', 'Fumoir'),
            ('Island tourism', 'Events, tours, boat trips and maps from the local tourism office.', 'https://www.tourismeilesdelamadeleine.com/', 'Tourisme Îles'),
        ],
    },
    'events': {
        'url': 'https://www.tourismeilesdelamadeleine.com/', 'button': 'See Tourisme Îles de la Madeleine',
        'cards': [
            ('July and August', 'High season', 'Warmest water, busiest weekends; book rooms and cars early.'),
            ('June and September', 'Shoulder season', 'Quieter, cooler and windier; some places keep shorter hours.'),
            ('Off season', 'Mostly closed', 'Many restaurants and inns close; weather can be rough.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample long weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Morning', 'Clear customs and fill the tanks at Charlottetown, subject to weather and your actual flight plan.'),
                ('Arrival', 'Fly the short crossing to CYGR and pick up the rental car.'),
                ('Evening', 'Dinner at Quai 360, then sunset at the cliffs.')]),
            ('DAY 2', 'The islands', [
                ('Morning', 'Drive south to Havre-Aubert and La Grave; tour Le Fumoir d’Antan.'),
                ('Afternoon', 'A beach afternoon or a kitesurf lesson.'),
                ('Evening', 'Beer at À l’abri de la Tempête.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Cheese at Pied-De-Vent on the way to the airport.'),
                ('Fly', 'Refuel at Charlottetown, then clear U.S. customs in Maine. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Fuel', 'No avgas: Jet A-1 only. Arrive with round-trip fuel.'),
        ('Customs', 'Weekdays only here; or clear at Charlottetown.'),
        ('Language', 'Mostly French; English is widely understood in tourism.'),
        ('Time zone', 'Atlantic time, an hour ahead of the rest of Québec.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
