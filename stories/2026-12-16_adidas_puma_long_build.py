# Generator for the 2026-12-16 long video (Dassler brothers' fight -> Adidas vs Puma, a town split in two), 3D "cine" style, landscape.
# python3 stories/2026-12-16_adidas_puma_long_build.py <out.json>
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

BLUE = 'shoe:#2f6fd8'; RED = 'shoe:#d8302a'; BLK = 'shoe:#2a2a30'; BLUES = 'shoe:#2f6fd8|studs'; YELS = 'shoe:#f2c230|studs'; WHT = 'shoe:#e8e4da'
# ---------------- locations
TOWN = {'type': 'town', 'sign': 'HERZOGENAURACH', 'window': 'SHOES  SHOES'}
TOWN_A = {'type': 'town', 'sign': 'ADIDAS SIDE', 'window': 'BAKERY'}
TOWN_P = {'type': 'town', 'sign': 'PUMA SIDE', 'window': 'BAKERY', 'golden': True}
HOUSE = {'type': 'living', 'tv': False, 'wall': '#e8dcc0', 'props': [{'type': 'washer', 'at': [2.6, -3.6]}, {'type': 'workbench', 'at': [-2.6, -3.8]}, {'type': 'cardboardBox', 'at': [3.6, -2.8]}]}
FACT = {'type': 'factory', 'col': '#6b4630', 'text': 'DASSLER BROTHERS SHOES', 'props': [{'type': 'conveyor', 'at': [0, -3.4]}, {'type': 'cardboardBox', 'at': [3.4, -1.2]}, {'type': 'cardboardBox', 'at': [3.9, -1.8]}, {'type': 'workbench', 'at': [-3.4, -1.4]}]}
TRACK = {'type': 'stadium', 'score': '1936  OLYMPICS'}
TRAIN = {'type': 'station', 'trainCol': '#3b4f7a'}
KITCHEN = {'type': 'living', 'tv': False, 'wall': '#d9c9a8', 'props': [{'type': 'kitchenTable', 'at': [0.0, -3.4]}, {'type': 'stove', 'at': [3.4, -4.4]}, {'type': 'fridge', 'at': [-3.8, -4.4]}]}
FACT_A = {'type': 'factory', 'col': '#2f6fd8', 'text': 'ADIDAS', 'props': [{'type': 'conveyor', 'at': [0, -3.4]}, {'type': 'cardboardBox', 'at': [3.4, -1.2]}]}
FACT_P = {'type': 'factory', 'col': '#d8302a', 'text': 'PUMA', 'props': [{'type': 'conveyor', 'at': [0, -3.4]}, {'type': 'cardboardBox', 'at': [-3.4, -1.2]}]}
RIVER = {'type': 'park', 'props': [{'type': 'pond', 'at': [0.0, -4.0], 's': 2.2}, {'type': 'streetSign', 'at': [-3.6, -2.0]}, {'type': 'streetSign', 'at': [3.6, -2.0]}]}
PUB = {'type': 'diner'}
SCHOOL = {'type': 'school', 'board': 'ADIDAS KIDS\n| PUMA KIDS'}
STADIUM54 = {'type': 'stadium', 'score': 'WORLD CUP 1954'}
STADIUM70 = {'type': 'stadium', 'score': 'BRAZIL - PERU  1970'}
SHOP = {'type': 'supermarket', 'sign': 'SPORT SHOP', 'props': [{'type': 'gameBoxStack', 'at': [-2.6, -1.4], 'n': 8, 'text': 'SHOES'}]}
NEWS = {'type': 'newsroom', 'screen': 'BROTHERS\nAT WAR\n(WITH SHOES)', 'sign': 'SPORT NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'PEACE\nMATCH!', 'sign': 'SPORT NEWS'}
OFFICE_A = {'type': 'boardroom', 'sign': 'ADIDAS', 'screen': 'NO PELE\nDEAL'}
OFFICE_P = {'type': 'boardroom', 'sign': 'PUMA', 'screen': 'PELE?\n...MAYBE'}
PARK = {'type': 'park', 'golden': True, 'props': [{'type': 'flowerBed', 'at': [-4.0, -2.6]}, {'type': 'flowerBed', 'at': [4.0, -2.6]}]}
FIELD = {'type': 'stadium', 'score': 'ADIDAS + PUMA  2009'}
LOT = {'type': 'lot', 'props': [{'type': 'soccerGoal', 'at': [0.0, -5.0]}, {'type': 'soccerBall', 'at': [2.2, -1.0]}]}

CAST = {
 'adi': {'preset': 'inventor2', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'slick', 'beard': False, 'mustache': False, 'glasses': False, 'shirt': '#ffffff', 'outfit': 'apron', 'outfitCol': '#2f6fd8', 'earrings': False, 'lashes': False, 'build': 'slim'},
 'adiS': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'slick', 'beard': False, 'glasses': False, 'jacket': '#2f6fd8', 'tie': '#ffffff', 'build': 'slim'},
 'rudi': {'preset': 'banker1', 'skin': '#f2c4a0', 'hair': '#1d1433', 'hairStyle': 'swoop', 'vest': '#d8302a', 'tie': '#1d1d24', 'glasses': False, 'build': 'round'},
 'rudiS': {'preset': 'ceo2', 'skin': '#f2c4a0', 'hair': '#1d1433', 'hairStyle': 'swoop', 'jacket': '#d8302a', 'tie': '#1d1d24', 'glasses': False, 'build': 'round', 'earrings': False, 'lashes': False},
 'mom': {'preset': 'grandma1'},
 'runner': {'preset': 'soccer1', 'skin': '#8a5a3c', 'hair': '#1d1433', 'hairStyle': 'bald', 'jersey': '#ffffff', 'number': 'USA', 'stripe': '#2f6fd8'},
 'player': {'preset': 'soccer2', 'jersey': '#ffffff', 'number': '10', 'stripe': '#1d1d24'},
 'pele': {'preset': 'soccer1', 'skin': '#6e4630', 'hair': '#1d1433', 'hairStyle': 'curly', 'jersey': '#f2c230', 'number': '10', 'stripe': '#2fa050', 'earrings': False, 'lashes': False},
 'ref': {'preset': 'referee1'},
 'baker': {'preset': 'chef1', 'shirt': '#2f6fd8'},
 'baker2': {'preset': 'chef2', 'shirt': '#d8302a'},
 'local': {'preset': 'grandpa1'},
 'local2': {'preset': 'tourist2'},
 'reporter': {'preset': 'reporter2', 'jacket': '#ff4f7b'},
 'cam': {'preset': 'cameraman1'},
 'boss1': {'preset': 'ceo1', 'jacket': '#2f6fd8', 'tie': '#ffffff', 'hair': '#c8c8c8', 'beard': False},
 'boss2': {'preset': 'founder2', 'shirt': '#d8302a', 'earrings': False, 'lashes': False, 'hairStyle': 'spiky'},
 'teacher': {'preset': 'teacher2'},
 'hary': {'preset': 'soccer2', 'hair': '#e0c060', 'hairStyle': 'swoop', 'jersey': '#ffffff', 'number': 'GER', 'stripe': '#1d1d24', 'earrings': False, 'lashes': False},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', RIVER, "Two brothers once had a fight so big, it split their whole town in half. For more than sixty years.",
  [c('adiS', [-2.0, 0.2], 'angry', ['point', 'fight', 'cross', 'half'], prop=BLUE), c('rudiS', [2.0, 0.2], 'angry', ['slam', 'fight', 'cross', 'half'], prop=RED, face=-1)],
  cam('wide', ['adiS', 'rudiS'], 'in', 0), [['fight', cam('mid', ['adiS', 'rudiS'], 'orbitR', 10)], ['half', cam('wide', ['adiS', 'rudiS'], 'crane', 0)]],
  card={'big': 'ONE TOWN. TWO SIDES.', 'sub': 'A TRUE STORY', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', TOWN, "People stopped talking to each other. Bakeries picked sides. And before saying hello, people looked down. At your shoes.",
  [c('local', [-1.4, 1.0], 'suspicious', ['cross', 'Bakeries', 'think', 'looked', 'shock', 'shoes']), c('local2', [1.6, 0.9], 'nervous', ['wave', 'hello', 'scared', 'shoes'], prop=RED, face=-1, enter=[6, 0.9])],
  cam('mid', ['local', 'local2'], 'in', 10), [['Bakeries', cam('wide', ['local', 'local2'], 'orbitL', 0)], ['shoes', cam('close', 'local', 'push', 10)]],
  card={'big': 'SHOES FIRST', 'sub': 'THEN HELLO', 'at': 'shoes', 'color': 'lemon'})
b('hook', NEWS, "Because those two brothers started two of the biggest shoe companies on Earth. Adidas. And Puma. This is the true story of the family fight that made them.",
  [c('reporter', [-1.0, 0.2], 'talk', ['present', 'Adidas', 'point', 'Puma', 'excited', 'fight'], prop=BLUE), c('cam', [1.6, 0.2], 'shock', ['excited', 'Puma'], face=-1)],
  cam('mid', 'reporter', 'in', 10), [['Adidas', cam('close', 'reporter', 'push', 0)], ['fight', cam('mid', ['reporter', 'cam'], 'orbitR', 0)]],
  card={'big': 'ADIDAS vs PUMA', 'sub': 'BROTHER vs BROTHER', 'at': 'Adidas', 'color': 'mint'}, fx='shake')

# ================= SETUP
b('setup', TOWN, "Let's go back about a hundred years, to a small town in Germany called Herzogenaurach. Yes, that's a real name. Try saying it three times fast. People there just call it Herzo.",
  [c('local', [-1.4, 1.0], 'wave', ['talk', 'Herzogenaurach', 'confused', 'three', 'dizzy', 'fast'])],
  cam('wide', 'local', 'truckR', 0), [['Herzogenaurach', cam('mid', 'local', 'in', 10)], ['fast', cam('close', 'local', 'push', 0)]],
  card={'big': 'HERZOGENAURACH', 'sub': 'GERMANY', 'at': 'Herzogenaurach', 'color': 'mint'})
b('setup', HOUSE, "Here live two brothers. Adolf, who everybody calls Adi. And his older brother Rudolf, called Rudi.",
  [c('adi', [-1.2, -2.6], 'wave', ['proud', 'Adi'], prop=WHT), c('rudi', [1.2, -2.6], 'idle', ['wave', 'Rudi'], face=-1, enter=[6, -2.6], enterAt='older')],
  cam('mid', ['adi', 'rudi'], 'in', -20), [['Adi', cam('close', 'adi', 'push', -20)], ['Rudi', cam('close', 'rudi', 'push', -30)]],
  card={'big': 'ADI + RUDI', 'sub': 'THE DASSLER BROTHERS', 'at': 'Adi', 'color': 'lemon'})
b('setup', HOUSE, "Adi is the quiet one. He loves to tinker. And he wants to make shoes for athletes. Better shoes. Faster shoes.",
  [c('adi', [-1.2, -2.6], 'think', ['type', 'tinker', 'present', 'athletes', 'excited', 'Faster'], prop=WHT)],
  cam('mid', 'adi', 'orbitR', -20), [['tinker', cam('close', 'adi', 'push', -20)], ['Faster', cam('mid', 'adi', 'in', -25)]])
b('setup', HOUSE, "He starts making them in the only free room in the house. His mom's laundry room.",
  [c('adi', [-1.2, -2.6], 'type', ['present', 'laundry'], prop=WHT), c('mom', [1.4, -2.6], 'shock', ['angry', 'laundry'], face=-1, prop='paper', enter=[6, -2.6])],
  cam('mid', ['adi', 'mom'], 'in', -25), [['laundry', cam('close', 'mom', 'push', -30)]],
  card={'big': "MOM'S LAUNDRY ROOM", 'sub': 'SHOE FACTORY #1', 'at': 'laundry', 'color': 'berry'}, fx='shake')
b('setup', HOUSE, "Picture it. Socks drying on one side. Running shoes being built on the other. Mom is probably not thrilled.",
  [c('mom', [1.4, -2.6], 'facepalm', ['angry', 'Running', 'cross', 'thrilled'], face=-1), c('adi', [-1.2, -2.6], 'nervous', ['present', 'Running', 'embarrassed', 'thrilled'], prop=WHT)],
  cam('mid', ['adi', 'mom'], 'orbitL', -25), [['Running', cam('close', 'adi', 'push', -20)], ['thrilled', cam('close', 'mom', 'push', -30)]])
b('setup', HOUSE, "Adi uses whatever materials he can find. Leather scraps. Old bits and pieces. And his shoes are good. Really good.",
  [c('adi', [-1.2, -2.6], 'count', ['present', 'good', 'proud', 'Really'], prop=WHT)],
  cam('close', 'adi', 'in', -20), [['good', cam('mid', 'adi', 'orbitR', -25)]])
b('setup', HOUSE, "Now, Rudi is the opposite of Adi. Loud. Chatty. A born salesman. He can sell shoes to anyone.",
  [c('rudi', [1.2, -2.6], 'pitch', ['talk', 'Loud', 'laugh', 'Chatty', 'present', 'anyone'], face=-1, prop=WHT, enter=[6, -2.6]), c('adi', [-1.2, -2.6], 'bored', ['shrug', 'anyone'])],
  cam('mid', 'rudi', 'in', -30), [['Loud', cam('close', 'rudi', 'push', -30)], ['anyone', cam('mid', ['adi', 'rudi'], 'orbitL', -25)]],
  card={'big': 'THE SALESMAN', 'at': 'salesman', 'color': 'lemon'})
b('setup', HOUSE, "So the brothers make a deal. Adi makes the shoes. Rudi sells them. Perfect team. What could possibly go wrong?",
  [c('adi', [-1.0, -2.6], 'thumbs', ['present', 'makes', 'cheer', 'Perfect'], prop=WHT), c('rudi', [1.0, -2.6], 'thumbs', ['count', 'sells', 'cheer', 'Perfect'], face=-1, prop='money')],
  cam('mid', ['adi', 'rudi'], 'in', -25), [['makes', cam('close', 'adi', 'push', -20)], ['sells', cam('close', 'rudi', 'push', -30)], ['Perfect', cam('mid', ['adi', 'rudi'], 'orbitR', -25)]],
  card={'big': 'PERFECT TEAM', 'at': 'Perfect', 'color': 'mint'})
b('setup', FACT, "In nineteen twenty-four, they start a real company: the Dassler Brothers Shoe Factory.",
  [c('adi', [-1.2, 0.4], 'write', ['proud', 'Dassler'], prop='contract', enter=[-6, 0.4]), c('rudi', [1.2, 0.4], 'cheer', ['clap', 'Dassler'], face=-1, enter=[6, 0.4])],
  cam('wide', ['adi', 'rudi'], 'crane', 0), [['Dassler', cam('mid', ['adi', 'rudi'], 'in', 10)]],
  card={'big': '1924', 'sub': 'DASSLER BROTHERS SHOE FACTORY', 'at': 'twenty', 'color': 'lemon'})
b('setup', FACT, "Adi puts little metal spikes under running shoes, so runners don't slip. Rudi takes the shoes on the road and gets athletes to try them. Talking is his superpower.",
  [c('adi', [-1.2, 0.4], 'type', ['present', 'spikes', 'thumbs', 'slip'], prop='shoe:#f4f4f0|studs'), c('rudi', [1.2, 0.4], 'pitch', ['wave', 'road', 'point', 'try'], face=-1, prop='briefcase', move=[['road', [5.0, 0.4]]])],
  cam('mid', 'adi', 'in', 10), [['spikes', cam('close', 'adi', 'push', 0)], ['road', cam('wide', ['adi', 'rudi'], 'truckR', 0)]],
  card={'big': 'SPIKES!', 'sub': 'NO MORE SLIPPING', 'at': 'spikes', 'color': 'mint'})
b('setup', TRAIN, "And it works. Top athletes start wearing Dassler shoes.",
  [c('rudi', [-1.2, 0.4], 'present', ['cheer', 'works', 'proud', 'Dassler'], prop=WHT), c('player', [1.4, 0.4], 'excited', ['run', 'Dassler'], face=-1, prop=WHT, enter=[6, 0.4])],
  cam('wide', ['rudi', 'player'], 'in', 0), [['works', cam('mid', 'player', 'in', -10)]],
  card={'big': 'TOP ATHLETES', 'at': 'athletes', 'color': 'lemon'})
b('setup', TRACK, "Before the nineteen thirty-six Olympics, the brothers give a pair of their running shoes to a young American sprinter. A sprinter is someone who runs short races, super fast.",
  [c('rudi', [-1.4, 0.4], 'present', ['wave', 'give', 'point', 'sprinter'], prop='shoe:#f4f4f0|studs', enter=[-6, 0.4]), c('runner', [1.4, 0.4], 'surprised', ['excited', 'sprinter', 'run', 'fast'], face=-1)],
  cam('wide', ['rudi', 'runner'], 'in', 0), [['give', cam('mid', 'rudi', 'in', 10)], ['fast', cam('mid', 'runner', 'orbitR', -10)]],
  card={'big': 'FREE SHOES', 'sub': 'FOR A SPRINTER', 'at': 'give', 'color': 'lemon'})
b('setup', TRACK, "Then comes nineteen thirty-six. At the Olympic Games, the American sprinter Jesse Owens races in shoes from the Dassler brothers.",
  [c('runner', [-1.0, 0.2], 'run', ['determined', 'Jesse', 'run', 'shoes'], prop='shoe:#f4f4f0|studs', move=[['Owens', [3.0, 0.2]]])],
  cam('wide', 'runner', 'truckR', 0), [['Jesse', cam('mid', 'runner', 'in', 10)], ['shoes', cam('low', 'runner', 'push', 0)]],
  card={'big': 'JESSE OWENS', 'sub': '1936 OLYMPICS', 'at': 'Jesse', 'color': 'mint'})
b('setup', TRACK, "And he wins four gold medals. Four! All at one single Olympics. The whole world sees him. And the whole world sees his shoes. Shoes made in a little German town. Started in a laundry room.",
  [c('runner', [0.0, 0.2], 'cheer', ['proud', 'four', 'dance', 'Four', 'present', 'shoes'], prop='trophy')],
  cam('mid', 'runner', 'in', 10), [['Four', cam('close', 'runner', 'push', 0)], ['shoes', cam('wide', 'runner', 'crane', 0)]],
  card={'big': '4 GOLD MEDALS', 'at': 'four', 'color': 'lemon'}, fx='shake')
b('setup', FACT, "Orders pour in. The little laundry room business is now a real factory, with lots of workers. Mom finally gets her laundry room back.",
  [c('rudi', [1.2, 0.4], 'count', ['cheer', 'pour', 'dance', 'workers'], face=-1, prop='money'), c('adi', [-1.2, 0.4], 'type', ['excited', 'factory'], prop=WHT)],
  cam('wide', ['adi', 'rudi'], 'orbitR', 0), [['pour', cam('mid', 'rudi', 'in', -10)], ['factory', cam('mid', 'adi', 'in', 10)]],
  card={'big': 'ORDERS POUR IN', 'at': 'pour', 'color': 'mint'})

# ================= MOCK: the fight
b('mock', KITCHEN, "But there's a problem. The two brothers, and their wives, and their kids, all live together. In one house.",
  [c('adi', [-1.6, -2.4], 'nervous', ['shrug', 'wives', 'facepalm', 'house'], prop='coffee'), c('rudi', [1.6, -2.4], 'suspicious', ['cross', 'house'], face=-1, prop='coffee')],
  cam('mid', ['adi', 'rudi'], 'in', -20), [['wives', cam('close', 'adi', 'push', -20)], ['house', cam('mid', ['adi', 'rudi'], 'orbitL', -25)]],
  card={'big': 'ONE HOUSE', 'sub': 'TWO FAMILIES', 'at': 'one', 'color': 'berry'})
b('mock', KITCHEN, "One kitchen. One bathroom. Two very different brothers. You can guess how that goes.",
  [c('rudi', [1.6, -2.4], 'angry', ['point', 'bathroom', 'slam', 'goes'], face=-1), c('adi', [-1.6, -2.4], 'angry', ['cross', 'brothers', 'shout' if False else 'angry', 'goes'])],
  cam('mid', ['adi', 'rudi'], 'orbitR', -25), [['bathroom', cam('close', 'rudi', 'push', -30)], ['goes', cam('close', 'adi', 'push', -20)]], fx='shake')
b('mock', KITCHEN, "They start arguing. About the business. About money. About who does more work.",
  [c('adi', [-1.6, -2.4], 'angry', ['point', 'business', 'slam', 'money', 'angry', 'work']), c('rudi', [1.6, -2.4], 'angry', ['count', 'money', 'point', 'work'], face=-1, prop='money')],
  cam('mid', ['adi', 'rudi'], 'in', -25), [['business', cam('close', 'adi', 'push', -20)], ['money', cam('close', 'rudi', 'push', -30)], ['work', cam('mid', ['adi', 'rudi'], 'orbitL', -25)]],
  card={'big': 'ARGUE. ARGUE. ARGUE.', 'at': 'arguing', 'color': 'berry'})
b('mock', KITCHEN, "And then the fight gets so bad, they can't work together anymore. What exactly started it? Nobody really knows. Some people say it was a misunderstanding.",
  [c('rudi', [1.6, -2.4], 'angry', ['slam', 'bad', 'shrug', 'Nobody', 'confused', 'misunderstanding'], face=-1), c('adi', [-1.6, -2.4], 'sad', ['angry', 'bad', 'shrug', 'Nobody'])],
  cam('mid', ['adi', 'rudi'], 'orbitR', -25), [['bad', cam('close', 'rudi', 'push', -30)], ['Nobody', cam('mid', ['adi', 'rudi'], 'in', -25)]],
  card={'big': 'WHY? NOBODY KNOWS', 'at': 'Nobody', 'color': 'lemon'}, fx='shake')
b('mock', KITCHEN, "Others say the wives didn't get along. Rudi himself blamed the stress of sharing one house. Either way, it's over. The perfect team is finished.",
  [c('rudi', [1.6, -2.4], 'point', ['angry', 'blamed', 'cross', 'over'], face=-1), c('adi', [-1.6, -2.4], 'shrug', ['sad', 'over'])],
  cam('mid', 'rudi', 'in', -30), [['blamed', cam('close', 'rudi', 'push', -30)], ['over', cam('mid', ['adi', 'rudi'], 'out', -25)]],
  card={'big': 'IT\'S OVER', 'at': 'over', 'color': 'berry'})
b('mock', FACT, "In nineteen forty-eight, the brothers split the company. Rudi packs his things and walks out.",
  [c('rudi', [1.2, 0.4], 'angry', ['wave', 'packs', 'run', 'walks'], face=1, prop='briefcase', move=[['walks', [6.0, 0.4]]]), c('adi', [-1.2, 0.4], 'cross', ['angry', 'walks'])],
  cam('wide', ['adi', 'rudi'], 'truckR', 0), [['packs', cam('mid', 'rudi', 'in', -10)]],
  card={'big': '1948: SPLIT!', 'at': 'nineteen', 'color': 'berry'}, fx='shake')
b('mock', RIVER, "And here's the thing. The town has a little river running through it, called the Aurach. Adi stays on one side. Rudi builds a brand new factory on the other side.",
  [c('adi', [-2.2, 0.2], 'cross', ['point', 'one'], prop=BLUE), c('rudi', [2.2, 0.2], 'cross', ['point', 'other', 'smug', 'side.'], face=-1, prop=RED, enter=[7, 0.2])],
  cam('wide', ['adi', 'rudi'], 'crane', 0), [['Aurach', cam('wide', 'pond', 'in', 0)], ['one', cam('mid', 'adi', 'in', 15)], ['other', cam('mid', 'rudi', 'in', -15)]],
  card={'big': 'THE RIVER AURACH', 'sub': 'LEFT vs RIGHT', 'at': 'Aurach', 'color': 'mint'})
b('mock', FACT_P, "Rudi first calls his company Ruda. Rudi, plus Dassler. Then, still in nineteen forty-eight, he changes the name to something cooler: Puma. A big, fast wild cat. Not a bad name for running shoes.",
  [c('rudiS', [-0.8, 0.4], 'think', ['shrug', 'Ruda', 'excited', 'cooler', 'proud', 'Puma'], prop='sign:RUDA')],
  cam('mid', 'rudiS', 'in', 10), [['Ruda', cam('close', 'rudiS', 'push', 0)], ['Puma', cam('wide', 'rudiS', 'crane', 0)]],
  card={'big': 'RUDA → PUMA', 'sub': '1948', 'at': 'Puma', 'color': 'berry'})
b('mock', FACT_A, "And Adi? In nineteen forty-nine, he names his company after himself too. Adi, plus the first letters of Dassler. Adi-Das. Adidas.",
  [c('adiS', [-0.8, 0.4], 'write', ['present', 'Adi-Das', 'proud', 'Adidas.'], prop='sign:ADI + DAS')],
  cam('mid', 'adiS', 'in', 10), [['Adi-Das', cam('close', 'adiS', 'push', 0)], ['Adidas.', cam('wide', 'adiS', 'crane', 0)]],
  card={'big': 'ADI + DAS = ADIDAS', 'sub': '1949', 'at': 'Adi-Das', 'color': 'mint'})

# ================= ESC1: the town splits
b('esc1', TOWN, "Now Herzogenaurach has two shoe factories. Two brothers who won't talk. And about half the town works for each of them.",
  [c('local', [-1.4, 1.0], 'shrug', ['point', 'two', 'confused', 'half']), c('local2', [1.6, 0.9], 'nervous', ['count', 'half'], face=-1, prop=RED)],
  cam('wide', ['local', 'local2'], 'in', 0), [['two', cam('mid', 'local', 'in', 10)], ['half', cam('mid', ['local', 'local2'], 'orbitR', 0)]],
  card={'big': '2 FACTORIES', 'sub': '1 SMALL TOWN', 'at': 'two', 'color': 'lemon'}, level=1)
b('esc1', TOWN_A, "And the fight spreads. Some bakeries only serve Adidas people. Others only serve Puma people.",
  [c('baker', [-1.2, 1.0], 'cross', ['point', 'Adidas', 'smug', 'Puma'], prop='sign:ADIDAS ONLY'), c('local2', [1.6, 0.9], 'shock', ['sad', 'Puma'], face=-1, prop=RED, enter=[6, 0.9])],
  cam('mid', 'baker', 'in', 10), [['Adidas', cam('close', 'baker', 'push', 0)], ['Puma', cam('mid', ['baker', 'local2'], 'orbitL', 0)]],
  card={'big': 'ADIDAS ONLY', 'at': 'bakeries', 'color': 'mint'}, level=1)
b('esc1', TOWN_P, "You want bread? Better be wearing the right shoes. Wrong shoes? No bread for you.",
  [c('baker2', [-1.2, 1.0], 'suspicious', ['point', 'right'], prop='sign:PUMA ONLY'), c('local', [1.6, 0.9], 'nervous', ['embarrassed', 'right'], face=-1, prop=BLUE)],
  cam('mid', 'baker2', 'in', 10), [['right', cam('close', 'local', 'push', -10)]],
  card={'big': 'WRONG SHOES = NO BREAD', 'at': 'right', 'color': 'berry'}, fx='shake', level=1)
b('esc1', PUB, "Pubs pick sides too. Even schools are split, with Adidas families on one side and Puma families on the other.",
  [c('local', [-1.2, 0.4], 'angry', ['point', 'Pubs', 'cross', 'split'], prop='coffee'), c('local2', [1.4, 0.4], 'angry', ['cross', 'Pubs', 'point', 'split'], face=-1, prop='coffee')],
  cam('mid', ['local', 'local2'], 'in', 10), [['Pubs', cam('close', 'local', 'push', 10)], ['split', cam('mid', ['local', 'local2'], 'orbitR', 0)]],
  card={'big': 'PUBS PICK SIDES', 'at': 'Pubs', 'color': 'lemon'}, level=1)
b('esc1', PUB, "Even the stonemasons who carve names into gravestones pick a side. This feud follows you everywhere.",
  [c('local', [-1.2, 0.4], 'shock', ['facepalm', 'side', 'dizzy', 'everywhere'], prop='coffee'), c('local2', [1.4, 0.4], 'cross', ['point', 'side', 'smug', 'everywhere'], face=-1, prop='coffee')],
  cam('mid', ['local', 'local2'], 'orbitL', 10), [['side', cam('close', 'local2', 'push', -10)], ['everywhere', cam('mid', ['local', 'local2'], 'in', 0)]],
  card={'big': 'EVERYONE PICKS A SIDE', 'at': 'side', 'color': 'berry'}, level=1)
b('esc1', STADIUM54, "Even soccer gets split. Puma backs one local club, FC Herzogenaurach. Adidas backs the other one, ASV. And when those two teams play each other, it is not a friendly game.",
  [c('player', [-1.2, 0.4], 'angry', ['point', 'Adidas', 'run', 'play', 'angry', 'friendly'], prop=BLUES), c('local2', [1.4, 0.4], 'angry', ['point', 'Puma', 'slam', 'friendly'], face=-1, prop='shoe:#d8302a|studs', enter=[6, 0.4])],
  cam('wide', ['player', 'local2'], 'in', 0), [['Puma', cam('mid', 'local2', 'in', -10)], ['Adidas', cam('mid', 'player', 'in', 10)], ['friendly', cam('wide', ['player', 'local2'], 'orbitR', 0)]],
  card={'big': 'FC vs ASV', 'sub': 'PUMA CLUB vs ADIDAS CLUB', 'at': 'Puma', 'color': 'berry'}, fx='shake', level=1)
b('esc1', SCHOOL, "Imagine your best friend sitting on the other side of the room, just because of their parents' job.",
  [c('teacher', [0.25, -4.5], 'shrug', ['point', 'other', 'facepalm', 'job'], prop='book')],
  cam('wide', 'board', 'in', 0, h=2.2), [['other', cam('mid', 'teacher', 'in', 10)]], level=1)
b('esc1', TOWN, "It gets so extreme that people in town walk around looking down. Before they talk to someone, they check their shoes. Adidas or Puma? Friend or enemy? Only then do they say hello. Or don't.",
  [c('local', [-1.4, 1.0], 'suspicious', ['think', 'down', 'shock', 'shoes', 'point', 'enemy']), c('local2', [1.6, 0.9], 'suspicious', ['scared', 'shoes', 'angry', 'enemy'], face=-1, prop=RED)],
  cam('mid', ['local', 'local2'], 'in', 10), [['down', cam('low', ['local', 'local2'], 'push', 0)], ['enemy', cam('close', 'local2', 'push', -10)]],
  card={'big': 'FRIEND OR ENEMY?', 'at': 'Adidas', 'color': 'berry'}, level=1)
b('esc1', TOWN, "That's why Herzogenaurach gets a funny nickname: the town of bent necks. Because everybody is always staring at everybody's feet.",
  [c('local', [-1.4, 1.0], 'think', ['laugh', 'bent', 'point', 'feet']), c('local2', [1.6, 0.9], 'think', ['dizzy', 'bent', 'laugh', 'feet'], face=-1)],
  cam('mid', ['local', 'local2'], 'orbitR', 10), [['bent', cam('close', 'local', 'push', 10)], ['feet', cam('low', ['local', 'local2'], 'in', 0)]],
  card={'big': 'TOWN OF BENT NECKS', 'at': 'bent', 'color': 'lemon'}, fx='shake', level=1)

# ================= ESC2: the brands battle on the world stage
b('esc2', STADIUM54, "But it gets bigger. The brothers' fight goes from their little town onto the biggest sports stage in the world.",
  [c('adiS', [-1.2, 0.4], 'determined', ['point', 'bigger', 'proud', 'world'], prop=BLUES), c('rudiS', [1.4, 0.4], 'determined', ['angry', 'world'], face=-1, prop=RED, enter=[6, 0.4])],
  cam('wide', ['adiS', 'rudiS'], 'crane', 0), [['bigger', cam('mid', 'adiS', 'in', 10)], ['world', cam('wide', ['adiS', 'rudiS'], 'orbitL', 0)]],
  card={'big': 'THE WORLD STAGE', 'at': 'biggest', 'color': 'mint'}, level=2)
b('esc2', STADIUM54, "In nineteen fifty-four, the soccer World Cup final in Switzerland. The pitch is soaked with rain. West Germany wears boots from Adi.",
  [c('player', [-1.0, 0.4], 'determined', ['run', 'soaked', 'present', 'Adi'], prop=BLUES), c('adiS', [1.6, 0.4], 'nervous', ['think', 'Adi'], face=-1)],
  cam('wide', 'player', 'truckR', 0), [['soaked', cam('mid', 'player', 'in', 10)], ['Adi', cam('close', 'adiS', 'push', -10)]],
  card={'big': 'WORLD CUP FINAL 1954', 'at': 'nineteen', 'color': 'lemon'}, level=2)
b('esc2', STADIUM54, "Their opponent is Hungary, the best team in the world. Hungary hasn't lost a match in years. Nobody expects West Germany to win.",
  [c('player', [-1.0, 0.4], 'nervous', ['scared', 'best', 'shrug', 'Nobody'], prop=BLUES), c('local', [1.6, 0.4], 'laugh', ['point', 'Nobody'], face=-1, prop='coffee', enter=[6, 0.4])],
  cam('mid', 'player', 'in', 10), [['best', cam('close', 'player', 'push', 0)], ['Nobody', cam('mid', ['player', 'local'], 'orbitR', 0)]],
  card={'big': 'HUNGARY: UNBEATABLE', 'at': 'Hungary', 'color': 'berry'}, level=2)
b('esc2', STADIUM54, "And these boots have a trick. Screw-in studs. When the grass gets wet, you just screw in longer ones. Better grip in the mud.",
  [c('adiS', [1.6, 0.4], 'present', ['type', 'Screw-in', 'point', 'longer', 'proud', 'mud'], face=-1, prop=BLUES), c('player', [-1.0, 0.4], 'excited', ['thumbs', 'grip'], prop=BLUES)],
  cam('mid', 'adiS', 'in', -10), [['Screw-in', cam('close', 'adiS', 'push', -10)], ['mud', cam('mid', ['player', 'adiS'], 'orbitR', 0)]],
  card={'big': 'SCREW-IN STUDS', 'sub': 'MORE GRIP IN THE MUD', 'at': 'Screw-in', 'color': 'mint'}, level=2)
b('esc2', STADIUM54, "West Germany wins, three to two. People call it the Miracle of Bern. And suddenly, Adidas boots are famous all over the world.",
  [c('player', [-1.0, 0.4], 'cheer', ['dance', 'Miracle', 'present', 'famous'], prop='trophy'), c('adiS', [1.6, 0.4], 'cheer', ['proud', 'famous'], face=-1, prop=BLUES)],
  cam('wide', ['player', 'adiS'], 'crane', 0), [['Miracle', cam('mid', 'player', 'in', 10)], ['famous', cam('close', 'adiS', 'push', -10)]],
  card={'big': 'MIRACLE OF BERN', 'at': 'Miracle', 'color': 'lemon'}, fx='shake', level=2)
b('esc2', FACT_P, "Across the river, Rudi is furious. His little brother is winning. So Puma fights back, and signs up its own sports stars.",
  [c('rudiS', [-0.8, 0.4], 'angry', ['slam', 'winning', 'determined', 'fights', 'write', 'stars'], prop='contract')],
  cam('mid', 'rudiS', 'in', 10), [['winning', cam('close', 'rudiS', 'push', 0)], ['stars', cam('wide', 'rudiS', 'orbitR', 0)]],
  card={'big': 'PUMA FIGHTS BACK', 'at': 'fights', 'color': 'berry'}, fx='shake', level=2)
b('esc2', TRACK, "And then the athletes figure out something clever. If two companies want you so badly, why not take money from both?",
  [c('player', [0.0, 0.4], 'think', ['wink', 'clever', 'count', 'both'], prop='money')],
  cam('mid', 'player', 'in', 10), [['clever', cam('close', 'player', 'push', 0)], ['both', cam('mid', 'player', 'orbitL', 0)]],
  card={'big': 'WHY NOT BOTH?', 'at': 'both', 'color': 'lemon'}, level=2)
b('esc2', TRACK, "Meet German sprinter Armin Hary. In nineteen sixty, he becomes the first man to run one hundred meters in ten seconds flat. The fastest man on Earth.",
  [c('hary', [-1.0, 0.4], 'run', ['determined', 'first', 'cheer', 'fastest'], prop='shoe:#d8302a|studs', move=[['first', [3.0, 0.4]]])],
  cam('wide', 'hary', 'truckR', 0), [['first', cam('mid', 'hary', 'in', 10)], ['fastest', cam('close', 'hary', 'push', 0)]],
  card={'big': '100 M IN 10.0 SECONDS', 'sub': 'WORLD RECORD 1960', 'at': 'ten', 'color': 'mint'}, level=2)
b('esc2', TRACK, "At the Olympics in Rome that summer, he wins gold in the hundred meters. Wearing Puma spikes.",
  [c('hary', [0.0, 0.4], 'cheer', ['dance', 'gold', 'present', 'Puma'], prop='shoe:#d8302a|studs')],
  cam('mid', 'hary', 'in', 10), [['gold', cam('wide', 'hary', 'crane', 0)], ['Puma', cam('close', 'hary', 'push', 0)]],
  card={'big': 'OLYMPIC GOLD', 'sub': 'IN PUMA SPIKES', 'at': 'gold', 'color': 'lemon'}, level=2)
b('esc2', TRACK, "And then he walks up to get his medal. Wearing Adidas shoes. He had made deals with both companies. Without telling either of them.",
  [c('hary', [-1.0, 0.4], 'proud', ['wave', 'medal', 'present', 'Adidas', 'wink', 'either'], prop='shoe:#2f6fd8', move=[['walks', [1.0, 0.4]]]), c('ref', [2.6, 0.4], 'shock', ['facepalm', 'either'], face=-1, prop='trophy')],
  cam('wide', ['hary', 'ref'], 'truckR', 0), [['Adidas', cam('mid', 'hary', 'in', 10)], ['either', cam('close', 'hary', 'push', 0)]],
  card={'big': 'RACE: PUMA. PODIUM: ADIDAS.', 'at': 'Adidas', 'color': 'berry'}, fx='shake', level=2)
b('esc2', NEWS, "For years, the two companies battle over every athlete, every team, and every big game. Who wears what becomes a big deal. A really, really big deal.",
  [c('reporter', [-1.0, 0.2], 'talk', ['point', 'athlete', 'present', 'game', 'shock', 'deal'], prop=BLUE), c('cam', [1.6, 0.2], 'excited', ['clap', 'deal'], face=-1)],
  cam('mid', 'reporter', 'orbitR', 10), [['athlete', cam('close', 'reporter', 'push', 0)], ['deal', cam('mid', ['reporter', 'cam'], 'in', 0)]], level=2)
b('esc2', STADIUM70, "The biggest deal of all is the soccer World Cup. Every four years, the best national teams on the planet play for the trophy. And billions of people watch.",
  [c('pele', [-1.0, 0.4], 'excited', ['run', 'four', 'present', 'trophy', 'cheer', 'watch'], prop='ball'), c('cam', [1.6, 0.4], 'excited', ['point', 'watch'], face=-1)],
  cam('wide', ['pele', 'cam'], 'crane', 0), [['four', cam('mid', 'pele', 'in', 10)], ['watch', cam('wide', ['pele', 'cam'], 'orbitL', 0)]],
  card={'big': 'THE WORLD CUP', 'sub': 'EVERY 4 YEARS', 'at': 'World', 'color': 'mint'}, level=2)
b('esc2', OFFICE_A, "And it gets so expensive that, according to a famous story, the two sides make a secret deal in nineteen seventy. Nobody signs the biggest star of all: Pelé.",
  [c('boss1', [-5.0, -3.4], 'nervous', ['write', 'secret', 'point', 'Pelé'], prop='contract'), c('boss2', [-3.6, -2.6], 'nervous', ['thumbs', 'secret', 'shock', 'Pelé'], face=-1, prop='contract', enter=[0, -2.0])],
  cam('mid', ['boss1', 'boss2'], 'in', 20), [['secret', cam('close', 'boss1', 'push', 15)], ['Pelé', cam('mid', ['boss1', 'boss2'], 'orbitR', 15)]],
  card={'big': 'THE PELÉ PACT', 'sub': 'ACCORDING TO THE FAMOUS STORY', 'at': 'secret', 'color': 'lemon'}, level=2)
b('esc2', OFFICE_A, "Pelé is the greatest soccer player in the world. A bidding war over him could cost both companies a fortune. So: hands off.",
  [c('boss1', [-5.0, -3.4], 'cross', ['count', 'fortune', 'slam', 'hands'], prop='money'), c('boss2', [-3.6, -2.6], 'nervous', ['shrug', 'fortune', 'cross', 'hands'], face=-1)],
  cam('mid', ['boss1', 'boss2'], 'orbitL', 20), [['fortune', cam('close', 'boss1', 'push', 15)], ['hands', cam('close', 'boss2', 'push', -10)]],
  card={'big': 'HANDS OFF PELÉ', 'at': 'hands', 'color': 'berry'}, level=2)

# ================= ESC3: Pelé's shoelaces, more town, peace match
b('esc2', OFFICE_A, "A bidding war is like an auction. I offer more. You offer even more. I offer even more than that. And in the end, everybody's wallet is empty.",
  [c('boss1', [-5.0, -3.4], 'count', ['point', 'more', 'shock', 'empty'], prop='money'), c('boss2', [-3.6, -2.6], 'count', ['angry', 'even', 'cry', 'empty'], face=-1, prop='money')],
  cam('mid', ['boss1', 'boss2'], 'in', 20), [['more', cam('close', 'boss1', 'push', 15)], ['even', cam('close', 'boss2', 'push', -10)], ['empty', cam('mid', ['boss1', 'boss2'], 'orbitR', 15)]],
  card={'big': 'BIDDING WAR', 'sub': '= EMPTY WALLETS', 'at': 'auction', 'color': 'berry'}, level=2)
b('esc3', OFFICE_P, "Then Puma quietly breaks the deal. According to the story, they offer Pelé one hundred twenty thousand dollars.",
  [c('boss2', [-5.0, -3.4], 'smug', ['wink', 'breaks', 'present', 'hundred'], prop='cheque:$120,000'), c('pele', [-3.6, -2.6], 'surprised', ['excited', 'hundred'], face=-1, prop=YELS, enter=[0, -2.0])],
  cam('mid', ['boss2', 'pele'], 'in', 20), [['breaks', cam('close', 'boss2', 'push', 15)], ['hundred', cam('mid', ['boss2', 'pele'], 'orbitR', 15)]],
  card={'big': '$120,000', 'sub': 'ACCORDING TO THE STORY', 'at': 'hundred', 'color': 'lemon'}, fx='shake', level=3)
b('esc3', STADIUM70, "World Cup nineteen seventy. Brazil against Peru. Seconds before kickoff, Pelé walks up to the referee and asks for a moment.",
  [c('pele', [-1.2, 0.4], 'wave', ['point', 'referee', 'pitch', 'moment'], prop=YELS, move=[['walks', [0.0, 0.4]]]), c('ref', [1.6, 0.4], 'confused', ['shrug', 'moment'], face=-1, prop='paper')],
  cam('wide', ['pele', 'ref'], 'truckR', 0), [['referee', cam('mid', ['pele', 'ref'], 'in', 10)], ['moment', cam('close', 'ref', 'push', -10)]],
  card={'big': 'BRAZIL vs PERU', 'sub': 'WORLD CUP 1970', 'at': 'Brazil', 'color': 'mint'}, level=3)
b('esc3', STADIUM70, "Then he kneels down. And slowly, very slowly, he ties his shoelaces. Right in front of the cameras.",
  [c('pele', [-0.6, 0.4], 'sit', ['present', 'slowly', 'wink', 'cameras'], prop=YELS), c('cam', [2.0, 0.4], 'excited', ['point', 'cameras'], face=-1, enter=[6, 0.4], enterAt='slowly')],
  cam('low', 'pele', 'in', 10), [['slowly', cam('close', 'pele', 'push', 0)], ['cameras', cam('mid', ['pele', 'cam'], 'orbitL', 0)]],
  card={'big': 'TIE. VERY. SLOWLY.', 'at': 'slowly', 'color': 'lemon'}, level=3)
b('esc3', SHOP, "Millions of people watching at home see a close-up of Pelé's shoes. Puma shoes. It's like a giant advertisement in the middle of the World Cup. Over at Adidas, they are not happy.",
  [c('local2', [-1.2, 0.4], 'shock', ['point', 'close-up', 'excited', 'Puma'], prop=YELS), c('adiS', [1.6, 0.4], 'angry', ['facepalm', 'happy'], face=-1, enter=[6, 0.4], enterAt='Adidas')],
  cam('mid', 'local2', 'in', 10), [['close-up', cam('close', 'local2', 'push', 0)], ['happy', cam('close', 'adiS', 'push', -10)]],
  card={'big': 'PUMA ON CAMERA', 'at': 'Puma', 'color': 'berry'}, fx='shake', level=3)
b('esc3', STADIUM70, "Oh, and Brazil wins that game, four to two, and then the whole World Cup. Pelé, in Puma shoes, is a world champion again.",
  [c('pele', [-0.6, 0.4], 'cheer', ['dance', 'whole', 'proud', 'champion'], prop='trophy')],
  cam('wide', 'pele', 'crane', 0), [['whole', cam('mid', 'pele', 'in', 10)]],
  card={'big': 'WORLD CHAMPIONS', 'sub': 'BRAZIL 1970', 'at': 'whole', 'color': 'mint'}, level=3)
b('esc3', RIVER, "And the brothers? They never really make up. They hardly speak to each other again for the rest of their lives. Two brothers. Two brands. One little river between them.",
  [c('adiS', [-2.2, 0.2], 'sad', ['cross', 'make', 'sad', 'lives'], prop=BLUE), c('rudiS', [2.2, 0.2], 'sad', ['cross', 'make', 'sad', 'lives'], face=-1, prop=RED)],
  cam('wide', ['adiS', 'rudiS'], 'in', 0), [['make', cam('mid', 'adiS', 'in', 15)], ['lives', cam('mid', 'rudiS', 'in', -15)]],
  card={'big': 'NO MAKING UP', 'at': 'never', 'color': 'berry'}, level=3)
b('esc3', PARK, "Rudi dies in nineteen seventy-four. Adi, in nineteen seventy-eight. And they are buried in the same cemetery. On opposite sides. Of course.",
  [c('local', [-1.0, 0.2], 'sad', ['point', 'same', 'facepalm', 'course'])],
  cam('wide', 'local', 'truckR', 0), [['same', cam('mid', 'local', 'in', 10)], ['course', cam('close', 'local', 'push', 0)]],
  card={'big': 'OPPOSITE SIDES', 'sub': 'TO THE VERY END', 'at': 'opposite', 'color': 'lemon'}, level=3)
b('esc3', TOWN, "But the town keeps the feud going for decades. Slowly, the anger fades. But for a long time, grandparents tell the grandkids: we're an Adidas family. Or: we're Puma. Forever.",
  [c('local', [-1.4, 1.0], 'proud', ['point', 'Adidas', 'cross', 'Forever'], prop=BLUE), c('local2', [1.6, 0.9], 'proud', ['point', 'Puma', 'cross', 'Forever'], face=-1, prop=RED)],
  cam('mid', ['local', 'local2'], 'in', 10), [['Adidas', cam('close', 'local', 'push', 10)], ['Puma', cam('close', 'local2', 'push', -10)], ['Forever', cam('wide', ['local', 'local2'], 'out', 0)]], level=3)
b('esc3', NEWS2, "Until, in September two thousand nine, more than sixty years after the split, something amazing happens.",
  [c('reporter', [-1.0, 0.2], 'talk', ['surprised', 'sixty', 'excited', 'amazing'], prop='mic')],
  cam('mid', 'reporter', 'in', 10), [['sixty', cam('close', 'reporter', 'push', 0)]],
  card={'big': 'SEPTEMBER 2009', 'sub': '60+ YEARS LATER', 'at': 'September', 'color': 'mint'}, level=3)
b('esc3', FIELD, "Workers from Adidas and Puma meet on a soccer field in Herzogenaurach. And they don't play against each other. They play in mixed teams. Adidas and Puma people, side by side, passing the ball to each other.",
  [c('boss1', [-1.4, 0.4], 'wave', ['run', 'meet', 'cheer', 'mixed'], prop=BLUES, enter=[-6, 0.4]), c('boss2', [1.4, 0.4], 'wave', ['run', 'meet', 'cheer', 'mixed'], face=-1, prop='shoe:#d8302a|studs', enter=[6, 0.4])],
  cam('wide', ['boss1', 'boss2'], 'crane', 0), [['meet', cam('mid', ['boss1', 'boss2'], 'in', 0)], ['mixed', cam('wide', ['boss1', 'boss2'], 'orbitR', 0)]],
  card={'big': 'MIXED TEAMS', 'sub': 'ADIDAS + PUMA', 'at': 'mixed', 'color': 'lemon'}, level=3)
b('esc3', FIELD, "Even the two bosses play on the same team. And their team wins. A peace match. The brothers' feud ends with a game of soccer.",
  [c('boss1', [-1.0, 0.4], 'cheer', ['clap', 'peace', 'dance', 'soccer'], prop='ball'), c('boss2', [1.0, 0.4], 'cheer', ['clap', 'peace', 'dance', 'soccer'], face=-1)],
  cam('mid', ['boss1', 'boss2'], 'in', 0), [['peace', cam('close', 'boss1', 'push', 10)], ['soccer', cam('wide', ['boss1', 'boss2'], 'crane', 0)]],
  card={'big': 'THE PEACE MATCH', 'at': 'peace', 'color': 'mint'}, fx='shake', level=3)

# ================= YOU SEE
b('yousee', RIVER, "You see, if Adi and Rudi had stayed friends, there would probably be just one shoe company from Herzogenaurach.",
  [c('adiS', [-1.0, 0.2], 'think', ['shrug', 'friends', 'present', 'one'], prop=WHT), c('rudiS', [1.0, 0.2], 'think', ['shrug', 'one'], face=-1)],
  cam('mid', ['adiS', 'rudiS'], 'in', 0), [['friends', cam('close', 'adiS', 'push', 10)], ['one', cam('mid', ['adiS', 'rudiS'], 'orbitL', 0)]],
  card={'big': 'ONE COMPANY?', 'at': 'one', 'color': 'lemon'})
b('yousee', RIVER, "Instead, their fight pushed each of them to beat the other one. Better spikes. Better boots. Bigger stars.",
  [c('adiS', [-2.0, 0.2], 'determined', ['present', 'spikes', 'point', 'stars'], prop=BLUES), c('rudiS', [2.0, 0.2], 'determined', ['present', 'Better', 'point', 'stars'], face=-1, prop='shoe:#d8302a|studs')],
  cam('wide', ['adiS', 'rudiS'], 'orbitR', 0), [['spikes', cam('close', 'adiS', 'push', 15)], ['boots', cam('close', 'rudiS', 'push', -15)], ['stars', cam('wide', ['adiS', 'rudiS'], 'in', 0)]],
  card={'big': 'RIVALS = BETTER SHOES', 'at': 'pushed', 'color': 'mint'})

# ================= PAYOFF
b('yousee', TRACK, "It's like running a race. When someone runs right next to you, you run faster. For sixty years, Adi and Rudi never stopped racing each other.",
  [c('adiS', [-1.6, 0.4], 'run', ['determined', 'faster', 'angry', 'racing'], prop=BLUES, move=[['someone', [2.6, 0.4]]]), c('rudiS', [-2.4, 0.9], 'run', ['determined', 'faster', 'angry', 'racing'], prop='shoe:#d8302a|studs', move=[['someone', [2.0, 0.9]]])],
  cam('wide', ['adiS', 'rudiS'], 'truckR', 0), [['faster', cam('mid', ['adiS', 'rudiS'], 'in', 0)], ['racing', cam('wide', ['adiS', 'rudiS'], 'crane', 0)]],
  card={'big': 'THE RACE NEVER ENDED', 'at': 'racing', 'color': 'lemon'}, fx='shake')
b('payoff', TOWN, "Today, Adidas and Puma are two of the biggest sportswear brands on the planet. And both are still in the same small town. Still neighbors. Still on opposite sides of the river.",
  [c('local', [-1.4, 1.0], 'cheer', ['point', 'biggest', 'laugh', 'same'], prop=BLUE), c('local2', [1.6, 0.9], 'cheer', ['point', 'biggest', 'laugh', 'same'], face=-1, prop=RED)],
  cam('wide', ['local', 'local2'], 'crane', 0), [['biggest', cam('mid', ['local', 'local2'], 'in', 10)], ['same', cam('wide', ['local', 'local2'], 'orbitR', 0)]],
  card={'big': 'STILL NEIGHBORS', 'at': 'same', 'color': 'lemon'})
b('payoff', HOUSE, "And it all began with two brothers, one laundry room, and one argument that never really ended.",
  [c('adi', [-1.2, -2.6], 'angry', ['point', 'laundry', 'cross', 'ended'], prop=WHT), c('rudi', [1.2, -2.6], 'angry', ['point', 'laundry', 'cross', 'ended'], face=-1, prop=WHT), c('mom', [0.0, -3.6], 'facepalm', ['cry', 'ended'])],
  cam('mid', ['adi', 'rudi'], 'in', -25), [['laundry', cam('close', 'mom', 'push', -25)], ['ended', cam('mid', ['adi', 'rudi', 'mom'], 'out', -25)]],
  card={'big': '1 LAUNDRY ROOM → 2 GIANTS', 'at': 'laundry', 'color': 'mint'}, fx='shake')
b('payoff', TOWN, "So next time someone looks at your sneakers before they say hello, don't worry. In Herzogenaurach, that was totally normal.",
  [c('local', [-1.4, 1.0], 'suspicious', ['think', 'sneakers', 'wave', 'hello', 'laugh', 'normal']), c('local2', [1.6, 0.9], 'confused', ['wave', 'hello', 'laugh', 'normal'], face=-1, prop=RED)],
  cam('mid', ['local', 'local2'], 'in', 10), [['sneakers', cam('low', ['local', 'local2'], 'push', 0)], ['normal', cam('wide', ['local', 'local2'], 'orbitR', 0)]],
  card={'big': 'SHOES FIRST. THEN HELLO.', 'at': 'normal', 'color': 'lemon'})
b('outro', LOT, "Follow for more true stories like this.",
  [c('adiS', [-1.6, 0.4], 'wave', prop=BLUE), c('pele', [0.0, 0.5], 'wave', prop='ball'), c('rudiS', [1.6, 0.6], 'cross', face=-1, prop=RED)],
  cam('wide', ['adiS', 'pele', 'rudiS'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'adidas_puma_brothers', 'long': True,
  'highlight': ['Adidas', 'Puma', 'Adi', 'Rudi', 'brothers', 'shoes', 'river', 'bent', 'Pelé', 'fight', 'split', 'peace', 'laundry'],
  'caps': [['nineteen twenty-four', '1924'], ['nineteen thirty-six', '1936'], ['nineteen forty-eight', '1948'], ['nineteen forty-nine', '1949'], ['nineteen fifty-four', '1954'],
           ['nineteen seventy-four', '1974'], ['nineteen seventy-eight', '1978'], ['nineteen seventy', '1970'], ['two thousand nine', '2009'], ['one hundred twenty thousand dollars', '$120,000'],
           ['a hundred years', '100 years'], ['sixty years', '60 years'], ['four gold medals', '4 gold medals']],
  'cast': CAST,
  'thumb': {'top': 'TWO BROTHERS. ONE FIGHT.', 'big': 'ADIDAS vs PUMA', 'pill': 'IT SPLIT A WHOLE TOWN', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'rudiS', 'pose': 'angry', 'prop': RED, 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
