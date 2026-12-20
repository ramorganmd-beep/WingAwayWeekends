"""Hand-written "Flying in <State>" overviews for the state pages (tools/seo/build_destinations.py).

Keep each point to stable, well-established facts (airspace class, terrain, seasonal weather, standing
special procedures). No frequencies, fees, NOTAM numbers or anything that changes month to month.
Elevations are field elevations rounded to the nearest foot as published. Update CHECKED when reviewed.
"""
CHECKED = 'December 2026'

OVERVIEWS = {
    'GA': [
        ('Airspace', 'Atlanta Hartsfield-Jackson sits under Class B airspace; Peachtree-DeKalb (KPDK) and the other reliever fields are the easier way into the metro area. Savannah (KSAV) has Class C airspace.'),
        ('Terrain', 'North Georgia climbs into the Blue Ridge, with ridges above 4,000 ft (Brasstown Bald, the state’s highest point, is 4,784 ft). The rest of the state and the coast are low and flat.'),
        ('Weather and seasons', 'Expect hazy, humid summers with afternoon thunderstorms, morning fog in the valleys and along the coast, and hurricane season from June to November. Spring and fall are the easiest flying.'),
        ('Special-use airspace', 'Military operations areas and restricted areas lie around the Army and Air Force bases in central and coastal Georgia. Check them on the sectional and ask Flight Service or ATC about their status.'),
    ],
    'FL': [
        ('Airspace', 'Miami, Orlando International and Tampa each sit under Class B airspace, and several more airports have Class C. Plenty of quieter fields serve the same towns: Kissimmee (KISM) for Orlando, Peter O. Knight (KTPF) for Tampa.'),
        ('Standing restrictions', 'A permanent flight restriction covers Walt Disney World. Rocket launches from Cape Canaveral bring temporary flight restrictions on the Space Coast, so check NOTAMs before every flight there.'),
        ('Special-use airspace', 'Large military operations areas and restricted areas lie across the Panhandle and off both coasts, and around Key West. Plan routes around them or ask ATC whether they are active.'),
        ('Weather and seasons', 'Summer brings near-daily afternoon thunderstorms; fly in the morning. Hurricane season runs June to November. Winter is the best flying season, with occasional cold fronts and morning fog.'),
        ('Over water', 'Routes to the Keys and the Bahamas cross open water. Carry life vests and know your glide distance to land.'),
    ],
    'CA': [
        ('Airspace', 'Los Angeles, San Diego and San Francisco each sit under Class B airspace. The Los Angeles Special Flight Rules Area lets VFR pilots cross directly over LAX on a published route; brief its procedures and altitudes before you use it.'),
        ('Terrain', 'Mountains ring the coastal basins and the Central Valley. Mountain passes such as Tehachapi and Cajon can bring strong winds and turbulence. Several fields are high: Truckee-Tahoe (KTRK) is at 5,904 ft and Big Bear City (L35) at 6,752 ft, so density altitude matters on summer afternoons.'),
        ('Weather and seasons', 'A marine layer of low stratus and fog often covers the coast on mornings from late spring into summer, usually burning off by midday. Inland valleys run hot in summer. Santa Ana winds in fall and winter bring gusty, turbulent offshore winds in Southern California.'),
        ('Standing restrictions', 'A permanent flight restriction covers Disneyland in Anaheim. Wildfires bring temporary flight restrictions, especially in summer and fall; check NOTAMs.'),
    ],
    'TX': [
        ('Airspace', 'Dallas-Fort Worth and Houston sit under Class B airspace, and Austin, San Antonio, El Paso and several other airports have Class C. Reliever fields serve each big city.'),
        ('Distances and terrain', 'Texas is big: a crossing can take several hours. The east is low and wooded, the Hill Country rolls, and West Texas rises toward mountains, where fields such as Marfa (KMRF) sit near 4,850 ft and density altitude is high in summer.'),
        ('Weather and seasons', 'Spring brings severe thunderstorms, hail and the occasional tornado, especially across North and Central Texas. Summers are hot. Low clouds and fog are common along the Gulf Coast on winter and spring mornings, and hurricane season runs June to November.'),
        ('Special-use airspace', 'Texas has many military training areas, including large restricted areas in Central Texas and military operations areas across the state. Check the sectional and ask ATC whether they are active.'),
    ],
    'NC': [
        ('Airspace', 'Charlotte sits under Class B airspace; Raleigh-Durham and Greensboro have Class C.'),
        ('Terrain', 'Western North Carolina is the highest ground in the East: Mount Mitchell, at 6,684 ft, is the highest peak east of the Mississippi. Plan for ridges, valley fog and fast-changing mountain weather around Asheville and Boone. The Piedmont and the coast are low.'),
        ('Special-use airspace', 'Restricted areas and military operations areas lie around the Army and Marine Corps bases in the east and along the coast. Check them on the sectional before you fly to the Outer Banks or the southern coast.'),
        ('Weather and seasons', 'Summer afternoons bring thunderstorms, and hurricane season runs June to November along the coast. Fall color in the mountains is a busy, beautiful time to fly.'),
        ('Aviation history', 'First Flight Airport (KFFA), next to the Wright Brothers National Memorial at Kill Devil Hills, is a pilgrimage for many pilots. Its runway is short and parking time is limited; check the Chart Supplement.'),
    ],
    'PA': [
        ('Airspace', 'Philadelphia and Pittsburgh each sit under Class B airspace. Camp David’s prohibited area (P-40) and, farther south, the Washington, D.C., Special Flight Rules Area lie just across the Maryland line; check them on routes south.'),
        ('Terrain', 'The Allegheny ridges run diagonally across the state. Expect mechanical turbulence over the ridges on windy days and higher minimum altitudes in the central and western mountains.'),
        ('Weather and seasons', 'Winter brings icing in clouds and lake-effect snow in the northwest near Erie. Summer has haze and afternoon thunderstorms. Fall color across the ridges is spectacular.'),
    ],
    'WI': [
        ('Airspace', 'There’s no Class B airspace in Wisconsin; Milwaukee and Madison have Class C.'),
        ('EAA AirVenture', 'Every late July, Oshkosh (KOSH) hosts EAA AirVenture, and a special FAA notice sets arrival procedures for the whole area. If you fly anywhere near Oshkosh that week, read the current notice before you go.'),
        ('Lakes', 'Lake Michigan forms the eastern border, and Door County and the Apostle Islands sit on the big lakes. Don’t plan to cross Lake Michigan beyond gliding distance without life vests and a plan.'),
        ('Weather and seasons', 'Summer and early fall are the best flying. Winters are cold and snowy, with lake-effect snow near Lake Superior and Lake Michigan.'),
    ],
    'AZ': [
        ('Airspace', 'Phoenix Sky Harbor sits under Class B airspace and Tucson has Class C. Scottsdale, Deer Valley and other relievers serve the Phoenix area.'),
        ('Grand Canyon', 'The Grand Canyon has a Special Flight Rules Area with flight-free zones, set corridors and minimum altitudes. Study it before you fly anywhere near the canyon.'),
        ('Density altitude', 'Northern Arizona is high: Sedona (KSEZ) sits at 4,830 ft and Flagstaff (KFLG) near 7,000 ft. Summer afternoons push density altitude far higher, so fly early and run your numbers.'),
        ('Weather and seasons', 'The summer monsoon, roughly July to September, brings afternoon thunderstorms, microbursts and blowing dust. Winter is the prime flying season in the low desert.'),
        ('Special-use airspace', 'Large restricted areas and military operations areas cover much of southern and western Arizona. Check the sectional and ask ATC whether they are active.'),
    ],
    'NY': [
        ('Airspace', 'The New York Class B covers JFK, LaGuardia and Newark. The Hudson River Special Flight Rules Area lets VFR pilots fly the river below the Class B on set procedures; the FAA recommends taking its online training first.'),
        ('Terrain', 'The Catskills and the Adirondacks bring higher ground and fewer airports upstate; the Finger Lakes and the Hudson Valley are gentler.'),
        ('Weather and seasons', 'Lake-effect snow and low clouds downwind of Lake Erie and Lake Ontario make Buffalo, Rochester and Syracuse tough in winter. Summer brings haze and thunderstorms; fall color upstate is a favorite time to go.'),
        ('Border', 'Niagara Falls and the St. Lawrence are on the Canadian border. Stay on the U.S. side unless you have filed for an international flight.'),
    ],
    'MI': [
        ('Airspace', 'Detroit Metro sits under Class B airspace; Grand Rapids, Lansing and Flint have Class C.'),
        ('Lakes', 'Michigan is surrounded by the Great Lakes, and fields like Mackinac Island and Drummond Island are reached across open water. Carry life vests and keep gliding distance to shore in mind.'),
        ('Weather and seasons', 'Lake-effect clouds and snow cover the west side of the state and the Upper Peninsula from late fall through winter. Summer is the season for the islands, with fog over cold water in spring and early summer.'),
        ('Distances', 'The Upper Peninsula is remote: airports and fuel are farther apart, so plan fuel stops before you go.'),
    ],
    'OR': [
        ('Airspace', 'There’s no Class B airspace in Oregon; Portland International has Class C, and Hillsboro, Troutdale and other fields serve the Portland area.'),
        ('Terrain', 'The Cascades split the state, with peaks above 10,000 ft (Mount Hood is 11,249 ft). The Coast Range separates the Willamette Valley from the coast. Crossing the mountains in cloud from fall to spring means icing.'),
        ('Weather and seasons', 'West of the Cascades, fall through spring is cloudy and wet; summer is dry and clear. The coast gets fog and strong winds. The Columbia River Gorge funnels strong winds and turbulence. East of the Cascades is drier, with high summer density altitude.'),
        ('Wildfire', 'Summer and early fall wildfires bring smoke and temporary flight restrictions; check NOTAMs.'),
    ],
    'SC': [
        ('Airspace', 'There’s no Class B airport in South Carolina, though Charlotte’s Class B reaches across the state line near Rock Hill. Charleston, Columbia, Greenville-Spartanburg and Myrtle Beach have Class C airspace. Charleston International shares its runways with Joint Base Charleston.'),
        ('Terrain', 'The Upstate rises into the Blue Ridge foothills around Greenville and Lake Keowee; Sassafras Mountain, the state’s highest point, is 3,553 ft. The Midlands and the Lowcountry coast are low and flat.'),
        ('Special-use airspace', 'Military operations areas and restricted areas lie around the Air Force, Army and Marine Corps bases in the Midlands and along the coast near Beaufort. Check them on the sectional and ask ATC about their status.'),
        ('Weather and seasons', 'Summers are hot and humid with afternoon thunderstorms; fly in the morning. Morning fog is common along the coast and the rivers. Hurricane season runs June to November. Spring and fall are the easiest flying.'),
    ],
    'VA': [
        ('Washington, D.C.', 'The Washington, D.C., Special Flight Rules Area and Flight Restricted Zone cover much of Northern Virginia. VFR flight within 60 nm of the DCA VOR requires the FAA’s special awareness training, and flying inside the SFRA needs a flight plan, a discrete code and ATC contact. Washington Dulles and Reagan National sit under Class B airspace.'),
        ('Airspace elsewhere', 'Norfolk, Richmond and Roanoke have Class C airspace.'),
        ('Terrain', 'The Blue Ridge and the Appalachian ridges run along the west of the state, with the Shenandoah Valley between them; Mount Rogers, the highest point, is 5,729 ft. Expect valley fog in the mornings and turbulence over the ridges on windy days.'),
        ('Special-use airspace', 'Restricted and warning areas lie around the Norfolk naval bases and the Army and Marine Corps bases. Rocket launches from Wallops Island, near Chincoteague, bring temporary flight restrictions; check NOTAMs.'),
        ('Weather and seasons', 'Summer brings haze and afternoon thunderstorms, winter brings icing in clouds over the mountains, and hurricane season runs June to November on the coast. Fall color along the Blue Ridge is a beautiful time to fly.'),
    ],
    'ME': [
        ('Airspace', 'There’s no Class B airspace in Maine; Portland and Bangor have Class C.'),
        ('Remote country', 'Northern and western Maine are mostly forest, with long distances between airports and few roads. Carry survival gear and file a flight plan. Many lakes have seaplane bases, and floatplanes share the water with boats in summer.'),
        ('Terrain', 'The western mountains and the Katahdin area rise well above the surrounding forest; Katahdin, the highest point, is 5,269 ft. The coast is low but rocky and indented.'),
        ('Weather and seasons', 'Summer brings coastal fog that can roll in quickly around Penobscot Bay and Mount Desert Island. Winters are long, with snow and icing. Summer and early fall are the main flying season.'),
        ('Special-use airspace', 'Large military operations areas cover parts of interior Maine. Check the sectional and ask ATC whether they are active.'),
    ],
    'MN': [
        ('Airspace', 'Minneapolis-St. Paul International sits under Class B airspace. St. Paul Downtown (KSTP), Flying Cloud and Anoka County are the usual reliever fields for the Twin Cities.'),
        ('Boundary Waters', 'An airspace reservation over the Boundary Waters Canoe Area Wilderness, near Grand Marais and the Gunflint Trail, bars flight below 4,000 ft MSL. It’s marked on the sectional; plan your route and altitude around it.'),
        ('Lakes', 'Minnesota has thousands of lakes and plenty of seaplane flying. Lake Superior is large and very cold; don’t plan to cross it beyond gliding distance without life vests and a plan.'),
        ('Weather and seasons', 'Summer brings thunderstorms, and fog forms along the North Shore of Lake Superior. Winters are long and cold, with snow and icing. Late spring to early fall is the main season.'),
    ],
    'CO': [
        ('Airspace', 'Denver International sits under Class B airspace; Centennial (KAPA) and Rocky Mountain Metropolitan (KBJC) are the usual reliever fields. Colorado Springs (KCOS, 6,187 ft) has Class C airspace.'),
        ('Mountain flying', 'Much of Colorado is serious mountain flying. Cross the ranges through the passes, at the right altitude, with an escape route. Strong winds aloft bring mountain wave, rotor and downdrafts on the lee side. A mountain flying course is worth taking before your first trip.'),
        ('Density altitude', 'The mountain airports are high: Telluride (KTEX) sits at 9,070 ft and Aspen (KASE) near 8,000 ft. Summer afternoons push density altitude far higher, so fly early, run your takeoff numbers and lean for best power.'),
        ('Weather and seasons', 'Summer afternoons bring thunderstorms over the mountains, often by midday. Winter brings snow, icing and strong winds. Several mountain airports have special procedures or local rules; read the Chart Supplement before you go.'),
    ],
    'WA': [
        ('Airspace', 'Seattle-Tacoma International sits under Class B airspace, with Boeing Field (KBFI) and other busy towered fields beneath it. Spokane has Class C airspace.'),
        ('Terrain', 'The Cascades split the state, crowned by Mount Rainier at 14,410 ft. The passes can close in cloud, and crossing in cloud from fall to spring means icing. The Olympic Mountains rise west of Puget Sound.'),
        ('Weather and seasons', 'West of the Cascades, fall through spring is cloudy and wet, with low clouds and drizzle; summer is dry and clear. East of the Cascades is sunnier and drier, with hot summers and high density altitude. Summer wildfire smoke can lower visibility statewide.'),
        ('Special-use airspace and the border', 'Restricted areas and military operations areas lie around the Navy and Army bases in western Washington and the training areas east of the Cascades. The San Juan Islands sit right on the Canadian border; stay on the U.S. side unless you’ve planned customs.'),
    ],
    'TN': [
        ('Airspace', 'Memphis sits under Class B airspace, and Nashville, Knoxville, Chattanooga and the Tri-Cities have Class C. John C. Tune (KJWN) is an easier way into Nashville.'),
        ('Terrain', 'The Great Smoky Mountains line the eastern border; Clingmans Dome, the state’s highest point, is 6,643 ft. The Cumberland Plateau crosses the middle of the state. Expect morning valley fog in the east.'),
        ('Special-use airspace', 'Restricted areas lie around Arnold Air Force Base, near Tullahoma, and Fort Campbell on the Kentucky line. Check them on the sectional and ask ATC whether they are active.'),
        ('Weather and seasons', 'Spring brings severe thunderstorms. Summers are hazy and humid with afternoon storms. Fall color in the Smokies is a beautiful, busy time to fly.'),
    ],
    'ON': [
        ('Airspace', 'Toronto Pearson sits in Class C airspace, which in Canada needs a clearance for VFR flight. Billy Bishop (CYTZ), on the Toronto Islands, has its own procedures and limited hours. Carry the current VFR Navigation Chart and the Toronto VFR Terminal Area chart.'),
        ('Customs and paperwork', 'From the U.S., land first at a Canadian airport of entry and report to CBSA through CANPASS. Canada doesn’t accept BasicMed or a sport pilot certificate. Each guide on this page has a both-ways border checklist.'),
        ('Uncontrolled airports', 'Many Canadian aerodromes have a mandatory frequency (MF) or an aerodrome traffic frequency (ATF) with set reporting points. Check the Canada Flight Supplement for each one before you go.'),
        ('Lakes and the north', 'Southern Ontario sits between the Great Lakes; plan crossings within gliding distance or carry life vests. Northern Ontario is remote, and Canada requires survival equipment over sparsely settled areas.'),
        ('Weather and seasons', 'Summer brings thunderstorms and lake breezes; winter brings lake-effect snow near Lake Huron and Georgian Bay, and icing. Summer and early fall are the main season.'),
    ],
    'BC': [
        ('Airspace', 'Vancouver International sits in Class C airspace, which in Canada needs a clearance for VFR flight. Floatplanes are busy around Vancouver Harbour and Victoria Harbour. Carry the current VFR Navigation Chart and the Vancouver VFR Terminal Area chart.'),
        ('Mountain flying', 'British Columbia is mountain flying almost everywhere: the Coast Mountains, the Columbia ranges and the Rockies. Follow the valleys, know your escape route, and watch for strong winds, turbulence and quickly lowering cloud in the passes.'),
        ('Customs and paperwork', 'From the U.S., land first at a Canadian airport of entry and report to CBSA through CANPASS. Canada doesn’t accept BasicMed or a sport pilot certificate. Each guide on this page has a both-ways border checklist.'),
        ('Weather and seasons', 'The coast is cloudy and wet from fall to spring, with morning fog in summer. The Okanagan is drier and hot in summer. Summer wildfire smoke can lower visibility across the interior. Canada requires survival equipment over sparsely settled areas.'),
    ],
    'BS': [
        ('Customs both ways', 'From the U.S., make your first landing at a Bahamas airport of entry. Coming home, file U.S. arrival eAPIS at least 60 minutes before takeoff, and before leaving the Bahamas, contact CBP at your first U.S. airport of entry and obtain permission to land. Our Flying to the Bahamas checklist has every step.'),
        ('The ADIZ', 'An Air Defense Identification Zone lies off the Florida coast. To cross it you need a flight plan, a working transponder and two-way radio; coming back VFR, get a discrete transponder code before you enter it.'),
        ('Over water', 'Every route to the islands crosses open water. Carry a life jacket for each person aboard; a life raft is recommended. Know your glide distance to land.'),
        ('Fuel', 'Many Bahamas airports have no fuel. Plan the round trip, or a fuel stop at an airport that sells it, and call ahead.'),
        ('Weather and seasons', 'Winter and spring are the main season, with occasional cold fronts. Summer brings afternoon thunderstorms, and hurricane season runs June to November.'),
    ],
    'MA': [
        ('Airspace', 'Boston Logan sits under Class B airspace. Hanscom Field (KBED) and Norwood are the usual reliever fields for the Boston area.'),
        ('The islands', 'Nantucket and Martha’s Vineyard are short flights over open water, and both get very busy on summer weekends. Carry life vests, know your glide distance to land, and expect traffic and a queue for parking.'),
        ('Weather and seasons', 'Sea fog often closes Nantucket, Martha’s Vineyard and Cape Cod, sometimes for hours, even on sunny summer days; have an alternate on the mainland. Winters bring nor’easters, snow and icing. Fall color in the Berkshires is a beautiful time to fly.'),
        ('Terrain and special-use airspace', 'The Berkshires in the west rise to Mount Greylock, the state’s highest point, at 3,491 ft. Restricted airspace lies over Joint Base Cape Cod on the upper Cape; check it on the sectional.'),
    ],
    'KY': [
        ('Airspace', 'Cincinnati/Northern Kentucky International, just south of the Ohio River, sits under Class B airspace. Louisville and Lexington have Class C.'),
        ('Terrain', 'Eastern Kentucky is Appalachian ridge country, rising to Black Mountain, the state’s highest point, at 4,145 ft, with few good places for a forced landing. The center and west are rolling and low.'),
        ('Special-use airspace', 'Restricted areas lie around Fort Knox, south of Louisville, and Fort Campbell on the Tennessee line. Check them on the sectional and ask ATC whether they are active. Big events such as the Kentucky Derby can bring temporary flight restrictions; check NOTAMs.'),
        ('Weather and seasons', 'Spring brings severe thunderstorms. Summers are hazy and humid with afternoon storms, and morning fog settles in the river valleys. Winter brings icing in clouds.'),
    ],
    'AR': [
        ('Airspace', 'There’s no Class B airspace in Arkansas; Little Rock has Class C. Northwest Arkansas National (KXNA) is the airline airport for Bentonville; smaller fields such as Bentonville (KVBT) are closer to town.'),
        ('Terrain', 'The Ozarks in the north and the Ouachitas in the west are wooded hills and ridges; Mount Magazine, the state’s highest point, is 2,753 ft. Expect morning fog in the river valleys. The east is flat Delta farmland.'),
        ('Special-use airspace', 'Military operations areas and restricted areas lie around Little Rock Air Force Base and Fort Chaffee, near Fort Smith. Check the sectional and ask ATC whether they are active.'),
        ('Weather and seasons', 'Spring brings severe thunderstorms and the occasional tornado. Summers are hot and humid with afternoon storms. Fall color in the Ozarks is a good time to fly.'),
    ],
    'AK': [
        ('Getting there', 'From the lower 48, flying your own plane to Alaska is an expedition, usually up the Alaska Highway through Canada, with Canadian customs both ways. Many visitors fly commercially and book local air taxis and flightseeing instead.'),
        ('Survival gear', 'Alaska law requires survival equipment aboard most private flights, and long distances between airports make it essential. File a flight plan and carry enough food, clothing and shelter to wait for rescue.'),
        ('Weather', 'Weather changes fast, especially in the mountain passes and along the coast. Use the FAA weather cameras to see conditions before you go, and have a way to turn back.'),
        ('Terrain and daylight', 'Mountains, glaciers and open water are everywhere. Daylight runs nearly around the clock in early summer and only a few hours in midwinter; plan around it. Ted Stevens Anchorage International has Class C airspace, and Merrill Field nearby is one of the busiest general aviation airports in the state.'),
    ],
    'AL': [
        ('Airspace', 'There’s no Class B airspace in Alabama; Birmingham, Huntsville, Mobile and Montgomery have Class C.'),
        ('Special-use airspace', 'The Army’s aviation training center near Enterprise and Dothan, in the southeast, has some of the busiest helicopter traffic in the country, and restricted areas surround Redstone Arsenal at Huntsville. Check the sectional, and ask ATC about traffic and active areas.'),
        ('Terrain', 'The north has the southern end of the Appalachians; Cheaha Mountain, the state’s highest point, is 2,413 ft. The south runs low and flat to the Gulf Coast.'),
        ('Weather and seasons', 'Spring brings severe thunderstorms and tornadoes. Summers are hot and humid with afternoon storms, and hurricane season runs June to November on the Gulf Coast. Fall and early spring are the easiest flying.'),
    ],
    'WV': [
        ('Terrain', 'West Virginia is almost entirely mountains, with few flat places for a forced landing; Spruce Knob, the highest point, is 4,863 ft. Plan higher altitudes, routes along the valleys and a careful look at minimum altitudes on the chart.'),
        ('Airports on ridges', 'Several airports sit on leveled ridgetops, including Charleston’s Yeager Airport (KCRW), which has Class C airspace. Expect drop-offs at the runway ends, and turbulence and wind shear on approach on windy days.'),
        ('Weather and seasons', 'Morning valley fog is common, especially in summer and fall, and often lasts into mid-morning. Winter brings icing in clouds and snow on the high ground. Fall color is spectacular.'),
        ('Nearby airspace', 'The eastern panhandle lies near the Washington, D.C., Special Flight Rules Area and Washington’s Class B airspace. Check both on routes east.'),
    ],
    'MD': [
        ('Washington, D.C.', 'The Washington, D.C., Special Flight Rules Area covers much of central Maryland, and the Flight Restricted Zone covers the area closest to Washington. VFR flight within 60 nm of the DCA VOR requires the FAA’s special awareness training, and flying inside the SFRA needs a flight plan, a discrete code and ATC contact. Baltimore/Washington International sits under Class B airspace.'),
        ('Camp David', 'Prohibited area P-40 surrounds Camp David in the Catoctin Mountains and can expand when the President is there. Check NOTAMs on any route across western Maryland.'),
        ('Special-use airspace', 'Restricted areas cover Aberdeen Proving Ground at the head of the Chesapeake and the Patuxent River naval air station in southern Maryland. Check them on the sectional and ask ATC whether they are active.'),
        ('Over water and weather', 'Crossing the Chesapeake Bay to the Eastern Shore means open water; climb to stay within gliding distance of land, or carry life vests. Summers bring haze and afternoon thunderstorms; winter brings icing. The western mountains around Deep Creek Lake get much more snow than the rest of the state.'),
    ],
    'IN': [
        ('Airspace', 'Indianapolis has Class C airspace, as do Fort Wayne, South Bend and Evansville. In the northwest corner, Chicago’s Class B airspace reaches over the state line near Gary.'),
        ('Special-use airspace', 'Restricted areas lie over the military training ranges in southern Indiana. Check the sectional and ask ATC whether they are active. Major races at the Indianapolis Motor Speedway bring temporary flight restrictions; check NOTAMs.'),
        ('Terrain', 'Most of Indiana is flat farmland with plenty of places to land. The south is hillier and wooded, around Bloomington, Brown County and French Lick.'),
        ('Weather and seasons', 'Spring brings severe thunderstorms and the occasional tornado. Summers are hot and humid with afternoon storms. Winter brings icing in clouds and lake-effect snow near Lake Michigan.'),
    ],
    'MO': [
        ('Airspace', 'Kansas City International and St. Louis Lambert each sit under Class B airspace. Downtown Kansas City (KMKC) and Spirit of St. Louis (KSUS) are easier ways into each city. Springfield has Class C airspace.'),
        ('Terrain', 'The Ozarks cover the south of the state with wooded hills, lakes and river valleys; Taum Sauk Mountain, the highest point, is 1,772 ft. Expect morning fog in the valleys. The north is rolling farmland.'),
        ('Special-use airspace', 'Restricted areas lie around Fort Leonard Wood, in the Ozarks, and military operations areas cover parts of the state. Check the sectional and ask ATC whether they are active.'),
        ('Weather and seasons', 'Spring brings severe thunderstorms and tornadoes. Summers are hot and humid with afternoon storms. Winter brings icing in clouds and the occasional ice storm.'),
    ],
}
