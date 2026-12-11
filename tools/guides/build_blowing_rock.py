"""Generate docs/blowing-rock/index.html: Blowing Rock & Boone, North Carolina, via Wilkes County (KUKF)."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from simple_guide import build  # noqa: E402

GUIDE = {
    'slug': 'blowing-rock', 'name': 'Blowing Rock & Boone', 'state': 'North Carolina', 'number': 357,
    'reviewed': 'December 11, 2026', 'researched': 'December 11, 2026',
    'airport': 'KUKF', 'nm': 186, 'flight_time': '~1 hr 29 <small>min</small>', 'style': 'Rental car, about 50 minutes up the mountain',
    'place': 'Blowing Rock, North Carolina',
    'description': 'A mountain village on the Blue Ridge Parkway, about 3,600 ft up: cool summers, fall color, the Moses Cone estate, Grandfather Mountain’s Mile High Swinging Bridge and a walkable Main Street of inns and restaurants, with Boone just up the road. Land in the foothills at Wilkes County and drive up.',
    'lede': 'Cool air and long views on the Parkway.',
    'intro': 'Blowing Rock has been a summer escape since the 1880s, when families came up from the lowlands to get out of the heat. It is still a village of inns and gardens on a ridge of the Blue Ridge, with a walkable Main Street and the Parkway at its edge. Moses Cone’s Flat Top Manor and its carriage trails are a few minutes away, Grandfather Mountain is about half an hour, and Boone, a college town with its own restaurants, is 15 minutes north. The best airport is in the foothills: Wilkes County, with a 6,200-ft runway, about 50 minutes’ drive below the village.',
    'pills': ['Mountains', 'Inns', 'Fall color'],
    'flight': {
        'title': 'Land in the foothills, drive up the mountain.',
        'intro': 'KUKF, Wilkes County, has runway 1/19, 6,201 ft by 100 ft, at 1,303 ft elevation. It’s non-towered (CTAF 122.7) with an AWOS (126.625), and is attended dawn to dusk; it’s unattended on Thanksgiving and Christmas. The airport runs its own FBO.',
        'fbo': ['Wilkes County Airport', 'North Wilkesboro, NC', '336-696-2000'],
        'notes': ['100LL and Jet A are listed during business hours, with after-hours call-out by arrangement (fee). No live fuel price is shown; call about overnight parking.',
                  'The Chart Supplement notes deer on and near the airport, no line of sight between the runway ends and an unlit water tank in the runway 1 approach.',
                  'Mountain flying: expect turbulence and gusty winds over the ridges, low clouds and fog in the valleys and rapidly changing weather. Winter brings ice and snow at the village elevation.',
                  'Closer but harder: Ashe County (KGEV), about 20 nm farther, has a 5,002-ft runway at 3,177 ft with rising terrain and steep drop-offs. Read the Chart Supplement carefully before choosing it.'],
        'around_title': 'You’ll want a car.',
        'around': 'Enterprise has an office in Wilkesboro (336-838-2285); call ahead about an airport pickup. The drive to Blowing Rock takes about 50 minutes, climbing US 421 to Boone and then south on US 321. Once you’re in the village, Main Street is walkable, but the Parkway, Grandfather Mountain and Boone need the car.',
    },
    'stay': {
        'title': 'Village inns and a mountain resort.',
        'intro': 'October weekends sell out early. Rates and availability need travel dates.',
        'cards': [
            ('Our pick · Walk to Main Street', 'The Embers Hotel', 'A newer, highly rated hotel a short walk from Main Street.', 'https://www.hotelembers.com/'),
            ('Resort · Lake and spa', 'Chetola Resort', 'A resort on its own lake at the edge of the village, next to Moses Cone Park.', 'http://chetola.com/'),
            ('Boutique · In the village', 'The Windmoor Hotel', 'A small boutique hotel on Sunset Drive, a block from Main Street.', 'http://windmoorhotel.com/'),
            ('Historic inn · Gardens', 'The Inn at Ragged Gardens', 'A stone-and-chestnut inn with gardens, a block from Main Street.', 'http://www.ragged-gardens.com/'),
            ('Mountain views · Quiet', 'Gideon Ridge Inn', 'A stone inn on a ridge just outside the village, with long views.', 'https://www.gideonridge.com/'),
            ('Luxury · Spa', 'Westglow Resort & Spa', 'A spa resort in a historic mansion with views toward Grandfather Mountain.', 'http://www.westglow.com/'),
        ],
    },
    'eat': {
        'title': 'Trout, tavern food and mountain views.',
        'intro': 'Reserve dinner on summer and fall weekends.',
        'cards': [
            ('Friday dinner · Mountain trout', 'The Speckled Trout', 'A Main Street landmark with a bottle shop, known for local trout.', 'https://thespeckledtrout.com/'),
            ('Saturday dinner · Main Street', 'Storie Street Grille', 'A popular Blowing Rock dinner spot with a small bar next door.', 'http://www.storiestreetgrille.com/'),
            ('Dinner · Small plates', 'Social on Main', 'A newer Main Street restaurant with a lively bar.', 'http://socialonmainbr.com/'),
            ('Lunch · Pub', 'Six Pence Pub', 'A British-style pub on Main Street with a patio.', 'https://sixpencepub.com/'),
            ('Casual · Pizza', 'Fabled Pizza and Provisions', 'Highly rated pizza just south of the village.', 'https://www.fabledpizza.com/'),
            ('Boone · Dinner', 'The Local', 'A busy downtown Boone restaurant on Howard Street.', 'http://www.thelocalboone.com/'),
        ],
    },
    'explore': {
        'title': 'Overlooks, a swinging bridge and a manor.',
        'intro': 'Pick one big outing a day and leave time for Main Street.',
        'items': [
            ('Moses H. Cone Memorial Park', 'Flat Top Manor on the Parkway, with a craft shop and miles of carriage trails around Bass Lake.', 'https://www.blueridgeheritage.com/attractions-destinations/moses-cone-manor', 'Blue Ridge Heritage'),
            ('Grandfather Mountain', 'The Mile High Swinging Bridge, wildlife habitats and trails, about 30 minutes from the village.', 'https://grandfather.com/', 'Grandfather Mountain'),
            ('The Blowing Rock', 'The cliff the town is named for, with views over the Johns River Gorge.', 'http://www.theblowingrock.com/', 'The Blowing Rock'),
            ('Julian Price Memorial Park', 'Price Lake and trails on the Parkway, a few minutes beyond Cone Park.', 'https://www.blueridgeheritage.com/attractions-destinations/julian-price-memorial-park', 'Blue Ridge Heritage'),
            ('Blowing Rock Art & History Museum', 'BRAHM, a small museum just off Main Street.', 'http://www.blowingrockmuseum.org/', 'BRAHM'),
            ('Tweetsie Railroad', 'A steam train and Wild West park between Blowing Rock and Boone; seasonal, a favorite with grandchildren.', 'http://www.tweetsie.com/', 'Tweetsie'),
        ],
    },
    'events': {
        'url': 'https://www.blowingrock.com/', 'button': 'Browse Blowing Rock events',
        'cards': [
            ('June to August', 'Cool summer', 'Highs often in the 70s while the coast is hot; art shows on Main Street.'),
            ('October', 'Fall color', 'Peak leaves along the Parkway, usually mid-October. Book early.'),
            ('Winter', 'Snow season', 'Ski areas nearby, but icy roads and mountain weather; plan carefully.'),
        ],
    },
    'itinerary': {
        'intro': 'A sample two-night mountain weekend. No bookings or availability confirmed.',
        'days': [
            ('DAY 1', 'Up the mountain', [
                ('Arrival', 'Land at KUKF, pick up the rental car and drive up, subject to weather and your actual flight plan.'),
                ('Afternoon', 'Check in and walk Main Street.'),
                ('Evening', 'Dinner at The Speckled Trout.')]),
            ('DAY 2', 'The Parkway', [
                ('Morning', 'Moses Cone Park and Flat Top Manor.'),
                ('Midday', 'Grandfather Mountain and the swinging bridge.'),
                ('Afternoon', 'The Blowing Rock at golden hour.'),
                ('Evening', 'Dinner at Storie Street Grille.')]),
            ('DAY 3', 'Home', [
                ('Morning', 'Breakfast in the village, or downtown Boone.'),
                ('Fly home', 'Drive down to Wilkes County, then about an hour and a half to the coast.')]),
        ],
    },
    'know': [
        ('Mountain weather', 'Turbulence, valley fog and fast changes. Plan a flexible return.'),
        ('Rental car', 'About 50 minutes each way from the airport.'),
        ('Parkway status', 'Sections of the Blue Ridge Parkway have closed since Hurricane Helene in 2024; check the Parkway’s road status page before you go.'),
        ('Best season', 'June to October; fall color usually peaks in mid-October.'),
    ],
}

if __name__ == '__main__':
    build(GUIDE, sys.argv[1])
