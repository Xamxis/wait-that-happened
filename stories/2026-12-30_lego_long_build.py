# Generator for the 2026-12-30 long video (LEGO: wooden toys, 'plastic will never replace wood', near-bankruptcy, biggest toy company), cine, landscape.
# No real logos: LEGO appears only as plain text on signs/cards. New props: held 'brick[:color|wood]', object 'brickTower'.
# python3 stories/2026-12-30_lego_long_build.py <out.json>
import json, sys
B = []
def b(part, loc, say, cast, cam, cams=None, card=None, **kw):
    d = {'part': part, 'loc': loc, 'cam': cam, 'cast': cast, 'say': say}
    if cams: d['cams'] = cams
    if card: d['card'] = card
    d.update(kw); B.append(d)
def c(id, at, pose='idle', then=None, **kw):
    d = {'id': id, 'at': at, 'pose': pose}
    if then: d['then'] = then
    d.update(kw); return d
def cam(shot, on, move='in', yaw=0, **kw):
    d = {'shot': shot, 'on': on, 'move': move, 'yaw': yaw}; d.update(kw); return d

TOWER = lambda x, z, n=6, w=2, seed=5, **o: {'type': 'brickTower', 'at': [x, z], 'n': n, 'w': w, 'seed': seed, **o}
VILLAGE = {'type': 'town', 'sign': 'CARPENTER', 'window': 'BILLUND'}
VILLAGE_G = {**VILLAGE, 'golden': True}
SHOP = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [2.2, -1.2]}, TOWER(-2.4, -1.2, 4, 2, 3, wood=True), {'type': 'log', 'at': [-3.2, 0.2]}]}
SHOP_N = {**SHOP, 'night': True}
TOYSHOP_W = {'type': 'supermarket', 'sign': 'TOY SHOP', 'props': [TOWER(-0.2, -1.8, 5, 3, 4, wood=True), {'type': 'rubberDuck', 'at': [1.4, -1.6], 'y': 0.9, 's': 2.2, 'col': '#d9a868'}]}
TOYSHOP_P = {'type': 'supermarket', 'sign': 'TOY SHOP', 'props': [{'type': 'cardboardBox', 'at': [-0.4, -1.6]}, {'type': 'cardboardBox', 'at': [0.4, -1.8], 's': 1.2}, {'type': 'cardboardBox', 'at': [0.0, -1.7], 'y': .45}]}
FACTORY_W = {'type': 'factory', 'col': '#8a6a40', 'text': 'WOODEN TOYS', 'props': [TOWER(2.6, -0.8, 5, 2, 8, wood=True), {'type': 'workbench', 'at': [-3.0, -0.8]}]}
FACTORY_P = {'type': 'factory', 'col': '#e03a3a', 'text': 'PLASTIC!', 'props': [{'type': 'gear', 'at': [2.6, -1.2]}, {'type': 'conveyor', 'at': [0, -3.2]}, TOWER(-3.0, -0.8, 4, 2, 2)]}
FACTORY_B = {'type': 'factory', 'col': '#ffd23f', 'text': 'BRICKS', 'props': [{'type': 'conveyor', 'at': [0, -3.2]}, TOWER(-3.0, -0.8, 7, 2, 6), TOWER(2.8, -0.8, 6, 3, 9)]}
NEWS = {'type': 'newsroom', 'screen': '"PLASTIC?\nNEVER!"', 'sign': 'NEWS 1949'}
NEWS14 = {'type': 'newsroom', 'screen': 'BIGGEST TOY\nCOMPANY', 'sign': 'NEWS 2014'}
LAB = {'type': 'lab', 'board': 'STUDS +\nTUBES = CLICK', 'props': [TOWER(2.4, -1.6, 3, 2, 11)]}
SCHOOL = {'type': 'school', 'board': '6 BRICKS =\n915 MILLION\nWAYS'}
HOME_N = {'type': 'living', 'tv': False, 'night': True, 'wall': '#d8c8a8'}
BOARD = {'type': 'boardroom', 'sign': 'LEGO', 'screen': 'LOSS\n-£174 MILLION'}
BOARD2 = {'type': 'boardroom', 'sign': 'LEGO', 'screen': 'BACK TO\nTHE BRICK'}
BOARD0 = {'type': 'boardroom', 'sign': 'LEGO', 'screen': 'PARKS, CLOTHES,\nGAMES, TV...'}
PARK = {'type': 'park', 'golden': True, 'props': [TOWER(-3.2, -2.0, 9, 3, 12), TOWER(3.4, -2.4, 7, 2, 14), TOWER(0.6, -4.0, 11, 2, 15)]}
CINEMA = {'type': 'concert', 'screen': 'THE LEGO\nMOVIE'}
HQ = {'type': 'hq', 'sign': 'LEGO'}
LOT = {'type': 'lot', 'props': [TOWER(-2.6, -1.2, 8, 2, 21), TOWER(2.8, -1.4, 6, 3, 22)]}
SNOWV = {'type': 'snowvillage', 'night': True}

CAST = {
 'ole': {'preset': 'grandpa2', 'skin': '#f2c4a0', 'hair': '#c8c8c8', 'hairStyle': 'slick', 'mustache': True, 'freckles': False, 'outfit': 'apron', 'apron': '#c8a06a', 'shirt': '#ffffff', 'pants': '#4a3a30', 'glasses': True},
 'god': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'swoop', 'outfit': None, 'shirt': '#ffffff', 'jacket': '#2b3a5a', 'tie': '#e03a3a', 'freckles': False, 'glasses': False, 'build': 'slim'},
 'critic': {'preset': 'reporter1', 'jacket': '#6b5a48', 'tie': '#1d1d24', 'mustache': True, 'hat': {'type': 'cowboy', 'color': '#4a3a30'}},
 'clerk': {'preset': 'clerk1'},
 'buyer': {'preset': 'grandma2', 'dress': '#2fa050', 'shirt': '#2fa050'},
 'worker': {'preset': 'builder1', 'shirt': '#e03a3a', 'hair': '#3a2418'},
 'kjeld': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#d9a040', 'hairStyle': 'swoop', 'beard': False, 'jacket': '#5a6270', 'tie': '#ffd23f', 'glasses': True},
 'jorgen': {'preset': 'coder1', 'skin': '#f2c4a0', 'hair': '#3a2418', 'hairStyle': 'bald', 'shirt': '#ffffff', 'jacket': '#1d1d24', 'tie': '#2a6fd8', 'glasses': True, 'build': None},
 'anchor': {'preset': 'host2', 'jacket': '#e03a3a'},
 'fan': {'preset': 'student1', 'hairStyle': 'spiky', 'hair': '#3b2416', 'shirt': '#ffd23f', 'outfit': None},
 'fan2': {'preset': 'student2', 'shirt': '#2a6fd8'},
 'rival': {'preset': 'ceo2', 'jacket': '#ff4f7b', 'tie': '#ffffff'},
 'fireman': {'preset': 'firefighter1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', NEWS, "A newspaper once said plastic toys would never replace good, solid wooden toys.",
  [c('critic', [1.6, -0.6], 'smug', ['laugh', 'never', 'point', 'wooden'], prop='brick:wood', face=-1), c('god', [-1.6, -0.6], 'shock', ['sad', 'wooden'], prop='brick')],
  cam('mid', ['critic', 'god'], 'in', 10, focus='critic'), [['never', cam('close', 'critic', 'push', -10)]],
  card={'big': '"NEVER!"', 'sub': 'PLASTIC TOYS?', 'at': 0, 'color': 'slate'}, fx='shake')
b('hook', TOYSHOP_P, "The little plastic bricks didn't sell. Shops sent boxes of them back.",
  [c('clerk', [1.4, -0.2], 'angry', ['slam', 'back'], prop='brick', face=-1), c('god', [-1.2, -0.2], 'sad', ['facepalm', 'back'])],
  cam('mid', ['clerk', 'god'], 'in', 10, focus='clerk'), [['back', cam('close', 'god', 'push', 10)]],
  card={'big': 'RETURNED', 'at': 'back', 'color': 'berry'})
b('hook', HQ, "Today, those bricks belong to the biggest toy company in the world.",
  [c('fan', [-1.2, 0.0], 'cheer', ['dance', 'biggest'], prop='brick:#2a6fd8'), c('fan2', [1.2, 0.0], 'present', ['cheer', 'world'], prop='brick:#ffd23f', face=-1)],
  cam('wide', ['fan', 'fan2'], 'crane', 0), [['biggest', cam('mid', ['fan', 'fan2'], 'in', 10)]],
  card={'big': '#1 TOY COMPANY', 'at': 'biggest', 'color': 'lemon'}, fx='flash')
b('hook', LOT, "And on the way there, the company survived three fires, a world war, and almost going broke. This is the true story of LEGO.",
  [c('ole', [-1.2, 0.0], 'proud', ['shock', 'fires', 'determined', 'broke', 'present', 'LEGO'], prop='brick:wood'), c('god', [1.2, 0.0], 'proud', ['nervous', 'broke', 'cheer', 'LEGO'], prop='brick', face=-1)],
  cam('wide', ['ole', 'god'], 'orbitR', 10), [['fires', cam('close', 'ole', 'push', 10)], ['LEGO', cam('mid', ['ole', 'god'], 'in', 0)]],
  card={'big': 'THE TRUE STORY', 'sub': 'OF LEGO', 'at': 'LEGO', 'color': 'mint'})

# ================= SETUP 1: the carpenter
b('setup', VILLAGE, "Our story starts in a tiny village in Denmark called Billund. Back then, it's mostly farms and fields. In nineteen sixteen, a carpenter named Ole Kirk Christiansen opens his own woodshop there.",
  [c('ole', [-1.6, -1.2], 'wave', ['proud', 'carpenter', 'present', 'woodshop'], prop='brick:wood', enter=[-6, -1.2])],
  cam('wide', 'ole', 'truckR', 10), [['Ole', cam('mid', 'ole', 'in', 20)]],
  card={'big': 'OLE KIRK CHRISTIANSEN', 'sub': 'CARPENTER, BILLUND', 'at': 'Ole', 'color': 'mint'})
b('setup', SHOP, "A carpenter is someone who builds things out of wood. Ole makes doors, windows, ladders and furniture for the farmers around the village.",
  [c('ole', [-0.6, -0.6], 'write', ['count', 'doors', 'present', 'furniture'], prop='pen')],
  cam('mid', 'ole', 'orbitL', 15), [['doors', cam('close', 'ole', 'push', 0)], ['furniture', cam('wide', 'ole', 'out', -10)]],
  card={'big': 'CARPENTER', 'sub': 'BUILDS WITH WOOD', 'at': 'carpenter', 'color': 'lemon'})
b('setup', SHOP, "But in nineteen twenty-four, a fire starts in a pile of wood shavings. The workshop and the family home burn down.",
  [c('ole', [-0.6, -0.6], 'scared', ['shock', 'fire', 'cry', 'burn'], move=[['fire', [0.8, -0.2]]]), c('fireman', [2.0, 0.2], 'run', ['point', 'burn'], face=-1, enter=[6, 0.2], enterAt='fire', run=True)],
  cam('wide', ['ole', 'fireman'], 'in', 10, focus='ole'), [['fire', cam('mid', 'ole', 'in', 10)], ['burn', cam('close', 'ole', 'push', 0)]],
  card={'big': 'FIRE #1', 'sub': '1924', 'at': 'fire', 'color': 'berry'}, fx='shake')
b('setup', VILLAGE, "Ole doesn't give up. He builds a new workshop. Even bigger than before. Lesson number one from Ole: when something falls down, build it back bigger.",
  [c('ole', [-1.6, -1.2], 'determined', ['slam', 'new', 'proud', 'bigger'], prop='brick:wood')],
  cam('mid', 'ole', 'crane', 10), [['bigger', cam('wide', 'ole', 'out', 0)]],
  card={'big': 'EVEN BIGGER', 'at': 'bigger', 'color': 'mint'})
b('setup', VILLAGE, "Then comes the Great Depression, starting in nineteen twenty-nine. All over the world, people suddenly have very little money. The farmers stop buying furniture.",
  [c('buyer', [1.2, -1.0], 'sad', ['shrug', 'money', 'cross', 'stop'], prop='money', face=-1, enter=[6, -1.0]), c('ole', [-1.6, -1.2], 'nervous', ['sad', 'stop'])],
  cam('mid', ['buyer', 'ole'], 'in', 10, focus='buyer'), [['money', cam('close', 'buyer', 'push', -10)], ['stop', cam('close', 'ole', 'in', 10)]],
  card={'big': 'NO MONEY', 'sub': 'THE GREAT DEPRESSION', 'at': 'Depression', 'color': 'slate'})
b('setup', SHOP_N, "Ole has to send many of his workers home. And he has to think of something new. Something people will still buy, even when money is tight.",
  [c('ole', [-0.6, -0.6], 'think', ['sad', 'home', 'determined', 'new', 'suspicious', 'tight'], prop='brick:wood')],
  cam('close', 'ole', 'in', 10), [['new', cam('mid', 'ole', 'orbitR', 10)]])
b('setup', SHOP, "His answer? Toys. Small, cheap wooden toys. Yo-yos, toy cars, piggy banks. Parents may not buy a new table, but they'll still buy something to make their kids happy.",
  [c('ole', [-0.6, -0.6], 'present', ['excited', 'Toys', 'count', 'Yo-yos', 'proud', 'happy'], prop='brick:wood')],
  cam('mid', 'ole', 'truckL', 15), [['Toys', cam('close', 'ole', 'push', 10)], ['happy', cam('mid', 'ole', 'out', 0)]],
  card={'big': 'WOODEN TOYS', 'at': 'Toys', 'color': 'lemon'}, fx='flash')
b('setup', TOYSHOP_W, "His best seller is a wooden duck on wheels. When you pull it along, its beak opens and closes. Quack, quack.",
  [c('buyer', [-1.2, -0.2], 'laugh', ['dance', 'pull', 'excited', 'Quack'], prop='brick:wood'), c('clerk', [1.6, -0.2], 'present', ['wave', 'Quack'], face=-1)],
  cam('wide', ['buyer', 'clerk'], 'in', 10, focus='buyer'), [['duck', cam('mid', 'clerk', 'in', -10)], ['Quack', cam('close', 'buyer', 'push', 10)]],
  card={'big': 'QUACK QUACK', 'sub': 'THE BEST SELLER', 'at': 'Quack', 'color': 'mint'})
b('setup', SHOP, "In nineteen thirty-four, Ole needs a name for his company. He picks two Danish words: leg godt. That means play well. Squish them together, and you get LEGO.",
  [c('ole', [-0.6, -0.6], 'think', ['write', 'leg', 'cheer', 'LEGO'], prop='sign:LEG GODT')],
  cam('mid', 'ole', 'in', 15), [['leg', cam('close', 'ole', 'push', 10)], ['LEGO', cam('mid', 'ole', 'orbitL', 10)]],
  card={'big': 'LEG GODT = PLAY WELL', 'at': 'leg', 'color': 'lemon'})
b('setup', SHOP, "Fun fact: in Latin, an old language, lego can mean I put together. Ole didn't plan that. Pretty lucky for a company that will one day make bricks you put together.",
  [c('ole', [-0.6, -0.6], 'surprised', ['laugh', 'Latin', 'wink', 'lucky'], prop='brick:wood')],
  cam('close', 'ole', 'orbitR', 10), [['Latin', cam('mid', 'ole', 'in', 10)]],
  card={'big': 'LEGO = "I PUT TOGETHER"', 'sub': 'IN LATIN', 'at': 'Latin', 'color': 'mint'})
b('setup', SHOP, "Ole has a motto for his workers: only the best is good enough. Every toy has to be perfect. If a toy isn't good enough, it gets fixed.",
  [c('ole', [-0.6, -0.6], 'point', ['proud', 'best', 'suspicious', 'perfect', 'type', 'fixed'], prop='brick:wood'), c('worker', [1.6, -0.6], 'nervous', ['write', 'fixed'], prop='pen', face=-1)],
  cam('mid', ['ole', 'worker'], 'orbitR', 10, focus='ole'), [['best', cam('close', 'ole', 'push', 10)], ['fixed', cam('close', 'worker', 'in', -10)]],
  card={'big': 'ONLY THE BEST', 'sub': 'IS GOOD ENOUGH', 'at': 'best', 'color': 'mint'})
b('setup', SHOP, "According to LEGO's own history, his son Godtfred once tried to save money by giving some wooden ducks two coats of paint instead of three. Ole found out, and sent him back at night to fetch the ducks and paint them again.",
  [c('god', [1.4, -0.6], 'wink', ['present', 'two', 'scared', 'found', 'write', 'again'], prop='brick:wood', face=-1, enter=[6, -0.6]), c('ole', [-0.6, -0.6], 'suspicious', ['angry', 'found', 'point', 'night'])],
  cam('mid', ['god', 'ole'], 'in', 10, focus='god'), [['found', cam('close', 'ole', 'push', 10)], ['again', cam('close', 'god', 'in', -10)]],
  card={'big': '3 COATS, NOT 2', 'at': 'paint', 'color': 'lemon'})
b('setup', SHOP_N, "Then comes World War Two. Denmark is occupied, and wood, paint and nails are hard to get. And in nineteen forty-two, another fire. This time, the whole factory burns down.",
  [c('ole', [-0.6, -0.6], 'shock', ['cry', 'fire', 'facepalm', 'whole']), c('fireman', [2.0, 0.2], 'run', ['point', 'whole'], face=-1, enter=[6, 0.2], run=True)],
  cam('wide', ['ole', 'fireman'], 'in', 10, focus='ole'), [['fire', cam('close', 'ole', 'push', 0)]],
  card={'big': 'FIRE #2', 'sub': '1942', 'at': 'fire', 'color': 'berry'}, fx='shake')
b('setup', VILLAGE, "Two fires. Most people would quit. Ole builds it all up again.",
  [c('ole', [-1.6, -1.2], 'determined', ['hips', 'quit', 'proud', 'again'], prop='brick:wood'), c('worker', [1.0, -1.2], 'type', ['cheer', 'again'], prop='brick:wood', face=-1, enter=[6, -1.2])],
  cam('mid', ['ole', 'worker'], 'in', 10), [['quit', cam('close', 'ole', 'push', 10)], ['again', cam('wide', ['ole', 'worker'], 'crane', 0)]])

# ================= SETUP 2: plastic
b('setup', FACTORY_P, "After the war, Ole sees something brand new. A machine that shoots hot, melted plastic into a mold. When it cools down, out pops a perfect toy.",
  [c('ole', [-1.2, -0.2], 'surprised', ['point', 'machine', 'excited', 'pops'], prop='brick:#e03a3a'), c('worker', [1.4, -0.2], 'type', ['present', 'pops'], prop='brick:#2a6fd8', face=-1)],
  cam('wide', ['ole', 'worker'], 'in', 10, focus='ole'), [['machine', cam('mid', 'worker', 'in', -10)], ['pops', cam('close', 'ole', 'push', 10)]],
  card={'big': 'PLASTIC MACHINE', 'at': 'machine', 'color': 'lemon'})
b('setup', FACTORY_P, "It's the first machine like this in Denmark. And it costs a lot of money. But Ole buys it anyway. It arrives in Billund in nineteen forty-seven.",
  [c('ole', [-1.2, -0.2], 'count', ['nervous', 'money', 'determined', 'anyway', 'cheer', 'arrives'], prop='money')],
  cam('mid', 'ole', 'orbitR', 15), [['money', cam('close', 'ole', 'push', 10)], ['arrives', cam('wide', 'ole', 'out', 0)]],
  card={'big': 'FIRST IN DENMARK', 'at': 'first', 'color': 'mint'})
b('setup', FACTORY_P, "His son Godtfred isn't so sure. He tells a newspaper you can make cute things in plastic, but wood is stronger.",
  [c('god', [1.4, -0.2], 'suspicious', ['shrug', 'cute', 'cross', 'stronger'], prop='brick:wood', face=-1, enter=[6, -0.2]), c('ole', [-1.2, -0.2], 'surprised', ['sad', 'stronger'], prop='brick')],
  cam('mid', ['god', 'ole'], 'in', 10, focus='god'), [['Godtfred', cam('close', 'god', 'push', -10)], ['stronger', cam('close', 'ole', 'in', 10)]],
  card={'big': 'GODTFRED', 'sub': 'OLE\'S SON', 'at': 'Godtfred', 'color': 'mint'})
b('setup', FACTORY_P, "And according to LEGO's own history, Ole answers: Have you no faith? If we get this right, we can sell these bricks all over the world!",
  [c('ole', [-1.2, -0.2], 'angry', ['point', 'faith', 'present', 'right', 'cheer', 'world'], prop='brick'), c('god', [1.4, -0.2], 'embarrassed', ['think', 'world'], face=-1)],
  cam('mid', ['ole', 'god'], 'orbitL', 10, focus='ole'), [['faith', cam('close', 'ole', 'push', 10)], ['world', cam('wide', ['ole', 'god'], 'crane', 0)]],
  card={'big': '"HAVE YOU NO FAITH?"', 'at': 'faith', 'color': 'lemon'}, fx='shake')
b('setup', LAB, "In nineteen forty-nine, LEGO makes its first plastic bricks. Little colorful blocks with bumps on top, so they stick together. They're called Automatic Binding Bricks.",
  [c('god', [-1.2, -0.8], 'present', ['count', 'bumps', 'proud', 'Automatic'], prop='brick'), c('ole', [1.2, -0.8], 'proud', ['clap', 'stick'], prop='brick:#2a6fd8', face=-1)],
  cam('mid', ['god', 'ole'], 'in', 15), [['bumps', cam('close', 'god', 'push', 10)], ['Automatic', cam('mid', ['god', 'ole'], 'orbitR', 10)]],
  card={'big': 'AUTOMATIC BINDING BRICKS', 'sub': '1949', 'at': 'Automatic', 'color': 'mint'})
b('setup', LAB, "Not the catchiest name. Try saying it five times fast. Automatic Binding Bricks. Automatic Binding Bricks.",
  [c('ole', [1.2, -0.8], 'talk', ['dizzy', 'fast', 'facepalm', 'Automatic'], prop='brick', face=-1), c('god', [-1.2, -0.8], 'laugh', ['wink', 'Binding'], prop='brick')],
  cam('close', 'ole', 'orbitL', -10), [['fast', cam('mid', ['ole', 'god'], 'in', 10)]])

# ================= MOCK
b('mock', TOYSHOP_P, "And then the bricks go into the shops. And people don't want them. Remember, even Godtfred had his doubts.",
  [c('buyer', [-1.2, -0.2], 'disgust', ['shrug', 'want'], prop='brick:wood'), c('clerk', [1.4, -0.2], 'present', ['sad', 'want'], prop='brick', face=-1)],
  cam('mid', ['buyer', 'clerk'], 'in', 10, focus='buyer'), [['want', cam('close', 'clerk', 'push', -10)]],
  card={'big': 'NOBODY WANTS THEM', 'at': 'want', 'color': 'slate'})
b('mock', TOYSHOP_P, "Back then, plastic is something new and strange. Parents trust wood and metal. Plastic seems cheap. Like a toy that'll break tomorrow.",
  [c('buyer', [-1.2, -0.2], 'suspicious', ['cross', 'trust', 'disgust', 'cheap', 'laugh', 'break'], prop='brick:wood'), c('clerk', [1.4, -0.2], 'nervous', ['shrug', 'cheap'], prop='brick', face=-1)],
  cam('mid', ['buyer', 'clerk'], 'orbitR', 10, focus='buyer'), [['trust', cam('close', 'buyer', 'push', 10)], ['break', cam('close', 'clerk', 'in', -10)]],
  card={'big': 'PLASTIC = CHEAP?', 'at': 'cheap', 'color': 'slate'})
b('mock', NEWS, "One Danish journalist even wrote that plastics will never take the place of good, solid wooden toys.",
  [c('critic', [1.6, -0.6], 'smug', ['laugh', 'never', 'present', 'wooden'], prop='brick:wood', face=-1), c('anchor', [-1.6, -0.6], 'talk', ['laugh', 'never'], prop='mic')],
  cam('mid', ['critic', 'anchor'], 'in', 10, focus='critic'), [['never', cam('close', 'critic', 'push', -10)], ['wooden', cam('mid', 'critic', 'orbitL', 10)]],
  card={'big': '"NEVER"', 'sub': 'PLASTIC vs WOOD', 'at': 'never', 'color': 'slate'}, fx='shake')
b('mock', NEWS, "Never. That's a big word. Remember it.",
  [c('critic', [1.6, -0.6], 'proud', ['wink', 'Remember'], prop='brick:wood', face=-1)],
  cam('close', 'critic', 'in', -10),
  card={'big': 'REMEMBER THIS', 'at': 'Remember', 'color': 'lemon'})
b('mock', SNOWV, "Selling plastic bricks in nineteen forty-nine is a bit like selling ice cream in a snowstorm. Nobody is lining up.",
  [c('god', [-1.0, 0.0], 'present', ['shrug', 'snowstorm', 'sad', 'Nobody'], prop='brick')],
  cam('mid', 'god', 'truckL', 10), [['snowstorm', cam('wide', 'god', 'out', 0)], ['Nobody', cam('close', 'god', 'push', 0)]])
b('mock', TOYSHOP_P, "The bricks sell badly. Many shops send boxes of them straight back to LEGO, unsold. Imagine opening the door every morning to another pile of your own toys. Returned.",
  [c('clerk', [1.4, -0.2], 'angry', ['slam', 'badly', 'point', 'back'], prop='brick', face=-1), c('god', [-1.2, -0.2], 'sad', ['facepalm', 'back'], enter=[-6, -0.2])],
  cam('wide', ['clerk', 'god'], 'in', 10, focus='clerk'), [['badly', cam('mid', 'clerk', 'in', -10)], ['back', cam('close', 'god', 'push', 10)]],
  card={'big': 'RETURN TO SENDER', 'at': 'back', 'color': 'berry'})
b('mock', TOYSHOP_P, "And honestly, the first bricks have a problem. They don't hold together very well. You build a tall tower, you bump the table, and it all falls apart.",
  [c('god', [-1.2, -0.2], 'type', ['proud', 'tall', 'shock', 'bump', 'fall', 'apart'], prop='brick')],
  cam('mid', 'god', 'in', 10), [['tall', cam('close', 'god', 'push', 0)], ['apart', cam('wide', 'god', 'out', 0)]],
  card={'big': 'WOBBLY', 'at': 'apart', 'color': 'slate'}, fx='shake')
b('mock', HOME_N, "Any normal company would give up on plastic right here. Go back to the trusty wooden duck. But the Christiansens don't do normal.",
  [c('god', [-3.4, -3.9], 'think', ['sad', 'give', 'determined', 'normal'], prop='brick')],
  cam('mid', 'god', 'in', 18), [['give', cam('close', 'god', 'push', 10)], ['normal', cam('mid', 'god', 'orbitR', 15)]])

# ================= ESC 1: the click
b('esc1', HOME_N, "Godtfred keeps thinking. In the mid nineteen-fifties, he has a big idea. Not just single toys, but a whole system. Houses, cars, trees, people. All made from the same bricks. All fitting together.",
  [c('god', [-3.4, -3.9], 'excited', ['count', 'system', 'present', 'Houses', 'cheer', 'together'], prop='brick')],
  cam('mid', 'god', 'truckL', 15), [['system', cam('close', 'god', 'push', 10)], ['together', cam('mid', 'god', 'out', 15)]], level=1,
  card={'big': 'A SYSTEM OF PLAY', 'at': 'system', 'color': 'mint'})
b('esc1', LAB, "But first, he has to fix the wobbly bricks. And in nineteen fifty-eight, the team finds the trick. Little tubes inside the bottom of each brick.",
  [c('god', [-1.2, -0.8], 'think', ['point', 'trick', 'present', 'tubes'], prop='brick:#2a6fd8'), c('worker', [1.2, -0.8], 'type', ['surprised', 'tubes'], prop='brick', face=-1)],
  cam('mid', ['god', 'worker'], 'in', 15, focus='god'), [['trick', cam('close', 'god', 'push', 10)], ['tubes', cam('close', 'worker', 'in', -10)]], level=1,
  card={'big': 'TUBES INSIDE', 'sub': '1958', 'at': 'tubes', 'color': 'lemon'})
b('esc1', LAB, "LEGO calls those bumps studs, by the way. Now the studs on top squeeze into the tubes below. Click. The bricks hold tight. But you can still pull them apart. Perfect.",
  [c('worker', [1.2, -0.8], 'present', ['excited', 'Click', 'cheer', 'Perfect'], prop='brick', face=-1), c('god', [-1.2, -0.8], 'type', ['proud', 'Perfect'], prop='brick:#ffd23f')],
  cam('close', 'worker', 'in', -10), [['Click', cam('mid', ['worker', 'god'], 'orbitR', 10)], ['Perfect', cam('close', 'god', 'push', 10)]], level=1,
  card={'big': 'CLICK!', 'at': 'Click', 'color': 'mint'}, fx='flash')
b('esc1', LAB, "LEGO gets a patent for it. That's the official paper that says: this is our invention. And here's the amazing part. A brick from back then still clicks onto bricks made today.",
  [c('god', [-1.2, -0.8], 'write', ['present', 'patent', 'cheer', 'today'], prop='contract'), c('worker', [1.2, -0.8], 'clap', ['present', 'today'], prop='brick', face=-1)],
  cam('mid', ['god', 'worker'], 'in', 10), [['patent', cam('close', 'god', 'push', 10)], ['today', cam('mid', ['god', 'worker'], 'crane', 0)]], level=1,
  card={'big': 'STILL FITS TODAY', 'at': 'today', 'color': 'lemon'})
b('esc1', FACTORY_W, "Sadly, Ole doesn't see where this goes. He dies in nineteen fifty-eight, the same year. Now Godtfred is in charge.",
  [c('god', [-1.2, -0.2], 'sad', ['determined', 'Godtfred'], prop='brick')],
  cam('mid', 'god', 'in', 10), [['Godtfred', cam('close', 'god', 'push', 0)]], level=1)
b('esc1', FACTORY_W, "And then, in nineteen sixty, fire number three. This time, it burns the warehouse full of wooden toys.",
  [c('god', [-1.2, -0.2], 'shock', ['facepalm', 'three', 'cry', 'wooden'], prop='brick:wood'), c('fireman', [1.6, 0.2], 'run', ['point', 'warehouse'], face=-1, enter=[6, 0.2], run=True)],
  cam('wide', ['god', 'fireman'], 'in', 10, focus='god'), [['three', cam('close', 'god', 'push', 10)], ['wooden', cam('mid', 'fireman', 'in', -10)]], level=1,
  card={'big': 'FIRE #3', 'sub': '1960', 'at': 'three', 'color': 'berry'}, fx='shake')
b('esc1', FACTORY_B, "And Godtfred makes a huge decision. LEGO will stop making wooden toys. Forever. From now on, it's only plastic bricks.",
  [c('god', [-1.2, -0.2], 'determined', ['slam', 'stop', 'present', 'only'], prop='brick'), c('worker', [1.4, -0.2], 'surprised', ['cheer', 'only'], prop='brick:#ffd23f', face=-1)],
  cam('mid', ['god', 'worker'], 'in', 10, focus='god'), [['stop', cam('close', 'god', 'push', 10)], ['only', cam('wide', ['god', 'worker'], 'crane', 0)]], level=1,
  card={'big': 'NO MORE WOOD', 'sub': 'ONLY BRICKS', 'at': 'Forever', 'color': 'mint'})
b('esc1', FACTORY_B, "It's a huge gamble. The wooden toys were still making money. Now everything depends on the little plastic bricks.",
  [c('god', [-1.2, -0.2], 'nervous', ['think', 'gamble', 'determined', 'everything'], prop='brick')],
  cam('close', 'god', 'in', 10), [['everything', cam('mid', 'god', 'orbitR', 10)]], level=1,
  card={'big': 'ALL IN', 'at': 'gamble', 'color': 'berry'})
b('esc1', NEWS, "Remember the journalist who said plastic would never replace wooden toys? At LEGO, it just did.",
  [c('critic', [1.6, -0.6], 'shock', ['facepalm', 'just'], prop='brick:wood', face=-1)],
  cam('close', 'critic', 'in', -10), [['just', cam('mid', 'critic', 'orbitR', 10)]], level=1,
  card={'big': 'OOPS', 'at': 'just', 'color': 'berry'})

# ================= ESC 2: the boom
b('esc2', SCHOOL, "And the bricks are a hit. Kids build houses, spaceships, castles, whatever they can imagine. Because the bricks fit together in so many ways.",
  [c('fan', [-1.4, -2.0], 'type', ['excited', 'spaceships', 'cheer', 'imagine'], prop='brick'), c('fan2', [1.6, -2.0], 'type', ['dance', 'castles'], prop='brick:#2fa050', face=-1)],
  cam('mid', ['fan', 'fan2'], 'in', 10), [['spaceships', cam('close', 'fan', 'push', 10)], ['imagine', cam('wide', ['fan', 'fan2'], 'out', 0, h=2.0)]], level=2)
b('esc2', SCHOOL, "How many ways? LEGO did the math. Just six of the classic bricks with eight bumps can be put together in more than nine hundred fifteen million different ways.",
  [c('god', [0.25, -4.5], 'point', ['count', 'six', 'shock', 'nine'], prop='brick'), c('fan2', [1.6, -2.0], 'dizzy', ['fall', 'nine'], prop='brick', face=-1)],
  cam('wide', 'board', 'in', 0, h=2.2), [['six', cam('mid', 'god', 'push', 10)], ['nine', cam('close', 'fan2', 'in', -10)]], level=2,
  card={'big': '915 MILLION', 'sub': 'WAYS WITH 6 BRICKS', 'at': 'nine', 'color': 'lemon'}, fx='shake')
b('esc2', SCHOOL, "Nine hundred fifteen million. From six bricks. You could build a new thing every second for almost thirty years and never repeat yourself.",
  [c('fan', [-1.4, -2.0], 'type', ['surprised', 'second', 'laugh', 'repeat'], prop='brick'), c('god', [0.25, -4.5], 'wink', ['proud', 'repeat'], prop='brick:#ffd23f')],
  cam('mid', ['fan', 'god'], 'orbitR', 10, focus='fan'), [['second', cam('close', 'fan', 'push', 10)], ['repeat', cam('close', 'god', 'in', 0)]], level=2,
  card={'big': '~29 YEARS', 'sub': 'ONE BUILD PER SECOND', 'at': 'thirty', 'color': 'mint'})
b('esc2', PARK, "In nineteen sixty-eight, LEGO even opens its own theme park in Billund. A whole park full of things built from bricks. It's called LEGOLAND.",
  [c('fan', [-1.2, 0.6], 'cheer', ['run', 'park', 'dance', 'LEGOLAND'], prop='brick', move=[['park', [0.2, 0.6]]]), c('god', [1.6, 0.6], 'wave', ['proud', 'LEGOLAND'], prop='brick:#2a6fd8', face=-1)],
  cam('wide', ['fan', 'god'], 'crane', 0), [['park', cam('mid', 'fan', 'in', 10)], ['LEGOLAND', cam('wide', ['fan', 'god'], 'orbitR', 15)]], level=2,
  card={'big': 'LEGOLAND', 'sub': '1968', 'at': 'LEGOLAND', 'color': 'lemon'}, fx='flash')
b('esc2', LAB, "In nineteen seventy-eight, LEGO adds little people. The minifigure. With a smiley face, arms that move, and hands that can hold things.",
  [c('worker', [1.2, -0.8], 'present', ['cheer', 'minifigure', 'wave', 'arms', 'count', 'hold'], prop='brick:#ffd23f', face=-1), c('fan', [-1.2, -0.8], 'excited', ['dance', 'smiley'], prop='brick')],
  cam('mid', ['worker', 'fan'], 'in', 10, focus='worker'), [['minifigure', cam('close', 'worker', 'push', -10)], ['hold', cam('mid', ['worker', 'fan'], 'orbitL', 10)]], level=2,
  card={'big': 'MINIFIGURES', 'sub': '1978', 'at': 'minifigure', 'color': 'mint'})
b('esc2', SCHOOL, "And let's be honest. LEGO also created the most painful thing in the world to step on with bare feet.",
  [c('fan2', [1.6, -2.0], 'shock', ['cry', 'painful', 'fall', 'feet'], prop='brick', face=-1)],
  cam('mid', 'fan2', 'in', -10), [['feet', cam('close', 'fan2', 'push', 0)]], level=2,
  card={'big': 'OUCH!', 'at': 'step', 'color': 'berry'}, fx='shake')
b('esc2', VILLAGE_G, "Little Billund grows with it. In the nineteen-sixties, LEGO even helps build an airport there, so visitors and business people can fly in. An airport. For a village of farms.",
  [c('god', [-1.6, -1.2], 'proud', ['point', 'airport', 'laugh', 'farms'], prop='brick', enter=[-6, -1.2]), c('buyer', [1.2, -1.0], 'surprised', ['cheer', 'airport'], prop='bag', face=-1)],
  cam('wide', ['god', 'buyer'], 'crane', 0), [['airport', cam('mid', 'god', 'in', 10)], ['farms', cam('close', 'buyer', 'push', -10)]], level=2,
  card={'big': 'AN AIRPORT!', 'sub': 'FOR A TINY VILLAGE', 'at': 'airport', 'color': 'mint'})
b('esc2', FACTORY_B, "In the nineteen-eighties and nineties, there are LEGO trains, pirates, space stations and castles. Kids can build whole worlds.",
  [c('fan', [-1.2, -0.2], 'type', ['excited', 'pirates', 'cheer', 'worlds'], prop='brick:#5a6270'), c('fan2', [1.4, -0.2], 'present', ['dance', 'castles'], prop='brick:#2fa050', face=-1, enter=[6, -0.2])],
  cam('mid', ['fan', 'fan2'], 'in', 10, focus='fan'), [['pirates', cam('close', 'fan', 'push', 10)], ['worlds', cam('wide', ['fan', 'fan2'], 'out', 0)]], level=2,
  card={'big': 'WHOLE WORLDS', 'at': 'worlds', 'color': 'lemon'})
b('esc2', FACTORY_B, "For years and years, LEGO grows and grows. Kids all over the world have a box of bricks under their bed. Ole's dream comes true. Sell these bricks all over the world.",
  [c('worker', [-1.2, -0.2], 'type', ['cheer', 'grows'], prop='brick'), c('kjeld', [1.4, -0.2], 'proud', ['present', 'world'], prop='brick:#ffd23f', face=-1, enter=[6, -0.2])],
  cam('wide', ['worker', 'kjeld'], 'truckR', 10), [['grows', cam('mid', 'worker', 'in', 10)], ['world', cam('close', 'kjeld', 'push', -10)]], level=2,
  card={'big': 'ALL OVER THE WORLD', 'at': 'world', 'color': 'mint'})

# ================= ESC 2b: crisis
b('esc2', BOARD0, "But here's the crazy part. By the late nineteen-nineties, LEGO gets into big trouble.",
  [c('kjeld', [-5.0, -3.4], 'nervous', ['shock', 'trouble'], prop='paper')],
  cam('close', 'kjeld', 'in', 15), [['trouble', cam('mid', 'kjeld', 'orbitR', 10)]], level=2,
  card={'big': 'BIG TROUBLE', 'at': 'trouble', 'color': 'berry'}, fx='shake')
b('esc2', BOARD0, "One problem: in nineteen eighty-one, LEGO's old brick patent ran out. Now other companies can make bricks that look almost the same.",
  [c('kjeld', [-5.0, -3.4], 'angry', ['shock', 'ran', 'facepalm', 'same'], prop='contract'), c('rival', [-3.6, -2.6], 'smug', ['present', 'same'], prop='brick:#ff8a3d', face=-1, enter=[0, -1.0])],
  cam('mid', ['kjeld', 'rival'], 'in', 20, focus='kjeld'), [['ran', cam('close', 'kjeld', 'push', 10)], ['same', cam('close', 'rival', 'in', -10)]], level=2,
  card={'big': 'COPYCATS', 'at': 'same', 'color': 'slate'})
b('esc2', BOARD0, "Many kids start to think bricks are for little kids. They play video games instead. So LEGO tries everything. More theme parks. Clothes. Video games. TV shows. Way too many new toys, all at once.",
  [c('kjeld', [-5.0, -3.4], 'pitch', ['count', 'parks', 'present', 'Clothes', 'dizzy', 'once'], prop='tablet'), c('rival', [-3.6, -2.6], 'type', ['laugh', 'video'], prop='gamepad', face=-1)],
  cam('mid', ['kjeld', 'rival'], 'in', 20, focus='kjeld'), [['parks', cam('close', 'kjeld', 'push', 10)], ['once', cam('mid', ['kjeld', 'rival'], 'orbitL', 10)]], level=2,
  card={'big': 'TOO MUCH AT ONCE', 'at': 'once', 'color': 'slate'})
b('esc2', BOARD, "In nineteen ninety-eight, LEGO loses money for the first time ever. And in two thousand four, it loses one hundred seventy-four million pounds in a single year.",
  [c('kjeld', [-5.0, -3.4], 'shock', ['cry', 'first', 'dizzy', 'hundred'], prop='paper'), c('god', [-3.6, -2.6], 'facepalm', ['sad', 'hundred'], face=-1)],
  cam('mid', ['kjeld', 'god'], 'in', 20, focus='kjeld'), [['first', cam('close', 'kjeld', 'push', 10)], ['hundred', cam('close', 'god', 'in', -10)]], level=2,
  card={'big': '-£174 MILLION', 'sub': 'IN ONE YEAR, 2004', 'at': 'hundred', 'color': 'berry'}, fx='shake')
b('esc2', BOARD, "One LEGO boss later said the company was almost bankrupt. Bankrupt means a company has so little money left, it has to close.",
  [c('kjeld', [-5.0, -3.4], 'scared', ['nervous', 'bankrupt', 'cry', 'close'], prop='money')],
  cam('close', 'kjeld', 'in', 15), [['bankrupt', cam('mid', 'kjeld', 'out', 10)]], level=2,
  card={'big': '"ALMOST BANKRUPT"', 'at': 'bankrupt', 'color': 'berry'})
b('esc2', BOARD, "Another LEGO boss later admitted: we failed to innovate enough. Innovate means coming up with good new ideas. For a company built on imagination, that hurts.",
  [c('kjeld', [-5.0, -3.4], 'embarrassed', ['facepalm', 'failed', 'sad', 'hurts'], prop='paper')],
  cam('mid', 'kjeld', 'orbitR', 15), [['failed', cam('close', 'kjeld', 'push', 10)]], level=2,
  card={'big': '"WE FAILED"', 'sub': 'TO COME UP WITH NEW IDEAS', 'at': 'failed', 'color': 'slate'})
b('esc2', NEWS, "Out there, people start to wonder. Is it over for LEGO? Are bricks just old-fashioned now?",
  [c('critic', [1.6, -0.6], 'smug', ['laugh', 'over', 'shrug', 'old-fashioned'], prop='paper', face=-1), c('anchor', [-1.6, -0.6], 'talk', ['think', 'over'], prop='mic')],
  cam('mid', ['critic', 'anchor'], 'orbitR', 10, focus='critic'), [['over', cam('close', 'critic', 'push', -10)]], level=2,
  card={'big': 'GAME OVER?', 'at': 'over', 'color': 'slate'})

# ================= ESC 3: comeback
b('esc3', BOARD2, "In two thousand four, LEGO picks a new boss, Jorgen Vig Knudstorp. For the first time, the boss is not from the family.",
  [c('jorgen', [-3.6, -2.6], 'wave', ['proud', 'boss', 'determined', 'family'], prop='brick', face=-1, enter=[0, -1.0]), c('kjeld', [-5.0, -3.4], 'clap', ['nervous', 'family'])],
  cam('mid', ['jorgen', 'kjeld'], 'in', 20, focus='jorgen'), [['Knudstorp', cam('close', 'jorgen', 'push', -10)]], level=3,
  card={'big': 'NEW BOSS', 'sub': 'NOT FROM THE FAMILY', 'at': 'Knudstorp', 'color': 'mint'})
b('esc3', BOARD2, "It's like cleaning out a messy room and finding your favorite toy at the bottom of the box. He cuts the stuff that isn't working. LEGO even sells its theme parks. And the company goes back to what made it special in the first place. The brick.",
  [c('jorgen', [-3.6, -2.6], 'slam', ['point', 'sells', 'present', 'brick'], prop='brick', face=-1), c('kjeld', [-5.0, -3.4], 'shock', ['proud', 'brick'], prop='paper')],
  cam('mid', ['jorgen', 'kjeld'], 'orbitR', 10, focus='jorgen'), [['sells', cam('close', 'kjeld', 'push', 10)], ['brick', cam('close', 'jorgen', 'in', -10)]], level=3,
  card={'big': 'BACK TO THE BRICK', 'at': 'brick', 'color': 'lemon'}, fx='shake')
b('esc3', FACTORY_B, "Some of the smart moves were already there. Since nineteen ninety-nine, LEGO had sets based on famous space movies. Kids loved building ships they knew from the big screen. Later came superheroes, wizards, and even big sets for grown-ups. Today, lots of adults build with bricks too.",
  [c('fan', [-1.2, -0.2], 'type', ['excited', 'space', 'cheer', 'ships'], prop='brick:#5a6270'), c('worker', [1.4, -0.2], 'present', ['proud', 'loved'], prop='brick', face=-1)],
  cam('mid', ['fan', 'worker'], 'in', 10, focus='fan'), [['space', cam('close', 'fan', 'push', 10)], ['ships', cam('wide', ['fan', 'worker'], 'crane', 0)]], level=3,
  card={'big': 'MOVIE SETS', 'sub': 'SINCE 1999', 'at': 'space', 'color': 'mint'})
b('esc3', CINEMA, "And in twenty fourteen, the bricks get their own movie. The LEGO Movie, with a song that gets stuck in everybody's head: Everything Is Awesome. It makes about four hundred sixty-eight million dollars around the world.",
  [c('fan', [-1.6, 0.6], 'laugh', ['dance', 'movie', 'cheer', 'hundred'], prop='popcorn'), c('fan2', [1.6, 0.6], 'cheer', ['present', 'hundred'], prop='brick', face=-1)],
  cam('wide', ['fan', 'fan2'], 'in', 0), [['movie', cam('mid', 'fan', 'in', 10)], ['hundred', cam('wide', ['fan', 'fan2'], 'orbitR', 10)]], level=3,
  card={'big': '$468 MILLION', 'sub': 'THE LEGO MOVIE', 'at': 'hundred', 'color': 'lemon'}, fx='flash')
b('esc3', NEWS14, "And that same year, something nobody would have believed ten years earlier. LEGO passes the company that makes Barbie. It becomes the biggest toy company in the world.",
  [c('anchor', [-1.6, -0.6], 'talk', ['shock', 'passes', 'cheer', 'biggest'], prop='mic'), c('rival', [1.6, -0.6], 'shock', ['cry', 'biggest'], face=-1)],
  cam('mid', ['anchor', 'rival'], 'in', 10, focus='anchor'), [['passes', cam('close', 'rival', 'push', -10)], ['biggest', cam('close', 'anchor', 'in', 10)]], level=3,
  card={'big': 'NUMBER ONE', 'sub': 'BIGGEST TOY COMPANY', 'at': 'biggest', 'color': 'lemon'}, fx='shake')
b('esc3', NEWS14, "From almost bankrupt, to number one. In about ten years. Today there are LEGO stores and LEGOLAND parks in many countries.",
  [c('jorgen', [-1.6, -0.6], 'proud', ['cheer', 'number'], prop='brick:#ffd23f'), c('anchor', [1.6, -0.6], 'clap', ['laugh', 'ten'], prop='mic', face=-1)],
  cam('mid', ['jorgen', 'anchor'], 'orbitL', 10), [['number', cam('close', 'jorgen', 'push', 10)]], level=3,
  card={'big': 'BROKE → #1', 'at': 'number', 'color': 'mint'})

# ================= YOU SEE
b('yousee', SHOP, "You see, it all started with a carpenter, a wooden duck, and three fires. Ole Kirk Christiansen loved wood. But he was willing to bet everything on something new.",
  [c('ole', [-0.6, -0.6], 'proud', ['present', 'wood', 'determined', 'new'], prop='brick:wood')],
  cam('mid', 'ole', 'in', 10), [['new', cam('close', 'ole', 'push', 0)]])
b('yousee', LAB, "And the plastic brick wasn't a hit because it was fancy. It was a hit because of one tiny detail. It clicks. It holds. And it lets you build anything.",
  [c('god', [-1.2, -0.8], 'present', ['count', 'tiny', 'excited', 'clicks', 'cheer', 'anything'], prop='brick')],
  cam('close', 'god', 'in', 10), [['clicks', cam('extreme', 'god', 'push', 0)], ['anything', cam('mid', 'god', 'out', 10)]],
  card={'big': 'CLICK. HOLD. BUILD.', 'at': 'clicks', 'color': 'mint'})

# ================= PAYOFF
b('payoff', NEWS, "So the journalist who said plastic would never take the place of good, solid wooden toys?",
  [c('critic', [1.6, -0.6], 'smug', ['proud', 'never'], prop='brick:wood', face=-1)],
  cam('mid', 'critic', 'in', -10), [['never', cam('close', 'critic', 'push', 0)]])
b('payoff', HQ, "LEGO hasn't made a wooden toy since nineteen sixty. And its plastic bricks built the biggest toy company in the world.",
  [c('god', [-1.0, 0.0], 'proud', ['present', 'wooden', 'cheer', 'biggest'], prop='brick'), c('critic', [1.4, 0.0], 'shock', ['facepalm', 'biggest'], prop='brick:wood', face=-1, enter=[6, 0.0])],
  cam('wide', ['god', 'critic'], 'in', 10, focus='god'), [['wooden', cam('close', 'critic', 'push', -10)], ['biggest', cam('wide', ['god', 'critic'], 'crane', 0)]],
  card={'big': 'NEVER SAY NEVER', 'at': 'biggest', 'color': 'lemon'}, fx='flash')
b('outro', LOT, "Follow for more true stories like this.",
  [c('ole', [-1.6, 0.0], 'wave', prop='brick:wood'), c('god', [0.0, 0.1], 'wave', prop='brick'), c('critic', [1.6, 0.2], 'facepalm', face=-1)],
  cam('wide', ['ole', 'god', 'critic'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'lego_plastic_never', 'long': True,
  'highlight': ['LEGO', 'never', 'plastic', 'wooden', 'fire', 'Click', 'bricks', 'brick', 'bankrupt', 'biggest', 'Ole', 'Godtfred', 'million', 'returned'],
  'caps': [['nineteen sixteen', '1916'], ['nineteen twenty-four', '1924'], ['nineteen twenty-nine', '1929'], ['nineteen thirty-four', '1934'], ['nineteen forty-two', '1942'],
           ['nineteen forty-seven', '1947'], ['nineteen forty-nine', '1949'], ['nineteen-fifties', '1950s'], ['nineteen fifty-eight', '1958'], ['nineteen sixty-eight', '1968'],
           ['nineteen sixty', '1960'], ['nineteen-nineties', '1990s'], ['nineteen-sixties', '1960s'], ['nineteen-eighties', '1980s'], ['nineteen ninety-eight', '1998'], ['nineteen ninety-nine', '1999'], ['two thousand four', '2004'],
           ['twenty fourteen', '2014'], ['nine hundred fifteen million', '915 million'], ['one hundred seventy-four million pounds', '£174 million'],
           ['four hundred sixty-eight million dollars', '$468 million'], ['thirty years', '30 years'], ['ten years', '10 years'], ['nineteen seventy-eight', '1978'], ['nineteen eighty-one', '1981']],
  'cast': CAST,
  'thumb': {'top': '"PLASTIC TOYS?', 'big': 'NEVER!"', 'pill': 'THEN LEGO BECAME #1', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'critic', 'pose': 'laugh', 'prop': 'brick:wood', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
