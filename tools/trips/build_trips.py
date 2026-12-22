"""Build the multi-stop trip pages in docs/trips/ from ROUTES below and template.html.
Usage: python3 tools/trips/build_trips.py
Each route: id, title (page title), h1, lede, desc (meta), wx (weather tip), regions (for "add a stop"),
defaultSeason (months 1-12), season overrides, and route: [slug, nights, [alternative slugs]].
The page logic lives in docs/trips/trip.js.
"""
import json, urllib.parse
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
TPL = (ROOT / 'tools/trips/template.html').read_text()
SUMMER = [5, 6, 7, 8, 9, 10]
ROUTES = [
 dict(id='northeast', title='Northeast Flying Trip', h1='The Northeast in a week',
  lede='Seven nights by air: Cape May’s Victorian beach town, Newport’s mansions, Nantucket, Acadia and Bar Harbor, then Stowe in the Green Mountains.',
  desc='A seven-night flying loop through the Northeast, with dates, legs, fuel-stop flags and a guide for every stop. Swap stops to make it your own.',
  wx='Northeast summers bring afternoon thunderstorms and coastal fog; plan at least one spare day on a week-long trip, and fly the long legs in the morning.',
  regions=['Northeast', 'Mid-Atlantic'], defaultSeason=SUMMER,
  season={'stowe': [1, 2, 3, 6, 7, 8, 9, 10, 12], 'woodstock-vt': [1, 2, 3, 5, 6, 7, 8, 9, 10, 12], 'north-conway': [1, 2, 3, 6, 7, 8, 9, 10], 'lake-placid': [1, 2, 3, 6, 7, 8, 9, 10],
          'annapolis': [4, 5, 6, 7, 8, 9, 10], 'st-michaels': [4, 5, 6, 7, 8, 9, 10], 'bucks-county': [4, 5, 6, 7, 8, 9, 10, 11, 12], 'providence': [4, 5, 6, 7, 8, 9, 10, 11, 12],
          'burlington-vt': [6, 7, 8, 9, 10], 'bar-harbor': [6, 7, 8, 9, 10], 'camden': [6, 7, 8, 9, 10]},
  route=[['cape-may', 1, ['annapolis', 'st-michaels', 'rehoboth-lewes', 'bucks-county']],
         ['newport', 2, ['mystic', 'watch-hill', 'block-island', 'providence']],
         ['nantucket', 1, ['marthas-vineyard', 'chatham', 'block-island']],
         ['bar-harbor', 2, ['camden', 'portland-maine', 'kennebunkport', 'portsmouth']],
         ['stowe', 1, ['burlington-vt', 'woodstock-vt', 'manchester-vt', 'lake-placid', 'north-conway']]]),
 dict(id='lowcountry', title='Carolina & Georgia Coast Flying Trip', h1='The Carolina and Georgia coast',
  lede='Seven nights down the coast: Ocracoke’s island airstrip, Southport and Bald Head Island, Charleston, Beaufort and Savannah’s squares.',
  desc='A seven-night flying trip down the Carolina and Georgia coast, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer afternoons bring thunderstorms along the coast, and hurricane season runs June to November; spring and fall are the best months. Plan a spare day.',
  regions=['Southeast', 'Florida'], defaultSeason=[3, 4, 5, 6, 9, 10, 11],
  season={'ocracoke': [5, 6, 7, 8, 9, 10], 'outer-banks': [5, 6, 7, 8, 9, 10]},
  route=[['ocracoke', 1, ['outer-banks']],
         ['southport', 1, ['pinehurst']],
         ['charleston', 2, ['hilton-head']],
         ['beaufort', 1, ['hilton-head']],
         ['savannah', 2, ['golden-isles', 'amelia-island', 'st-augustine']]]),
 dict(id='florida', title='Florida Flying Trip', h1='Florida, coast to Keys',
  lede='Seven nights around Florida: St. Augustine’s old town, Gulf beaches on Sanibel, Naples, Key West and Islamorada, home by way of Palm Beach.',
  desc='A seven-night flying loop around Florida, from St. Augustine to Key West, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Winter and spring are the best flying months; summer brings daily afternoon thunderstorms, and hurricane season runs June to November. Watch the Key West and Miami airspace.',
  regions=['Florida'], defaultSeason=[11, 12, 1, 2, 3, 4, 5],
  route=[['st-augustine', 1, ['amelia-island', 'tavares', 'vero-beach', 'orlando', 'space-coast']],
         ['sanibel', 2, ['anna-maria-island', 'naples', 'crystal-river', 'st-petersburg']],
         ['key-west', 2, ['islamorada', 'marathon']],
         ['islamorada', 1, ['marathon', 'palm-beach']],
         ['palm-beach', 1, ['fort-lauderdale', 'vero-beach', 'tavares', 'amelia-island']]]),
 dict(id='florida-extended', title='Florida Extended Flying Trip', h1='Florida, the long way: Keys to Panhandle',
  lede='Nine nights around Florida: St. Augustine’s old town, Palm Beach, Key West and Islamorada, Gulf beaches on Sanibel, then Destin’s emerald water and Crab Island.',
  desc='A nine-night flying trip around Florida, from St. Augustine and the Keys to the Panhandle beaches of Destin, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Winter and spring are the best flying months; summer brings daily afternoon thunderstorms, and hurricane season runs June to November. Key West and Miami airspace need a careful brief, and the Panhandle sits under Eglin military airspace.',
  regions=['Florida'], defaultSeason=[3, 4, 5, 9, 10, 11],
  route=[['st-augustine', 1, ['amelia-island', 'tavares', 'orlando', 'space-coast']],
         ['palm-beach', 1, ['fort-lauderdale', 'vero-beach', 'tavares']],
         ['key-west', 2, ['islamorada', 'marathon']],
         ['islamorada', 1, ['marathon', 'naples']],
         ['sanibel', 2, ['st-petersburg', 'anna-maria-island', 'naples', 'crystal-river']],
         ['destin', 2, ['30a']]]),
 dict(id='rockies', title='Rocky Mountain Flying Trip', h1='The Colorado and Utah high country',
  lede='Seven nights in the mountains: Aspen, Telluride’s box canyon, the red rock of Moab, Park City and Steamboat Springs.',
  desc='A seven-night mountain flying trip through Colorado and Utah, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Mountain flying: high density altitude on summer afternoons, strong winds over the ridges and afternoon thunderstorms. Fly early, compute performance at every airport and plan a spare day.',
  regions=['Mountain West'], defaultSeason=[6, 7, 8, 9],
  season={'aspen': [1, 2, 3, 6, 7, 8, 9, 12], 'telluride': [1, 2, 3, 6, 7, 8, 9, 12], 'park-city': [1, 2, 3, 6, 7, 8, 9, 12], 'steamboat-springs': [1, 2, 3, 6, 7, 8, 9, 12], 'moab': [3, 4, 5, 9, 10]},
  route=[['aspen', 2, ['crested-butte', 'estes-park', 'colorado-springs']],
         ['telluride', 1, ['durango', 'crested-butte']],
         ['moab', 2, ['bryce-canyon', 'zion']],
         ['park-city', 1, ['bear-lake', 'jackson-hole']],
         ['steamboat-springs', 1, ['estes-park', 'saratoga-wy']]]),
 dict(id='california', title='California Coast Flying Trip', h1='The California coast',
  lede='Seven nights up the coast: San Diego, Santa Barbara, Paso Robles wine country, Monterey and Carmel, and Napa and Sonoma.',
  desc='A seven-night flying trip up the California coast, from San Diego to wine country, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Coastal marine layer and low ceilings are common on summer mornings, especially May to July; plan coastal legs for midday and keep an inland alternate. Brief the busy Los Angeles and Bay Area airspace.',
  regions=['Southern California', 'Central California', 'Northern California'], defaultSeason=[3, 4, 5, 6, 7, 8, 9, 10, 11],
  route=[['san-diego', 1, ['temecula', 'catalina-island', 'palm-springs', 'disneyland', 'carlsbad']],
         ['santa-barbara', 2, ['solvang', 'ojai', 'catalina-island', 'san-luis-obispo']],
         ['paso-robles', 1, ['solvang', 'big-sur', 'halter-ranch', 'san-luis-obispo', 'harris-ranch']],
         ['monterey-carmel', 2, ['big-sur', 'san-francisco']],
         ['napa-sonoma', 1, ['mendocino', 'san-francisco', 'lake-tahoe']]]),
 dict(id='great-lakes', title='Great Lakes Flying Trip', h1='The upper Great Lakes',
  lede='Seven nights around Lake Michigan and Lake Superior: Traverse City, Mackinac Island, Marquette and Pictured Rocks, the Apostle Islands and Door County.',
  desc='A seven-night flying loop through Michigan and Wisconsin, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer is the season up north; watch for lake fog, cold water under long overwater legs and fast-moving fronts. Plan a spare day and carry flotation for the big-water crossings.',
  regions=['Midwest'], defaultSeason=[6, 7, 8, 9],
  route=[['traverse-city', 1, ['saugatuck', 'harbor-springs']],
         ['mackinac', 2, ['harbor-springs', 'drummond-island']],
         ['marquette', 1, ['drummond-island']],
         ['bayfield', 1, ['hayward', 'minocqua']],
         ['door-county', 2, ['kohler', 'elkhart-lake', 'lake-geneva']]]),
 dict(id='texas', title='Texas Hill Country Flying Trip', h1='Texas Hill Country and the Gulf',
  lede='Seven nights in Texas: Galveston’s Victorian Strand, Round Top’s antiques, Fredericksburg’s wineries, a fly-in resort at Horseshoe Bay and San Antonio’s River Walk.',
  desc='A seven-night flying trip through the Texas Hill Country and Gulf Coast, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Spring brings wildflowers and severe storms; summer afternoons are hot and bumpy. Fly early, watch for morning stratus off the Gulf and brief the Houston and San Antonio airspace.',
  regions=['Texas'], defaultSeason=[3, 4, 5, 10, 11],
  route=[['galveston', 1, ['port-aransas', 'south-padre']],
         ['round-top', 1, ['waco', 'austin']],
         ['fredericksburg', 2, ['new-braunfels', 'austin']],
         ['horseshoe-bay', 1, ['granbury', 'austin']],
         ['san-antonio', 2, ['new-braunfels', 'port-aransas']]]),
 dict(id='southwest', title='Southwest Flying Trip', h1='Red rock and the high desert',
  lede='Seven nights in Arizona and New Mexico: Sedona’s red rock, the Grand Canyon, Santa Fe’s plazas, Taos and Albuquerque.',
  desc='A seven-night flying trip through Arizona and New Mexico, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Desert and mountain flying: high density altitude, strong afternoon winds and turbulence, and monsoon storms from July to September. Fly in the morning and compute performance at every field.',
  regions=['Mountain West'], defaultSeason=[3, 4, 5, 9, 10, 11],
  route=[['sedona', 2, ['prescott', 'scottsdale']],
         ['grand-canyon', 1, ['lake-havasu', 'zion']],
         ['santa-fe', 2, ['taos', 'albuquerque']],
         ['taos', 1, ['ruidoso']],
         ['albuquerque', 1, ['white-sands', 'ruidoso', 'tucson']]]),
 dict(id='pacific-northwest', title='Pacific Northwest Flying Trip', h1='Puget Sound to the Columbia Gorge',
  lede='Seven nights in Washington and Oregon: Seattle and the Museum of Flight, the San Juan Islands, Port Townsend, Willamette Valley wine country and Hood River.',
  desc='A seven-night flying trip through Washington and Oregon, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer is the dry, clear season; the rest of the year brings low ceilings, rain and icing in the mountains. Watch for marine stratus on summer mornings and plan Cascade crossings carefully.',
  regions=['Pacific Northwest'], defaultSeason=[6, 7, 8, 9],
  route=[['seattle', 1, ['leavenworth', 'lake-chelan']],
         ['san-juan-islands', 2, ['port-townsend', 'victoria-bc']],
         ['port-townsend', 1, ['oregon-coast']],
         ['willamette-valley', 2, ['oregon-coast', 'eugene', 'bend-sunriver']],
         ['hood-river', 1, ['walla-walla', 'bend-sunriver', 'crater-lake']]]),
 dict(id='virginia', title='Virginia Flying Trip', h1='Virginia, coast to Blue Ridge',
  lede='Seven nights in Virginia: Colonial Williamsburg, Chincoteague’s wild ponies, Hunt Country wineries, Charlottesville and Monticello, and a Blue Ridge lake.',
  desc='A seven-night flying trip through Virginia, from Williamsburg and the Eastern Shore to the Blue Ridge, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer haze and afternoon thunderstorms, busy military and Washington-area airspace (brief the restricted areas and the DC SFRA), and mountain turbulence over the Blue Ridge. Spring and fall are the best months; plan a spare day.',
  regions=['Mid-Atlantic'], defaultSeason=[4, 5, 6, 9, 10, 11],
  route=[['williamsburg', 2, ['annapolis', 'st-michaels']],
         ['chincoteague', 1, ['ocean-city', 'st-michaels']],
         ['hunt-country', 1, ['harpers-ferry', 'shenandoah']],
         ['charlottesville', 2, ['shenandoah', 'homestead']],
         ['smith-mountain-lake', 1, ['homestead', 'greenbrier', 'elkins']]]),
 dict(id='bahamas', title='Bahamas Island-Hopping Flying Trip', h1='Island-hopping the Bahamas',
  lede='Eight nights across the islands: Bimini, George Town in the Exumas, Harbour Island’s pink sand, Marsh Harbour and Hope Town in the Abacos, and Grand Bahama on the way home.',
  desc='An eight-night island-hopping flying trip through the Bahamas, from Bimini to the Exumas, Eleuthera and the Abacos, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='International trip: read our <a href="../../flying-to-the-bahamas/">Flying to the Bahamas</a> checklist first. File departure eAPIS at least 60 minutes before takeoff, then wait for CBP departure clearance, as set out in your eAPIS Notification of Receipt email, before you leave the U.S. Clear Bahamas Customs at your first stop; between islands you only need your cruising permit, and you clear out at your last stop. Coming home to the U.S.: File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules. There is no fuel on Bimini, so leave Florida with enough for the next leg; the other stops list fuel, but call ahead. Fly in daylight, keep life jackets aboard, and watch for summer thunderstorms and hurricane season (June to November).',
  regions=['Bahamas'], defaultSeason=[11, 12, 1, 2, 3, 4, 5],
  route=[['bimini', 1, ['grand-bahama', 'andros']],
         ['exumas', 2, ['staniel-cay', 'harbour-island']],
         ['harbour-island', 2, ['marsh-harbour']],
         ['marsh-harbour', 2, ['treasure-cay', 'harbour-island']],
         ['grand-bahama', 1, ['bimini']]]),
 dict(id='maritimes', title='Canadian Maritimes Flying Trip', h1='The Canadian Maritimes',
  lede='Seven nights by the sea: Charlottetown and Prince Edward Island, Cabot Links and the Cabot Trail on Cape Breton, Lunenburg’s painted harbour, and the Bay of Fundy’s giant tides.',
  desc='A seven-night flying trip through Prince Edward Island, Nova Scotia and New Brunswick, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer and early fall are the season; coastal fog is common, especially in the mornings, and the Gulf of St. Lawrence and Bay of Fundy bring fast-changing weather. Fuel is unconfirmed at some stops, so check the Canada Flight Supplement and call ahead. Coming from the U.S., file departure eAPIS at least 60 minutes before takeoff, then wait for CBP departure clearance, as set out in your eAPIS Notification of Receipt email, before you leave the U.S, and clear Canadian customs at your first stop (Charlottetown is an airport of entry). Coming home to the U.S.: File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
  regions=['Canada'], defaultSeason=[6, 7, 8, 9, 10],
  route=[['pei', 2, []],
         ['cape-breton', 2, []],
         ['lunenburg', 2, ['bay-of-fundy']],
         ['bay-of-fundy', 1, ['lunenburg']]]),
 dict(id='atlantic-loop', title='Atlantic Canada Loop Flying Trip', h1='The Atlantic Canada loop',
  lede='Eight nights around the Bay of Fundy and the Gulf of St. Lawrence: Saint John and the whale-watching town of St. Andrews, Halifax and Peggy’s Cove, the red cliffs of the Magdalen Islands, and Charlottetown on Prince Edward Island to finish.',
  desc='An eight-night loop through Saint John, Halifax, the Magdalen Islands and Prince Edward Island, with customs at Saint John going in and Bangor coming home, dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer and early fall are the season. Coastal fog is common, especially on summer mornings, and the Bay of Fundy and Gulf of St. Lawrence bring fast-changing weather, so build in a spare day. File departure eAPIS at least 60 minutes before takeoff, then wait for CBP departure clearance, as set out in your eAPIS Notification of Receipt email, before you leave the U.S. Clear Canadian customs at Saint John (CYSJ), your first stop and an airport of entry, about 920 nm from Myrtle Beach; Halifax is also an airport of entry. The Magdalen Islands have Jet A-1 but no avgas: fill up at Halifax and arrive with enough for the 88 nm on to Charlottetown, plus reserves. The 169 nm crossing from Halifax is mostly over cold water, so carry life jackets and file a flight plan, and check NOTAMs for the 2027 runway work at the Magdalen Islands. Coming home, clear U.S. customs at Bangor (KBGR), about 256 nm from Charlottetown. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
  regions=['Canada'], defaultSeason=[6, 7, 8, 9],
  route=[['saint-john', 2, ['bay-of-fundy']], ['halifax', 2, ['lunenburg']], ['magdalen-islands', 2, ['cape-breton']], ['pei', 2, []]]),
 dict(id='gulf-coast', title='Gulf Coast and Cajun Country Flying Trip', h1='The Gulf Coast and Cajun Country',
  lede='Seven nights on the Gulf: Fairhope’s bayfront on Mobile Bay, New Orleans, Cajun Country around Lafayette, and Natchez high on the Mississippi bluffs.',
  desc='A seven-night flying trip from Mobile Bay to New Orleans, Cajun Country and Natchez, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Spring and fall are the best seasons. Summer brings afternoon thunderstorms, and hurricane season runs June to November, so keep a spare day and an eye on the tropics. Winter mornings along the Gulf can bring fog. New Orleans fills up around Mardi Gras, which falls on February 9 in 2027; book rooms and rental cars well ahead if you go in Carnival season.',
  regions=['Southeast'], defaultSeason=[3, 4, 5, 10, 11],
  route=[['fairhope', 2, ['gulf-shores']], ['new-orleans', 2, ['bay-st-louis']], ['lafayette', 2, ['natchitoches']], ['natchez', 1, ['st-francisville']]]),
 dict(id='ottawa-valley', title='Ottawa Valley Loop Flying Trip', h1='The Ottawa Valley loop',
  lede='Seven nights in Canada and back: Ottawa’s Parliament Hill and museums, the lakes and river around Maniwaki, whitewater rafting on the Ottawa River at Pembroke, and the castles and wooden boats of the Thousand Islands on the way home.',
  desc='A seven-night loop through Ottawa, Maniwaki, Pembroke and the Thousand Islands, with customs at Ottawa going in and Watertown coming home, dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer is the season: Maniwaki’s airport is attended May to September, and rafting runs about late May to early September. File departure eAPIS at least 60 minutes before takeoff, then wait for CBP departure clearance, as set out in your eAPIS Notification of Receipt email, before you leave the U.S. Clear Canadian customs at Ottawa (CYOW), your first stop; Maniwaki and Pembroke are domestic hops from there and neither is an airport of entry. Neither has an instrument approach, so plan the middle of the trip VFR. Coming home, clear U.S. customs at Watertown (KART), the Thousand Islands airport. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules. Watch for summer thunderstorms, morning river fog and Garrison Petawawa’s airspace next to Pembroke. Fuel hours are limited at Maniwaki and Pembroke, so call ahead.',
  regions=['Canada'], defaultSeason=[6, 7, 8, 9],
  route=[['ottawa', 1, ['montreal']],
         ['maniwaki', 2, ['mont-tremblant']],
         ['pembroke', 2, ['muskoka']],
         ['thousand-islands', 2, ['prince-edward-county', 'lake-placid']]]),
 dict(id='canadian-rockies', title='Canadian Rockies Loop Flying Trip', h1='The Canadian Rockies loop', home='KBFI',
  lede='Ten nights around the Rockies, starting from the Pacific Northwest: Kelowna’s wineries on Okanagan Lake, the mountain town of Revelstoke, Jasper’s lakes and icefields, Calgary and the peaks of Kananaskis, and the hot springs of Radium and Fairmont to finish.',
  desc='A ten-night loop from Seattle through Kelowna, Revelstoke, Jasper, Calgary and Kananaskis, and Radium Hot Springs, with customs at Kelowna, dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer is the season, roughly late June to mid-September, when the high roads, lake cruises and gondolas are open. This is mountain flying: plan routes along the valleys and through the passes, compute density altitude, fly early before afternoon thunderstorms and wind, and expect possible wildfire smoke in late summer. File departure eAPIS at least 60 minutes before takeoff, then wait for CBP departure clearance, as set out in your eAPIS Notification of Receipt email, before you leave the U.S. From Seattle, it’s about 186 nm to Kelowna (CYLW), an airport of entry, so clear Canadian customs at your first stop. Springbank (CYBW) is also an airport of entry; Revelstoke, Jasper-Hinton and Fairmont Hot Springs are not. Jasper-Hinton lists Jet A-1 but no 100LL, so top up at Revelstoke and arrive with enough for the 182 nm on to Springbank. Coming home, clear U.S. customs at Spokane (KGEG), about 175 nm from Fairmont Hot Springs, before the last 190 nm to Seattle. File U.S. arrival eAPIS at least 60 minutes before takeoff. Before leaving the foreign airport, contact CBP at your first U.S. airport of entry and obtain permission to land. Confirm that port’s hours, notice window, and ETA rules.',
  regions=['Canada'], defaultSeason=[6, 7, 8, 9],
  route=[['kelowna', 2, ['okanagan']],
         ['revelstoke', 2, []],
         ['jasper', 2, ['drumheller']],
         ['calgary-kananaskis', 2, ['canmore-banff']],
         ['radium-hot-springs', 2, []]]),
 dict(id='western-canada', title='Western Canada Flying Trip', h1='Western Canada: coast to Rockies',
  lede='Eight nights from the Pacific to the Badlands: Victoria’s harbour, Tofino’s surf beaches, Okanagan wine country, Canmore and Banff in the Rockies, and Drumheller’s dinosaurs.',
  desc='An eight-night flying trip across British Columbia and Alberta, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer and early fall are the season. Mountain flying: plan routes through the passes with care, compute density altitude, and watch for afternoon thunderstorms, strong winds and wildfire smoke. Tofino often has morning fog. Coming from the U.S., clear Canadian customs at your first stop (Victoria is an airport of entry).',
  regions=['Canada'], defaultSeason=[6, 7, 8, 9],
  route=[['victoria-bc', 1, []],
         ['tofino', 2, []],
         ['okanagan', 2, []],
         ['canmore-banff', 2, []],
         ['drumheller', 1, []]]),
 dict(id='upstate-new-york', title='Upstate New York Flying Trip', h1='Upstate New York and the Finger Lakes',
  lede='Seven nights upstate: Cooperstown and the Hall of Fame, Ithaca’s gorges, Belhurst Castle and the Seneca Lake wine trail, the Thousand Islands and Lake Placid.',
  desc='A seven-night flying trip through upstate New York and the Finger Lakes wine country, with dates, legs, fuel-stop flags and a guide for every stop.',
  wx='Summer and early fall are the season; watch for lake-effect showers, morning valley fog, summer thunderstorms and the high terrain of the Adirondacks. Plan a spare day.',
  regions=['Northeast'], defaultSeason=[6, 7, 8, 9, 10],
  route=[['cooperstown', 1, ['hudson-valley', 'saratoga', 'niagara-on-the-lake']],
         ['finger-lakes', 1, ['seneca-lake']],
         ['seneca-lake', 2, ['finger-lakes']],
         ['thousand-islands', 2, ['long-lake-ny', 'quebec-city']],
         ['lake-placid', 1, ['saratoga', 'long-lake-ny']]]),
]
def main():
    js = (ROOT / 'docs/destinations.js').read_text()
    for r in ROUTES:
        for s, n, alts in r['route']:
            for x in [s] + alts:
                assert f'"guide": "{x}/"' in js, (r['id'], x)
        cfg = {k: r[k] for k in ('id', 'route', 'regions', 'season', 'defaultSeason') if k in r}
        html = TPL
        for k, v in [('__TRIP__', json.dumps(cfg, ensure_ascii=False)), ('__TITLE__', r['title']), ('__DESC__', r['desc']), ('__H1__', r['h1']),
                     ('__LEDE__', r['lede']), ('__WX__', r['wx']), ('__SUBJ__', urllib.parse.quote(r['title'])), ('__ID__', r['id'])]:
            html = html.replace(k, v)
        out = ROOT / 'docs/trips' / r['id'] / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html)
        print('wrote', out.relative_to(ROOT))
    build_custom()
    return ROUTES

CUSTOM = dict(id='build', title='Build Your Own Flying Trip', h1='Build your own trip',
    desc='Plan your own multi-stop flying trip from any WingAway Weekends destinations, with dates, legs, fuel-stop flags and a guide for every stop.',
    lede='Start from your home airport, choose your first stop from any of our destinations, then add stops one at a time. Every leg shows distance, time and fuel for your airplane.',
    wx='Leave a spare day somewhere in the trip, and check each leg’s weather the day before you fly it.')
def build_custom():
    r = CUSTOM
    cfg = {'id': r['id'], 'custom': True, 'route': [], 'regions': []}
    html = TPL
    for k, v in [('__TRIP__', json.dumps(cfg)), ('__TITLE__', r['title']), ('__DESC__', r['desc']), ('__H1__', r['h1']),
                 ('__LEDE__', r['lede']), ('__WX__', r['wx']), ('__SUBJ__', urllib.parse.quote(r['title'])), ('__ID__', r['id'])]:
        html = html.replace(k, v)
    html = html.replace('<p>Pick your start date and aircraft. Swap any stop, change the nights or add a stop, and the dates, legs and fuel-stop flags update.</p>',
                        '<p>Pick your start date and aircraft first. Your trip link keeps every choice, so you can share it or come back to it later.</p>')
    out = ROOT / 'docs/trips/build/index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print('wrote', out.relative_to(ROOT))
if __name__ == '__main__':
    main()

def index(routes):
    js = (ROOT / 'docs/destinations.js').read_text()
    import re as _re
    s = js[js.index('['):js.rindex(']') + 1]
    D = {d['guide'].strip('/'): d for d in json.loads(s) if d.get('guide')}
    cards = []
    for r in routes:
        first = D[r['route'][0][0]]
        p = first.get('photo') or {}
        img = (p['remote'] + '&w=600&h=450&fit=crop&q=75') if p.get('remote') else ('../assets/destinations/' + p.get('slug', '') + '-480.jpg')
        stops = ' → '.join(_re.sub(r' & .*|,.*', '', D[x[0]]['name']) for x in r['route'])
        nights = sum(x[1] for x in r['route'])
        import math as _m
        pts = [(D[x[0]]['lat'], D[x[0]]['lon']) for x in r['route']]
        def _nm(a, b):
            la1, lo1, la2, lo2 = map(_m.radians, (*a, *b))
            return 3440.065 * 2 * _m.asin(_m.sqrt(_m.sin((la2 - la1) / 2) ** 2 + _m.cos(la1) * _m.cos(la2) * _m.sin((lo2 - lo1) / 2) ** 2))
        between = round(sum(_nm(pts[i], pts[i + 1]) for i in range(len(pts) - 1)))
        dp = ';'.join(f'{a:.4f},{b:.4f}' for a, b in pts)
        cards.append(f'<a class="tr-card" href="{r["id"]}/" data-pts="{dp}"><img src="{img}" alt="" loading="lazy"><span><b>{r["h1"]}</b><small>{nights} nights · {stops}</small><strong class="tr-tot">About {between:,} nm between stops</strong><em>{r["lede"]}</em></span></a>')
    tpl = (ROOT / 'tools/trips/index_template.html').read_text()
    (ROOT / 'docs/trips/index.html').write_text(tpl.replace('__CARDS__', '\n'.join(cards)))
    print('wrote docs/trips/index.html')

if __name__ == '__main__':
    index(ROUTES)
