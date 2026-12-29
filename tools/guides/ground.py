"""Add a "Getting into town" block to each guide's aviation section, under the FBO panel.

Usage: python3 tools/guides/ground.py docs/<guide>/index.html [...]

One short, scannable block per guide: crew car, rental car, rideshare, how far
town is, and whether a downtown weekend works without a rental car. Pilot perks
(fly-in discounts, pilot rates) appear only where confirmed. Every entry carries
the month it was checked and a reminder to call the FBO, because crew cars and
perks change often. Idempotent: the block sits between <!--wa-ground--> markers.
"""
import json
import urllib.parse
import re
import sys
from pathlib import Path

# guide folder -> facts. Keep each value short; the guide body has the detail.
GROUND = {
    'knoxville': {
        'fbo': 'Signature Knoxville',
        'crew': 'Listed by Signature; ask when you call ahead',
        'rental': 'At the FBO (Go Rentals) and in the terminal',
        'ride': 'Uber and Lyft; about 25 minutes downtown',
        'norental': 'Yes, for a downtown weekend: ride in, then walk Market Square and the Old City',
        'checked': 'Nov 2026',
    },
    'smoky-mountains': {
        'fbo': 'Gatlinburg-Pigeon Forge Airport',
        'crew': 'Recent pilot reports (2025–26) mention one for short trips; call ahead',
        'rental': 'Enterprise, picked up at the FBO; reserve by phone, as online booking isn’t offered',
        'ride': 'Limited; arrange a ride before you land',
        'town': 'About 30 minutes to Gatlinburg and the park entrance',
        'norental': 'No: plan on a rental car for the park and Gatlinburg',
        'checked': 'Nov 2026',
    },
    'san-luis-obispo': {
        'fbo': 'ACI Jet San Luis Obispo · 805-548-1330',
        'crew': 'Not confirmed; ask when you call ahead',
        'rental': 'Avis, Budget, Enterprise, Hertz and National at the airline terminal; the airport advises reserving ahead for evenings',
        'ride': 'Uber and Lyft serve the airport, but the airport warns drivers can be scarce in the evening',
        'town': 'About 10 minutes to downtown San Luis Obispo, 15 to Pismo Beach',
        'norental': 'Possible for a downtown weekend by rideshare; you’ll want a car for Pismo and wine country',
        'checked': 'Nov 2026',
    },
    'harris-ranch': {
        'fbo': 'Harris Ranch Airport · 559-935-0717, ext. 6444',
        'crew': 'None needed: the hotel and restaurants are a short walk from the tie-downs',
        'rental': 'None on the field',
        'town': 'Everything for an overnight stop is on the resort property',
        'norental': 'Yes: walk from the airplane to your room and dinner',
        'checked': 'Nov 2026',
    },
    'halter-ranch': {
        'fbo': 'Halter Ranch fly-in requests · 805-226-9455',
        'crew': 'None needed for a visit: the tasting room and restaurant are on the estate',
        'rental': 'None on the field; Paso Robles (KPRB) is 11 nm east',
        'town': 'Paso Robles is about 11 nm east; arrange a car or taxi ahead',
        'norental': 'Yes, for a fly-in lunch and tasting on the estate',
        'checked': 'Nov 2026',
    },
    'block-island': {
        'fbo': 'No FBO. Airport parking and safety brief on 122.85, or call 401-466-5511',
        'crew': 'None on the field (pilot report)',
        'rental': 'Not at the airport; rental cars, scooters and bikes are in town',
        'ride': 'Taxis are plentiful and meet the planes',
        'town': 'A pleasant 20-minute walk into town',
        'norental': 'Yes: walk or take a taxi into town, then rent bikes or a scooter',
        'checked': 'Nov 2026; pilot report from a Cirrus SR20 owner',
    },
    'lake-oconee': {
        'fbo': 'Spirit Aviation · 706-453-2715',
        'crew': 'Not confirmed; ask when you call ahead',
        'rental': 'Arrange through the FBO before you land',
        'ride': 'Rideshare is thin in rural Greene County; arrange a ride ahead',
        'town': 'About 20 to 25 minutes to the lake hotels; Madison about 25 minutes west',
        'norental': 'No: plan on a car for the lake, golf and Madison',
        'checked': 'Nov 2026',
    },
    'willamette-valley': {
        'fbo': 'Trimble Aviation · 971-901-2034',
        'crew': 'Not confirmed; ask when you call ahead',
        'rental': 'Enterprise is in McMinnville on Highway 99W; ask about pickup at the airport',
        'ride': 'Uber serves McMinnville; drivers can be few at the airport, so book ahead',
        'town': 'About 10 minutes to downtown McMinnville; the aerospace museum and its Aviator Café are next to the airport',
        'norental': 'Possible for the museum and downtown McMinnville; you’ll want a car or a wine-tour driver for the Dundee Hills',
        'checked': 'Nov 2026',
    },
    'canmore-banff': {
        'fbo': 'Springbank Aero Services · 403-247-8833; 100LL and Jet A-1',
        'crew': 'Not confirmed',
        'rental': 'Arrange a car to meet you at Springbank, or rent at Calgary International',
        'ride': 'Calgary taxis and rideshare serve Springbank',
        'town': 'About an hour to Canmore; 20 minutes more to Banff',
        'norental': 'No: plan on a car for the mountains',
        'checked': 'Dec 2026',
    },
    'drumheller': {
        'fbo': 'Drumheller Municipal Airport · 403-321-3124; self-serve 100LL 24/7',
        'crew': 'Reports differ; call ahead',
        'rental': 'Limited; arrange ahead',
        'ride': 'Call ahead for a taxi',
        'town': 'A few minutes to town; about 10 minutes to the Royal Tyrrell Museum',
        'norental': 'Possible for the museum and town; a car for the hoodoos and canyon',
        'checked': 'Dec 2026',
    },
    'st-johns': {
        'fbo': "St. John's International Airport · 709-758-8500; several FBOs, avgas not confirmed",
        'crew': 'Not confirmed',
        'rental': 'Enterprise, Avis, Budget, Alamo and National at the airport',
        'ride': 'Taxis at the terminal',
        'town': 'About 15 minutes to downtown',
        'norental': 'Yes for downtown with taxis; a car for Cape Spear and the boat tours',
        'checked': 'Dec 2026',
    },
    'gros-morne': {
        'fbo': 'Deer Lake Regional Airport · 709-635-3601; avgas not confirmed',
        'crew': 'Not confirmed',
        'rental': 'Enterprise, Budget, Avis, National and Hertz at the airport',
        'ride': 'Taxis are few; rent a car',
        'town': 'About 45 minutes to an hour to Rocky Harbour and Norris Point',
        'norental': 'No: plan on a car',
        'checked': 'Dec 2026',
    },
    'waskesiu': {
        'fbo': 'Transwest Air · 306-764-1404; 100LL and Jet A listed',
        'crew': 'Not confirmed',
        'rental': 'Enterprise and others in Prince Albert; arrange ahead',
        'ride': 'Taxis in Prince Albert',
        'town': 'About an hour north to Waskesiu',
        'norental': 'No: plan on a car',
        'checked': 'Dec 2026',
    },
    'moose-jaw': {
        'fbo': 'Moose Jaw Municipal (CJS4); fuel not confirmed',
        'crew': 'Not confirmed',
        'rental': 'Arrange ahead',
        'ride': 'Arrange a taxi ahead',
        'town': 'About 15 minutes to downtown',
        'norental': 'Possible with taxis; downtown is walkable',
        'checked': 'Dec 2026',
    },
    'churchill': {
        'fbo': 'Churchill Airport; avgas uncertain',
        'crew': 'Not confirmed',
        'rental': 'None needed',
        'ride': 'Hotel and tour pickups',
        'town': 'A few miles to town',
        'norental': 'Yes: tours provide transport; don’t walk outside town',
        'checked': 'Dec 2026',
    },
    'gimli': {
        'fbo': 'Gimli airport · 431-641-3050; self-serve 100LL listed',
        'crew': 'Not confirmed',
        'rental': 'Not needed',
        'ride': 'Taxi or hotel ride',
        'town': 'A few minutes to the harbour',
        'norental': 'Yes: the town is walkable',
        'checked': 'Dec 2026',
    },
    'okanagan': {
        'fbo': 'Penticton Regional · 250-770-4422; Executive Flight Centre, 100LL listed',
        'crew': 'Not confirmed',
        'rental': 'Budget at the airport; Enterprise in town',
        'ride': 'Taxis at the terminal',
        'town': 'About 10 minutes to downtown',
        'norental': 'Possible with taxis and a wine tour',
        'checked': 'Dec 2026',
    },
    'jekyll-island': {
        'fbo': 'Jekyll Island Airport · 912-635-9330; self-serve 100LL listed, confirm',
        'crew': 'Not confirmed',
        'rental': 'Not needed; golf carts for rent at the airport',
        'ride': 'Ask your hotel about a pickup',
        'town': 'About a mile to the Jekyll Island Club',
        'norental': 'Yes: golf cart from the airport, or bikes',
        'checked': 'Dec 2026',
    },
    'prince-edward-county': {
        'fbo': 'Tyendinaga Mohawk (CPU6); fuel disputed',
        'crew': 'Not confirmed',
        'rental': 'Arrange ahead, or rent in Belleville',
        'ride': 'Arrange ahead',
        'town': '30 to 40 minutes to Picton',
        'norental': 'No: plan on a car',
        'checked': 'Dec 2026',
    },
    'saint-john': {
        'fbo': 'Atlantic Flight Centre · 506-634-5565; 100LL self-serve, Jet A-1',
        'crew': 'Not confirmed',
        'rental': 'Budget, Avis, Alamo, National and Enterprise at the airport',
        'ride': 'Taxis at the terminal',
        'town': 'About 20 to 25 minutes to uptown Saint John; about 1 hr 15 min to St. Andrews',
        'norental': 'Possible for Saint John only; a car for St. Andrews',
        'checked': 'Dec 2026',
    },
    'magdalen-islands': {
        'fbo': 'Aéropro (airport operator) · 418-969-2180; Jet A-1 only, no avgas',
        'crew': 'Not confirmed',
        'rental': 'Agence de location des Îles (418-969-4000) and Leblanc (418-969-9006) at the airport',
        'ride': 'Limited taxis; book ahead',
        'town': 'About 15 minutes to Cap-aux-Meules',
        'norental': 'Not really: you’ll want a car or bikes',
        'checked': 'Dec 2026',
    },
    'oshkosh': {
        'fbo': 'Basler Flight Service · 920-236-7827; 100LL and Jet A',
        'crew': 'Courtesy transportation listed; ask when you call',
        'rental': 'Enterprise in Oshkosh (920-236-6777); ask about FBO pickup',
        'ride': 'Rideshare and taxis in town',
        'town': 'About 10 minutes to downtown; the EAA museum is on the airport’s west side',
        'norental': 'Yes, with the courtesy car or rideshare',
        'checked': 'Dec 2026',
    },
    'lakeland': {
        'fbo': 'Aero Center Lakeland · 863-644-4460; also Aero Center East · 863-647-3911',
        'crew': 'Not confirmed',
        'rental': 'Avis and Budget at the airport terminal',
        'ride': 'Rideshare',
        'town': 'About 15 minutes to downtown Lakeland',
        'norental': 'Yes, with rideshare for a downtown weekend',
        'checked': 'Dec 2026',
    },
    'halifax': {
        'fbo': 'Gateway Facilities · 902-873-1900; also Shell Aerocentre and PAL Aviation',
        'crew': 'Not confirmed',
        'rental': 'Major rental companies in the terminal',
        'ride': 'Taxis and airport shuttles',
        'town': 'About 30 to 35 minutes to downtown Halifax',
        'norental': 'Possible for downtown with a taxi; a car for Peggy’s Cove',
        'checked': 'Dec 2026',
    },
    'riding-mountain': {
        'fbo': 'Brandon Flight Centre · 204-728-7691; 100LL and Jet A-1',
        'crew': 'Not confirmed',
        'rental': 'Enterprise at Brandon airport (204-725-1300)',
        'ride': 'Not practical for the park',
        'town': 'About 1 hr 15 min to Wasagaming and Clear Lake',
        'norental': 'No: you need a car for the park',
        'checked': 'Dec 2026',
    },
    'saskatoon': {
        'fbo': 'Lockhart Aviation · 306-242-0088; also Kreos Aviation',
        'crew': 'Not confirmed',
        'rental': 'Several companies at the terminal',
        'ride': 'Taxis and rideshare',
        'town': 'About 10 minutes to downtown',
        'norental': 'Yes for downtown; a car for Wanuskewin',
        'checked': 'Dec 2026',
    },
    'whitehorse-dawson': {
        'fbo': 'Alkan Air at Whitehorse · 867-668-2107; Dawson fuel weekdays in summer',
        'crew': 'Not confirmed',
        'rental': 'Budget and Driving Force at Whitehorse airport; none found in Dawson',
        'ride': 'Taxis in Whitehorse; arrange a taxi in Dawson',
        'town': 'About 5 to 10 minutes to downtown Whitehorse; about 15 km from Dawson airport to town',
        'norental': 'In Dawson, yes: the town is walkable',
        'checked': 'Dec 2026',
    },
    'mammoth-lakes': {
        'fbo': 'Hot Creek Aviation · 760-924-9127; 100LL self-serve 24 hours',
        'crew': 'Not confirmed',
        'rental': 'Enterprise and National at the airport',
        'ride': 'Local shuttles; book ahead',
        'town': 'About 15 minutes to town',
        'norental': 'Not really: you’ll want a car',
        'checked': 'Dec 2026',
    },
    'pei': {
        'fbo': 'Charlottetown Airport Authority · 902-566-7997; avgas reported during daytime hours',
        'crew': 'Not confirmed',
        'rental': 'Avis, Budget, Enterprise, Hertz and National in the terminal',
        'ride': 'Taxis at the terminal',
        'town': 'About 10 minutes to downtown Charlottetown; 30 to 40 minutes to the north shore',
        'norental': 'Possible for downtown with taxis; a car for the beaches',
        'checked': 'Dec 2026',
    },
    'cape-breton': {
        'fbo': 'Celtic Air Services · 902-625-2206; 100LL listed',
        'crew': 'Not confirmed; ask Celtic Air Services',
        'rental': 'Ask Celtic Air Services, or Enterprise in Port Hawkesbury',
        'ride': 'Taxis are few; arrange ahead',
        'town': 'About an hour to Inverness and Cabot; an hour to Baddeck',
        'norental': 'No: plan on a car',
        'checked': 'Dec 2026',
    },
    'lunenburg': {
        'fbo': 'Liverpool South Shore Regional Airport · 902-354-5741; fuel not confirmed',
        'crew': 'Not confirmed',
        'rental': 'Arrange ahead; Enterprise near Bridgewater (Hebbville)',
        'ride': 'Arrange ahead; the airport is rural',
        'town': 'About 45 minutes to Lunenburg',
        'norental': 'No: plan on a car',
        'checked': 'Dec 2026',
    },
    'bay-of-fundy': {
        'fbo': 'Greater Moncton Roméo LeBlanc International Airport · 506-856-5444; avgas not confirmed',
        'crew': 'Not confirmed',
        'rental': 'Avis, Budget, Enterprise, Hertz, National and others in the terminal',
        'ride': 'Taxis at the terminal',
        'town': 'About 15 minutes to downtown Moncton; 35 minutes to Hopewell Rocks',
        'norental': 'No: plan on a car for the coast and the park',
        'checked': 'Dec 2026',
    },
    'vancouver': {
        'fbo': 'Boundary Bay Air Services · 866-946-2922; airport operator Alpha Aviation 604-946-5361 (PPR)',
        'crew': 'Not confirmed',
        'rental': 'Car rental listed at the terminal',
        'ride': 'Taxis at the terminal',
        'town': 'About 40 minutes north to downtown; floats can land in Coal Harbour downtown',
        'norental': 'Yes downtown: walk, SkyTrain and SeaBus; a car helps for the North Shore',
        'checked': 'Dec 2026',
    },
    'kenora': {
        'fbo': 'Kenora Airport Shell · 807-548-9907; airport 807-548-5377',
        'crew': 'Not confirmed',
        'rental': 'Enterprise, off-airport with pickup',
        'town': 'About 10 minutes to town and the harbourfront',
        'norental': 'Possible with taxis if you stay downtown; the harbour is walkable',
        'checked': 'Dec 2026',
    },
    'tofino': {
        'fbo': 'Tofino–Long Beach Airport · 250-725-3751; fuel listed (confirm)',
        'crew': 'Not confirmed',
        'rental': 'Budget at the airport',
        'ride': 'Taxis and shuttles such as Tiki Cab (250-266-1521)',
        'town': 'About 20 minutes north to Tofino; the beaches are along the way',
        'norental': 'Possible with taxis if you stay in town; a car makes the beaches easier',
        'checked': 'Dec 2026',
    },
    'mont-tremblant': {
        'fbo': 'Mont-Tremblant International Airport · 819-275-9099; prior permission 24 hours ahead',
        'crew': 'Not confirmed',
        'rental': 'Arrange ahead; Enterprise has offices in the area',
        'ride': 'Taxi Tremblant (819-808-8294); book ahead',
        'town': 'About 25 minutes to the pedestrian village',
        'norental': 'Yes, if you book a taxi or shuttle and stay in the village',
        'checked': 'Dec 2026',
    },
    'charlevoix': {
        'fbo': 'Charlevoix Airport · 418-489-2010; fuel not confirmed',
        'crew': 'Not confirmed',
        'rental': 'Location Voitures Charlevoix (418-999-7703); ask about meeting you',
        'ride': 'Arrange ahead; taxis are few',
        'town': 'About 15 minutes to La Malbaie and Le Manoir Richelieu',
        'norental': 'No: you’ll want a car for the region',
        'checked': 'Dec 2026',
    },
    'muskoka': {
        'fbo': 'Muskoka Airport · 705-687-2194',
        'crew': 'Not confirmed',
        'rental': 'Enterprise in Bracebridge; arrange delivery',
        'ride': 'Muskoka Taxi (705-687-2111)',
        'town': 'About 10 minutes to Gravenhurst; 30 to 45 minutes to the lake resorts',
        'norental': 'Possible for Gravenhurst with taxis; a car for the resorts',
        'checked': 'Dec 2026',
    },
    'treasure-cay': {
        'fbo': 'Treasure Cay airport · 242-365-8919; Bahamas Customs and Immigration on the field; Jet A listed, avgas uncertain',
        'crew': 'None',
        'rental': 'Cars and golf carts in Treasure Cay; golf carts on Green Turtle Cay',
        'ride': 'Taxis meet flights; the Green Turtle Cay Ferry (242-475-3841) leaves from a dock a few minutes north',
        'town': 'A short taxi ride to Treasure Cay Beach or the ferry dock',
        'norental': 'Yes: taxi, ferry and a golf cart',
        'checked': 'Dec 2026',
    },
    'andros': {
        'fbo': 'No FBO and no fuel; Bahamas Customs and Immigration at the airport · 242-368-2030',
        'crew': 'None',
        'rental': 'Limited; arrange through your lodge',
        'ride': 'Most lodges meet guests at the airport; taxis are few',
        'town': 'Small Hope Bay Lodge is a few miles north; Fresh Creek is close by',
        'norental': 'Yes, if your lodge picks you up',
        'checked': 'Dec 2026',
    },
    'long-island': {
        'fbo': 'Hawkline Aviation · 242-338-2006 (per AirNav; confirm); customs and fuel listed on the field',
        'crew': 'Not confirmed; ask Hawkline',
        'rental': 'Not confirmed: ask your hotel about a driver or rental car; traffic keeps left',
        'ride': 'Taxis are generally at the airport, per Stella Maris Resort',
        'town': 'Stella Maris Resort is about half a mile from the airport; Clarence Town and Dean’s Blue Hole are a long drive south',
        'norental': 'Possible at Stella Maris with taxis; a car or driver makes the island much easier',
        'checked': 'Dec 2026',
    },
    'columbia': {
        'fbo': 'Bald Eagle Aviation · 209-533-4616 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask Bald Eagle',
        'rental': 'AirNav lists a rental car and a courtesy car at the FBO; confirm when you call',
        'ride': 'Not confirmed; ask the FBO',
        'town': 'Columbia State Historic Park is about a mile from the airport; Sonora is about three miles south of the park',
        'norental': 'Possible with the FBO courtesy car; confirm ahead',
        'checked': 'Dec 2026',
    },
    'pensacola': {
        'fbo': 'Innisfree Jet Center · 850-436-4500; Pensacola Aviation Center · 850-434-0636',
        'crew': 'Not confirmed; ask the FBOs',
        'rental': 'Rental car counters are in the terminal at baggage claim (per the airport); ask the FBO about a courtesy car',
        'ride': 'Taxis and ride sharing serve the terminal; taxi rates are set by city ordinance',
        'town': 'The museum is on NAS Pensacola, reached through the West Gate; downtown Pensacola has Joe Patti’s Seafood',
        'norental': 'Not really: the museum is on a military base, so plan a car or taxi',
        'checked': 'Dec 2026',
    },
    'kalamazoo': {
        'fbo': 'Duncan Aviation · 269-343-2548 (per the airport; confirm)',
        'crew': 'Not confirmed; ask Duncan',
        'rental': 'Listings mention a courtesy car and a rental car at the FBO; confirm when you call',
        'ride': 'Not confirmed; ask the FBO about a shuttle, taxi or ride share',
        'town': 'The Air Zoo’s Flight Innovation Center is at 6151 Portage Rd, just south of the airport; downtown Kalamazoo is a few miles north',
        'norental': 'Not really: the Air Zoo is close but not walkable, so plan a car or shuttle',
        'checked': 'Dec 2026',
    },
    'cincinnati': {
        'fbo': 'ASRI / Waypoint Aviation · 513-740-8990; Signature Aviation · 513-871-8600 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBOs',
        'rental': 'Not confirmed; ask the FBOs about a rental or courtesy car',
        'ride': 'Not confirmed; ask the FBOs about a taxi or ride share',
        'town': 'Downtown Cincinnati is about three miles northwest of the field, per AirNav',
        'norental': 'Possible with a ride share; a car is easier for Union Terminal, the riverfront and Findlay Market',
        'checked': 'Dec 2026',
    },
    'ely': {
        'crew': 'None: there is no FBO',
        'rental': 'Not confirmed; ask your lodge or outfitter about a pickup',
        'ride': 'Not confirmed; arrange a ride before you land',
        'town': 'Ely is about four miles north of the airport',
        'norental': 'Not really: arrange a pickup, since we could not confirm a rental car or taxi',
        'checked': 'Dec 2026', 'nofbo': True,
        'nofbo_note': 'There is no FBO here: call the airport office above (attended 0800 to 1700; after hours 218-343-8774) before you go.',
    },
    'ogden': {
        'fbo': 'Avflight Ogden · 801-627-0040; Mountain Valley Aviation · 801-394-3400 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO about a courtesy car or rental car',
        'ride': 'Not confirmed; ask the FBO about a shuttle, taxi or ride share',
        'town': 'Downtown Ogden and Historic 25th Street are a few miles northeast; the Hill Aerospace Museum is by the Roy gate near I-15 exit 338, per listings',
        'norental': 'No: the museum, 25th Street and Ogden Valley are each a drive',
        'checked': 'Dec 2026',
    },
    'cedar-city': {
        'fbo': 'GateOne Cedar City (formerly Sphere One) · 435-586-4504 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO about a courtesy car or rental car',
        'ride': 'Not confirmed; ask the FBO about a taxi or ride share',
        'town': 'Downtown Cedar City is about 2 miles southeast of the airport; Cedar Breaks and Brian Head are about 40 minutes up the mountain, per Big Yellow Inn',
        'norental': 'No: Cedar Breaks and the other sights are drives, though downtown is walkable once you are there',
        'checked': 'Dec 2026',
    },
    'springfield-il': {
        'fbo': 'Stellar Aviation of Springfield · 217-523-5080 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO about a courtesy car or rental car',
        'ride': 'Not confirmed; ask the FBO about a taxi or ride share',
        'town': 'Downtown Springfield and the Lincoln sites are about 3 miles southeast of the airport',
        'norental': 'Not really: downtown sites are close together, but the airport is a few miles out',
        'checked': 'Dec 2026',
    },
    'alton-grafton': {
        'fbo': 'West Star Aviation · 618-259-3230 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO about a courtesy car or rental car',
        'ride': 'Not confirmed; ask the FBO about a taxi or ride share',
        'town': 'Alton is about 4 miles west of the airport; Grafton and Pere Marquette State Park are farther up the Great River Road',
        'norental': 'No: the eagle spots, Alton and Grafton are each a drive',
        'checked': 'Dec 2026',
    },
    'minden-carson': {
        'fbo': 'Hutt Aviation · 775-782-8277 · 8-5 daily, 24-hour call-out (ForeFlight, Dec 2026)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO about a courtesy car or rental car',
        'ride': 'Not confirmed; ask the FBO about a taxi or ride share',
        'town': 'Minden and Gardnerville are a few miles south of the field, Genoa is a few miles beyond, and Carson City is to the north; Lake Tahoe is roughly 20 minutes away per Carson Valley Inn',
        'norental': 'No: Genoa, Carson City and Tahoe are each a drive',
        'checked': 'Dec 2026',
    },
    'elko': {
        'fbo': 'Mountain West Aviation · 775-738-7123 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Enterprise 775-738-2899, Hertz 775-738-3147 and Avis 775-738-4426 per the Western Folklife Center (confirm)',
        'ride': 'Not confirmed',
        'town': 'Elko is about one mile east of the airport per AirNav, along Idaho St and I-80',
        'norental': 'No: the Trail Center and the Ruby Mountains are each a drive',
        'checked': 'Dec 2026',
    },
    'laramie': {
        'fbo': 'Cowboy Aviation · 307-742-4164 (per AirNav; confirm)',
        'crew': 'AirNav lists courtesy transportation; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'Downtown Laramie is about three miles east of the airport per AirNav',
        'norental': 'No: the prison and the mountains are each a drive',
        'checked': 'Dec 2026',
    },
    'cheyenne': {
        'fbo': 'Legend AeroServe · 307-634-7079 · 6 a.m.-10 p.m. daily (ForeFlight, Dec 2026)',
        'crew': 'Crew cars listed by the FBO; ask about availability',
        'rental': 'Hertz, Avis and Enterprise listed by the FBO',
        'ride': 'Not confirmed',
        'town': 'Downtown Cheyenne is a few miles south of the airport; AirNav lists the field one mile north of town',
        'norental': 'No: downtown and the museums are a drive from the field',
        'checked': 'Dec 2026',
    },
    'baton-rouge': {
        'fbo': 'Velocity BTR, Williams Jet Center and Signature Aviation (see the FBO cards)',
        'crew': 'Not confirmed; ask each FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about four miles north of downtown Baton Rouge per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'shreveport': {
        'fbo': 'Signature Aviation · 318-524-8461 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about four miles southwest of Shreveport per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'lake-charles': {
        'fbo': 'Freeman Jet Center · 337-478-7722 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles south of Lake Charles per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'new-iberia': {
        'fbo': 'Freeman Jet Center Acadiana · 337-367-1401 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about four miles northwest of New Iberia per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'houma': {
        'fbo': 'Apex Jet Center and Simon Aviation Services (see the FBO cards)',
        'crew': 'Not confirmed; ask each FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles southeast of Houma per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'vicksburg': {
        'fbo': 'Vicksburg Municipal FBO · 601-636-4925 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles south of Vicksburg per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'biloxi': {
        'fbo': 'Million Air Gulfport-Biloxi · 228-701-0400 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is in Gulfport, a drive west of Biloxi',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'tupelo': {
        'fbo': 'Tupelo Aviation · 662-823-4359 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles west of downtown Tupelo per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'mason-city': {
        'fbo': 'North Iowa Air Service · 641-424-9366 (per AirNav; directories disagree, confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles south of Mason City per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'cedar-rapids': {
        'fbo': 'Signature Flight Support · 319-366-1925 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles southwest of Cedar Rapids',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'sioux-city': {
        'fbo': 'Hawthorne Global Aviation Services · 712-258-6563 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about seven miles south of Sioux City per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'topeka': {
        'fbo': 'TOP Fuel Service · after-hours 785-234-2602 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles north of downtown Topeka per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'dodge-city': {
        'fbo': 'Crotts Aircraft Service · 620-227-3553 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles southeast of Dodge City per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'grand-island': {
        'fbo': 'Trego-Dugan Aviation · 308-382-5788 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles northwest of Grand Island per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'hutchinson': {
        'fbo': 'Wells Aircraft · 620-663-1546 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles north of Hutchinson per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'kearney': {
        'fbo': 'Kearney Flight Services · 308-234-4072 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles northwest of Kearney per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'north-platte': {
        'fbo': 'Trego-Dugan Aviation · 308-532-5864 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles northeast of North Platte per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'pierre': {
        'fbo': 'Mustang Aviation · 605-224-9000 · 4000 Airport Rd. · 0600-2200, 24 hr on call (per ForeFlight)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles east of Pierre per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'mitchell': {
        'fbo': 'Wright Brothers Aviation · attendant 605-996-1228 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles northwest of Mitchell per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'hot-springs-sd': {
        'fbo': 'Hot Springs Municipal Airport · 605-745-3555 (per AirNav; self-serve 100LL, confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is just north of Hot Springs per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'montpelier': {
        'fbo': 'Vermont Flying Service · 802-223-2221 (per VTrans; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles northwest of Montpelier per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'bennington': {
        'fbo': 'Vermont Airport Services · 802-442-5503 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles northwest of Bennington per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'rutland': {
        'fbo': 'Modern Aviation · 802-773-3348 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about four miles north of Rutland per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'grand-forks': {
        'fbo': 'Avflight Grand Forks · 844-383-5435 (per airport directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles northwest of Grand Forks per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'minot': {
        'fbo': 'Avflight Minot · 701-857-4738 (per Avflight and CBP listings; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles north of Minot per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'jamestown-nd': {
        'fbo': 'First Class Aviation · 701-952-1515 (per AirNav and directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles northeast of Jamestown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'morristown': {
        'fbo': 'Signature 973-292-1300 · Atlantic 973-401-1900 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles southeast of Morristown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'sussex-nj': {
        'fbo': 'Sussex Aviation · 973-702-1640 (FAA owner listing; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles east of Sussex per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'lambertville': {
        'fbo': 'FlightServ 609-583-4705 · Signature 609-771-9500 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about twelve miles from Lambertville; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'hartford': {
        'fbo': 'Hartford Jet Center · 860-548-9334 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is on the Connecticut River just south of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'danbury': {
        'fbo': 'Business Aircraft Center 203-748-7000 · Westconn 203-826-7893 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles northwest of Danbury per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'windsor-locks': {
        'fbo': 'Atlantic 860-627-3300 · Signature 860-623-4955 (per AirNav)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The museum is on the airport property per its address; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'hanover': {
        'fbo': 'Granite Air Center · 603-298-6555 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles south of Lebanon per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'keene': {
        'fbo': 'Monadnock Aviation · 603-357-7600 (per AirNav and the city; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles east of Keene per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'concord-nh': {
        'fbo': 'Concord Aviation Services · 603-229-1760 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles east of Concord per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'quonset-wickford': {
        'fbo': 'FlightLevel Aviation · 401-295-5020 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles north of Wickford per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'odessa-de': {
        'fbo': 'Summit Aviation · 302-449-1052 (listings differ; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about four miles south of Middletown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'worcester': {
        'fbo': 'Atlantic Aviation · 508-755-5870 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about four miles west of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'mobile': {
        'fbo': 'Signature Aviation · 251-433-2800 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles southwest of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'montgomery': {
        'fbo': 'Montgomery Aviation · 334-288-7334 (lease reportedly expiring; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about seven miles southwest of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'auburn': {
        'fbo': 'Auburn University Airport · 334-844-4597 (per the university; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles northeast of downtown Auburn per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'charleston-wv': {
        'fbo': 'Capital Jet Center · 304-346-9977 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles east of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'wheeling': {
        'fbo': 'Ohio County Aviation Center · 304-277-3499 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about eight miles east of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'frederick': {
        'fbo': 'Signature Aviation · 301-662-8156 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles east of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'cumberland-md': {
        'fbo': 'Potomac Highlands Airport Authority · 304-738-0002 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about seven miles south of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'port-clinton': {
        'fbo': 'Erie-Ottawa International Airport · 419-734-6297 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles southwest of Port Clinton per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'madison-in': {
        'fbo': 'City of Madison Aviation · 812-273-1914 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles north of downtown per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'hannibal': {
        'fbo': 'City of Hannibal · 573-406-3728 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles from downtown per directories; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'holmes-county': {
        'fbo': 'Holmes County Airport · 330-674-0674 (listings differ; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles west-southwest of Millersburg per directories; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'bartlesville': {
        'fbo': 'Phillips Aviation Services · 918-661-3121 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles northwest of downtown per directories; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'pawhuska': {
        'fbo': 'No staffed FBO; fuel listings conflict (confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is a short drive from town per directories; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'ponca-city': {
        'fbo': 'Fuel PNC · 580-767-0429 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles north of downtown per directories; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'carlsbad-nm': {
        'fbo': 'Chandler Aviation · 575-887-1500 (per AirNav and the city; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles southwest of Carlsbad per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'silver-city': {
        'fbo': 'Grant County Airport FBO · 575-388-4554 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about ten miles southeast of Silver City per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'las-cruces': {
        'fbo': 'Southwest Aviation · 575-524-8047 (listings differ; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about eight miles west of Las Cruces per AirNav; confirm',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'boise': {
        'fbo': 'Jackson Jet Center · 208-383-3300 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles south of Boise per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'idaho-falls': {
        'fbo': 'Aero Mark · 208-524-1202 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles northwest of Idaho Falls per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'livingston-mt': {
        'fbo': 'Yellowstone Air Service · 406-222-6504 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about five miles east of Livingston per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'helena': {
        'fbo': 'Skyservice Helena · 406-442-2190 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles northeast of Helena per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'great-falls': {
        'fbo': 'Great Falls Jet Center · 406-727-0663 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles southwest of Great Falls per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'rockford': {
        'fbo': 'Emery Air · 815-968-8287 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is south of Rockford; confirm the ride',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'kahului': {
        'fbo': 'Atlantic Aviation · 808-871-5572 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'Wailuku and Iao Valley are a short drive from the airport',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'sitka': {
        'fbo': 'Aero Services · 907-747-7222 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'Downtown is about a mile from the airport across a bridge per directories',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'skagway': {
        'fbo': 'Petro Marine Services (fuel) · 907-983-2259 (confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is beside town; arrange a ride ahead',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'vernal': {
        'fbo': 'Classic Aviation · 435-789-8494 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about a mile southeast of Vernal per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'carson-city': {
        'fbo': 'Stellar Aviation · 775-877-5099 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about three miles northeast of Carson City per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'casper': {
        'fbo': 'Aero Center · 307-233-8420 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about seven miles northwest of Casper per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'cabo-san-lucas': {
        'fbo': 'PrimeSky · +52 624 146 5111 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'Cabo San Lucas is about 30 to 50 minutes by road from the airport per travel guides; arrange a transfer ahead',
        'norental': 'Possibly: transfers and taxis are common in the resort area, but we did not verify; arrange a transfer ahead',
        'checked': 'Dec 2026',
    },
    'bristol-tn': {
        'fbo': 'Tri-City Aviation · 423-325-6261 (per directories; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'Bristol is a drive from the airport; confirm the ride',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'frankfort-ky': {
        'fbo': 'Capital City Airport FBO · 502-564-3714 (per the airport; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about a mile southwest of Frankfort per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'mena': {
        'fbo': 'Mena Air Center · 479-394-5800 (per AirNav; confirm)',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Not confirmed; ask the FBO',
        'ride': 'Not confirmed',
        'town': 'The airport is about two miles southeast of Mena per AirNav',
        'norental': 'No: plan on a rental car',
        'checked': 'Dec 2026',
    },
    'staniel-cay': {
        'fbo': 'No FBO, no fuel and no customs; call the Staniel Cay Yacht Club ahead (242-355-2024)',
        'crew': 'None',
        'rental': 'Golf carts, for example through Isles Inn (242-355-2007); boats for the cays',
        'ride': 'Ask your hotel to meet you; most places are a short walk or cart ride',
        'town': 'The village and yacht club are a few minutes from the strip',
        'norental': 'Yes: walk or take a golf cart; boats for everything else',
        'checked': 'Dec 2026',
    },
    'grand-bahama': {
        'fbo': 'Freeport Flight Centre · 242-350-4233; Bahamas Customs and Immigration on the field',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Hertz, Avis and local companies at or near the airport, such as Brad’s Car Rental (242-352-7930); traffic keeps left',
        'ride': 'Taxis meet flights',
        'town': 'About 15 minutes to Lucaya and Port Lucaya',
        'norental': 'Possible if you stay in Lucaya and use taxis; rent a car for the national park',
        'checked': 'Nov 2026',
    },
    'exumas': {
        'fbo': 'Odyssey Aviation · 242-702-0261; Bahamas Customs and Immigration on the field',
        'crew': 'Not confirmed; ask Odyssey Aviation',
        'rental': 'Rental cars at the airport, such as Out Island Car Rentals (242-826-9796); traffic keeps left',
        'ride': 'Taxis at the airport',
        'town': 'About 15 to 20 minutes south to George Town; water taxis to Stocking Island',
        'norental': 'Possible if you stay in George Town and use taxis and water taxis; a car makes the island easier',
        'checked': 'Nov 2026',
    },
    'harbour-island': {
        'fbo': 'White Crown Aviation · 242-335-1650; Bahamas Customs and Immigration on the field',
        'crew': 'None; you won’t need one',
        'rental': 'Golf carts on Harbour Island, such as Dunmore Rentals (242-557-7897)',
        'ride': 'Taxis meet flights for the short ride to the Three Island Dock',
        'town': 'A short taxi ride and a water taxi across to Dunmore Town',
        'norental': 'Yes: taxi, water taxi, then a golf cart or your feet',
        'checked': 'Nov 2026',
    },
    'marsh-harbour': {
        'fbo': 'Cherokee Aviation · 242-367-1900; Bahamas Customs and Immigration on the field',
        'crew': 'Not confirmed; ask Cherokee Aviation',
        'rental': 'Several rental car companies serve the airport, such as Abaco Cars (242-816-2277) or Rental Wheels (242-367-4643); traffic keeps left',
        'ride': 'Taxis at the airport',
        'town': 'About 10 minutes to the harbor; ferries to Hope Town leave from the Crossing Beach dock',
        'norental': 'Possible: taxi to the harbor and ferries to the cays; rent a car to explore Great Abaco',
        'checked': 'Nov 2026',
    },
    'bimini': {
        'fbo': 'No FBO and no fuel; Bahamas Customs and Immigration at the airport · 242-347-3101',
        'crew': 'None',
        'rental': 'No rental cars needed; golf carts in Alice Town, such as Green Carts (242-465-7157)',
        'ride': 'Taxis meet flights for the short ride to the ferry dock',
        'town': 'A short water-taxi ride across the channel to Alice Town on North Bimini',
        'norental': 'Yes: taxi, water taxi, then a golf cart or your feet',
        'checked': 'Nov 2026',
    },
    'cedar-key': {
        'fbo': 'No FBO, no fuel; the airport is unattended',
        'crew': 'None',
        'rental': 'Golf carts: Gulf Kart Company (352-543-5090) or Cedar Key Adventures (727-410-2112); ask about meeting you at the airport',
        'town': 'About a mile to downtown and Dock Street: a short cart ride or a 20-minute walk',
        'norental': 'Yes: a golf cart, bikes or your feet are all you need',
        'checked': 'Nov 2026',
    },
    'asheville': {
        'fbo': 'Signature Asheville',
        'crew': 'Listed by Signature; ask when you call ahead',
        'rental': 'On site at the FBO; a car service can be booked through the FBO',
        'ride': 'Uber and Lyft; about 20 minutes downtown',
        'norental': 'Yes, for a downtown weekend; you’ll want a car for the Blue Ridge Parkway or Biltmore',
        'checked': 'Nov 2026',
    },
    'chattanooga': {
        'fbo': 'Wilson Air Center',
        'crew': 'Listed, run through Go Rentals; one pilot reports a minimum age of 25',
        'rental': 'Through the FBO; arrange ahead',
        'ride': 'No rideshare pickup on the GA ramp; arrange a car or taxi ahead',
        'town': 'About 15 minutes downtown',
        'norental': 'Yes, for a downtown weekend: downtown is walkable and a free electric shuttle runs through it; you’ll want a car for Lookout Mountain',
        'checked': 'Nov 2026',
    },
    'charleston': {
        'fbo': 'Atlantic Aviation Charleston · 843-746-7600',
        'crew': 'Listed by Atlantic Aviation; ask when you call ahead',
        'rental': 'Go Rentals at the FBO; airline-terminal rental counters are a short ride away',
        'ride': 'Uber and Lyft; confirm the pickup point at the FBO entrance',
        'town': 'About 12 miles to the historic district, 20–30 minutes',
        'norental': 'Yes: ride in, then walk the peninsula',
        'checked': 'Nov 2026',
    },
    'savannah': {
        'fbo': 'Sheltair Savannah · 912-965-0095',
        'crew': 'Listed as complimentary; ask when you call ahead',
        'rental': 'Hertz at the FBO; pilots report cars brought planeside',
        'ride': 'Uber and Lyft serve the airport; confirm pickup at the FBO; taxi or car service as a fallback',
        'town': 'About 10 miles to the Historic District, 15–20 minutes',
        'norental': 'Yes: ride in, then walk the squares',
        'checked': 'Nov 2026',
    },
    'key-west': {
        'fbo': 'Signature Key West · 305-296-5439',
        'crew': 'Listed by Signature; ask when you call ahead',
        'rental': 'National and other providers through the FBO',
        'ride': 'Taxis; Signature lists local taxi and limo partners',
        'town': 'Old Town is about 10 minutes by taxi',
        'norental': 'Yes: walk or bike Old Town; parking is scarce',
        'checked': 'Nov 2026',
    },
    'nantucket': {
        'fbo': 'Nantucket Memorial Airport (town-run FBO, next to the terminal)',
        'crew': 'Not confirmed; ask when you call ahead',
        'rental': 'Available at the airport; book well ahead in summer',
        'ride': 'Taxis, plus Uber and Lyft; seasonal shuttle buses run from the airport',
        'town': 'About 3 miles to town',
        'norental': 'Yes: taxis and shuttles in, then bikes and walking',
        'checked': 'Nov 2026',
    },
    'bar-harbor': {
        'fbo': 'Modern Aviation · Bar Harbor · 207-667-5534',
        'crew': 'Not confirmed; ask when you call ahead',
        'rental': 'Hertz year-round and Enterprise (May–October) at counters in the terminal',
        'ride': 'The free Island Explorer bus runs from the airport to Mount Desert Island in summer (late June to mid-October); taxis otherwise',
        'town': 'About 20 minutes to downtown Bar Harbor',
        'norental': 'Possible in summer: the Island Explorer links the airport, town and park; otherwise rent a car',
        'checked': 'Nov 2026',
    },
    'jackson-hole': {
        'fbo': 'Jackson Hole Flight Services · 307-733-4767 · 0600-2130 daily, no services after hours (ForeFlight, Dec 2026)',
        'crew': 'Not confirmed; ask when you call ahead',
        'rental': 'Avis, Budget, Enterprise, Hertz and National on site at the airport',
        'ride': 'Uber and Lyft run but can be scarce in peak season; taxis and shuttles too',
        'town': 'About 9–10 miles to the town of Jackson, roughly 20 minutes',
        'norental': 'No: plan on a rental car for the park',
        'checked': 'Nov 2026',
    },
    'sedona': {
        'fbo': 'Red Rock Aviation · 928-282-1046',
        'crew': 'None, according to the airport',
        'rental': 'Sedona Car Rentals on the field rents by the hour when cars are available; call ahead. Hertz and Enterprise may deliver',
        'ride': 'Taxi or shuttle; arrange before you land',
        'town': 'The airport sits on a mesa above town, a few minutes’ drive to West Sedona and Uptown',
        'norental': 'No: plan on a car for the trailheads',
        'checked': 'Nov 2026',
    },
    'santa-barbara': {
        'fbo': 'Signature Santa Barbara · 805-967-5608',
        'crew': 'Not confirmed; ask when you call ahead',
        'rental': 'Enterprise and National through Signature; most major companies at the terminal. Atlantic Aviation is the other FBO',
        'ride': 'Uber and Lyft; about 15 minutes to downtown',
        'town': 'About 8 miles to downtown and State Street',
        'norental': 'Yes, for a downtown weekend: ride in, then walk State Street and the waterfront; you’ll want a car for wine country',
        'checked': 'Nov 2026',
    },
}

GROUND['mackinac'] = {
    'crew': 'None: there is no FBO, and cars are not allowed on the island',
    'rental': 'None: no cars on Mackinac Island',
    'town': 'Horse-drawn taxi from the airport into town; arrange it ahead of time',
    'norental': 'Yes: horses, bikes and walking',
    'checked': 'Nov 2026', 'nocars': True,
}

GROUND['ocracoke'] = {
    'crew': 'None: there is no FBO',
    'rental': 'No rental cars on the island; rent a golf cart or bikes in the village',
    'town': 'About a mile to the village; arrange a golf-cart or bike pickup at the airstrip with your rental company',
    'norental': 'Yes: golf carts, bikes and walking',
    'checked': 'Dec 2026', 'nofbo': True,
}
GROUND['put-in-bay'] = {
    'crew': 'None: there is no FBO',
    'rental': 'No rental cars; golf carts rent at the airport (Erie Island Carts)',
    'town': 'Drive a golf cart or take a taxi into downtown',
    'norental': 'Yes: golf carts and bikes cover the island',
    'checked': 'Dec 2026', 'nofbo': True,
}
GROUND['stowe'] = {
    'crew': 'None listed: there is no full-service FBO',
    'rental': 'None at the airport; ask your hotel or a rental company about delivery, or fly into Burlington (KBTV) for rental counters',
    'ride': 'Uber lists service in Stowe, but drivers can be few; book a taxi or hotel pickup ahead',
    'town': 'About 8 miles to Stowe village',
    'norental': 'No: plan on a car for the village and the mountain',
    'checked': 'Dec 2026', 'nofbo': True,
}
GROUND['hermann'] = {
    'crew': 'None: the airport is unattended, with no FBO',
    'rental': 'None at the airport; arrange a ride with your inn or a local service before you go',
    'ride': 'Uber lists service in Hermann, but drivers can be few; book a ride ahead',
    'town': 'A few minutes to downtown',
    'norental': 'Possible: downtown is walkable; arrange rides to the outlying wineries',
    'checked': 'Dec 2026', 'nofbo': True,
}
GROUND['hana'] = {
    'crew': 'None: there is no FBO',
    'rental': 'Not at the airport, and cars in Hana are limited; ask your hotel before you go',
    'town': 'A few miles to Hana town; the resort can arrange a pickup',
    'norental': 'Possible with a resort pickup; a car helps for Kipahulu and Waianapanapa',
    'checked': 'Dec 2026', 'nofbo': True,
}
GROUND['catalina-island'] = {
    'crew': 'None: there is no FBO',
    'rental': 'No rental cars; golf carts rent in Avalon',
    'town': 'A shuttle or tour runs about 10 miles of mountain road to Avalon; book ahead',
    'norental': 'Yes: take the shuttle, then walk or rent a golf cart in Avalon',
    'checked': 'Dec 2026', 'nofbo': True,
    'nofbo_note': 'There is no FBO here: call the airport office above (open 8 a.m. to 5 p.m.) before you go.',
}
GROUND['molokai'] = {
    'crew': 'None: there is no FBO',
    'rental': 'Rental cars at the airport terminal; cars on Molokai are limited, so reserve ahead',
    'town': 'About 15 minutes to Kaunakakai',
    'norental': 'No: plan on a rental car',
    'checked': 'Dec 2026', 'nofbo': True,
}
GROUND['mountain-view-ar'] = {
    'crew': 'None listed: the airport is unattended',
    'rental': 'None at the airport; ask your lodging about a ride',
    'town': 'Close to town and the Ozark Folk Center',
    'norental': 'Possible in town; a car helps for the caverns and the river',
    'checked': 'Dec 2026', 'nofbo': True,
    'nofbo_note': 'No staffed FBO is listed: call the city airport contact above before you go.',
}
for _k in ('harris-ranch', 'block-island', 'cedar-key', 'staniel-cay', 'mackinac'):
    GROUND[_k]['nofbo'] = True

ROWS = [('crew', 'Crew car'), ('rental', 'Rental car'), ('ride', 'Rideshare'), ('town', 'Into town'),
        ('norental', 'No rental car needed?'), ('perks', 'Pilot perks')]
MARK = re.compile(r'<!--wa-ground-->.*?<!--/wa-ground-->', re.S)
STYLE = ('<style>.wa-ground{margin:16px 0 12px;padding:14px 18px;background:#fff;border:1px solid #dbe3e9;'
         'border-left:4px solid #efbd70;border-radius:3px;font-size:.95rem}.wa-ground h3{margin:0 0 8px;font-size:1rem;'
         'color:#102d40}.wa-ground dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 14px;margin:0}'
         '.wa-ground dt{font-weight:700;color:#102d40}.wa-ground dd{margin:0;color:#33475a}.wa-ground p{margin:8px 0 0;'
         'font-size:.85rem;color:#647784}@media(max-width:560px){.wa-ground dl{grid-template-columns:1fr}'
         '.wa-ground dd{margin-bottom:6px}}</style>')


# Seaplane batch (Dec 6, 2026): hand-checked from FAA data, the airports and the listings named in each guide.
GROUND.update({
    'winter-haven': {
        'fbo': 'City of Winter Haven FBO · 863-845-0748; 7 a.m.–7 p.m., self-serve fuel 24 hours',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Ask the FBO about delivery from a local rental office',
        'ride': 'Rideshare works for a LEGOLAND weekend',
        'town': 'About 15 minutes to LEGOLAND',
        'norental': 'Likely: stay at the park and use rideshare',
        'checked': 'Dec 2026',
    },
    'daytona-beach': {
        'fbo': 'Sheltair Daytona Beach · 386-255-0471',
        'crew': 'Listed by directories; ask the FBO',
        'rental': 'Airline-airport rental counters; ask the FBO about delivery',
        'ride': 'Rideshare is widely available',
        'town': 'About 5 miles to the beach hotels',
        'norental': 'Possible with rideshare; a car helps for Ponce Inlet and the beach',
        'checked': 'Dec 2026',
    },
    'west-yellowstone': {
        'fbo': 'Yellowstone Airport FBO · 406-646-7359; open about May to October',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Avis and Budget have seasonal counters at the airport; reserve early',
        'town': 'A few minutes to West Yellowstone; Old Faithful is about 30 miles',
        'norental': 'No: plan on a car for the park',
        'checked': 'Dec 2026',
    },
    'voyageurs': {
        'fbo': 'Einarson Flying Service · 218-283-4461; customs on the field',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Arrange ahead; ask the FBO',
        'town': 'Minutes to International Falls; about 12 miles to the Rainy Lake Visitor Center',
        'norental': 'No: plan on a car to reach the lake, then boats',
        'checked': 'Dec 2026',
    },
    'katahdin': {
        'fbo': 'Millinocket Municipal (town) · 207-723-6649; fuel 24 hours by credit card',
        'crew': 'Not confirmed; ask the airport',
        'rental': 'None listed at the airport; arrange a car or a lodge pickup ahead',
        'town': 'About a mile to downtown Millinocket; Baxter’s south gate is about 18 miles',
        'norental': 'No: plan on a car or a lodge pickup',
        'checked': 'Dec 2026',
    },
    'sault-ste-marie': {
        'fbo': 'Sanderson Field FBO · 906-635-0252; self-serve fuel 24 hours',
        'crew': 'Listed by directories; ask the FBO',
        'rental': 'Ask the FBO to arrange one',
        'town': 'A few minutes to downtown and the locks',
        'norental': 'Possible with a crew car; the locks and downtown are close together',
        'checked': 'Dec 2026',
    },
    'port-angeles': {
        'fbo': 'Citizen Air (formerly Rite Bros. Aviation) · 360-452-6226',
        'crew': 'Not confirmed; ask the FBO',
        'rental': 'Ask the FBO about a rental in town',
        'town': 'About 3 miles to downtown and the harbor',
        'norental': 'No: plan on a car for the national park',
        'checked': 'Dec 2026',
    },
    'florence-oregon': {
        'fbo': 'Florence Municipal (city) · 541-997-3437; self-serve fuel',
        'crew': 'A volunteer-run courtesy car is reported; call ahead',
        'rental': 'None listed at the airport',
        'town': 'About a mile to Old Town: an easy walk',
        'norental': 'Possible: walk to Old Town; a car helps for the dunes and Sea Lion Caves',
        'checked': 'Dec 2026',
    },
})



# Carolinas & Florida batch (Dec 11, 2026): hand-checked from FAA data, AirNav and the listings named in each guide.
GROUND.update({
    'new-bern': {
        'fbo': 'Tidewater Air Services · 252-633-1400; 100LL and Jet A',
        'crew': 'Not confirmed',
        'rental': 'Hertz at the terminal (252-200-0471)',
        'ride': 'Taxis and ride services',
        'town': 'About 10 minutes to downtown',
        'norental': 'Possible: take a taxi and stay downtown; everything is walkable',
        'checked': 'Dec 2026',
    },
    'edenton': {
        'fbo': 'Northeastern Regional Airport · 252-333-6665; 100LL and Jet A',
        'crew': 'Not confirmed; ask the airport',
        'rental': 'Enterprise in Elizabeth City (252-334-1601), about 40 minutes away',
        'ride': 'Ask your inn about a pickup',
        'town': 'About 3 miles to downtown',
        'norental': 'Yes once you are in town; arrange the ride from the airport first',
        'checked': 'Dec 2026',
    },
    'blowing-rock': {
        'fbo': 'Wilkes County Airport · 336-696-2000; 100LL and Jet A',
        'crew': 'Not confirmed',
        'rental': 'Enterprise in Wilkesboro (336-838-2285); call about pickup',
        'town': 'About 50 minutes up the mountain to Blowing Rock',
        'norental': 'No: you need a car for the drive and the Parkway',
        'checked': 'Dec 2026',
    },
    'apalachicola': {
        'fbo': 'Centric Aviation · 850-290-8282; 100LL and Jet A',
        'crew': 'Not confirmed',
        'rental': 'Quest Car Rental at the FBO (850-290-8282)',
        'town': 'About 5 minutes to downtown; 25 minutes to St. George Island',
        'norental': 'Possible downtown, but a car is needed for the island',
        'checked': 'Dec 2026',
    },
    'sebring': {
        'fbo': 'Sebring Flight Center · 863-314-1305; 100LL, Jet A and UL94',
        'crew': 'Not confirmed',
        'rental': 'Enterprise in Sebring (863-385-6969); ask the FBO',
        'town': 'Runway Cafe on the field; the raceway next door; about 15 minutes to downtown',
        'norental': 'Possible for a raceway weekend; a car is needed for town and the park',
        'checked': 'Dec 2026',
    },
})


# Canada batch (Dec 11, 2026): from the Canada Flight Supplement, SkyVector and the listings named in each guide.
GROUND.update({
    'montreal': {
        'fbo': 'H-18 FBO · 450-468-4400; LUX FBO 514-312-1885',
        'crew': 'Not confirmed',
        'rental': 'Car rental listed at the airport; Enterprise in St-Hubert (579-274-1004)',
        'ride': 'Taxis at the airport',
        'town': 'About 20–30 minutes to Old Montreal',
        'norental': 'Yes downtown: walk, Métro and taxis',
        'checked': 'Dec 2026',
    },
    'ottawa': {
        'fbo': 'Ottawa Flying Club · 613-523-2142; Skyservice 613-739-3776',
        'crew': 'Not confirmed',
        'rental': 'Car rental at the terminal',
        'ride': 'Taxis at the terminal',
        'town': 'About 20 minutes to downtown (10 from Rockcliffe)',
        'norental': 'Yes: downtown and the museums are walkable',
        'checked': 'Dec 2026',
    },
    'toronto': {
        'fbo': 'Stolport FBO · 416-203-1144; Porter FBO 416-203-2424',
        'crew': 'Not needed',
        'rental': 'Car rental listed in the terminal',
        'ride': 'Pedestrian tunnel or ferry, then streetcar or taxi',
        'town': 'About 10 minutes to downtown hotels',
        'norental': 'Yes: walk, subway and streetcars',
        'checked': 'Dec 2026',
    },
    'stratford': {
        'fbo': 'Stratford Air Services · 519-271-4881',
        'crew': 'Not confirmed',
        'rental': 'Enterprise in Stratford (519-275-3800)',
        'ride': 'Stratford City Cabs (519-272-2222)',
        'town': 'About 2 miles to downtown and the theatres',
        'norental': 'Yes: take a cab to town and walk',
        'checked': 'Dec 2026',
    },
})

GROUND.update({
    'pembroke': {
        'fbo': 'Pembroke & Area Airport · 855-539-3019; 100LL and Jet A-1, limited hours',
        'crew': 'Not confirmed',
        'rental': 'Enterprise in Pembroke (613-635-7368); ask about airport delivery',
        'ride': 'Local taxi in Pembroke; book ahead',
        'town': 'About 10 minutes to Pembroke; 40 minutes to the rafting resorts',
        'norental': 'Not really: you’ll want a car for the river',
        'checked': 'Dec 2026',
    },
    'calgary-kananaskis': {
        'fbo': 'Springbank Aero Services · 403-247-8833; 100LL and Jet A-1',
        'crew': 'Not confirmed',
        'rental': 'Arrange a car to meet you, or Enterprise in west Calgary or Cochrane',
        'ride': 'Calgary taxis and rideshare serve Springbank',
        'town': 'About 30 minutes to downtown Calgary; an hour to Kananaskis',
        'norental': 'Only for a city stay; plan on a car for the mountains',
        'checked': 'Dec 2026',
    },
    'jasper': {
        'fbo': 'Unstaffed; Jet A-1 from a private supplier (1-888-778-8765); no 100LL listed',
        'crew': 'None',
        'rental': 'None confirmed at the field; Avis and National in Jasper',
        'ride': 'Book a taxi ahead: MM Taxi (Jasper) or Lady D Taxi (Hinton)',
        'town': 'About an hour to Jasper; 10 minutes to Hinton',
        'norental': 'Taxi to Jasper, then rent in town',
        'checked': 'Dec 2026',
    },
    'revelstoke': {
        'fbo': 'Columbia-Shuswap Regional District · 250-837-7007; 100LL and Jet A-1',
        'crew': 'Not confirmed',
        'rental': 'Listed in the terminal; RevyCar in town (1-888-587-1772)',
        'ride': 'Johnnie’s Taxi, 250-837-3000',
        'town': 'About 5 minutes to downtown',
        'norental': 'Possible: taxis and a walkable downtown',
        'checked': 'Dec 2026',
    },
    'kelowna': {
        'fbo': 'Executive Flight Centre · 250-765-8155; 100LL and Jet A',
        'crew': 'Not confirmed',
        'rental': 'Enterprise, Budget and others at the terminal',
        'ride': 'Taxis and rideshare at the terminal',
        'town': 'About 20 to 25 minutes to downtown',
        'norental': 'Downtown, yes; for wineries, take a tour or a car',
        'checked': 'Dec 2026',
    },
    'radium-hot-springs': {
        'fbo': 'Columbia Valley Airport Society · 250-345-2121; self-serve 100LL and Jet A',
        'crew': 'Not confirmed',
        'rental': 'None confirmed nearby; Cranbrook is about 90 minutes',
        'ride': 'Valley Vibes Shuttle, 250-342-5301; ask the resort about pickup',
        'town': 'A few minutes to Fairmont Hot Springs Resort; 30 to Radium',
        'norental': 'Yes, if you stay at the resort',
        'checked': 'Dec 2026',
    },
    'maniwaki': {
        'fbo': 'Maniwaki Airport (Régie intermunicipale) · 819-441-4567; 100LL and Jet A-1 listed',
        'crew': 'Not confirmed',
        'rental': 'None confirmed in town; ask your hotel or the airport',
        'ride': 'No local taxi found; arrange a hotel pickup',
        'town': 'About 15 minutes north to Maniwaki',
        'norental': 'Only with a pickup arranged; a car helps for the lakes',
        'checked': 'Dec 2026',
    },
})

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def block(g, slug=''):
    rows = ''.join(f'<dt>{label}</dt><dd>{esc(g[k])}</dd>' for k, label in ROWS if g.get(k))
    return ('<!--wa-ground-->' + STYLE + '<div class="wa-ground" aria-label="Getting into town"><h3>Getting into town</h3>'
            f'<dl>{rows}</dl>'
            + (f'<p>Checked {esc(g["checked"])}. No cars on the island: plan on the taxi, bikes and your own two feet. '
               if g.get('nocars') else
               f'<p>Checked {esc(g["checked"])}. {esc(g.get("nofbo_note", "There is no FBO here: call the airport contact above before you go."))} '
               if g.get('nofbo') else
               f'<p>Checked {esc(g["checked"])}. Crew cars and pilot perks change often: call the FBO before you go. '
               '<a href="../rental-cars/">How to have a rental car waiting at the FBO</a> · ')
            + report(slug) + '</p>'
            '</div><!--/wa-ground-->')


_DEST = None


def report(slug):
    """'Flown here? Send a pilot report' mailto, with the guide and airport in the subject and short prompts in the body."""
    global _DEST
    if _DEST is None:
        t = (Path(__file__).resolve().parents[2] / 'docs/destinations.js').read_text()
        _DEST = {d['guide'].strip('/'): d for d in json.loads(t[t.index('['):t.rindex(']') + 1]) if d.get('guide')}
    d = _DEST.get(slug, {})
    where = f"{d['name']} ({d['airport']})" if d else 'this guide'
    body = ('Thanks for helping other pilots. Answer what you can:\n\n'
            'When you flew in:\nFuel (type, self-serve or full-service, price):\nFBO and crew car:\n'
            'Getting to town (walk, taxi, Uber/Lyft, rentals):\nLanding or parking fees:\nTips for other pilots:\n\n'
            'Your name and airplane (optional). May we credit you by name? Yes / No\n')
    href = 'mailto:hello@wingawayweekends.com?' + urllib.parse.urlencode({'subject': 'Pilot report: ' + where, 'body': body}, quote_via=urllib.parse.quote)
    return f'Flown here? <a href="{esc(href)}">Send a pilot report</a>.'


NEEDS_CAR = re.compile(r'rental|\bcar\b', re.I)
NO_CAR = re.compile(r'walk|shuttle|rideshare|\bride\b|pickup|transfer|uber|lyft|taxi|trolley|bike|golf cart|boat|ferry|van|tram|resort', re.I)


RIDES = json.load(open(Path(__file__).with_name('rideshare.json')))['guides']


def rideshare(slug):
    r = RIDES.get(slug)
    if not r:
        return ''
    who = 'Uber and Lyft both list' if r['uber'] and r['lyft'] else ('Uber lists' if r['uber'] else 'Lyft lists')
    return f"{who} service in {r['town']}; drivers can be few near a small airport, so ask the FBO"


def auto_block(s, slug=''):
    """A plainer box for guides without hand-checked details, built from what the guide already says."""
    m = re.search(r'<div class="fbo"><div><strong>([^<]+)</strong>.*?</div>(?:<a href="(tel:[^"]+)">([^<]+)</a>)?', s, re.S)
    t = re.search(r'data-transport="([^"]+)"', s) or re.search(r'WEEKEND STYLE</span><strong[^>]*>[^<]*<small>· ([^<]+)</small>', s)
    if not m or not t:
        return ''
    fbo = m.group(1) + (f' · <a href="{m.group(2)}">{m.group(3)}</a>' if m.group(2) else '')
    way = t.group(1)
    plain = re.sub(r'crew car|courtesy car', '', way, flags=re.I)
    if NEEDS_CAR.search(plain) and (not NO_CAR.search(plain) or re.match(r'(rental )?car( and| \+)', plain, re.I)):
        norental = 'No: plan on a rental car'
    elif not NEEDS_CAR.search(plain):
        norental = 'Likely: ' + way[0].lower() + way[1:]
    else:
        norental = ''
    rows = [('Crew car', 'Ask when you call the FBO ahead'),
            ('Rental car', 'Ask the FBO which companies deliver there, and about any delivery fee'),
            ('Rideshare', rideshare(slug))]
    dl = ''.join(f'<dt>{k}</dt><dd>{esc(v)}</dd>' for k, v in rows if v)
    return ('<!--wa-ground-->' + STYLE + '<div class="wa-ground" aria-label="Getting into town"><h3>Getting into town</h3>'
            f'<dl>{dl}</dl>'
            '<p>Crew cars change often: call the FBO before you go. '
            '<a href="../rental-cars/">How to have a rental car waiting at the FBO</a> · ' + report(slug) + '</p>'
            '</div><!--/wa-ground-->')


def main(paths):
    n = 0
    for p in map(Path, paths):
        key = p.parent.name
        s = MARK.sub('', p.read_text())
        i = s.find('<section id="flight"')
        if i < 0 or 'data-dest=' not in s:
            continue
        j = s.index('</section>', i)
        k = s.find('<div class="arrival-main">', i, j)
        if k < 0:
            print('ground: skipped (no aviation section):', p)
            continue
        b = block(GROUND[key], key) if key in GROUND else auto_block(s, key)
        if not b:
            print('ground: skipped (no FBO or transport found):', p)
            continue
        # after the last FBO card in the aviation section (before its notes)
        nt = s.find('<p class="note">', k, j)
        end = s.find('</div><aside>', k, j)
        at = nt if nt >= 0 else (end if end >= 0 else j)
        s = s[:at] + b + s[at:]
        p.write_text(s)
        n += 1
    print(f'ground: {n} guides')


if __name__ == '__main__':
    main(sys.argv[1:])

