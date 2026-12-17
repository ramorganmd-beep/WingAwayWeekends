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
}
