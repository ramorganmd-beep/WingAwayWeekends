"""Generate docs/charlevoix/index.html: Charlevoix & La Malbaie, Québec (CYML, CANPASS-only customs)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'charlevoix', 'name': 'Charlevoix & Le Manoir Richelieu', 'state': 'Québec', 'number': 328, 'reviewed': 'December 2, 2026',
    'researched': 'December 2, 2026',
    'airport': 'CYML', 'nm': 921, 'flight_time': '~6 hr 16 <small>min</small>', 'style': 'Rental car',
    'place': 'La Malbaie, Québec',
    'description': 'A grand château hotel on the St. Lawrence, villages of artists and bistros, deep river gorges and whale watching at Tadoussac: Charlevoix is Québec’s most scenic weekend, with its own airport above La Malbaie.',
    'lede': 'A château on the St. Lawrence, and whales downriver.',
    'intro': 'Charlevoix is a region of rolling hills along the north shore of the St. Lawrence, northeast of Québec City, famous for its views, food and artists. Its centrepiece is the Fairmont Le Manoir Richelieu, a château-style hotel above the river at La Malbaie, with a casino and golf next door. Baie-Saint-Paul has galleries and bistros, the Hautes-Gorges park has some of the deepest river gorges in eastern Canada, and the beluga and whale cruises of Tadoussac are about an hour up the coast. Charlevoix Airport (CYML) sits on the plateau above La Malbaie.',
    'pills': ['Scenic views', 'Dining', 'Whales'],
    'flight': {
        'title': 'A plateau runway above the river.',
        'intro': 'CYML has one paved, lighted runway, 14/32, about 4,500 ft long, at 977 ft elevation. Fuel is not confirmed; check the Canada Flight Supplement and call the airport (418-489-2010) before you count on it. Customs is listed for CANPASS members only, so most pilots coming from the U.S. clear customs first at Québec City (CYQB).',
        'fbo': ['Charlevoix Airport', '400 Rang Ste Madeleine, Saint-Irénée, QC', '418-489-2010', 'https://www.tourisme-charlevoix.com/en/'],
        'notes': ['Call ahead about fuel, parking and a ride; Québec City (CYQB), about 50 nm southwest, has full services.',
                  'The St. Lawrence valley brings low cloud and fog, and the hills funnel wind; check conditions carefully.',
                  'Winter brings snow, icing and short days.'],
        'around_title': 'Arrange a rental car.',
        'around': 'The airport is about 15 minutes from La Malbaie and Le Manoir Richelieu. Arrange a rental car ahead, for example through Location Voitures Charlevoix (418-999-7703), which can meet you; you’ll want a car for Baie-Saint-Paul, the park and Tadoussac.',
    },
    'stay': {
        'title': 'A château, or a spa in the hills.',
        'intro': 'Book ahead for summer and fall colours.',
        'cards': [
            ('Grand hotel · La Malbaie', 'Fairmont Le Manoir Richelieu', 'The château-style hotel on the cliffs above the St. Lawrence, with pools, a spa, golf and the casino next door.', 'https://www.fairmont.com/en/hotels/charlevoix/fairmont-le-manoir-richelieu.html'),
            ('Design hotel · Baie-Saint-Paul', 'Hôtel & Spa Le Germain Charlevoix', 'A modern hotel and spa on a farm property in Baie-Saint-Paul, with its own restaurant and gardens.', 'https://www.germainhotels.com/fr/hotel-et-spa-le-germain/charlevoix'),
        ],
    },
    'eat': {
        'title': 'Local cheese, lamb and microbrews.',
        'intro': 'Charlevoix calls itself a food region; reserve dinners.',
        'cards': [
            ('Dinner · La Malbaie', 'Resto Tandem', 'A small, highly rated restaurant by the water in La Malbaie.', 'https://www.restotandem.com/'),
            ('Bistro · La Malbaie', 'L’île Mystérieuse', 'A well-reviewed bistro on Rue Richelieu, close to the Manoir.', 'https://www.ilemysterieuse.com/'),
            ('Brewpub · Baie-Saint-Paul', 'Le Saint-Pub', 'The Charlevoix microbrewery’s pub in the heart of Baie-Saint-Paul.', 'https://microbrasserie.com/bienvenue-au-saint-pub/'),
        ],
    },
    'explore': {
        'title': 'Gorges, galleries and whales.',
        'intro': 'A car opens up the whole region.',
        'items': [
            ('Whale watching at Tadoussac', 'About an hour northeast, belugas, minke and other whales feed where the Saguenay fjord meets the St. Lawrence, from late spring to fall.', 'https://www.tadoussacautrement.com/', 'Tadoussac Autrement'),
            ('Hautes-Gorges-de-la-Rivière-Malbaie', 'A national park with some of the deepest river gorges in eastern Canada: hiking, cruises and kayaking.', 'https://www.sepaq.com/pq/hgo/', 'Sépaq'),
            ('Baie-Saint-Paul', 'An artists’ town of galleries, bistros and shops, about 45 minutes southwest.', 'https://www.tourisme-charlevoix.com/en/', 'Tourisme Charlevoix'),
            ('Casino de Charlevoix', 'Next to Le Manoir Richelieu.', 'https://casinos.lotoquebec.com/fr/charlevoix/accueil', 'Loto-Québec'),
        ],
    },
    'events': {
        'url': 'https://www.tourisme-charlevoix.com/en/', 'button': 'See Tourisme Charlevoix',
        'cards': [
            ('June to October', 'Whale season', 'Tadoussac cruises run from late spring to fall.'),
            ('Late September to October', 'Fall colours', 'The hills along the river turn red and gold.'),
            ('Winter', 'Snow & spa', 'Skiing at Le Massif and cozy hotel weekends; careful winter flying.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('FRIDAY', 'Arrive above the river', [
                ('Afternoon', 'Land at CYML, subject to weather and your actual flight plan, and drive to the Manoir.'),
                ('Evening', 'Dinner in La Malbaie.')]),
            ('SATURDAY', 'Whales or gorges', [
                ('Morning', 'Drive to Tadoussac for a whale cruise, or hike in the Hautes-Gorges.'),
                ('Afternoon', 'The spa or the casino at the Manoir.'),
                ('Evening', 'Dinner at Resto Tandem.')]),
            ('SUNDAY', 'Fly home', [
                ('Morning', 'Baie-Saint-Paul’s galleries and a lunch at Le Saint-Pub.'),
                ('Afternoon', 'Fly home.')]),
        ],
    },
    'know': [
        ('Fuel', 'Not confirmed at CYML; Québec City (CYQB) has full services.'),
        ('Customs', 'Listed for CANPASS members only; from the U.S., clear first at Québec City (CYQB).'),
        ('Language', 'French is the first language here; English is spoken at the hotels.'),
        ('Money', 'Prices are in Canadian dollars; cards are widely accepted.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
