"""Add a "Dogs welcome" note to stay cards whose hotel's own website confirms it.

Usage: python3 tools/guides/pets.py docs/<slug>/index.html [...]
Idempotent (replaces the wa-pet spans). Only hotels in PETS get a note; the homepage
"Bringing the dog" switch uses destinations.js "pets": true, set for these guides.
Each note was checked on the hotel's own pet page or FAQ on the date in CHECKED.
"""
import re, sys
from pathlib import Path
CHECKED = 'Nov 2026'
PETS = {
    'charleston': {
        'The Ansonborough': 'Dogs welcome; optional pet package.',
        'Wentworth Mansion': 'Dogs welcome in limited rooms, $40 a day; book through the concierge.',
        'The Vendue': 'Dogs welcome, one-time pet fee.',
        'The Charleston Place': 'Pets welcome, up to two; tell reservations ahead.',
        'Hotel Bennett': 'Dogs welcome in guest rooms, not in public spaces.',
    },
    'sedona': {
        'L’Auberge de Sedona': 'Dogs welcome in designated rooms; call reservations to book one.',
        'Enchantment Resort': 'Dogs welcome, with a pet program and dog-friendly trails.',
    },
    'bar-harbor': {
        'West Street Hotel': 'Dogs welcome in select rooms; fees and restrictions apply.',
        'Balance Rock Inn': 'Pets welcome in a few rooms, $50 per pet per night; call to book.',
    },
    'key-west': {
        'Sunset Key Cottages': 'Dogs up to 50 lbs welcome.',
    },
    'smoky-mountains': {
        'Dancing Bear Lodge': 'Dogs welcome in the standalone cabins (two max), $75 per stay.',
    },
    'savannah': {
        'Olde Harbour Inn': 'Pet-friendly suites; ask about fees when you book.',
        'Hotel Bardo Savannah': 'Dogs welcome: one up to 50 lbs, or two totaling 75 lbs; $200 nonrefundable fee.',
    },
    'asheville': {
        'The Foundry Hotel': 'Pets welcome, $75 per pet per stay.',
        'The Windsor Boutique Hotel': 'Dogs welcome in designated King Suites, $50 per pet per night.',
    },
    'st-augustine': {
        'St. Francis Inn': 'Dog-friendly rooms; see the inn’s dog-friendly lodging page.',
    },
    'destin': {
        'Henderson Beach Resort': 'Dogs welcome in select rooms; arrange it with the resort in advance.',
        'Sandestin Golf and Beach Resort': 'Select pet-friendly units; limited, so book early.',
    },
    'beaufort': {
        'Anchorage 1770': 'Dog-friendly inn; ask for details when you book.',
    },
    '30a': {
        'The Pearl Hotel': 'One pet under 30 lbs in designated rooms; request it when you book.',
        'Hotel Effie': 'Well-trained dogs up to 65 lbs welcome.',
    },
    'southport': {
        'The Marsh Harbour Inn': 'Approved dogs welcome, $75 pet fee; register your dog ahead.',
    },
    'ocracoke': {
        'Blackbeard’s Lodge': 'Pet-friendly; see the lodge’s pet page before you book.',
    },
    'lake-lure': {
        'Lake Lure Inn & Spa': 'Pets welcome, $60 per night, with a signed pet waiver before arrival.',
        'Rumbling Bald on Lake Lure': 'Pet-friendly options; ask Guest Services when you book.',
    },
    'greenville': {
        'Hotel Hartness': 'Dogs welcome (no cats) in limited rooms; book early by phone or email.',
        'Hotel Domestique': 'Pet-friendly; mention your dog when you book.',
    },
    'golden-isles': {
        'Jekyll Island Club Resort': 'One pet up to 30 lbs in a few designated rooms; book ahead.',
        'The Cloister at Sea Island': 'Dogs welcome for a fee; not in the cottages.',
    },
    'lake-keowee': {
        'Devils Fork State Park villas': 'Pets allowed in villas 1 to 5.',
    },
    'outer-banks': {
        'The White Doe Inn': 'Pet-friendly rooms; see the inn’s pet page.',
        'The Sanderling Resort': 'Dogs welcome in select rooms and rental homes.',
    },
    'amelia-island': {
        'The Ritz-Carlton, Amelia Island': 'Up to two dogs, 50 lbs max, $250 per stay.',
        'Elizabeth Pointe Lodge': 'Dogs welcome, $50 per night (two max, capped at $250 a stay).',
    },
    'highlands-cashiers': {
        'Hotel Cashiers': 'Pet-friendly, with a pet welcome kit.',
    },
    'williamsburg': {
        'Kingsmill Resort': 'Pet-friendly rooms available; book one ahead.',
    },
    'lake-lanier': {
        'Lanier Islands Legacy Lodge': 'Pet-friendly; see the resort’s pet policy.',
        'Lanier Islands lake houses': 'Dog-friendly lake houses.',
    },
    'homestead': {
        'The Inn at Gristmill Square': 'Select pet-friendly rooms.',
    },
    'greenbrier': {
        'The Greenbrier': 'Pets welcome on a leash; not in restaurants, pools or on the golf courses, and never left alone in the room.',
    },
    'charlottesville': {
        'Oakhurst Inn': 'Up to two dogs in a few rooms, $75 per pet; book with the inn directly.',
        'The Clifton': 'Pets welcome in limited rooms, $75 per stay; call before booking.',
        'Kimpton The Forum Hotel': 'Pet-friendly hotel.',
    },
    'new-river-gorge': {
        'Adventures on the Gorge': 'Pet-friendly options in several cabin types; confirm when you book.',
        'The Outpost': 'Dog-friendly premium cabins.',
        'New River Cabins': 'Pet-friendly cabins (not the tiny houses).',
    },
    'knoxville': {
        'The Tennessean Hotel': 'Dogs under 50 lbs welcome for a pet fee.',
        'The Oliver Hotel': 'Dog-friendly rooms.',
    },
    'shenandoah': {
        'Skyland': 'Pet-friendly rooms: up to two dogs or cats; not in public buildings.',
        'Big Meadows Lodge': 'Pet-friendly rooms available.',
    },
    'callaway-gardens': {
        'Mountain Top Inn & Resort': 'Dog-friendly select rooms and cabins.',
    },
    'elkins': {
        'Tygart Hotel': 'Up to two pets, $75 per stay.',
    },
    'chattanooga': {
        'The Read House': 'Pet-friendly hotel.',
    },
    'space-coast': {
        'Westgate Cocoa Beach Resort': 'Dogs welcome in pet-friendly suites.',
    },
    'hunt-country': {
        'Salamander Middleburg': 'Dog-friendly resort; a pet fee applies.',
        'Goodstone Inn & Restaurant': 'Pet-friendly rooms; see the inn’s policies.',
    },
    'ocean-city': {
        'SeaLoft Oceanfront Hotel': 'Pet-friendly oceanfront hotel.',
    },
    'annapolis': {
        'Historic Inns of Annapolis': 'Pet-friendly.',
    },
    'st-michaels': {
        'Inn at Perry Cabin': 'Dogs welcome in first-floor rooms, $200 fee plus $75 for each additional dog.',
    },
    'harpers-ferry': {
        'Hillbrook Inn': 'Pet-friendly; see the inn’s pet page.',
    },
    'deep-creek-lake': {
        'Lake Pointe Inn': 'Pet-friendly rooms available.',
        'Railey Mountain Lake Vacations': 'Dog-friendly rental homes.',
    },
    'rehoboth-lewes': {
        'Dogfish Inn': 'Seven dog-friendly rooms; give advance notice.',
    },
    "nashville": {
        "The Hermitage Hotel": "Pet-friendly; ask about the pet fee when you book.",
        "Germantown Inn": "Two suites (The Adams and The Parks) welcome up to 2 dogs, $50 per stay, no breed or weight limits.",
        "Union Station Hotel": "Pets welcome; a fee and a signed waiver are required.",
    },
    "new-orleans": {
        "Windsor Court Hotel": "Pets welcome through its Pampered Pets program.",
        "Hotel Monteleone": "Dogs and cats welcome, with no weight limit.",
    },
    "oxford": {
        "The Oliver Hotel": "Dog-friendly rooms available.",
    },
    "birmingham": {
        "The Inn at Pursell Farms": "Pet-friendly rooms with advance notice.",
    },
    "memphis": {
        "The Peabody Memphis": "Pets welcome; see the hotel’s pet policy for guidelines.",
        "Big Cypress Lodge": "Dog-friendly; see the lodge’s dog-friendly details.",
    },
    "tullahoma": {
        "Lynchburg Country Inn": "Pets allowed; charges may apply.",
    },
    "lake-oconee": {
        "The Lodge on Lake Oconee": "A limited number of pet-friendly rooms; fee applies.",
        "The Ritz-Carlton Reynolds, Lake Oconee": "Up to 2 dogs in ground-floor rooms, $150 per stay.",
    },
    "brandywine-valley": {
        "Hotel du Pont": "Pet-friendly; a pet fee applies.",
        "Inn at Montchanin Village": "Dogs welcome, $100 per night.",
    },
}
MARK = re.compile(r'<p class="wa-pet"[^>]*>.*?</p>', re.S)


def note(t):
    return (f'<p class="wa-pet" style="margin:8px 0 0;font-size:.88rem;color:#2d5a3d">'
            f'<span aria-hidden="true">🐾</span> <b>Dogs:</b> {t} <span style="color:#647784">Checked {CHECKED}; confirm when you book.</span></p>')


for path in map(Path, sys.argv[1:]):
    slug = path.parent.name
    s = MARK.sub('', path.read_text())
    for name, t in PETS.get(slug, {}).items():
        m = re.search(r'(<article class="card">(?:(?!</article>).)*?<h3>' + re.escape(name) + r'</h3>(?:(?!</article>).)*?)(<a class="textlink"|</article>)', s, re.S)
        if not m:
            print('pets: no card', slug, name, file=sys.stderr); continue
        s = s[:m.end(1)] + note(t) + s[m.end(1):]
    path.write_text(s)
