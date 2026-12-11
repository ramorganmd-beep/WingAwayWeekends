"""Generate docs/edenton/index.html: Edenton, North Carolina, via Northeastern Regional (KEDE)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'edenton', 'name': 'Edenton', 'state': 'North Carolina', 'number': 356,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'KEDE', 'nm': 183, 'flight_time': '~1 hr 28 <small>min</small>', 'style': 'A short ride to town, then walk',
    'place': 'Edenton, North Carolina',
    'description': 'A small colonial town on Albemarle Sound: a 1767 courthouse, a screw-pile lighthouse on the waterfront, the women of the Edenton Tea Party, historic inns and a quiet harbor. An easy weekend with a long runway nearby.',
    'lede': 'Colonial streets on Albemarle Sound.',
    'intro': 'Edenton was one of North Carolina’s earliest towns, and its compact historic district runs straight down Broad Street to the water. In 1774, 51 women led by Penelope Barker signed a protest against British taxes, now remembered as the Edenton Tea Party. Today the town is quiet in the best way: historic inns, a working waterfront, the restored 1886 Roanoke River Lighthouse at the end of a pier and sunsets over the sound. Northeastern Regional, with a 6,000-ft runway, is about 3 miles from town.',
    'pills': ['History', 'Waterfront', 'Quiet'],
    'flight': {
        'title': 'A long runway three miles from Broad Street.',
        'intro': 'KEDE, Northeastern Regional, has runway 1/19, 6,001 ft by 100 ft, at 19 ft elevation, with a 1,500-ft stopway at the north end. It’s non-towered (CTAF 123.0) with an AWOS (118.275). The airport is attended 0800–1700; for after-hours service call 252-217-4975.',
        'fbo': ['Northeastern Regional Airport', 'Edenton, NC · airport office', '252-333-6665'],
        'notes': ['100LL and Jet A are listed, with full-service and self-service 100LL (self-service available after hours by credit card). No live fuel price is shown.',
                  'The Chart Supplement warns of seasonal birds and deer on and near the airport.',
                  'Low, flat country by the sound: watch for summer thunderstorms, morning fog in the cooler months and hurricane season from June to November.'],
        'around_title': 'Arrange your ride before you go.',
        'around': 'Ground transportation is the one thing to plan. We couldn’t confirm a crew car or an on-airport rental, so call the airport (252-333-6665) about a courtesy car, and ask your inn whether it can help. The nearest Enterprise office we found is in Elizabeth City (252-334-1601), about 40 minutes away. Once you’re in town, the inns, restaurants, waterfront and lighthouse are all within a few blocks.',
    },
    'stay': {
        'title': 'Historic inns on Broad Street.',
        'intro': 'Edenton is a town of small inns. Rates and availability need travel dates.',
        'cards': [
            ('Our pick · Inn and restaurant', 'Inner Banks Inn', 'Historic buildings around a garden, a block from the water, with its own restaurant.', 'https://www.innerbanksinn.com/'),
            ('Historic district · B&B', 'Granville Queen Inn', 'A well-reviewed bed and breakfast in a historic house a short walk from Broad Street.', 'http://www.thecarolinaexperience.com/'),
            ('Historic district · B&B', 'Captain’s Quarters Inn', 'A sister inn to the Granville Queen on West Queen Street, also highly rated.', 'http://www.thecarolinaexperience.com/'),
        ],
    },
    'eat': {
        'title': 'Waterfront dinners, small-town lunches.',
        'intro': 'A small town: check hours and reserve dinner on weekends.',
        'cards': [
            ('Friday dinner · Waterfront', 'The Herringbone', 'Seafood and cocktails on Water Street, by the harbor.', 'https://www.the-herringbone.com/'),
            ('Saturday dinner · Italian', 'Carrozza', 'A small, highly rated Italian restaurant on Broad Street.', 'https://www.carrozza-nc.com/'),
            ('Lunch · Barbecue', 'Old Colony Smokehouse', 'Eastern North Carolina barbecue at the north end of Broad Street.', 'http://www.oldcolonysmokehouse.com/'),
            ('Lunch · Downtown', 'Downtown Roots', 'A popular café on Broad Street, near the waterfront.', gmap('Downtown Roots 415 S Broad St Edenton NC'), 'Map'),
            ('Breakfast · Diner', 'Broad Street Diner', 'An easy downtown breakfast before you fly home.', 'https://broadstdiner.com/'),
        ],
    },
    'explore': {
        'title': 'A lighthouse, a courthouse and the sound.',
        'intro': 'Start at the Penelope Barker House welcome center; the whole district is walkable.',
        'items': [
            ('Roanoke River Lighthouse', 'A restored 1886 screw-pile lighthouse on a pier off the waterfront, with guided tours.', 'https://historicsites.nc.gov/all-sites/historic-edenton', 'NC Historic Sites'),
            ('Historic Edenton State Historic Site', 'Guided tours of the 1767 Chowan County Courthouse, the Cupola House and other historic buildings.', 'https://historicsites.nc.gov/all-sites/historic-edenton', 'NC Historic Sites'),
            ('Penelope Barker House', 'The welcome center on the waterfront, home of the Edenton Historical Commission, which runs trolley tours of town.', 'https://ehcnc.org/', 'Historical Commission'),
            ('Colonial Waterfront Park', 'The park along the harbor at the foot of Broad Street, with benches facing the sound at sunset.', gmap('Colonial Waterfront Park Edenton NC'), 'Map'),
            ('Edenton Bay Cruises', 'Short boat cruises on Edenton Bay from the waterfront, in season.', 'http://edentonbaycruises.com/', 'Cruises'),
        ],
    },
    'events': {
        'url': 'https://www.visitedenton.com/', 'button': 'Browse Edenton events',
        'cards': [
            ('Spring', 'Garden and home tours', 'Historic houses and gardens open in spring; check dates.'),
            ('Summer', 'Evenings on the water', 'Long sunsets over the sound and cruises on the bay.'),
            ('December', 'Holidays in the historic district', 'Candlelight and holiday events downtown.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at KEDE and take your arranged ride to town, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in and walk Broad Street to the water.'),
                ('Evening', 'Dinner at The Herringbone.')]),
            ('DAY 2', 'Old Edenton', [
                ('Morning', 'The Penelope Barker House and a trolley tour.'),
                ('Midday', 'Barbecue at Old Colony Smokehouse.'),
                ('Afternoon', 'The courthouse and the Roanoke River Lighthouse.'),
                ('Evening', 'Dinner at Carrozza, then sunset at the waterfront park.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Breakfast at Broad Street Diner.'),
                ('Fly home', 'About an hour and a half back to the Grand Strand.')]),
        ],
    },
    'know': [
        ('Plan ground transport', 'No confirmed crew car or rental at the airport; call ahead.'),
        ('Walkable town', 'Everything is within a few blocks of Broad Street.'),
        ('Wildlife', 'Seasonal birds and deer at the airport.'),
        ('Best season', 'April to June and September to November.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
