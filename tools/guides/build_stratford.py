"""Generate docs/stratford/index.html: Stratford, Ontario, via Stratford Municipal (CYSA)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402
from seaplane_common import gmap  # noqa: E402

GUIDE = {
    'slug': 'stratford', 'name': 'Stratford', 'state': 'Ontario', 'number': 363,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'CYSA', 'nm': 592, 'flight_time': '~4 hr 12 <small>min</small>', 'style': 'Taxi to town, then walk',
    'place': 'Stratford, Ontario',
    'description': 'A theatre town on the Avon River: the Stratford Festival’s four stages, swans and riverside gardens, chef-driven restaurants and a chocolate trail. The airport is two miles from town and clears customs on weekdays.',
    'lede': 'Shakespeare by the river, swans included.',
    'intro': 'Stratford, Ontario, took its name and its river from Shakespeare’s hometown, and in 1953 it started a theatre festival in a tent. Today the Stratford Festival is one of North America’s great theatre festivals, with four stages running Shakespeare, classics and musicals from spring into fall. Between shows, walk the Avon River past the swans and the Shakespearean Gardens, browse the downtown shops and eat well: Stratford has a chefs’ school and a long list of good restaurants. The municipal airport, with a 5,000-ft runway, is about two miles from downtown.',
    'pills': ['Theatre', 'Food', 'Romance'],
    'flight': {
        'title': 'Two miles from the theatres.',
        'intro': 'CYSA, Stratford Municipal, has runway 05/23 at 5,003 ft by 100 ft (runway 23 threshold displaced 1,031 ft) and a narrow 2,699-ft 17/35, at 1,211 ft elevation. It’s uncontrolled; use 122.8 within 5 nm. The Canada Flight Supplement lists right-hand circuits for runways 17 and 23, and occasional deer crossing the runways.',
        'fbo': ['Stratford Air Services', 'Stratford Municipal Airport, Stratford, ON', '519-271-4881'],
        'notes': ['Customs (AOE/15) is listed only on weekdays, 14–22Z Monday to Friday, except holidays. Arrive on a weekday, or clear first at Waterloo (CYKF), about 20 nm east, which lists general aviation customs daily with two hours’ notice.',
                  '100LL and Jet A are listed; no live fuel price is shown. Call ahead about parking and tie-downs.',
                  'About 590 nm from Myrtle Beach: plan one fuel stop, and a U.S. customs airport such as Port Huron or Buffalo on the way home. See the Flying to Canada checklist below.',
                  'Southern Ontario weather: summer thunderstorms, and lake-effect snow and icing in winter.'],
        'around_title': 'A short taxi ride.',
        'around': 'Stratford City Cabs (519-272-2222) can take you the two miles into town; call ahead. Enterprise has an office in Stratford (519-275-3800) if you want a car for St. Jacobs or the countryside. Downtown, the theatres, the river and the restaurants are all within walking distance.',
    },
    'stay': {
        'title': 'Walk to the theatre.',
        'intro': 'Festival weekends book early. Rates need travel dates.',
        'cards': [
            ('Our pick · Luxury', 'The Bruce Hotel', 'Stratford’s finest hotel, with gardens, a fine-dining restaurant and a short walk to the Festival Theatre.', 'https://www.thebruce.ca/'),
            ('Downtown · Historic', 'The Parlour Inn', 'A historic downtown inn with its own restaurant, near the Avon Theatre.', 'https://www.theparlour.ca/'),
            ('Downtown · Boutique', 'Mercer Hotel Downtown', 'Rooms beside the Mercer Kitchen and Beer Hall on Ontario Street.', 'https://www.bestwestern.com/en_US/book/hotel-rooms.66132.html', 'Best Western'),
        ],
    },
    'eat': {
        'title': 'Dinner before the curtain.',
        'intro': 'Book pre-theatre dinners and tell them your curtain time.',
        'cards': [
            ('Friday dinner · Bistro', 'Rene’s Bistro', 'A small, highly rated bistro on Wellington Street.', 'https://www.renes-bistro.com/'),
            ('Saturday dinner · French', 'Bijou at the Church', 'A fixed-price French-inspired menu in a former church.', 'https://bijouatthechurch.com/'),
            ('Dinner · Italian', 'Pazzo', 'An Italian restaurant and pizzeria on Ontario Street, steps from the Avon Theatre.', 'https://pazzo.ca/'),
            ('Lunch · Downtown', 'Mercer Kitchen & Beer Hall', 'A lively downtown spot for lunch or a late bite after the show.', 'http://www.mercerhall.ca/'),
            ('Breakfast · Classic', 'Features', 'An old-school breakfast spot on Downie Street.', 'https://www.featuresrestaurant.com/'),
        ],
    },
    'explore': {
        'title': 'Four stages, a river and chocolate.',
        'intro': 'Plan around your show times; everything else is a short walk.',
        'items': [
            ('Stratford Festival', 'Shakespeare, classics and musicals on four stages, from spring into fall. Book tickets well ahead.', 'https://www.stratfordfestival.ca/', 'Stratford Festival'),
            ('The Avon River', 'Paths along the river and Lake Victoria past the swans; rent a canoe or paddleboat at the boathouse in summer.', 'http://www.avonboathouse.com/', 'Boathouse'),
            ('Shakespearean Gardens', 'Formal gardens by the river, with plants named in Shakespeare’s plays.', 'https://www.stratfordgardens.com/shakespearean', 'Gardens'),
            ('Chocolate shops', 'Rheo Thompson Candies and Chocolate Barr’s are local favorites; Stratford promotes a chocolate trail.', gmap('Rheo Thompson Candies Stratford ON'), 'Map'),
            ('Stratford Chefs School', 'Students cook multi-course dinners in season; check the school for dates.', 'http://www.stratfordchef.com/', 'Chefs School'),
        ],
    },
    'events': {
        'url': 'https://www.visitstratford.ca/', 'button': 'Browse Stratford events',
        'cards': [
            ('April', 'Swan Parade', 'The swans are paraded back to the river for the season.'),
            ('Spring to fall', 'Festival season', 'Shows on all four stages; summer weekends are busiest.'),
            ('November to December', 'Holidays in Stratford', 'Lights and holiday events downtown after the festival season.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-show weekend; arrive on a weekday for customs. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Arrive', [
                ('Arrival', 'Land at CYSA on a weekday and clear customs, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in and walk the Avon River.'),
                ('Evening', 'Dinner at Rene’s Bistro, then an evening show.')]),
            ('DAY 2', 'Theatre day', [
                ('Morning', 'Breakfast at Features and the Shakespearean Gardens.'),
                ('Afternoon', 'A matinee at the Festival Theatre.'),
                ('Evening', 'Dinner at Bijou at the Church.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Chocolate from Rheo Thompson for the trip home.'),
                ('Fly home', 'Clear U.S. customs at Port Huron or Buffalo. File U.S. arrival eAPIS and get CBP permission to land at your first U.S. airport of entry before you take off.')]),
        ],
    },
    'know': [
        ('Weekday customs', 'Stratford customs is listed Monday to Friday; Waterloo is the weekend option.'),
        ('Book shows early', 'Popular performances sell out.'),
        ('Border', 'eAPIS out (wait for CBP departure clearance), CANPASS in, and before the flight home, U.S. arrival eAPIS and CBP permission to land at a U.S. airport of entry.'),
        ('Best season', 'June to October.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
