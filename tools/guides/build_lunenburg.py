"""Generate docs/lunenburg/index.html: Lunenburg & the South Shore, Nova Scotia (CYAU, not an airport of entry)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'lunenburg', 'name': 'Lunenburg & the South Shore', 'state': 'Nova Scotia', 'number': 332, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYAU', 'nm': 909, 'flight_time': '~6 hr 11 <small>min</small>', 'style': 'Rental car',
    'place': 'Lunenburg, Nova Scotia',
    'description': 'A colourful UNESCO World Heritage harbour town, home of the schooner Bluenose II, with Mahone Bay’s three churches and the Peggy’s Cove lighthouse along the coast.',
    'lede': 'A painted harbour town and the Bluenose.',
    'intro': 'Lunenburg is one of Canada’s prettiest towns: a UNESCO World Heritage Site of brightly painted wooden houses stacked above a working harbour, the home port of the famous schooner Bluenose II. Nearby Mahone Bay has its three waterfront churches and craft shops, and the granite and lighthouse of Peggy’s Cove are about an hour up the coast. The closest good runway is Liverpool South Shore Regional (CYAU), about 45 minutes southwest by road.',
    'pills': ['History', 'Dining', 'Scenic views'],
    'flight': {
        'title': 'A quiet regional airport down the coast.',
        'intro': 'CYAU has one paved, lighted runway, 7/25, about 3,900 ft long, at 321 ft elevation. Fuel is not confirmed; check the Canada Flight Supplement and call ahead (902-354-5741). It is <b>not an airport of entry</b>: from the U.S., clear customs first at Halifax (CYHZ), about 50 nm northeast, which also has full services.',
        'fbo': ['Liverpool South Shore Regional Airport', '80 Airport Rd, Greenfield, NS', '902-354-5741', 'https://www.novascotia.com/'],
        'notes': ['Arrange a rental car ahead; the airport is rural.',
                  'Coastal fog is common, especially in spring and summer; Halifax (CYHZ) is the obvious alternate.',
                  'Check your runway numbers at 3,900 ft, especially in summer heat.'],
        'around_title': 'You’ll need a car.',
        'around': 'Lunenburg is about 45 minutes northeast of the airport. Arrange a rental car ahead; Enterprise has an office near Bridgewater (Hebbville) and may be able to deliver.',
    },
    'stay': {
        'title': 'Inns on the harbour.',
        'intro': 'Book ahead for summer.',
        'cards': [
            ('Harbourfront inn', 'Smugglers Cove Inn', 'Rooms with harbour views at the edge of Old Town.', 'https://www.smugglerscoveinn.ca/'),
            ('Harbourfront inn', 'Rum Runner Inn', 'A small inn on Montague Street, above the waterfront.', 'https://www.rumrunnerinn.com/'),
        ],
    },
    'eat': {
        'title': 'Scallops, chowder and a good pub.',
        'intro': 'Hours are shorter outside summer.',
        'cards': [
            ('Dinner · Montague St', 'The Beach Pea', 'A highly rated kitchen and bar on the waterfront street.', 'https://www.beachpeakitchen.com/'),
            ('Pub · Old Town', 'The Knot Pub', 'A beloved local pub for fish and chips and chowder.', 'https://www.theknotpub.ca/'),
            ('Casual · Waterfront', 'Salt Shaker Deli', 'Mussels, pizza and harbour views.', 'https://saltshakerdeli.com/'),
        ],
    },
    'explore': {
        'title': 'Schooners, churches and a lighthouse.',
        'intro': 'Some attractions are seasonal.',
        'items': [
            ('Bluenose II', 'A replica of Bluenose, the famous racing schooner on the Canadian dime, when she’s in port.', 'https://bluenose.novascotia.ca/', 'Bluenose II'),
            ('Fisheries Museum of the Atlantic', 'On the waterfront: the history of the North Atlantic fishery, with vessels to explore. Seasonal hours.', 'https://fisheriesmuseum.novascotia.ca/', 'Nova Scotia Museum'),
            ('Mahone Bay', 'Ten minutes away: three churches on the water, shops and cafés.', 'https://www.townofmahonebay.ca/', 'Town of Mahone Bay'),
            ('Peggy’s Cove', 'About an hour northeast: the famous lighthouse on granite rocks.', 'https://nslps.com/', 'Nova Scotia Lighthouse Preservation Society'),
        ],
    },
    'events': {
        'url': 'https://www.novascotia.com/', 'button': 'See Nova Scotia tourism',
        'cards': [
            ('June to September', 'Harbour season', 'Sailing, patios and the Bluenose II in port.'),
            ('Fall', 'Colours & quiet', 'Fewer crowds and good flying weather.'),
            ('Winter', 'Quiet season', 'Many seasonal places close.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive on the South Shore', [
                ('Afternoon', 'Land at CYAU, subject to weather and your actual flight plan, and drive to Lunenburg.'),
                ('Evening', 'Dinner at The Beach Pea.')]),
            ('SATURDAY', 'Old Town & the coast', [
                ('Morning', 'Walk Old Town and the waterfront; see Bluenose II if she’s in port.'),
                ('Afternoon', 'Mahone Bay’s shops and churches.'),
                ('Evening', 'The Knot Pub.')]),
            ('SUNDAY', 'Peggy’s Cove and home', [
                ('Morning', 'Drive to Peggy’s Cove.'),
                ('Afternoon', 'Back to CYAU and fly home.')]),
        ],
    },
    'know': [
        ('Not an airport of entry', 'From the U.S., clear customs first at Halifax (CYHZ).'),
        ('Fuel', 'Not confirmed at CYAU; Halifax has full services.'),
        ('Fog', 'Coastal fog is common; plan an alternate.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
