# Generates ../people.js: 100 ready-made characters (role + outfit + look). Re-run after editing ROLES.
import json, random, os
R = random.Random(42)
SKIN = ['#f5d0b0', '#f2c4a0', '#e9b48c', '#d8a07a', '#c98e64', '#a86a45', '#8a5a3a', '#6b4028', '#f0c8a8', '#e0a880']
HAIR = ['#2e211b', '#1d1433', '#6b4630', '#3a2418', '#d9a040', '#a0522d', '#c8c8c8', '#f0e0b0', '#8a3a1a', '#4a3a30']
F_HS = ['ponytail', 'bob', 'long', 'bun', 'curly', 'afro']
M_HS = ['swoop', 'slick', 'spiky', 'curly', 'bald', 'mohawk', 'afro']
# role: (description, base look, gender mix 'm'/'f'/'x', age 'y'/'a'/'o')
ROLES = [
 ('ceo', 'boss of a big company', dict(shirt='#fff4e0', jacket='#3a3356', tie='#ff4f7b', pants='#2b2545'), 'x', 'a'),
 ('investor', 'rich investor / millionaire', dict(shirt='#ffffff', jacket='#1d1d24', bowtie='#ffd23f', pants='#1d1d24', hat='top'), 'm', 'o'),
 ('banker', 'banker with money', dict(shirt='#e8f0ff', vest='#2b3a5a', tie='#2f6fd8', pants='#2b3a5a'), 'x', 'a'),
 ('lawyer', 'lawyer in a suit', dict(shirt='#ffffff', jacket='#2b2f45', tie='#c8352b', pants='#2b2f45'), 'x', 'a'),
 ('judge', 'judge in a black robe', dict(outfit='robe', shirt='#ffffff', pants='#23202c'), 'x', 'o'),
 ('police', 'police officer', dict(outfit='uniform', shirt='#3b5fa8', pants='#1f2a4a', hat='police'), 'x', 'a'),
 ('detective', 'detective in a trench coat', dict(outfit='trench', coat='#c9a27a', shirt='#f4f0e6', hat={'type': 'cowboy', 'color': '#6b5a48'}, pants='#4a3a30'), 'x', 'a'),
 ('firefighter', 'firefighter', dict(shirt='#c8352b', vest='#ffd23f', pants='#c8352b', hat={'type': 'hardhat', 'color': '#c8352b'}), 'x', 'a'),
 ('doctor', 'doctor in a lab coat', dict(outfit='labcoat', shirt='#7fd3ff', pants='#3b4f7a', necklace='#5a6270'), 'x', 'a'),
 ('nurse', 'nurse in scrubs', dict(shirt='#2fd6a3', pants='#2fd6a3'), 'x', 'y'),
 ('scientist', 'scientist', dict(outfit='labcoat', shirt='#ffd23f', pants='#3a3356', glasses=True), 'x', 'a'),
 ('inventor', 'crazy inventor', dict(outfit='labcoat', shirt='#ff8a3d', pants='#6b4a32', glasses=True, hairStyle='spiky'), 'm', 'o'),
 ('teacher', 'teacher', dict(shirt='#ffd23f', vest='#6b4de6', pants='#3a3356', glasses=True), 'x', 'a'),
 ('student', 'college student', dict(outfit='hoodie', shirt='#2fd6a3', pants='#3b4f7a'), 'x', 'y'),
 ('chef', 'chef', dict(outfit='apron', apron='#ffffff', shirt='#ffffff', pants='#3a3356', hat='chef'), 'x', 'a'),
 ('waiter', 'waiter', dict(shirt='#ffffff', vest='#1d1d24', bowtie='#c8352b', pants='#1d1d24'), 'x', 'y'),
 ('farmer', 'farmer', dict(outfit='overalls', overalls='#3b6fd8', shirt='#c8352b', pants='#3b6fd8', hat='straw'), 'x', 'o'),
 ('builder', 'construction worker', dict(shirt='#ff8a3d', vest='#ffd23f', pants='#3b4f7a', hat='hardhat'), 'x', 'a'),
 ('mechanic', 'mechanic', dict(outfit='overalls', overalls='#5a6270', shirt='#2f6fd8', pants='#5a6270', hat={'type': 'cap', 'color': '#c8352b'}), 'x', 'a'),
 ('pilot', 'airline pilot', dict(outfit='uniform', shirt='#ffffff', pants='#1d1d24', tie='#1d1d24', hat='pilot'), 'x', 'a'),
 ('flightcrew', 'flight attendant', dict(shirt='#2f6fd8', scarf='#ff4f7b', pants='#2f6fd8'), 'f', 'y'),
 ('astronaut', 'astronaut', dict(outfit='spacesuit', shirt='#f4f6fa', pants='#f4f6fa', shoes='#c9ccd2', hat='bubble'), 'x', 'a'),
 ('captain', 'ship captain', dict(shirt='#ffffff', jacket='#1f2a4a', pants='#1f2a4a', hat='captain', beard=True), 'm', 'o'),
 ('soccer', 'football / soccer player', dict(outfit='jersey', shirt='#c8352b', stripe='#ffffff', number='10', pants='#ffffff'), 'x', 'y'),
 ('basketball', 'basketball player', dict(outfit='jersey', shirt='#ffd23f', stripe='#6b4de6', number='23', pants='#6b4de6', build='slim'), 'x', 'y'),
 ('coach', 'sports coach', dict(outfit='hoodie', shirt='#2f6fd8', pants='#1d1d24', hat={'type': 'cap', 'color': '#2f6fd8'}), 'x', 'a'),
 ('referee', 'referee', dict(outfit='stripes', shirt='#ffffff', pants='#1d1d24'), 'x', 'a'),
 ('reporter', 'TV reporter', dict(shirt='#ffffff', jacket='#c8352b', pants='#2b2545'), 'x', 'a'),
 ('cameraman', 'camera operator', dict(shirt='#3a3356', vest='#5a6270', pants='#3b4f7a', hat='headset'), 'x', 'a'),
 ('host', 'TV show host', dict(shirt='#ffffff', jacket='#6b4de6', bowtie='#ffd23f', pants='#3a3356'), 'x', 'a'),
 ('rockstar', 'rock star', dict(shirt='#1d1d24', jacket='#2b2b2b', pants='#1d1d24', necklace='#c9ccd2', hairStyle='long'), 'x', 'y'),
 ('popstar', 'pop star', dict(outfit='dress', dress='#ff4f7b', shirt='#ff4f7b', earrings='#ffd23f', necklace='#ffd23f'), 'f', 'y'),
 ('dj', 'DJ', dict(outfit='hoodie', shirt='#6b4de6', pants='#1d1d24', hat='headset'), 'x', 'y'),
 ('artist', 'painter / artist', dict(outfit='apron', apron='#f4f0e6', shirt='#2fd6a3', pants='#3a3356', hat={'type': 'beret', 'color': '#c8352b'}), 'x', 'a'),
 ('gamer', 'gamer / streamer', dict(outfit='hoodie', shirt='#2fd6a3', pants='#3a3356', hat='headset'), 'x', 'y'),
 ('founder', 'tech founder', dict(outfit='hoodie', shirt='#3a3a44', pants='#3b4f7a', glasses=True), 'x', 'y'),
 ('coder', 'programmer', dict(shirt='#7fd3ff', pants='#3a3356', glasses=True), 'x', 'y'),
 ('clerk', 'shop clerk', dict(shirt='#3b6fd8', vest='#ffd23f', pants='#2b2545'), 'x', 'y'),
 ('delivery', 'delivery driver', dict(shirt='#8a5a3a', pants='#8a5a3a', hat={'type': 'cap', 'color': '#8a5a3a'}), 'x', 'a'),
 ('mail', 'mail carrier', dict(shirt='#7fb0e0', pants='#1f2a4a', hat={'type': 'cap', 'color': '#1f2a4a'}), 'x', 'a'),
 ('king', 'king', dict(cape='#c8352b', shirt='#ffd23f', pants='#6b4de6', hat='crown', beard=True), 'm', 'o'),
 ('queen', 'queen', dict(cape='#6b4de6', outfit='dress', dress='#ff4f7b', shirt='#ff4f7b', hat='crown', necklace='#ffd23f'), 'f', 'o'),
 ('wizard', 'wizard (costume / magician)', dict(outfit='robe', coat='#4a3aa8', shirt='#4a3aa8', pants='#4a3aa8', hat='wizard', beard=True), 'm', 'o'),
 ('cowboy', 'cowboy', dict(shirt='#c8352b', vest='#8a5a3a', pants='#3b4f7a', hat='cowboy', scarf='#ffd23f'), 'x', 'a'),
 ('explorer', 'explorer / adventurer', dict(shirt='#c8b48a', vest='#8a6a40', pants='#6b5a40', hat={'type': 'cowboy', 'color': '#c8b48a'}), 'x', 'a'),
 ('guard', 'security guard', dict(outfit='uniform', shirt='#2b2b2b', pants='#2b2b2b', hat={'type': 'police', 'color': '#2b2b2b'}), 'x', 'a'),
 ('tourist', 'tourist', dict(shirt='#2fd6a3', pants='#c8b48a', hat='straw', glasses=True), 'x', 'a'),
 ('grandpa', 'grandpa', dict(shirt='#c8b48a', vest='#6b4a32', pants='#4a3a30', glasses=True, mustache=True), 'm', 'o'),
 ('grandma', 'grandma', dict(outfit='dress', dress='#9a7ad0', shirt='#9a7ad0', glasses=True, hairStyle='bun'), 'f', 'o'),
 ('conductor', 'train conductor', dict(outfit='uniform', shirt='#2f4a3a', pants='#2f4a3a', hat={'type': 'police', 'color': '#2f4a3a'}), 'x', 'a'),
]
def gen(role, desc, base, g, age, i):
    female = g == 'f' or (g == 'x' and i % 2 == 1)
    look = {'skin': R.choice(SKIN)}
    look['hair'] = '#c8c8c8' if age == 'o' and R.random() < .6 else R.choice(HAIR[:6] + HAIR[7:9])
    look['hairStyle'] = R.choice(F_HS if female else M_HS)
    if female: look['lashes'] = True; look['earrings'] = R.choice(['#ffd23f', '#ff4f7b', '#7fd3ff', '#c9ccd2']) if R.random() < .5 else None
    look['build'] = R.choice(['round', 'slim', None, None]) if not female else R.choice(['slim', None, None])
    if R.random() < .15: look['freckles'] = True
    if not female and age != 'y' and R.random() < .25: look[R.choice(['beard', 'mustache'])] = True
    if look['hairStyle'] == 'mohawk' and role not in ('rockstar', 'dj', 'gamer', 'student', 'soccer', 'basketball', 'coder', 'clerk'): look['hairStyle'] = 'slick'
    look.update(base)
    if female and base.get('beard'): look.pop('beard')
    if (female and role in ('king',)): pass
    look = {k: v for k, v in look.items() if v not in (None, False)}
    return look
people = {}
for role, desc, base, g, age in ROLES:
    for i in range(2):
        look = gen(role, desc, base, g, age, i)
        # second variant: swap main colors a bit so the two look different
        if i == 1 and 'shirt' in base and role not in ('referee', 'astronaut', 'judge'):
            alt = {'#c8352b': '#2f6fd8', '#2f6fd8': '#c8352b', '#ffd23f': '#2fd6a3', '#2fd6a3': '#ff8a3d', '#3b6fd8': '#c8352b', '#3a3356': '#2b3a5a'}
            for k in ('shirt', 'jacket', 'vest', 'dress', 'overalls'):
                if k in look and look[k] in alt and k != 'shirt' or (k == 'shirt' and look.get(k) in alt and role not in ('police', 'pilot')): look[k] = alt.get(look[k], look[k])
        people[f'{role}{i + 1}'] = {'role': desc, 'look': look}
assert len(people) == 100, len(people)
out = os.path.join(os.path.dirname(__file__), '..', 'people.js')
with open(out, 'w') as f:
    f.write('// 100 ready-made characters (generated by tools/make_people.py). Use in story.json: "cast": {"boss": {"preset": "ceo1"}}\n')
    f.write('// Any field given next to "preset" overrides the preset (e.g. {"preset": "chef2", "shirt": "#ff4f7b"}).\n')
    f.write('export const PEOPLE = ' + json.dumps(people, indent=0, ensure_ascii=False).replace('\n', '') .replace('}}, "', '}},\n "') + ';\n')
print(len(people))
