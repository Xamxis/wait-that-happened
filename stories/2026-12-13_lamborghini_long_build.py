# Generator for the 2026-12-13 long video (Enzo Ferrari mocks tractor maker Ferruccio Lamborghini -> Lamborghini cars), 3D "cine" style, landscape.
# python3 stories/2026-12-13_lamborghini_long_build.py <out.json>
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
def car(id, frm, to, dur=6, col='#f2c230', typ='sports', **kw):
    d = {'id': id, 'type': typ, 'col': col, 'from': frm, 'to': to, 'dur': dur}; d.update(kw); return d

# ---------------- locations
FARM = {'type': 'park', 'golden': True, 'props': [{'type': 'hayBale', 'at': [3.2, -2.4]}, {'type': 'hayBale', 'at': [4.0, -3.4], 's': 1.1}, {'type': 'woodFence', 'at': [-3.6, -3.0]}, {'type': 'windmill', 'at': [6.5, -12]}, {'type': 'well', 'at': [-4.6, -1.4]}]}
FARM_D = {**FARM, 'golden': False}
WORKSHOP = {'type': 'garage', 'carCol': '#3a8a3a', 'props': [{'type': 'workbench', 'at': [-2.6, -1.6]}, {'type': 'toolbox', 'at': [2.6, -1.2]}, {'type': 'gear', 'at': [-1.4, -2.2], 's': 1.2}, {'type': 'oilDrum', 'at': [3.4, -1.8]}]}
TFACT = {'type': 'factory', 'col': '#3a8a3a', 'text': 'LAMBORGHINI TRACTORS', 'props': [{'type': 'tractor', 'at': [2.6, -1.0], 's': 1.3}, {'type': 'tractor', 'at': [-3.0, -1.4], 's': 1.3, 'col': '#c8352b'}, {'type': 'conveyor', 'at': [0, -3.4]}, {'type': 'gear', 'at': [4.2, -2.6]}]}
FIELD = {'type': 'desert', 'golden': True, 'props': [{'type': 'hayBale', 'at': [-4.0, -2.0]}, {'type': 'hayBale', 'at': [4.4, -2.6]}, {'type': 'sunflower', 'at': [-2.6, -2.8]}, {'type': 'sunflower', 'at': [2.2, -3.2]}]}
TOWN = {'type': 'town', 'sign': 'CENTO', 'window': 'CAFE  BAR'}
TOWN_G = {**TOWN, 'golden': True}
VILLA = {'type': 'living', 'tv': False, 'props': [{'type': 'moneyStack', 'at': [2.4, -2.8]}, {'type': 'grandClock', 'at': [-3.8, -4.2]}]}
GARAGE_F = {'type': 'garage', 'carCol': '#d8302a', 'props': [{'type': 'toolbox', 'at': [2.6, -1.2]}, {'type': 'workbench', 'at': [-2.8, -1.6]}]}
SHOP = {'type': 'supermarket', 'sign': 'SPARE PARTS'}
MARANELLO = {'type': 'hq', 'sign': 'FERRARI'}
ENZO_OFFICE = {'type': 'boardroom', 'sign': 'FERRARI', 'screen': 'TRACTOR\nDRIVER?'}
ROAD = {'type': 'desert', 'props': [{'type': 'streetSign', 'at': [3.4, -2.2]}, {'type': 'cactus', 'at': [-4.4, -3.2]}]}
CAFE = {'type': 'diner'}
NEWFACT = {'type': 'factory', 'col': '#f2c230', 'text': 'AUTOMOBILI LAMBORGHINI', 'props': [{'type': 'toolbox', 'at': [3.6, -1.2]}, {'type': 'scaffolding', 'at': [-4.6, -2.6]}, {'type': 'conveyor', 'at': [0, -3.4]}]}
LAB = {'type': 'lab', 'board': 'V12 ENGINE\n= 12 CYLINDERS'}
SHOW63 = {'type': 'museum', 'sign': 'TURIN MOTOR SHOW 1963', 'paintings': False}
SHOW64 = {'type': 'museum', 'sign': 'GENEVA MOTOR SHOW 1964', 'paintings': False}
SHOW66 = {'type': 'concert', 'screen': 'GENEVA 1966\nMIURA'}
SHOW71 = {'type': 'concert', 'screen': 'GENEVA 1971\nCOUNTACH'}
SCHOOL = {'type': 'school', 'board': 'ENGINE IN FRONT\nvs\nENGINE BEHIND YOU'}
NEWS = {'type': 'newsroom', 'screen': 'TRACTOR MAN\nBEATS FERRARI?', 'sign': 'CAR NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'FUEL PRICES\nUP UP UP', 'sign': 'NEWS'}
BEDROOM = {'type': 'living', 'tv': False, 'wall': '#3b4f7a', 'props': [{'type': 'bed', 'at': [2.6, -3.4]}, {'type': 'paintingFrame', 'at': [-1.8, -5.6]}]}
VINE = {'type': 'park', 'golden': True, 'props': [{'type': 'woodFence', 'at': [-3.4, -2.4]}, {'type': 'woodFence', 'at': [3.4, -2.4]}, {'type': 'flowerBed', 'at': [0.0, -3.4]}, {'type': 'tractor', 'at': [4.6, -3.8], 's': 1.2}]}
TRACK = {'type': 'stadium', 'score': 'LAMBO  vs  FERRARI'}
LOT = {'type': 'lot', 'props': [{'type': 'tractor', 'at': [-4.4, -2.4], 's': 1.4}, {'type': 'trafficCone', 'at': [3.6, -1.4]}, {'type': 'trafficCone', 'at': [4.2, -2.2]}]}

CAST = {
 'ferru': {'preset': 'mechanic1', 'skin': '#e9b48c', 'hair': '#2e211b', 'hairStyle': 'swoop', 'beard': False, 'mustache': False, 'build': 'round', 'shirt': '#ffffff', 'outfit': 'overalls', 'outfitCol': '#3a6a3a'},
 'ferruS': {'preset': 'ceo2', 'skin': '#e9b48c', 'hair': '#2e211b', 'hairStyle': 'swoop', 'beard': False, 'mustache': False, 'build': 'round', 'shirt': '#ffffff', 'jacket': '#8a6a40', 'tie': '#f2c230', 'glasses': False, 'earrings': False, 'lashes': False},
 'enzo': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#e8e8e8', 'hairStyle': 'slick', 'beard': False, 'jacket': '#1d1d24', 'tie': '#d8302a', 'glasses': True, 'build': 'slim'},
 'mech': {'preset': 'mechanic2', 'shirt': '#d8302a'},
 'mech2': {'preset': 'mechanic1', 'shirt': '#3a8a3a', 'hair': '#6b4630'},
 'farmer': {'preset': 'farmer1'},
 'farmer2': {'preset': 'farmer2'},
 'bizz': {'preset': 'inventor1', 'hair': '#1d1433', 'hairStyle': 'slick', 'shirt': '#f4efe2', 'earrings': False, 'lashes': False, 'mustache': True},
 'designer': {'preset': 'artist1', 'shirt': '#ff8a3d'},
 'reporter': {'preset': 'reporter1', 'jacket': '#2f6fd8'},
 'fan': {'preset': 'tourist1'},
 'fan2': {'preset': 'student2', 'shirt': '#ffd23f'},
 'clerk': {'preset': 'clerk1'},
 'host': {'preset': 'host1', 'jacket': '#3a3356'},
 'teacher': {'preset': 'teacher1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}
YEL = '#f2c230'; RED = '#d8302a'; ORG = '#ff8a3d'; GRN = '#3fae5a'

# ================= HOOK
b('hook', TOWN, "A tractor maker once got so angry at Ferrari, he built his own supercar. Spoiler: it did not go well for Ferrari.",
  [c('ferru', [-1.4, 1.0], 'angry', ['determined', 'built', 'wink', 'Spoiler'], prop='clutch'), c('enzo', [1.6, 0.6], 'laugh', ['smug', 'built', 'shock', 'Spoiler'], face=-1)],
  cam('mid', ['ferru', 'enzo'], 'in', 12, focus='ferru'), [['built', cam('wide', ['ferru', 'enzo'], 'orbitR', 0)]],
  card={'big': 'TRACTOR vs FERRARI', 'sub': 'A TRUE STORY', 'at': 0, 'color': 'lemon'}, fx='shake',
  vehicles=[car('lambo1', [-40, 4.5], [40, 4.5], 4, YEL, start='built', cruise=True)])
b('hook', ENZO_OFFICE, "His Ferrari kept breaking down. So he went to complain to the boss, Enzo Ferrari himself. And according to his own story, Enzo basically told him: go back to your tractors.",
  [c('ferru', [-3.6, -2.6], 'angry', ['slam', 'complain', 'shock', 'tractors'], prop='clutch', face=-1, enter=[0, -2.0], enterAt='complain'), c('enzo', [-5.0, -3.4], 'cross', ['smug', 'Enzo', 'laugh', 'tractors'])],
  cam('mid', ['ferru', 'enzo'], 'in', 20, focus='enzo'), [['Enzo', cam('close', 'enzo', 'push', 15)], ['tractors', cam('close', 'ferru', 'push', -10)]],
  card={'big': 'GO BACK TO YOUR TRACTORS', 'at': 'go', 'color': 'berry'})
b('hook', NEWFACT, "Big mistake. Because that tractor maker was Ferruccio Lamborghini. And this is the true story of how one rude answer created the wildest cars on the planet.",
  [c('ferruS', [-1.2, 0.4], 'proud', ['present', 'Lamborghini', 'cheer', 'wildest'], prop='sign:LAMBORGHINI'), c('mech2', [1.6, 0.2], 'clap', ['excited', 'wildest'], face=-1)],
  cam('wide', ['ferruS', 'mech2'], 'crane', 0), [['Lamborghini', cam('mid', 'ferruS', 'in', 10)], ['wildest', cam('wide', ['ferruS', 'mech2'], 'orbitL', -10)]],
  card={'big': 'LAMBORGHINI', 'sub': 'BORN FROM AN INSULT', 'at': 'Lamborghini', 'color': 'lemon'}, fx='shake',
  vehicles=[car('lambo2', [-14, -0.6], [-4, -0.6], 3, YEL, stop=True, start='wildest')])

# ================= SETUP: farm boy -> tractors -> rich
b('setup', FARM, "Let's go back to Italy, about a hundred years ago. A boy named Ferruccio grows up on a farm near a city called Ferrara.",
  [c('ferru', [-1.0, 0.0], 'wave', ['idle', 'Ferruccio', 'point', 'Ferrara'], enter=[-6, 0.2])],
  cam('wide', 'ferru', 'truckR', 10), [['Ferruccio', cam('mid', 'ferru', 'in', 15)]],
  card={'big': 'ITALY', 'sub': 'ABOUT 100 YEARS AGO', 'at': 'Italy', 'color': 'mint'})
b('setup', FARM, "His family grows grapes and vegetables. Everybody expects Ferruccio to become a farmer too, and take over the farm one day.",
  [c('ferru', [-1.0, 0.0], 'bored', ['nervous', 'expects']), c('farmer', [1.4, 0.0], 'point', ['proud', 'farmer'], face=-1, enter=[6, 0])],
  cam('mid', ['ferru', 'farmer'], 'orbitL', 10), [['expects', cam('close', 'farmer', 'push', -10)]])
b('setup', FARM, "But Ferruccio doesn't care about vegetables. He cares about machines. Engines. Gears. Anything with a motor.",
  [c('ferru', [-1.0, 0.0], 'disgust', ['excited', 'machines', 'present', 'Gears', 'cheer', 'motor'], prop='clutch'), c('farmer', [1.4, 0.0], 'confused', ['facepalm', 'machines'], face=-1)],
  cam('mid', 'ferru', 'in', 15), [['machines', cam('close', 'ferru', 'push', 0)], ['motor', cam('wide', ['ferru', 'farmer'], 'out', 10)]])
b('setup', WORKSHOP, "He takes apart every machine he can find, just to see how it works. Then he puts it back together. Usually.",
  [c('ferru', [-0.8, 0.4], 'type', ['think', 'works', 'present', 'back', 'embarrassed', 'Usually'], prop='clutch')],
  cam('mid', 'ferru', 'orbitR', 15), [['back', cam('close', 'ferru', 'push', 5)], ['Usually', cam('wide', 'ferru', 'out', 0)]])
b('setup', WORKSHOP, "He becomes a mechanic. Someone who fixes engines and machines. And he is really, really good at it.",
  [c('ferru', [-0.8, 0.4], 'proud', ['thumbs', 'mechanic', 'cheer', 'good'], prop='clutch'), c('mech2', [1.6, 0.4], 'shock', ['clap', 'good'], face=-1, enter=[6, 0.4])],
  cam('wide', ['ferru', 'mech2'], 'in', 0), [['mechanic', cam('mid', 'ferru', 'in', 10)], ['good', cam('mid', ['ferru', 'mech2'], 'orbitL', 0)]],
  card={'big': 'MECHANIC', 'sub': 'FIXES ENGINES', 'at': 'mechanic', 'color': 'mint'})
b('setup', WORKSHOP, "Give him a broken engine and a wrench, and he is happier than anyone at a birthday party.",
  [c('ferru', [-0.8, 0.4], 'excited', ['type', 'wrench', 'dance', 'party'], prop='clutch')],
  cam('close', 'ferru', 'in', 10), [['wrench', cam('mid', 'ferru', 'orbitR', 15)], ['party', cam('wide', 'ferru', 'out', 0)]])
b('setup', FIELD, "In the late nineteen-forties, Italy's farmers have a big problem. Lots of fields. Not enough tractors. Most of them still plow with animals. Slow, tired, and very hungry animals.",
  [c('farmer', [-1.0, 0.2], 'sad', ['cry', 'tractors', 'shrug', 'animals']), c('farmer2', [1.4, 0.2], 'nervous', ['facepalm', 'Lots'], face=-1)],
  cam('wide', ['farmer', 'farmer2'], 'crane', 0), [['Lots', cam('mid', 'farmer', 'in', 10)], ['animals', cam('wide', ['farmer', 'farmer2'], 'truckL', 0)]],
  card={'big': 'NOT ENOUGH TRACTORS', 'at': 'Not', 'color': 'berry'})
b('setup', WORKSHOP, "Ferruccio has an idea. He grabs old engines and spare parts that nobody needs anymore, and builds his own tractors from them.",
  [c('ferru', [-0.8, 0.4], 'think', ['excited', 'grabs', 'type', 'builds', 'cheer', 'tractors'], prop='clutch'), c('mech2', [1.6, 0.4], 'count', ['shock', 'tractors'], face=-1, prop='paper')],
  cam('mid', 'ferru', 'in', 15), [['grabs', cam('mid', ['ferru', 'mech2'], 'orbitR', 10)], ['tractors', cam('close', 'ferru', 'push', 0)]])
b('setup', FIELD, "And they work. Farmers love them. In nineteen forty-eight, he starts his own company: Lamborghini Tractors.",
  [c('farmer', [-1.4, 0.4], 'cheer', ['dance', 'love']), c('ferru', [1.0, 0.6], 'proud', ['present', 'Lamborghini'], face=-1, prop='sign:TRACTORS')],
  cam('wide', ['farmer', 'ferru'], 'in', 0), [['love', cam('mid', 'farmer', 'in', 10)], ['Lamborghini', cam('mid', 'ferru', 'orbitL', 0)]],
  card={'big': 'LAMBORGHINI TRACTORS', 'sub': 'STARTED 1948', 'at': 'Lamborghini', 'color': 'mint'},
  vehicles=[car('trac1', [-14, -1.8], [8, -1.8], 7, GRN, 'tractor', cruise=True)])
b('setup', TFACT, "Soon his factory builds thousands of them. Big ones. Strong ones. Tractors that pull plows through mud all day long, and never complain.",
  [c('ferru', [-0.4, 0.6], 'point', ['count', 'thousands', 'present', 'Strong', 'cheer', 'mud'], prop='clutch'), c('mech2', [1.8, 0.6], 'type', ['thumbs', 'Strong'], face=-1, prop='laptop')],
  cam('wide', ['ferru', 'mech2'], 'truckR', 0), [['thousands', cam('mid', 'ferru', 'in', 10)], ['mud', cam('wide', ['ferru', 'mech2'], 'orbitR', 0)]],
  card={'big': 'THOUSANDS OF TRACTORS', 'at': 'thousands', 'color': 'lemon'})
b('setup', VILLA, "And Ferruccio gets rich. Really rich. So rich that he can buy any car he wants.",
  [c('ferruS', [-1.2, -2.6], 'count', ['cheer', 'Really', 'smug', 'any'], prop='money')],
  cam('mid', 'ferruS', 'in', 15), [['Really', cam('close', 'ferruS', 'push', 0)], ['any', cam('mid', 'ferruS', 'orbitL', 0)]],
  card={'big': 'RICH!', 'sub': 'FROM TRACTORS', 'at': 'rich', 'color': 'mint'})
b('setup', VILLA, "A big house. Nice suits. And a garage full of shiny toys. Grown-up toys. With engines.",
  [c('ferruS', [-1.2, -2.6], 'proud', ['present', 'suits', 'wink', 'engines'], prop='trophy')],
  cam('mid', 'ferruS', 'orbitR', 15), [['suits', cam('close', 'ferruS', 'push', 0)], ['engines', cam('mid', 'ferruS', 'in', 0)]],
  vehicles=[car('ferr0', [-40, 6.5], [40, 6.5], 4, RED, start='engines', cruise=True)])
b('setup', TOWN_G, "And he does. He buys fancy sports cars. He drives them around town and loves every second of it.",
  [c('ferruS', [-1.6, 1.0], 'wave', ['excited', 'fancy', 'dance', 'loves']), c('fan', [1.8, 0.8], 'shock', ['clap', 'loves'], face=-1, prop='coffee')],
  cam('wide', ['ferruS', 'fan'], 'truckR', 0), [['drives', cam('mid', 'ferruS', 'in', 10)]],
  vehicles=[car('ferr1', [-40, 4.5], [40, 4.5], 4.5, RED, start='drives', cruise=True)])
b('setup', TOWN_G, "One of his favorites is a Ferrari. Back then, Ferrari makes some of the fastest and most famous cars in the world.",
  [c('ferruS', [-1.6, 1.0], 'proud', ['present', 'fastest', 'thumbs', 'famous'], prop='sign:FERRARI 250 GT'), c('fan', [1.8, 0.8], 'excited', ['cheer', 'famous'], face=-1)],
  cam('mid', 'ferruS', 'orbitL', 10), [['fastest', cam('wide', ['ferruS', 'fan'], 'in', 0)]],
  card={'big': 'FERRARI', 'sub': 'FAST + FAMOUS', 'at': 'Ferrari', 'color': 'berry'},
  vehicles=[car('ferr2', [3.2, 3.0], [3.2, 3.0], 1, RED, ry=0.4)])
b('setup', TOWN_G, "But there's a problem. His Ferrari keeps breaking down. Again. And again. And again.",
  [c('ferruS', [-1.6, 1.0], 'shock', ['angry', 'Again', 'facepalm', 'again']), c('fan', [1.8, 0.8], 'laugh', ['point', 'again'], face=-1)],
  cam('mid', 'ferruS', 'in', 15), [['Again', cam('close', 'ferruS', 'push', 0)], ['again.', cam('wide', ['ferruS', 'fan'], 'out', 0)]],
  card={'big': 'BROKEN. AGAIN.', 'at': 'problem', 'color': 'berry'}, fx='shake',
  vehicles=[car('ferr2', [3.2, 3.0], [3.2, 3.0], 1, RED, ry=0.4)])
b('setup', GARAGE_F, "The part that breaks is the clutch. That's the piece that connects the engine to the wheels. Without it, the car goes nowhere.",
  [c('mech', [-0.6, 0.4], 'present', ['point', 'connects', 'shrug', 'nowhere'], prop='clutch'), c('ferruS', [1.6, 0.4], 'think', ['confused', 'nowhere'], face=-1)],
  cam('mid', 'mech', 'in', 15), [['connects', cam('close', 'mech', 'push', 0)], ['nowhere', cam('mid', ['mech', 'ferruS'], 'orbitR', 0)]],
  card={'big': 'THE CLUTCH', 'sub': 'ENGINE → WHEELS', 'at': 'clutch', 'color': 'lemon'})
b('setup', GARAGE_F, "Think of the chain on a bike. If the chain breaks, you can pedal all you want. You're not going anywhere.",
  [c('mech', [-0.6, 0.4], 'shrug', ['present', 'chain', 'run', 'pedal', 'facepalm', 'anywhere'], prop='clutch'), c('ferruS', [1.6, 0.4], 'laugh', ['nervous', 'anywhere'], face=-1)],
  cam('mid', 'mech', 'orbitL', 15), [['pedal', cam('close', 'mech', 'push', 0)], ['anywhere', cam('mid', ['mech', 'ferruS'], 'in', 0)]])
b('setup', GARAGE_F, "Ferruccio sends the car to Ferrari to get it fixed. It comes back. And breaks again. Ferruccio is not amused.",
  [c('ferruS', [-0.6, 0.4], 'wave', ['nervous', 'back', 'angry', 'breaks'], prop='briefcase'), c('mech', [1.6, 0.4], 'thumbs', ['shrug', 'breaks'], face=-1, prop='clutch', enter=[6, 0.4], enterAt='back')],
  cam('wide', ['ferruS', 'mech'], 'in', 0), [['back', cam('mid', 'mech', 'in', -10)], ['breaks', cam('close', 'ferruS', 'push', 10)]], fx='shake')
b('setup', WORKSHOP, "So Ferruccio does what any mechanic would do. He opens it up himself.",
  [c('ferruS', [-0.8, 0.4], 'determined', ['type', 'opens'], prop='clutch')],
  cam('mid', 'ferruS', 'orbitL', 15), [['opens', cam('close', 'ferruS', 'push', 0)]])
b('setup', WORKSHOP, "And he finds something funny. The clutch inside his fancy Ferrari looks just like a clutch from his own tractors.",
  [c('ferruS', [-0.8, 0.4], 'suspicious', ['shock', 'funny', 'present', 'tractors'], prop='clutch'), c('mech2', [1.6, 0.4], 'confused', ['surprised', 'tractors'], face=-1, prop='clutch', enter=[6, 0.4])],
  cam('mid', ['ferruS', 'mech2'], 'in', 10), [['funny', cam('close', 'ferruS', 'push', 0)], ['tractors', cam('mid', ['ferruS', 'mech2'], 'orbitR', 0)]],
  card={'big': 'SAME CLUTCH?!', 'at': 'just', 'color': 'lemon'}, fx='shake')
b('setup', SHOP, "But there's one big difference. The Ferrari part costs way, way more.",
  [c('clerk', [-0.6, 0.4], 'smug', ['count', 'way'], prop='cheque:$$$$$'), c('ferruS', [1.6, 0.4], 'shock', ['fall', 'more'], face=-1)],
  cam('mid', ['clerk', 'ferruS'], 'in', 10), [['way', cam('close', 'ferruS', 'push', 0)]],
  card={'big': 'WAY MORE $$$', 'at': 'way', 'color': 'berry'}, fx='shake')
b('setup', SHOP, "Imagine buying a sandwich for one dollar. And then the exact same sandwich next door costs a hundred. That's how Ferruccio feels.",
  [c('ferruS', [1.6, 0.4], 'confused', ['count', 'same', 'angry', 'feels'], prop='burger', face=-1), c('clerk', [-0.6, 0.4], 'smug', ['laugh', 'hundred'], prop='money')],
  cam('mid', 'ferruS', 'in', -10), [['same', cam('mid', ['clerk', 'ferruS'], 'orbitL', 0)], ['feels', cam('close', 'ferruS', 'push', 0)]],
  card={'big': '$1 vs $100', 'sub': 'SAME SANDWICH', 'at': 'hundred', 'color': 'lemon'})
b('setup', WORKSHOP, "So Ferruccio fixes his Ferrari himself, with a better, stronger clutch. And it works.",
  [c('ferruS', [-0.8, 0.4], 'type', ['present', 'stronger', 'cheer', 'works'], prop='clutch:#d9b25a'), c('mech2', [1.6, 0.4], 'clap', ['thumbs', 'works'], face=-1)],
  cam('mid', 'ferruS', 'in', 15), [['stronger', cam('close', 'ferruS', 'push', 0)], ['works', cam('wide', ['ferruS', 'mech2'], 'out', 0)]])
b('setup', ROAD, "But he is still annoyed. He thinks: somebody should tell Enzo Ferrari that his cars have a problem. And who better than me?",
  [c('ferruS', [-0.6, 0.6], 'suspicious', ['think', 'somebody', 'determined', 'me'])],
  cam('mid', 'ferruS', 'orbitR', 10), [['somebody', cam('close', 'ferruS', 'push', 0)], ['me', cam('wide', 'ferruS', 'truckL', 0)]],
  vehicles=[car('ferr3', [-30, 3.4], [30, 3.4], 5, RED, start='Enzo', cruise=True)])

# ================= MOCK
b('mock', MARANELLO, "So in the spring of nineteen sixty-three, Ferruccio goes to the Ferrari factory in Maranello to see the big boss.",
  [c('ferruS', [-1.6, 0.4], 'determined', ['point', 'Maranello', 'nervous', 'boss'], prop='clutch', enter=[-6, 0.4])],
  cam('wide', 'ferruS', 'truckR', 0), [['Maranello', cam('mid', 'ferruS', 'in', 10)]],
  card={'big': 'SPRING 1963', 'sub': 'FERRARI FACTORY, MARANELLO', 'at': 'spring', 'color': 'mint'},
  vehicles=[car('ferr4', [3.6, 2.6], [3.6, 2.6], 1, RED, ry=0.3)])
b('mock', ENZO_OFFICE, "Enzo Ferrari is a legend. A racing man. He is proud, he is tough, and he does not like being told that his cars are bad. Not by anyone. And definitely not by a tractor maker.",
  [c('enzo', [-5.0, -3.4], 'proud', ['cross', 'tough', 'angry', 'bad'], prop='trophy')],
  cam('mid', 'enzo', 'in', 20), [['tough', cam('close', 'enzo', 'push', 10)], ['bad', cam('mid', 'enzo', 'orbitL', 0)]],
  card={'big': 'ENZO FERRARI', 'sub': 'THE BIG BOSS', 'at': 'Enzo', 'color': 'berry'})
b('mock', ENZO_OFFICE, "Ferruccio holds up the clutch and says: your cars break too much. I can help you fix them.",
  [c('ferruS', [-3.6, -2.6], 'present', ['pitch', 'break', 'point', 'help'], prop='clutch', face=-1), c('enzo', [-5.0, -3.4], 'suspicious', ['cross', 'help'])],
  cam('mid', ['ferruS', 'enzo'], 'in', 20, focus='ferruS'), [['break', cam('close', 'ferruS', 'push', -10)], ['help', cam('close', 'enzo', 'push', 15)]])
b('mock', ENZO_OFFICE, "Now think about that. A tractor maker walks into Ferrari's office and tells the king of race cars how to build cars. How do you think that went?",
  [c('enzo', [-5.0, -3.4], 'suspicious', ['angry', 'king', 'cross', 'went']), c('ferruS', [-3.6, -2.6], 'pitch', ['present', 'tells', 'nervous', 'went'], prop='clutch', face=-1)],
  cam('mid', ['enzo', 'ferruS'], 'orbitR', 15), [['king', cam('close', 'enzo', 'push', 15)], ['went', cam('close', 'ferruS', 'push', -10)]])
b('mock', ENZO_OFFICE, "Enzo looks at him. And then, according to Lamborghini, he says something like: you may be able to drive a tractor, but you will never be able to handle a Ferrari properly.",
  [c('enzo', [-5.0, -3.4], 'smug', ['laugh', 'tractor', 'point', 'never']), c('ferruS', [-3.6, -2.6], 'confused', ['shock', 'tractor', 'angry', 'properly'], prop='clutch', face=-1)],
  cam('close', 'enzo', 'in', 15), [['tractor', cam('mid', ['enzo', 'ferruS'], 'orbitR', 15)], ['properly', cam('close', 'ferruS', 'push', -10)]],
  card={'big': 'STICK TO TRACTORS!', 'sub': 'ACCORDING TO LAMBORGHINI', 'at': 'tractor', 'color': 'berry'}, fx='shake')
b('mock', ENZO_OFFICE, "Other versions of the story are a little different. In some, Enzo just calls him a farmer. Either way, it was not a compliment. And they all end the same way.",
  [c('enzo', [-5.0, -3.4], 'laugh', ['wave', 'farmer']), c('ferruS', [-3.6, -2.6], 'embarrassed', ['angry', 'same'], prop='clutch', face=-1)],
  cam('mid', ['enzo', 'ferruS'], 'orbitL', 15), [['farmer', cam('close', 'enzo', 'push', 15)], ['same', cam('close', 'ferruS', 'push', -10)]],
  card={'big': '"JUST A FARMER"', 'at': 'farmer', 'color': 'lemon'})
b('mock', MARANELLO, "Ferruccio is sent away. A rich, successful businessman, told off like a schoolboy.",
  [c('ferruS', [0.4, 0.6], 'sad', ['angry', 'businessman', 'cry', 'schoolboy'], prop='clutch', move=[['sent', [-4.0, 0.6]]]), c('enzo', [2.2, 0.2], 'wave', ['laugh', 'schoolboy'], face=-1)],
  cam('wide', ['ferruS', 'enzo'], 'truckL', 0), [['businessman', cam('mid', 'ferruS', 'in', 10)], ['schoolboy', cam('mid', 'enzo', 'in', -10)]],
  vehicles=[car('ferr4', [3.6, 2.6], [3.6, 2.6], 1, RED, ry=0.3)])
b('mock', ROAD, "And on the drive home, he gets angrier and angrier. Until he makes a decision. And this is where the story gets good.",
  [c('ferruS', [-0.6, 0.6], 'angry', ['slam', 'angrier', 'determined', 'decision'], prop='clutch')],
  cam('close', 'ferruS', 'in', 10), [['decision', cam('mid', 'ferruS', 'rise', 0)]],
  vehicles=[car('ferr5', [-30, 3.4], [30, 3.4], 5, RED, cruise=True)], fx='shake')
b('mock', ROAD, "Fine. If Enzo Ferrari won't build a better car, then the tractor guy will build one himself.",
  [c('ferruS', [-0.6, 0.6], 'determined', ['point', 'better', 'proud', 'himself'], prop='sign:CHALLENGE!')],
  cam('mid', 'ferruS', 'orbitR', 15), [['better', cam('close', 'ferruS', 'push', 0)], ['himself', cam('wide', 'ferruS', 'crane', 0)]],
  card={'big': 'CHALLENGE ACCEPTED', 'at': 'tractor', 'color': 'mint'})

# ================= ESC1: building the company
b('esc1', NEWFACT, "And he does not wait long. On the seventh of May, nineteen sixty-three, he starts a brand new car company: Automobili Lamborghini.",
  [c('ferruS', [-1.0, 0.4], 'write', ['present', 'Automobili', 'cheer', 'Lamborghini'], prop='contract', enter=[-6, 0.4])],
  cam('wide', 'ferruS', 'in', 0), [['seventh', cam('mid', 'ferruS', 'in', 10)], ['Lamborghini', cam('close', 'ferruS', 'push', 0)]],
  card={'big': 'MAY 7, 1963', 'sub': 'AUTOMOBILI LAMBORGHINI', 'at': 'seventh', 'color': 'lemon'}, level=1)
b('esc1', NEWFACT, "He builds his factory in a small town called Sant'Agata. And here's the cheeky part. It's only a short drive away from Ferrari.",
  [c('ferruS', [-1.0, 0.4], 'point', ['wink', 'cheeky', 'smug', 'Ferrari'], prop='sign:FERRARI →'), c('mech2', [1.6, 0.2], 'laugh', ['clap', 'Ferrari'], face=-1)],
  cam('mid', ['ferruS', 'mech2'], 'orbitL', 10), [['cheeky', cam('close', 'ferruS', 'push', 0)], ['Ferrari', cam('wide', ['ferruS', 'mech2'], 'out', 0)]],
  card={'big': "JUST DOWN THE ROAD", 'sub': 'FROM FERRARI', 'at': 'short', 'color': 'berry'}, level=1)
b('esc1', NEWFACT, "Then he hires a very smart engineer named Giotto Bizzarrini. And guess where Bizzarrini used to work? At Ferrari.",
  [c('bizz', [1.4, 0.4], 'wave', ['proud', 'Giotto', 'shrug', 'Ferrari'], face=-1, enter=[6, 0.4], prop='book'), c('ferruS', [-1.0, 0.4], 'clap', ['laugh', 'Ferrari'])],
  cam('mid', 'bizz', 'in', -10), [['guess', cam('mid', ['bizz', 'ferruS'], 'orbitR', 0)], ['Ferrari', cam('close', 'ferruS', 'push', 10)]],
  card={'big': 'EX-FERRARI ENGINEER', 'at': 'Ferrari', 'color': 'lemon'}, level=1)
b('esc1', LAB, "Ferruccio tells his team: I want a car that's fast, but comfortable. A car that doesn't break down every week. With a big twelve cylinder engine.",
  [c('ferruS', [-1.2, 0.2], 'pitch', ['point', 'comfortable', 'slam', 'break', 'present', 'twelve'], prop='clutch'), c('bizz', [1.4, 0.2], 'write', ['thumbs', 'twelve'], face=-1, prop='pen')],
  cam('mid', ['ferruS', 'bizz'], 'in', 10), [['comfortable', cam('close', 'ferruS', 'push', 0)], ['twelve', cam('mid', 'bizz', 'orbitL', 0)]],
  card={'big': 'V12 ENGINE', 'sub': '12 CYLINDERS', 'at': 'twelve', 'color': 'mint'}, level=1)
b('esc1', LAB, "Twelve cylinders is a lot. Think of each one as a little room where the fuel goes boom. More booms, more power.",
  [c('bizz', [1.4, 0.2], 'present', ['excited', 'boom', 'cheer', 'power'], face=-1, prop='tablet'), c('ferruS', [-1.2, 0.2], 'laugh', ['thumbs', 'power'])],
  cam('mid', 'bizz', 'in', -10), [['boom', cam('close', 'bizz', 'push', 0)], ['power', cam('wide', ['ferruS', 'bizz'], 'out', 0)]], fx='shake', level=1)
b('esc1', SHOW63, "Just a few months later, in October nineteen sixty-three, Lamborghini shows its very first car at the Turin Motor Show. The three-fifty GTV.",
  [c('ferruS', [-2.2, 0.6], 'present', ['proud', 'first', 'cheer', 'GTV'], prop='sign:350 GTV'), c('fan', [2.8, 0.6], 'shock', ['clap', 'GTV'], face=-1, prop='coffee')],
  cam('wide', ['ferruS', 'fan'], 'orbitR', 0), [['first', cam('mid', 'ferruS', 'in', 10)], ['GTV', cam('wide', ['ferruS', 'fan'], 'in', 0)]],
  card={'big': '350 GTV', 'sub': 'TURIN, OCTOBER 1963', 'at': 'October', 'color': 'lemon'}, level=1,
  vehicles=[car('gtv', [0.3, -0.4], [0.3, -0.4], 1, '#7fd3ff', ry=0.35)])
b('esc1', SHOW63, "People stare. A tractor company made this? Some of them laugh. But they all want to see it up close.",
  [c('fan', [2.8, 0.6], 'confused', ['laugh', 'laugh', 'excited', 'close'], face=-1, prop='coffee'), c('reporter', [-2.6, 0.6], 'surprised', ['point', 'close'], prop='mic', enter=[-6, 0.6], enterAt='laugh')],
  cam('mid', 'fan', 'in', -10), [['laugh', cam('wide', ['fan', 'reporter'], 'orbitL', 0)], ['close', cam('wide', ['fan', 'reporter'], 'push', 10)]],
  card={'big': 'A TRACTOR COMPANY?', 'at': 'tractor', 'color': 'berry'}, level=1,
  vehicles=[car('gtv', [0.3, -0.4], [0.3, -0.4], 1, '#7fd3ff', ry=0.35)])
b('esc1', SHOW64, "A year later, at the Geneva Motor Show, the first Lamborghini you could actually buy rolls out: the three-fifty GT. Fast, smooth, and comfortable.",
  [c('ferruS', [-2.2, 0.6], 'wave', ['present', 'buy', 'proud', 'comfortable'], prop='cheque:350 GT'), c('fan2', [2.8, 0.6], 'excited', ['count', 'buy', 'cheer', 'comfortable'], face=-1, prop='money', enter=[6, 0.6])],
  cam('wide', ['ferruS', 'fan2'], 'in', 0), [['buy', cam('mid', 'fan2', 'in', -10)], ['comfortable', cam('mid', 'ferruS', 'orbitR', 10)]],
  card={'big': '350 GT', 'sub': 'GENEVA 1964 · FOR SALE', 'at': 'three-fifty', 'color': 'mint'}, level=1,
  vehicles=[car('gt350', [-10, -0.4], [0.3, -0.4], 3, '#c9c9d2', stop=True, start='rolls')])
b('esc1', NEWS, "The tractor guy is now officially a car maker. But Ferruccio isn't done. He wants a car that will make the whole world's jaw drop.",
  [c('reporter', [-1.0, 0.2], 'talk', ['shock', 'officially', 'point', 'jaw'], prop='mic'), c('ferruS', [1.4, 0.2], 'determined', ['wink', 'jaw'], face=-1, enter=[6, 0.2], enterAt='Ferruccio')],
  cam('mid', 'reporter', 'in', 10), [['Ferruccio', cam('mid', ['reporter', 'ferruS'], 'orbitR', 0)], ['jaw', cam('close', 'ferruS', 'push', 0)]],
  card={'big': 'NOT DONE YET', 'at': "isn't", 'color': 'lemon'}, level=1)

# ================= ESC2: Miura
b('esc2', SCHOOL, "But it gets crazier. Back then, almost every fancy road car has its engine in the front. Like a horse pulling a cart.",
  [c('teacher', [0.25, -4.5], 'point', ['present', 'front', 'shrug', 'cart'], prop='book')],
  cam('wide', 'board', 'in', 0, h=2.2), [['front', cam('mid', 'teacher', 'in', 10)]],
  card={'big': 'ENGINE IN FRONT', 'at': 'front', 'color': 'mint'}, level=2)
b('esc2', SCHOOL, "Racing cars are different. Their engine sits right behind the driver. That makes them sharper in the corners. But nobody puts that into a car for the road.",
  [c('teacher', [0.25, -4.5], 'present', ['excited', 'behind', 'point', 'corners', 'shrug', 'nobody'], prop='tablet')],
  cam('mid', 'teacher', 'orbitR', 10), [['behind', cam('wide', 'board', 'in', 0, h=2.2)], ['nobody', cam('close', 'teacher', 'push', 0)]],
  card={'big': 'ENGINE BEHIND YOU', 'sub': 'LIKE A RACE CAR', 'at': 'behind', 'color': 'lemon'}, level=2)
b('esc2', LAB, "Ferruccio's young team says: let's do it anyway. They put a big twelve cylinder engine sideways, right behind the seats.",
  [c('bizz', [1.4, 0.2], 'excited', ['type', 'sideways', 'cheer', 'seats'], face=-1, prop='laptop'), c('designer', [-1.2, 0.2], 'pitch', ['present', 'anyway', 'point', 'seats'], prop='paper')],
  cam('mid', ['designer', 'bizz'], 'in', 10), [['anyway', cam('close', 'designer', 'push', 0)], ['seats', cam('mid', 'bizz', 'orbitL', -10)]], level=2)
b('esc2', LAB, "Then the design company Bertone wraps it in a long, low body. So low, it barely reaches your hips.",
  [c('designer', [-1.2, 0.2], 'write', ['present', 'low', 'laugh', 'hips'], prop='paper'), c('ferruS', [1.4, 0.2], 'shock', ['cheer', 'hips'], face=-1, enter=[6, 0.2])],
  cam('mid', 'designer', 'orbitR', 10), [['low', cam('mid', ['designer', 'ferruS'], 'in', 0)], ['hips', cam('close', 'ferruS', 'push', 0)]],
  card={'big': 'SUPER LOW', 'at': 'low', 'color': 'mint'}, level=2)
b('esc2', SHOW66, "In nineteen sixty-six, at the Geneva Motor Show, the curtain drops. And there it is: the Lamborghini Miura.",
  [c('host', [-2.4, 0.6], 'present', ['wave', 'curtain', 'cheer', 'Miura'], prop='mic'), c('fan', [2.6, 0.6], 'shock', ['excited', 'Miura'], face=-1)],
  cam('wide', ['host', 'fan'], 'crane', 0), [['curtain', cam('full', ['host', 'fan'], 'in', 15)], ['Miura', cam('wide', ['host', 'fan'], 'orbitL', 0)]],
  card={'big': 'MIURA', 'sub': 'GENEVA 1966', 'at': 'Miura', 'color': 'lemon'}, fx='shake', level=2,
  vehicles=[car('miura', [0.2, -0.6], [0.2, -0.6], 1, ORG, ry=0.4)])
b('esc2', SHOW66, "People go wild. It looks like a spaceship. It's named after a famous breed of Spanish fighting bulls. And it's fast. Really fast.",
  [c('fan', [2.6, 0.6], 'excited', ['dance', 'spaceship', 'cheer', 'fast']), c('reporter', [-2.6, 0.6], 'talk', ['point', 'bulls', 'surprised', 'Really'], prop='mic', enter=[-6, 0.6])],
  cam('mid', 'fan', 'in', -10), [['spaceship', cam('wide', ['fan', 'reporter'], 'orbitR', 10)], ['fast', cam('wide', ['fan', 'reporter'], 'in', 0)]],
  card={'big': 'NAMED AFTER BULLS', 'at': 'bulls', 'color': 'berry'}, level=2,
  vehicles=[car('miura', [0.2, -0.6], [0.2, -0.6], 1, ORG, ry=0.4)])
b('esc2', SHOW66, "For years, Ferrari was the king of cool cars. Now suddenly there's a new name in town. And it has a raging bull on its badge.",
  [c('fan', [2.6, 0.6], 'point', ['shock', 'suddenly', 'excited', 'bull'], face=-1), c('ferruS', [-2.6, 0.6], 'proud', ['wave', 'suddenly', 'wink', 'bull'], prop='sign:THE BULL', enter=[-6, 0.6])],
  cam('mid', 'fan', 'in', -10), [['suddenly', cam('wide', ['ferruS', 'fan'], 'orbitL', 0)], ['bull', cam('close', 'ferruS', 'push', 10)]],
  card={'big': 'A NEW KING?', 'at': 'suddenly', 'color': 'berry'}, level=2,
  vehicles=[car('miura', [0.2, -0.6], [0.2, -0.6], 1, ORG, ry=0.4)])
b('esc2', NEWS, "Lots of car fans call the Miura the very first supercar. A road car that looks and feels like a race car.",
  [c('reporter', [-1.0, 0.2], 'talk', ['present', 'first', 'excited', 'race'], prop='trophy')],
  cam('mid', 'reporter', 'in', 10), [['first', cam('close', 'reporter', 'push', 0)]],
  card={'big': 'THE FIRST SUPERCAR', 'at': 'first', 'color': 'lemon'}, level=2)
b('esc2', NEWS, "What's a supercar? Take a normal car. Now make it lower, louder, faster, and way more expensive. That's a supercar.",
  [c('reporter', [-1.0, 0.2], 'pitch', ['count', 'lower', 'excited', 'faster', 'shock', 'expensive'], prop='money'), c('host', [1.4, 0.2], 'surprised', ['cheer', 'supercar.'], face=-1, enter=[6, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['lower', cam('close', 'reporter', 'push', 0)], ['expensive', cam('mid', ['reporter', 'host'], 'orbitR', 0)]],
  card={'big': 'LOWER · LOUDER · FASTER', 'at': 'lower', 'color': 'mint'}, level=2)
b('esc2', TOWN_G, "Rich people line up to buy one. Movie stars. Singers. Kings. Everyone wants the car from the tractor guy. The farm boy from Ferrara is suddenly the coolest name in cars.",
  [c('fan2', [-1.6, 1.0], 'count', ['excited', 'Movie', 'cheer', 'Everyone'], prop='money', enter=[-6, 1.0]), c('ferruS', [1.6, 0.8], 'smug', ['wink', 'tractor'], face=-1, prop='cheque:SOLD!')],
  cam('wide', ['fan2', 'ferruS'], 'truckR', 0), [['Movie', cam('mid', 'fan2', 'in', 10)], ['tractor', cam('close', 'ferruS', 'push', -10)]],
  card={'big': 'EVERYONE WANTS ONE', 'at': 'Everyone', 'color': 'mint'}, level=2,
  vehicles=[car('miura2', [-40, 4.5], [40, 4.5], 4, ORG, start='Movie', cruise=True)])
b('esc2', ENZO_OFFICE, "And in Maranello, Ferrari has to answer. In the years after the Miura, Ferrari starts putting engines behind the driver in its own road cars too.",
  [c('enzo', [-5.0, -3.4], 'shock', ['nervous', 'answer', 'embarrassed', 'too'], prop='paper')],
  cam('close', 'enzo', 'in', 15), [['answer', cam('mid', 'enzo', 'orbitR', 10)], ['too', cam('close', 'enzo', 'push', 0)]],
  card={'big': 'FERRARI FOLLOWS', 'at': 'behind', 'color': 'berry'}, fx='shake', level=2)

# ================= ESC3: Countach, posters, oil crisis, later life
b('esc3', SHOW71, "And then, in nineteen seventy-one, Lamborghini shows a car that looks like it fell out of a comic book.",
  [c('host', [-2.4, 0.6], 'present', ['wave', 'comic'], prop='mic'), c('fan', [2.6, 0.6], 'surprised', ['shock', 'comic'], face=-1)],
  cam('wide', ['host', 'fan'], 'crane', 0), [['comic', cam('full', ['host', 'fan'], 'in', 15)]],
  card={'big': '1971', 'sub': 'GENEVA', 'at': 'nineteen', 'color': 'lemon'}, level=3,
  vehicles=[car('cnt', [0.2, -0.6], [0.2, -0.6], 1, YEL, ry=0.45)])
b('esc3', SHOW71, "It's flat, sharp and pointy, like a doorstop. Its doors don't open to the side. They swing straight up. It's called the Countach.",
  [c('fan', [2.6, 0.6], 'excited', ['point', 'doors', 'cheer', 'Countach']), c('reporter', [-2.6, 0.6], 'laugh', ['present', 'Countach'], prop='mic', enter=[-6, 0.6])],
  cam('wide', ['fan', 'reporter'], 'orbitR', 10), [['doors', cam('mid', 'fan', 'in', -10)], ['Countach', cam('wide', ['fan', 'reporter'], 'in', 0)]],
  card={'big': 'COUNTACH', 'sub': 'DOORS GO UP!', 'at': 'Countach', 'color': 'lemon'}, fx='shake', level=3,
  vehicles=[car('cnt', [0.2, -0.6], [0.2, -0.6], 1, YEL, ry=0.45)])
b('esc3', SHOW71, "The name comes from a word people in that part of Italy shout when they see something amazing. Kind of like: wow!",
  [c('fan', [2.6, 0.6], 'surprised', ['shock', 'shout', 'cheer', 'wow'], face=-1), c('reporter', [-2.6, 0.6], 'talk', ['point', 'amazing', 'excited', 'wow'], prop='mic')],
  cam('mid', ['reporter', 'fan'], 'orbitL', 0), [['shout', cam('close', 'fan', 'push', -10)], ['wow', cam('wide', ['reporter', 'fan'], 'in', 10)]],
  card={'big': '"WOW!"', 'sub': 'WHAT COUNTACH MEANS', 'at': 'wow', 'color': 'lemon'}, fx='shake', level=3,
  vehicles=[car('cnt', [0.2, -0.6], [0.2, -0.6], 1, YEL, ry=0.45)])
b('esc3', BEDROOM, "Over the next years, the Countach becomes one of the most famous car posters ever. It hangs on bedroom walls all over the world.",
  [c('fan2', [-1.0, -2.8], 'excited', ['present', 'posters', 'dance', 'world'], prop='sign:COUNTACH!')],
  cam('mid', 'fan2', 'in', -25), [['posters', cam('close', 'fan2', 'push', -30)], ['world', cam('mid', 'fan2', 'orbitL', -25)]],
  card={'big': 'THE POSTER CAR', 'at': 'posters', 'color': 'mint'}, level=3)
b('esc3', BEDROOM, "Millions of people have that poster. Most of them have no idea it all started with a broken clutch.",
  [c('fan2', [-1.0, -2.8], 'cheer', ['confused', 'idea', 'surprised', 'clutch'], prop='clutch')],
  cam('mid', 'fan2', 'orbitR', -30), [['clutch', cam('close', 'fan2', 'push', -30)]],
  card={'big': 'IT STARTED WITH A CLUTCH', 'at': 'broken', 'color': 'berry'}, level=3)
b('esc3', NEWS2, "But here's the twist. In the early seventies, fuel suddenly gets very expensive. And who wants a thirsty twelve cylinder sports car when gas costs a fortune?",
  [c('reporter', [-1.0, 0.2], 'shock', ['point', 'expensive', 'shrug', 'fortune'], prop='mic'), c('ferruS', [1.4, 0.2], 'nervous', ['sad', 'thirsty', 'facepalm', 'fortune'], face=-1, prop='money')],
  cam('mid', 'reporter', 'in', 10), [['expensive', cam('mid', ['reporter', 'ferruS'], 'orbitL', 0)], ['fortune', cam('close', 'ferruS', 'push', 0)]],
  card={'big': 'FUEL PRICES UP', 'at': 'expensive', 'color': 'berry'}, fx='shake', level=3)
b('esc3', NEWFACT, "Business gets hard. Really hard. So in nineteen seventy-two, Ferruccio sells most of his car company. A few years later, he steps away completely.",
  [c('ferruS', [-1.0, 0.4], 'sad', ['write', 'sells', 'wave', 'steps'], prop='contract', move=[['steps', [-5.0, 0.4]]]), c('mech2', [1.6, 0.2], 'sad', ['cry', 'steps'], face=-1)],
  cam('mid', 'ferruS', 'in', 10), [['sells', cam('close', 'ferruS', 'push', 0)], ['steps', cam('wide', ['ferruS', 'mech2'], 'truckL', 0)]],
  card={'big': 'SOLD', 'sub': '1972', 'at': 'sells', 'color': 'lemon'}, level=3)
b('esc3', VINE, "And where does he go? Back to the farm. He buys a big estate in the countryside and starts making wine. The farm boy is home again. This time, with a lot more money.",
  [c('ferru', [-1.0, 0.2], 'wave', ['present', 'farm', 'cheer', 'wine', 'proud', 'home'], prop='coffee', enter=[-6, 0.2])],
  cam('wide', 'ferru', 'truckR', 0), [['farm', cam('mid', 'ferru', 'in', 10)], ['home', cam('wide', 'ferru', 'crane', 0)]],
  card={'big': 'BACK TO THE FARM', 'at': 'farm', 'color': 'mint'}, level=3)
b('esc3', VINE, "He even names one of his wines after his most famous car. Its name means: Blood of the Miura.",
  [c('ferru', [-1.0, 0.2], 'present', ['laugh', 'famous', 'wink', 'Miura'], prop='coffee')],
  cam('mid', 'ferru', 'orbitL', 10), [['famous', cam('close', 'ferru', 'push', 0)]],
  card={'big': '"BLOOD OF THE MIURA"', 'sub': 'HIS OWN WINE', 'at': 'Blood', 'color': 'berry'}, level=3)
b('esc3', TRACK, "Meanwhile, the rivalry he started keeps going. For decades, Lamborghini and Ferrari try to out-do each other with faster, wilder and louder cars. Red against yellow. Horse against bull.",
  [c('fan', [-1.4, 0.6], 'cheer', ['point', 'decades', 'excited', 'louder'], prop='sign:LAMBO!'), c('fan2', [1.4, 0.6], 'angry', ['cheer', 'louder'], face=-1, prop='sign:FERRARI!')],
  cam('wide', ['fan', 'fan2'], 'orbitR', 0), [['decades', cam('mid', 'fan', 'in', 10)], ['louder', cam('wide', ['fan', 'fan2'], 'in', 0)]],
  card={'big': 'THE RIVALRY', 'sub': 'STILL GOING', 'at': 'rivalry', 'color': 'lemon'}, level=3,
  vehicles=[car('rr1', [-40, 4.5], [40, 4.5], 3.5, YEL, cruise=True), car('rr2', [-46, 6.5], [40, 6.5], 3.6, RED, cruise=True)])
b('esc3', NEWS, "Enzo Ferrari dies in nineteen eighty-eight, at the age of ninety. Ferruccio Lamborghini follows in nineteen ninety-three.",
  [c('reporter', [-1.0, 0.2], 'sad', ['talk', 'Ferruccio'], prop='paper')],
  cam('mid', 'reporter', 'in', 10), [['Ferruccio', cam('close', 'reporter', 'push', 0)]], level=3)
b('esc3', NEWS, "And in nineteen ninety-eight, Lamborghini becomes part of Audi and the Volkswagen Group. The little tractor guy's car company is now in a giant family.",
  [c('reporter', [-1.0, 0.2], 'talk', ['present', 'Audi', 'excited', 'giant'], prop='mic'), c('host', [1.4, 0.2], 'clap', ['thumbs', 'giant'], face=-1, enter=[6, 0.2])],
  cam('mid', 'reporter', 'orbitR', 10), [['Audi', cam('mid', ['reporter', 'host'], 'in', 0)], ['giant', cam('close', 'host', 'push', -10)]],
  card={'big': '1998: AUDI + VW', 'at': 'Audi', 'color': 'mint'}, level=3)

# ================= YOU SEE
b('yousee', FARM, "You see, Ferruccio didn't need a car company to get rich. He was already rich, from tractors.",
  [c('ferru', [-1.0, 0.0], 'shrug', ['count', 'rich', 'smug', 'tractors'], prop='money')],
  cam('mid', 'ferru', 'in', 10), [['rich', cam('close', 'ferru', 'push', 0)]],
  card={'big': 'ALREADY RICH', 'at': 'already', 'color': 'mint'},
  vehicles=[car('trac2', [-14, -1.8], [8, -1.8], 7, GRN, 'tractor', cruise=True)])
b('yousee', FARM, "He built the Miura and the Countach for one simple reason: to show Enzo Ferrari that a tractor maker could build a better car.",
  [c('ferru', [-1.0, 0.0], 'determined', ['point', 'Miura', 'present', 'show', 'proud', 'better'], prop='clutch:#d9b25a'), c('enzo', [1.6, 0.0], 'embarrassed', ['facepalm', 'better'], face=-1, enter=[6, 0], enterAt='show')],
  cam('mid', 'ferru', 'orbitR', 10), [['show', cam('mid', ['ferru', 'enzo'], 'in', 0)], ['better', cam('close', 'enzo', 'push', -10)]],
  card={'big': 'TO PROVE A POINT', 'at': 'show', 'color': 'lemon'})

# ================= PAYOFF
b('yousee', FARM, "And Enzo's rude answer? It might be the most expensive insult in car history. For Ferrari, at least.",
  [c('enzo', [1.6, 0.0], 'nervous', ['embarrassed', 'expensive', 'cry', 'Ferrari'], face=-1, prop='cheque:OOPS'), c('ferru', [-1.0, 0.0], 'laugh', ['point', 'expensive', 'smug', 'least'])],
  cam('mid', ['ferru', 'enzo'], 'in', 10), [['expensive', cam('close', 'enzo', 'push', -10)], ['least', cam('close', 'ferru', 'push', 10)]],
  card={'big': 'MOST EXPENSIVE INSULT', 'at': 'expensive', 'color': 'berry'})
b('payoff', LOT, "Today, Lamborghini sells more cars than ever. In twenty twenty-five alone, more than ten thousand of them. All from a tractor guy who got told off.",
  [c('fan', [-1.4, 0.6], 'cheer', ['count', 'twenty', 'excited', 'thousand'], prop='money'), c('ferruS', [1.4, 0.6], 'proud', ['thumbs', 'thousand'], face=-1)],
  cam('wide', ['fan', 'ferruS'], 'in', 0), [['twenty', cam('mid', 'fan', 'in', 10)], ['thousand', cam('wide', ['fan', 'ferruS'], 'orbitL', 0)]],
  card={'big': '10,747 CARS', 'sub': 'IN 2025 · A RECORD', 'at': 'ten', 'color': 'mint'},
  vehicles=[car('lambo3', [-30, 4.0], [30, 4.0], 4, YEL, cruise=True)])
b('payoff', LOT, "And the tractors? They still exist too. You can still buy a Lamborghini tractor today.",
  [c('farmer', [-1.4, 0.6], 'wave', ['laugh', 'tractor'], prop='sign:TRACTOR!'), c('ferru', [1.4, 0.6], 'wink', ['cheer', 'tractor'], face=-1)],
  cam('mid', ['farmer', 'ferru'], 'orbitR', 10), [['tractor', cam('wide', ['farmer', 'ferru'], 'out', 0)]],
  vehicles=[car('trac3', [-14, -0.8], [-5.5, -0.8], 4, GRN, 'tractor', stop=True)])
b('payoff', ENZO_OFFICE, "So Enzo Ferrari told him to stick to tractors. And he did. He just built the most famous Ferrari rival in the world next to them.",
  [c('enzo', [-5.0, -3.4], 'smug', ['shock', 'did', 'fall', 'rival']), c('ferruS', [-3.6, -2.6], 'wink', ['present', 'did', 'proud', 'rival'], prop='clutch:#d9b25a', face=-1, enter=[0, -2.0])],
  cam('mid', ['enzo', 'ferruS'], 'in', 20, focus='enzo'), [['did', cam('close', 'ferruS', 'push', -10)], ['rival', cam('close', 'enzo', 'push', 15)]],
  card={'big': 'TRACTORS + SUPERCARS', 'at': 'rival', 'color': 'lemon'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('ferruS', [-1.6, 0.4], 'wave', prop='clutch:#d9b25a'), c('farmer', [0.0, 0.5], 'wave'), c('enzo', [1.6, 0.6], 'facepalm', face=-1)],
  cam('wide', ['ferruS', 'farmer', 'enzo'], 'out', 0), endcard='NEW TRUE STORY TOMORROW',
  vehicles=[car('lambo4', [3.6, 3.0], [3.6, 3.0], 1, YEL, ry=0.4)])

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'lamborghini_tractor_insult', 'long': True,
  'highlight': ['Ferrari', 'Lamborghini', 'tractor', 'tractors', 'clutch', 'Miura', 'Countach', 'Enzo', 'Ferruccio', 'rich', 'twelve', 'supercar', 'farmer'],
  'caps': [['nineteen-forties', '1940s'], ['nineteen forty-eight', '1948'], ['nineteen sixty-three', '1963'], ['nineteen sixty-six', '1966'], ['nineteen seventy-one', '1971'],
           ['nineteen seventy-two', '1972'], ['nineteen eighty-eight', '1988'], ['nineteen ninety-three', '1993'], ['nineteen ninety-eight', '1998'], ['twenty twenty-five', '2025'],
           ['three-fifty GTV', '350 GTV'], ['three-fifty GT', '350 GT'], ['twelve cylinder', '12-cylinder'], ['ten thousand', '10,000'], ['a hundred years', '100 years'], ['ninety', '90']],
  'cast': CAST,
  'thumb': {'top': 'FERRARI LAUGHED AT', 'big': 'A TRACTOR MAKER', 'pill': 'SO HE BUILT LAMBORGHINI', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'enzo', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
