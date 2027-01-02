"""Give every hotel and restaurant card a link.

Usage: python3 tools/guides/maplinks.py docs/*/index.html

Cards in the Stay (including Luxury alternatives) and Eat sections that have
no confirmed official link get a "Website & map" link to a Google Maps search
for the place, which shows its website, phone and hours. Cards with an
official link keep it. Idempotent; run after luxury.py.
"""
import html
import re
import sys
import urllib.parse
from pathlib import Path

TOWN = {
    'savannah': 'Savannah, GA', 'charleston': 'Charleston, SC', 'asheville': 'Asheville, NC',
    'pinehurst': 'Pinehurst, NC', 'beaufort': 'Beaufort, SC', 'st-augustine': 'St. Augustine, FL',
    'greenville': 'Greenville, SC', 'charlottesville': 'Charlottesville, VA', 'nashville': 'Nashville, TN',
    'key-west': 'Key West, FL', 'outer-banks': 'Outer Banks, NC', 'amelia-island': 'Fernandina Beach, FL',
    'yadkin-valley': 'Elkin, NC', 'hunt-country': 'Middleburg, VA', 'dahlonega': 'Dahlonega, GA',
    'gulf-shores': 'Gulf Shores, AL', 'chattanooga': 'Chattanooga, TN', 'smoky-mountains': 'Gatlinburg, TN',
    'lake-lure': 'Lake Lure, NC', 'lake-keowee': 'Seneca, SC', 'lake-lanier': 'Gainesville, GA',
    'harpers-ferry': 'Harpers Ferry, WV',
    'hilton-head': 'Hilton Head Island, SC', 'highlands-cashiers': 'Highlands, NC',
    'st-michaels': 'St. Michaels, MD', 'cape-may': 'Cape May, NJ', 'shenandoah': 'Luray, VA',
    'homestead': 'Hot Springs, VA', 'greenbrier': 'White Sulphur Springs, WV',
    'newport': 'Newport, RI', 'nantucket': 'Nantucket, MA', 'bar-harbor': 'Bar Harbor, ME',
    'stowe': 'Stowe, VT', 'saratoga': 'Saratoga Springs, NY', 'gettysburg': 'Gettysburg, PA',
    'lancaster': 'Lancaster, PA', 'hudson-valley': 'Rhinebeck, NY', 'mystic': 'Mystic, CT', 'portsmouth': 'Portsmouth, NH',
    'kennebunkport': 'Kennebunkport, ME', 'berkshires': 'Lenox, MA', 'lake-placid': 'Lake Placid, NY', 'marthas-vineyard': 'Edgartown, MA',
    'bardstown': 'Bardstown, KY', 'dayton': 'Dayton, OH', 'mackinac': 'Mackinac Island, MI', 'french-lick': 'French Lick, IN',
    'galena': 'Galena, IL', 'door-county': 'Fish Creek, WI',
    'branson': 'Branson, MO', 'lake-ozarks': 'Osage Beach, MO', 'hot-springs': 'Hot Springs, AR', 'bentonville': 'Bentonville, AR',
    'eureka-springs': 'Eureka Springs, AR', 'duluth': 'Duluth, MN',
    'naples': 'Naples, FL', 'sanibel': 'Sanibel, FL', 'islamorada': 'Islamorada, FL', 'palm-beach': 'Palm Beach, FL',
    'ogden': 'Ogden, UT', 'cedar-city': 'Cedar City, UT', 'springfield-il': 'Springfield, IL', 'sault-ste-marie-on': 'Sault Ste. Marie, ON', 'alton-grafton': 'Alton, IL', 'minden-carson': 'Minden, NV', 'elko': 'Elko, NV', 'laramie': 'Laramie, WY', 'cheyenne': 'Cheyenne, WY', 'baton-rouge': 'Baton Rouge, LA', 'shreveport': 'Shreveport, LA', 'lake-charles': 'Lake Charles, LA', 'new-iberia': 'New Iberia, LA', 'houma': 'Houma, LA', 'vicksburg': 'Vicksburg, MS', 'biloxi': 'Biloxi, MS', 'tupelo': 'Tupelo, MS', 'mason-city': 'Mason City, IA', 'cedar-rapids': 'Cedar Rapids, IA', 'sioux-city': 'Sioux City, IA', 'topeka': 'Topeka, KS', 'dodge-city': 'Dodge City, KS', 'grand-island': 'Grand Island, NE', 'hutchinson': 'Hutchinson, KS', 'kearney': 'Kearney, NE', 'north-platte': 'North Platte, NE', 'pierre': 'Pierre, SD', 'mitchell': 'Mitchell, SD', 'hot-springs-sd': 'Hot Springs, SD', 'montpelier': 'Montpelier, VT', 'bennington': 'Bennington, VT', 'rutland': 'Rutland, VT', 'grand-forks': 'Grand Forks, ND', 'minot': 'Minot, ND', 'jamestown-nd': 'Jamestown, ND', 'morristown': 'Morristown, NJ', 'sussex-nj': 'Sussex, NJ', 'lambertville': 'Lambertville, NJ', 'hartford': 'Hartford, CT', 'danbury': 'Danbury, CT', 'windsor-locks': 'Windsor Locks, CT', 'hanover': 'Hanover, NH', 'keene': 'Keene, NH', 'concord-nh': 'Concord, NH', 'quonset-wickford': 'North Kingstown, RI', 'odessa-de': 'Odessa, DE', 'worcester': 'Worcester, MA', 'mobile': 'Mobile, AL', 'montgomery': 'Montgomery, AL', 'auburn': 'Auburn, AL', 'charleston-wv': 'Charleston, WV', 'wheeling': 'Wheeling, WV', 'frederick': 'Frederick, MD', 'cumberland-md': 'Cumberland, MD', 'port-clinton': 'Port Clinton, OH', 'madison-in': 'Madison, IN', 'hannibal': 'Hannibal, MO', 'holmes-county': 'Millersburg, OH', 'bartlesville': 'Bartlesville, OK', 'pawhuska': 'Pawhuska, OK', 'ponca-city': 'Ponca City, OK', 'carlsbad-nm': 'Carlsbad, NM', 'silver-city': 'Silver City, NM', 'las-cruces': 'Las Cruces, NM', 'boise': 'Boise, ID', 'idaho-falls': 'Idaho Falls, ID', 'livingston-mt': 'Livingston, MT', 'helena': 'Helena, MT', 'great-falls': 'Great Falls, MT', 'rockford': 'Rockford, IL', 'kahului': 'Kahului, Maui', 'sitka': 'Sitka, AK', 'skagway': 'Skagway, AK', 'vernal': 'Vernal, UT', 'carson-city': 'Carson City, NV', 'casper': 'Casper, WY', 'cabo-san-lucas': 'Cabo San Lucas, Mexico', 'bristol-tn': 'Bristol, TN', 'frankfort-ky': 'Frankfort, KY', 'mena': 'Mena, AR', 'cancun': 'Cancún, Mexico', 'cozumel': 'Cozumel, Mexico', 'merida': 'Mérida, Mexico', 'waterton': 'Waterton, AB', 'medicine-hat': 'Medicine Hat, AB', 'red-deer': 'Red Deer, AB', 'regina': 'Regina, SK', 'swift-current': 'Swift Current, SK', 'yorkton': 'Yorkton, SK', 'winnipeg': 'Winnipeg, MB', 'flin-flon': 'Flin Flon, MB', 'dauphin': 'Dauphin, MB', 'fredericton': 'Fredericton, NB', 'summerside': 'Summerside, PE', 'gander': 'Gander, NL', 'yarmouth': 'Yarmouth, NS', 'st-anthony': 'St. Anthony, NL', 'watson-lake': 'Watson Lake, YT', 'springfield-mo': 'Springfield, MO', 'millville': 'Millville, NJ', 'columbus-in': 'Columbus, IN', 'gaspe': 'Gaspé, QC', 'sherbrooke': 'Sherbrooke, QC', 'georgetown-de': 'Georgetown, DE', 'trois-rivieres': 'Trois-Rivières, QC', 'saguenay': 'Saguenay, QC', 'riviere-du-loup': 'Rivière-du-Loup, QC', 'hilo': 'Hilo, HI', 'digby': 'Digby, NS', 'miramichi': 'Miramichi, NB', 'shipshewana': 'Goshen, IN', 'oahu': 'Honolulu, HI', 'lincoln-ri': 'Lincoln, RI', 'maui': 'Kahului, HI', 'anchorage': 'Anchorage, AK', 'moncton': 'Moncton, NB', 'columbia': 'Columbia, CA', 'pensacola': 'Pensacola, FL', 'kalamazoo': 'Kalamazoo, MI', 'cincinnati': 'Cincinnati, OH', 'ely': 'Ely, MN', 'cedar-key': 'Cedar Key, FL', 'winter-haven': 'Winter Haven, FL', 'daytona-beach': 'Daytona Beach, FL', 'west-yellowstone': 'West Yellowstone, MT', 'voyageurs': 'International Falls, MN', 'katahdin': 'Millinocket, ME', 'sault-ste-marie': 'Sault Ste. Marie, MI', 'port-angeles': 'Port Angeles, WA', 'florence-oregon': 'Florence, OR', 'jekyll-island': 'Jekyll Island, GA', 'bimini': 'Alice Town, Bimini, Bahamas', 'marsh-harbour': 'Marsh Harbour, Abaco, Bahamas', 'harbour-island': 'Dunmore Town, Harbour Island, Bahamas', 'exumas': 'George Town, Exuma, Bahamas', 'grand-bahama': 'Lucaya, Grand Bahama, Bahamas', 'staniel-cay': 'Staniel Cay, Exuma, Bahamas', 'long-island': 'Stella Maris, Long Island, Bahamas', 'treasure-cay': 'Treasure Cay, Abaco, Bahamas', 'tofino': 'Tofino, BC', 'vancouver': 'Vancouver, BC', 'kenora': 'Kenora, ON', 'mont-tremblant': 'Mont-Tremblant, QC', 'charlevoix': 'La Malbaie, QC', 'muskoka': 'Gravenhurst, ON', 'atlanta': 'Atlanta, GA', 'tampa': 'Tampa, FL', 'clearwater-tarpon-springs': 'Clearwater, FL', 'sarasota-siesta-key': 'Sarasota, FL', 'philadelphia': 'Philadelphia, PA', 'valley-forge-main-line': 'Blue Bell, PA', 'denver': 'Denver, CO', 'boulder': 'Boulder, CO', 'golden-red-rocks': 'Golden, CO', 'miami': 'Miami, FL', 'coral-gables-coconut-grove': 'Coral Gables, FL', 'boca-raton': 'Boca Raton, FL', 'boston': 'Boston, MA', 'salem-north-shore': 'Salem, MA', 'lexington-concord': 'Concord, MA', 'new-york-city': 'New York, NY', 'long-island-ny': 'Farmingdale, NY', 'westchester-tarrytown': 'Tarrytown, NY', 'hickory': 'Hickory, NC', 'washington-dc': 'Washington, DC', 'manassas-northern-virginia': 'Manassas, VA', 'phoenix': 'Phoenix, AZ', 'tempe-mesa-chandler': 'Mesa, AZ', 'phoenix-west-valley': 'Goodyear, AZ', 'los-angeles': 'Hollywood, CA', 'santa-monica-westside': 'Santa Monica, CA', 'long-beach-south-bay': 'Long Beach, CA', 'chicago-western-suburbs': 'Naperville, IL', 'chicago-north-shore': 'Lake Forest, IL', 'houston': 'Houston, TX', 'clear-lake-kemah': 'Kemah, TX', 'the-woodlands-conroe': 'The Woodlands, TX', 'dallas': 'Dallas, TX', 'frisco-mckinney': 'McKinney, TX', 'arlington-grand-prairie': 'Arlington, TX', 'atlanta-downtown-westside': 'Atlanta, GA', 'gwinnett-suwanee': 'Suwanee, GA', 'marietta-kennesaw': 'Marietta, GA', 'midland-georgian-bay': 'Midland, ON', 'pei': 'Charlottetown, PE', 'waskesiu': 'Waskesiu Lake, SK', 'moose-jaw': 'Moose Jaw, SK', 'churchill': 'Churchill, MB', 'gimli': 'Gimli, MB', 'okanagan': 'Penticton, BC', 'prince-edward-county': 'Picton, ON', 'canmore-banff': 'Canmore, AB', 'drumheller': 'Drumheller, AB', 'st-johns': "St. John's, NL", 'gros-morne': 'Rocky Harbour, NL', 'cape-breton': 'Inverness, NS', 'lunenburg': 'Lunenburg, NS', 'bay-of-fundy': 'Moncton, NB', 'andros': 'Andros Town, Andros, Bahamas', '30a': 'Santa Rosa Beach, FL', 'new-bern': 'New Bern, NC', 'edenton': 'Edenton, NC', 'blowing-rock': 'Blowing Rock, NC', 'apalachicola': 'Apalachicola, FL', 'sebring': 'Sebring, FL', 'montreal': 'Montréal, QC', 'ottawa': 'Ottawa, ON', 'toronto': 'Toronto, ON', 'stratford': 'Stratford, ON', 'maniwaki': 'Maniwaki, QC', 'pembroke': 'Pembroke, ON', 'calgary-kananaskis': 'Calgary, AB', 'jasper': 'Jasper, AB', 'revelstoke': 'Revelstoke, BC', 'kelowna': 'Kelowna, BC', 'radium-hot-springs': 'Radium Hot Springs, BC', 'saint-john': 'Saint John, NB', 'magdalen-islands': 'Cap-aux-Meules, QC', 'oshkosh': 'Oshkosh, WI', 'lakeland': 'Lakeland, FL', 'halifax': 'Halifax, NS', 'riding-mountain': 'Wasagaming, MB', 'saskatoon': 'Saskatoon, SK', 'whitehorse-dawson': 'Whitehorse, YT', 'mammoth-lakes': 'Mammoth Lakes, CA',
    'fredericksburg': 'Fredericksburg, TX', 'san-antonio': 'San Antonio, TX', 'fort-worth': 'Fort Worth, TX', 'galveston': 'Galveston, TX', 'new-orleans': 'New Orleans, LA', 'space-coast': 'Titusville, FL', 'carlsbad': 'Carlsbad, CA', 'orlando': 'Kissimmee, FL', 'disneyland': 'Anaheim, CA', 'san-luis-obispo': 'San Luis Obispo, CA', 'harris-ranch': 'Coalinga, CA', 'halter-ranch': 'Paso Robles, CA', 'lake-oconee': 'Greensboro, GA', 'fort-lauderdale': 'Fort Lauderdale, FL', 'vero-beach': 'Vero Beach, FL', 'st-petersburg': 'St. Petersburg, FL', 'marathon': 'Marathon, FL', 'destin': 'Destin, FL', 'panama-city-beach': 'Panama City Beach, FL', 'myrtle-beach': 'Myrtle Beach, SC', 'victoria-bc': 'Victoria, BC', 'quebec-city': 'Québec City, QC', 'niagara-on-the-lake': 'Niagara-on-the-Lake, ON', 'seneca-lake': 'Geneva, NY', 'smith-mountain-lake': 'Moneta, VA', 'kiawah-island': 'Kiawah Island, SC', 'tullahoma': 'Lynchburg, TN', 'missoula': 'Missoula, MT', 'elkins': 'Elkins, WV', 'chincoteague': 'Chincoteague, VA', 'thousand-islands': 'Clayton, NY', 'cooperstown': 'Cooperstown, NY', 'provincetown': 'Provincetown, MA', 'williamsburg': 'Williamsburg, VA', 'lubbock': 'Lubbock, TX', 'guthrie': 'Guthrie, OK', 'callaway-gardens': 'Pine Mountain, GA', 'thomasville': 'Thomasville, GA', 'brainerd-lakes': 'Nisswa, MN', 'ocracoke': 'Ocracoke, NC', 'southport': 'Southport, NC', 'hermann': 'Hermann, MO', 'frankenmuth': 'Frankenmuth, MI', 'marquette': 'Marquette, MI', 'red-lodge': 'Red Lodge, MT', 'bear-lake': 'Garden City, UT', 'anna-maria-island': 'Anna Maria, FL', 'crystal-river': 'Crystal River, FL', 'round-top': 'Round Top, TX', 'lake-havasu': 'Lake Havasu City, AZ', 'payson': 'Payson, AZ', 'wickenburg': 'Wickenburg, AZ', 'ojai': 'Ojai, CA', 'big-bear': 'Big Bear Lake, CA', 'temecula': 'Temecula, CA', 'solvang': 'Solvang, CA', 'port-townsend': 'Port Townsend, WA', 'lake-chelan': 'Chelan, WA', 'leavenworth': 'Leavenworth, WA', 'walla-walla': 'Walla Walla, WA', 'seattle': 'Seattle, WA', 'saratoga-wy': 'Saratoga, WY', 'sheridan': 'Sheridan, WY', 'cody': 'Cody, WY', 'sandpoint': 'Sandpoint, ID', 'mccall': 'McCall, ID', 'coeur-dalene': "Coeur d'Alene, ID", 'granbury': 'Granbury, TX', 'waco': 'Waco, TX', 'new-braunfels': 'New Braunfels, TX', 'palo-duro-canyon': 'Canyon, TX', 'jefferson': 'Jefferson, TX', 'port-aransas': 'Port Aransas, TX', 'horseshoe-bay': 'Horseshoe Bay, TX', 'austin': 'Austin, TX', 'white-sands': 'Alamogordo, NM', 'ruidoso': 'Ruidoso, NM', 'albuquerque': 'Albuquerque, NM', 'taos': 'Taos, NM', 'prescott': 'Prescott, AZ', 'grand-canyon': 'Grand Canyon Village, AZ', 'bisbee': 'Bisbee, AZ', 'tucson': 'Tucson, AZ', 'scottsdale': 'Scottsdale, AZ', 'eugene': 'Eugene, OR', 'bryce-canyon': 'Bryce Canyon City, UT', 'zion': 'Springdale, UT', 'park-city': 'Park City, UT', 'crested-butte': 'Crested Butte, CO', 'estes-park': 'Estes Park, CO', 'colorado-springs': 'Colorado Springs, CO', 'steamboat-springs': 'Steamboat Springs, CO', 'durango': 'Durango, CO', 'telluride': 'Telluride, CO', 'kona': 'Kailua-Kona, HI', 'kauai': 'Lihue, HI', 'molokai': 'Kaunakakai, HI', 'hana': 'Hana, HI', 'lanai': 'Lanai City, HI', 'bend-sunriver': 'Sunriver, OR', 'ashland': 'Ashland, OR', 'crater-lake': 'Klamath Falls, OR', 'mount-shasta': 'Mount Shasta, CA', 'redwood-coast': 'Eureka, CA', 'great-basin': 'Baker, NV', 'reno-virginia-city': 'Reno, NV', 'boulder-city': 'Boulder City, NV', 'las-vegas': 'Las Vegas, NV', 'fairbanks': 'Fairbanks, AK', 'juneau': 'Juneau, AK', 'ketchikan': 'Ketchikan, AK', 'seward': 'Seward, AK', 'homer': 'Homer, AK', 'talkeetna-denali': 'Talkeetna, AK', 'oregon-coast': 'Cannon Beach, OR', 'willamette-valley': 'McMinnville, OR', 'hood-river': 'Hood River, OR', 'san-juan-islands': 'Friday Harbor, WA', 'san-francisco': 'San Francisco, CA', 'mendocino': 'Mendocino, CA', 'lake-tahoe': 'Tahoe City, CA', 'napa-sonoma': 'Yountville, CA', 'big-sur': 'Big Sur, CA', 'yosemite': 'Mariposa, CA', 'paso-robles': 'Paso Robles, CA', 'monterey-carmel': 'Carmel-by-the-Sea, CA', 'san-diego': 'Coronado, CA', 'palm-springs': 'Palm Springs, CA', 'catalina-island': 'Avalon, CA', 'santa-barbara': 'Santa Barbara, CA', 'bozeman-big-sky': 'Bozeman, MT', 'glacier-whitefish': 'Whitefish, MT', 'mountain-view-ar': 'Mountain View, AR', 'buffalo-river': 'Ponca, AR', 'bowling-green': 'Bowling Green, KY', 'red-river-gorge': 'Slade, KY', 'sedona': 'Sedona, AZ', 'moab': 'Moab, UT', 'sun-valley': 'Ketchum, ID', 'jackson-hole': 'Jackson, WY', 'santa-fe': 'Santa Fe, NM', 'aspen': 'Aspen, CO', 'gunflint-trail': 'Grand Marais, MN', 'drummond-island': 'Drummond Island, MI', 'lake-wawasee': 'Syracuse, IN', 'long-lake-ny': 'Long Lake, NY', 'moosehead-lake': 'Greenville, ME', 'rangeley': 'Rangeley, ME', 'tavares': 'Tavares, FL', 'havre-de-grace': 'Havre de Grace, MD', 'okoboji': 'Okoboji, IA', 'des-moines': 'Des Moines, IA', 'dubuque': 'Dubuque, IA', 'amana-colonies': 'Amana, IA', 'rehoboth-lewes': 'Rehoboth Beach, DE', 'bethany-beach': 'Bethany Beach, DE', 'brandywine-valley': 'Wilmington, DE', 'dover-de': 'Dover, DE', 'tulsa': 'Tulsa, OK', 'oklahoma-city': 'Oklahoma City, OK', 'wichita-mountains': 'Medicine Park, OK', 'broken-bow': 'Broken Bow, OK', 'north-shore': 'Grand Marais, MN', 'twin-cities': 'Minneapolis, MN', 'stillwater': 'Stillwater, MN', 'minocqua': 'Minocqua, WI', 'elkhart-lake': 'Elkhart Lake, WI', 'wisconsin-dells': 'Wisconsin Dells, WI', 'hayward': 'Hayward, WI', 'bedford-springs': 'Bedford, PA', 'laurel-highlands': 'Ligonier, PA', 'pittsburgh': 'Pittsburgh, PA', 'pine-creek-gorge': 'Wellsboro, PA', 'hershey': 'Hershey, PA', 'erie': 'Erie, PA', 'put-in-bay': 'Put-in-Bay, OH', 'hocking-hills': 'Logan, OH', 'cleveland': 'Cleveland, OH', 'indianapolis': 'Indianapolis, IN', 'brown-county': 'Nashville, IN', 'indiana-dunes': 'Chesterton, IN', 'chicago': 'Chicago, IL', 'starved-rock': 'Utica, IL', 'shawnee-hills': 'Cobden, IL', 'bayfield': 'Bayfield, WI', 'madison': 'Madison, WI', 'lake-geneva': 'Lake Geneva, WI', 'kohler': 'Kohler, WI', 'harbor-springs': 'Harbor Springs, MI', 'saugatuck': 'Saugatuck, MI', 'traverse-city': 'Traverse City, MI', 'lindsborg': 'Lindsborg, KS', 'lawrence': 'Lawrence, KS', 'flint-hills': 'Cottonwood Falls, KS', 'wichita': 'Wichita, KS', 'valentine': 'Valentine, NE', 'scottsbluff': 'Scottsbluff, NE', 'lincoln-ne': 'Lincoln, NE', 'omaha': 'Omaha, NE', 'peace-garden': 'Bottineau, ND', 'bismarck': 'Bismarck, ND', 'fargo': 'Fargo, ND', 'medora': 'Medora, ND', 'sioux-falls': 'Sioux Falls, SD', 'badlands': 'Interior, SD', 'deadwood': 'Deadwood, SD', 'black-hills': 'Custer, SD', 'north-conway': 'North Conway, NH', 'lake-winnipesaukee': 'Meredith, NH', 'bretton-woods': 'Bretton Woods, NH', 'burlington-vt': 'Burlington, VT', 'manchester-vt': 'Manchester, VT', 'woodstock-vt': 'Woodstock, VT', 'atlantic-city': 'Atlantic City, NJ', 'asbury-park': 'Asbury Park, NJ', 'litchfield-hills': 'Litchfield County, CT', 'essex-ct': 'Essex, CT', 'new-haven': 'New Haven, CT', 'watch-hill': 'Watch Hill, RI', 'providence': 'Providence, RI', 'block-island': 'Block Island, RI', 'princeton': 'Princeton, NJ', 'chatham': 'Chatham, MA', 'portland-maine': 'Portland, ME', 'camden': 'Camden, ME', 'poconos': 'Mount Pocono, PA', 'bucks-county': 'New Hope, PA', 'finger-lakes': 'Ithaca, NY', 'paducah': 'Paducah, KY', 'louisville': 'Louisville, KY', 'lexington': 'Lexington, KY', 'berkeley-springs': 'Berkeley Springs, WV', 'new-river-gorge': 'Fayetteville, WV', 'deep-creek-lake': 'Oakland, MD', 'ocean-city': 'Ocean City, MD', 'annapolis': 'Annapolis, MD', 'kansas-city': 'Kansas City, MO', 'st-louis': 'St. Louis, MO', 'little-rock': 'Little Rock, AR', 'natchitoches': 'Natchitoches, LA', 'clarksdale': 'Clarksdale, MS', 'golden-isles': 'St. Simons Island, GA', 'memphis': 'Memphis, TN', 'birmingham': 'Birmingham, AL', 'lake-martin': 'Dadeville, AL', 'huntsville': 'Huntsville, AL', 'fairhope': 'Fairhope, AL', 'lafayette': 'Lafayette, LA', 'st-francisville': 'St. Francisville, LA', 'bay-st-louis': 'Bay St. Louis, MS', 'oxford': 'Oxford, MS', 'natchez': 'Natchez, MS',
    'mountain-empire': 'Wytheville, VA', 'troy-oh': 'Troy, OH', 'springfield-oh': 'Springfield, OH', 'urbana-oh': 'Urbana, OH', 'ramona': 'Ramona, CA', 'south-padre': 'South Padre Island, TX', 'marfa': 'Marfa, TX', 'plymouth': 'Plymouth, MA', 'knoxville': 'Knoxville, TN',
}
# Full search text where the name plus the guide's town would be ambiguous or wrong.
QUERY = {
    'The Tidewater Inn': 'The Tidewater Inn, Easton, MD',
    'The Wylder Hotel': 'The Wylder Hotel, Tilghman Island, MD',
    'Bas Rouge': 'Bas Rouge, Easton, MD',
    'Stars': 'Stars, Inn at Perry Cabin, St. Michaels, MD',
    'Skyland': 'Skyland, Shenandoah National Park, VA',
    'Big Meadows Lodge': 'Big Meadows Lodge, Shenandoah National Park, VA',
    'Pollock Dining Room at Skyland': 'Pollock Dining Room, Skyland, Shenandoah National Park, VA',
    'The Inn at Little Washington': 'The Inn at Little Washington, Washington, VA',
    'The Inn at Gristmill Square': 'Inn at Gristmill Square, Warm Springs, VA',
    'Jefferson’s Restaurant & Taproom': 'Jefferson’s Restaurant, Omni Homestead, Hot Springs, VA',
    'American Audubon Dining Room': 'American Audubon Dining Room, Omni Homestead, Hot Springs, VA',
    'The Tavern at The Inn at Warm Springs': 'The Inn at Warm Springs, 12968 Sam Snead Hwy, Warm Springs, VA',
    'The General Lewis Inn': 'The General Lewis Inn, Lewisburg, WV',
    'Prime 44 West': 'Prime 44 West, The Greenbrier, White Sulphur Springs, WV',
    'The Main Dining Room': 'Main Dining Room, The Greenbrier, White Sulphur Springs, WV',
    'Montage Palmetto Bluff': 'Montage Palmetto Bluff, Bluffton, SC',
    'Ponte Vedra Inn & Club': 'Ponte Vedra Inn & Club, Ponte Vedra Beach, FL',
    'The Lodge & Club at Ponte Vedra Beach': 'The Lodge & Club at Ponte Vedra Beach, FL',
    'Hotel Domestique': 'Hotel Domestique, Travelers Rest, SC',
    'Elliotts on Linden': 'Elliotts on Linden, Southern Pines, NC',
    'Mid Pines Inn & Golf Club': 'Mid Pines Inn & Golf Club, Southern Pines, NC',
    'Pine Needles Lodge': 'Pine Needles Lodge & Golf Club, Southern Pines, NC',
    'The Sanderling Resort': 'The Sanderling Resort, Duck, NC',
    'Sanderling soundfront suites': 'The Sanderling Resort, Duck, NC',
    'Blue Point': 'The Blue Point, Duck, NC',
    'The White Doe Inn': 'White Doe Inn, Manteo, NC',
    'Tranquil House Inn': 'Tranquil House Inn, Manteo, NC',
    '1587 Restaurant & Lounge': '1587 Restaurant, Manteo, NC',
    'Salt & Cypress Kitchen': 'Salt & Cypress Kitchen, Manteo, NC',
    'Latitudes, Sunset Key': 'Latitudes, Sunset Key, Key West, FL',
    'Keswick Hall': 'Keswick Hall, Keswick, VA',
    'The Clifton': 'The Clifton, Charlottesville, VA',
    'The Ritz-Carlton, Amelia Island': 'The Ritz-Carlton, Amelia Island, FL',
    'Club level at The Ritz-Carlton': 'The Ritz-Carlton, Amelia Island, FL',
    'Omni oceanfront villas': 'Omni Amelia Island Resort, FL',
    'Elizabeth Pointe Lodge': 'Elizabeth Pointe Lodge, Fernandina Beach, FL',
    'The Rockford Inn': 'The Rockford Inn, Dobson, NC',
    'JOLO Winery & Vineyards': 'JOLO Winery & Vineyards, Pilot Mountain, NC',
    'Southern On Main': 'Southern On Main, 102 E Main St, Elkin, NC',
    'Spirits Tavern': 'Spirits Tavern, Dahlonega, GA',
    'The Bavarian Inn': 'Bavarian Inn, Shepherdstown, WV',
    'Redbook at Hillbrook Inn': 'Hillbrook Inn, Charles Town, WV',
    'Hillbrook Inn': 'Hillbrook Inn, Charles Town, WV',
    'Hotel Cashiers': 'Hotel Cashiers, Cashiers, NC',
    'The Orchard': 'The Orchard, Cashiers, NC',
    'High Hampton': 'High Hampton, Cashiers, NC',
    'CQ’s Restaurant': 'CQ’s Restaurant, Harbour Town, Hilton Head Island, SC',
    'Snallygasters Cafe & Wine Bar': 'Snallygasters, Harpers Ferry, WV',
    'Grassy Creek Klondike Cabins': 'Grassy Creek Vineyard & Winery, State Road, NC',
    'The Inn at Little Washington': 'The Inn at Little Washington, Washington, VA',
    'Salamander suites': 'Salamander Middleburg, VA',
    'The Conservatory at Goodstone': 'Goodstone Inn & Restaurant, Middleburg, VA',
    'Turquoise Place': 'Turquoise Place, Orange Beach, AL',
    'Perdido Beach Resort': 'Perdido Beach Resort, Orange Beach, AL',
    'Voyagers': 'Voyagers, Perdido Beach Resort, Orange Beach, AL',
    'Perch': 'Perch, The Lodge at Gulf State Park, Gulf Shores, AL',
    'Doc’s Seafood Shack & Oyster Bar': 'Doc’s Seafood Shack & Oyster Bar, Orange Beach, AL',
    'The Edwin suites': 'The Edwin Hotel, Chattanooga, TN',
    'Dancing Bear Lodge': 'Dancing Bear Lodge, Townsend, TN',
    'Dancing Bear Appalachian Bistro': 'Dancing Bear Appalachian Bistro, Townsend, TN',
    'Blackberry Farm': 'Blackberry Farm, Walland, TN',
    'Blackberry Mountain': 'Blackberry Mountain, Walland, TN',
    'Devils Fork State Park villas': 'Devils Fork State Park, Salem, SC',
    'The Lighthouse Restaurant': 'The Lighthouse Restaurant, Lake Keowee, Seneca, SC',
    'Lanier Islands Legacy Lodge': 'Lanier Islands Legacy Lodge, Buford, GA',
    'Sidney’s at Legacy Lodge': 'Sidney’s, Lanier Islands Legacy Lodge, Buford, GA',
}
SKIP = {'The Downtown Historic Island Hotel', 'Dock Street at sunset', 'Branson Landing', 'A dock-and-dine restaurant', 'A lakeside grill', 'Downtown Hot Springs', 'Downtown Eureka Springs', 'Downtown Bardstown', 'Main Street cafés', 'Fudge on Main Street', 'Stonington Borough', 'Greenbrier cottages & estate homes', 'Luxury beach homes', 'Vineyard cottage rentals', 'A picnic in Cades Cove'}
OLD = re.compile(r'<a class="textlink maplink"[^>]*>.*?</a>', re.S)


def link(name, slug):
    q = QUERY.get(name, f'{name}, {TOWN[slug]}')
    url = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(q)
    return (f'<a class="textlink maplink" href="{url}" target="_blank" rel="noopener">Website &amp; map'
            f'<span class="sr"> for {html.escape(name)}</span></a>')


for path in map(Path, sys.argv[1:]):
    slug = path.parent.name
    if slug not in TOWN:
        continue
    s = OLD.sub('', path.read_text())
    added = 0
    for sec in ('stay', 'eat'):
        i = s.index(f'<section id="{sec}">')
        j = s.index('</section>', i)
        part = s[i:j]

        def fix(m):
            global added
            art = m.group(0)
            if 'class="textlink"' in art:
                return art
            name = html.unescape(re.search(r'<h3>(.*?)</h3>', art).group(1))
            if name in SKIP:
                return art
            added += 1
            return art[:-len('</article>')] + link(name, slug) + '</article>'
        part = re.sub(r'<article class="card">.*?</article>', fix, part, flags=re.S)
        s = s[:i] + part + s[j:]
    path.write_text(s)
    print(f'map links: {path} (+{added})')
