"""Generate docs/gimli/index.html: Gimli & Lake Winnipeg (CYGM, home of the Gimli Glider story)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'gimli', 'name': 'Gimli & Lake Winnipeg', 'state': 'Manitoba', 'number': 341, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYGM', 'nm': 1285, 'flight_time': '~8 hr 44 <small>min</small>', 'style': 'Walk or taxi',
    'place': 'Gimli, Manitoba',
    'description': 'A friendly Icelandic-Canadian beach town on Lake Winnipeg, with a harbour, sandy beach and the Gimli Glider Museum, which tells the story of the Air Canada 767 that ran out of fuel and glided to a landing on this very airfield in 1983.',
    'lede': 'Land where the Gimli Glider landed.',
    'intro': 'Gimli is a lakeside town on Lake Winnipeg, settled by Icelanders in the 1870s and still proud of it, with a Viking statue, a harbour full of fishing boats and a long sandy beach. For pilots, it’s a pilgrimage: in 1983 an Air Canada Boeing 767 ran out of fuel at 41,000 ft and glided to a safe landing on a runway of the former air force base here. That base is now Gimli Industrial Park Airport (CYGM), and the Gimli Glider Museum downtown tells the story. Winnipeg is about 45 nm south.',
    'pills': ['Aviation history', 'Lake', 'Beach'],
    'flight': {
        'title': 'The Gimli Glider’s runway.',
        'intro': 'CYGM has a paved, lighted runway, 15/33, about 6,800 ft long, at 753 ft elevation. Self-serve 100LL and Jet A-1 are listed, paid by card. It isn’t listed as an airport of entry; from the U.S., clear customs first at Winnipeg (CYWG).',
        'fbo': ['Gimli Industrial Park Airport', 'Gimli, MB', '431-641-3050', 'https://www.gimli.ca/p/gimli-airport'],
        'notes': ['Confirm self-serve fuel before you count on it.',
                  'Lake Winnipeg weather can change quickly; summer thunderstorms build in the afternoon.',
                  'Winnipeg’s Class C airspace is to the south; brief your route.'],
        'around_title': 'A short ride to the harbour.',
        'around': 'The town and harbour are a few minutes from the airport; arrange a taxi or a ride from your hotel. Downtown, the beach, the museums and restaurants are all walkable.',
    },
    'stay': {
        'title': 'On the harbour.',
        'intro': 'Book ahead for summer weekends and the Icelandic Festival.',
        'cards': [
            ('Resort · Harbour', 'Lakeview Gimli Resort', 'On the waterfront, with the Gimli Glider Museum and Seagulls restaurant downstairs.', 'https://www.lakeviewhotels.com/gimli/'),
        ],
    },
    'eat': {
        'title': 'Pickerel, pubs and a brewery.',
        'intro': 'Try the local pickerel.',
        'cards': [
            ('Pub · Centre St', 'Ship & Plough', 'A popular pub in town.', 'https://www.shipandplough.ca/'),
            ('Brewery · Harbour', 'Interlake Brewing Co.', 'A local craft brewery and taproom.', 'https://www.interlakebrewing.com/'),
        ],
    },
    'explore': {
        'title': 'A glider, Vikings and the beach.',
        'intro': 'Everything is walkable from the harbour.',
        'items': [
            ('Gimli Glider Museum', 'The story of Air Canada Flight 143, the 767 that glided to a landing at Gimli in 1983.', 'https://gimliglider.org/', 'Gimli Glider Museum'),
            ('New Iceland Heritage Museum', 'The history of the Icelandic settlers of New Iceland.', 'https://nihm.ca/', 'New Iceland Heritage Museum'),
            ('Gimli Beach & harbour', 'A sandy beach and a working harbour on Lake Winnipeg, with the Viking statue nearby.', 'https://www.travelmanitoba.com/', 'Travel Manitoba'),
        ],
    },
    'events': {
        'url': 'https://www.travelmanitoba.com/', 'button': 'See Travel Manitoba',
        'cards': [
            ('Early August', 'Icelandic Festival', 'Íslendingadagurinn, one of North America’s largest Icelandic festivals.'),
            ('Summer', 'Beach season', 'Warm days on Lake Winnipeg.'),
            ('Winter', 'Ice fishing', 'A frozen lake and very cold flying.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample one- or two-night trip. No bookings or availability confirmed.',
        'days': [
            ('SATURDAY', 'Glider and harbour', [
                ('Morning', 'Land at CYGM, subject to weather and your actual flight plan.'),
                ('Midday', 'The Gimli Glider Museum, then lunch by the harbour.'),
                ('Afternoon', 'The New Iceland Heritage Museum and the beach.'),
                ('Evening', 'Dinner at Ship & Plough.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'A walk on the pier.'),
                ('Midday', 'Fly home before afternoon storms.')]),
        ],
    },
    'know': [
        ('Self-serve fuel', '100LL is listed as self-serve by card; confirm before you go.'),
        ('Aviation history', 'You’re landing where Flight 143 landed in 1983.'),
        ('Customs', 'From the U.S., clear first at Winnipeg (CYWG).'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
