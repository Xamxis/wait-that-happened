# Generator for the 2027-02-03 long video (Nerf ball: foam fight -> 4 million balls), 3D "cine" style, landscape. Made 2026-12-23 as stock (Vorrat), Lang-Thread 6.
# python3 stories/2027-02-03_nerf_long_build.py <out.json>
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

YEL, ORA, RED, BLU, ROCK = '#ffd23f', '#ff8a3d', '#e8453c', '#3b8de6', 'rock'
def FB(col): return 'foamball:' + col
# ---------------- locations
OFFICE = {'type': 'startup', 'sign': 'WINSOR CONCEPTS', 'board': 'NEW IDEAS: 0'}
LAB = {'type': 'lab', 'board': 'CAVEMAN GAME', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'cardboardBox', 'at': [3.0, -1.2]}, {'type': 'cardboardBox', 'at': [3.4, -1.8], 's': 1.2}]}
LAB2 = {'type': 'lab', 'board': 'FOAM TESTS', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'cardboardBox', 'at': [3.0, -1.2]}, {'type': 'toolbox', 'at': [-3.4, -0.8]}]}
SHOP = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [-2.6, -1.6]}, {'type': 'cardboardBox', 'at': [2.4, -1.2]}, {'type': 'cardboardBox', 'at': [2.8, -1.8], 's': 1.2}, {'type': 'toolbox', 'at': [-3.0, -0.8]}]}
HOME = {'type': 'living', 'tv': False, 'wall': '#e8dcc0', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'grandClock', 'at': [3.4, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}, {'type': 'armchair', 'at': [-5.6, -5.4]}]}
MB = {'type': 'boardroom', 'sign': 'MILTON BRADLEY', 'screen': 'BOARD GAMES\n+ PUZZLES'}
MB2 = {'type': 'boardroom', 'sign': 'MILTON BRADLEY', 'screen': 'NO BALLS,\nTHANKS'}
PB = {'type': 'boardroom', 'sign': 'PARKER BROTHERS', 'screen': 'MONOPOLY'}
PB2 = {'type': 'boardroom', 'sign': 'PARKER BROTHERS', 'screen': 'JUST THE BALL'}
PB3 = {'type': 'boardroom', 'sign': 'PARKER BROTHERS', 'screen': 'EXCLUSIVE\nFOAM RIGHTS'}
STORE = {'type': 'supermarket', 'sign': 'TOY STORE', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [2.8, -1.4], 's': 1.2}, {'type': 'balloons', 'at': [3.2, -1.0]}]}
STORE2 = {'type': 'supermarket', 'sign': 'NERF BALLS!', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [-3.2, -1.9], 's': 1.2}, {'type': 'cardboardBox', 'at': [2.8, -1.4]}]}
DESERT = {'type': 'desert'}
FACTORY = {'type': 'factory', 'col': '#ff8a3d', 'text': 'NERF', 'props': [{'type': 'conveyor', 'at': [0, -3.2]}, {'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'forklift', 'at': [4.2, -2.6], 'ry': -.6}]}
NEWS = {'type': 'newsroom', 'screen': '4 MILLION\nNERF BALLS', 'sign': 'TOY NEWS'}
LOT = {'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [2.8, -1.4]}]}
STADIUM = {'type': 'stadium', 'score': 'NERF FOOTBALL'}
PARK = {'type': 'park'}
MUSEUM = {'type': 'museum', 'sign': 'TOY HALL OF FAME', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
HQ = {'type': 'hq', 'sign': 'HASBRO'}

CAST = {
 'reyn': {'preset': 'inventor1', 'skin': '#f2c4a0', 'hair': '#4a3320', 'hairStyle': 'swoop', 'shirt': '#3f7f6a', 'glasses': True, 'beard': False, 'mustache': False, 'outfit': None, 'earrings': False, 'lashes': False},
 'norton': {'preset': 'founder1', 'skin': '#e8b894', 'hair': '#2a1d12', 'hairStyle': 'slick', 'shirt': '#c8352b', 'tie': '#ffd23f', 'mustache': True, 'beard': False, 'earrings': False, 'lashes': False},
 'marty': {'preset': 'builder1', 'skin': '#d9a37e', 'shirt': '#2b5fb8', 'beard': False, 'earrings': False, 'lashes': False},
 'will': {'preset': 'coder1', 'skin': '#f5d0b0', 'hair': '#e0b050', 'hairStyle': 'spiky', 'shirt': '#2fd6a3', 'glasses': False, 'beard': False, 'earrings': False, 'lashes': False},
 'ken': {'preset': 'artist1', 'skin': '#8a5a3a', 'hairStyle': 'afro', 'dress': None, 'shirt': '#6b4de6', 'earrings': False, 'lashes': False},
 'mbboss': {'preset': 'ceo1', 'skin': '#f0c8a8', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#2b3a5a', 'tie': '#ff4f7b', 'mustache': False, 'beard': False, 'build': 'round'},
 'mbexec': {'preset': 'lawyer1', 'jacket': '#4a4a58', 'tie': '#1d1d24'},
 'simmons': {'preset': 'banker1', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'swoop', 'vest': '#2e7d32', 'tie': '#ffd23f', 'glasses': True, 'mustache': False},
 'buyer': {'preset': 'clerk1', 'skin': '#d9a37e', 'shirt': '#ff8a3d'},
 'mom': {'preset': 'teacher2', 'dress': '#ff7eb6'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#3b8de6'},
 'driver': {'preset': 'explorer1', 'skin': '#e8b894', 'hat': {'type': 'cowboy', 'color': '#8a5a3a'}},
 'cox': {'preset': 'coach1', 'skin': '#d9a37e', 'outfit': 'jersey', 'jersey': '#6b4de6', 'number': 12, 'stripe': '#ffd23f'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'hasbro': {'preset': 'ceo1', 'skin': '#d9a37e', 'hair': '#1d1d24', 'hairStyle': 'slick', 'jacket': '#3a3356', 'tie': '#2fd6a3', 'mustache': False, 'beard': False},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', LAB, "A toy company invented this ball by accident. In the middle of a foam fight.",
  [c('reyn', [-1.0, -0.4], 'present', ['laugh', 'accident', 'cheer', 'fight'], prop=FB(ORA)), c('will', [1.4, -0.4], 'excited', ['dance', 'fight'], prop=FB(ROCK), face=-1)],
  cam('mid', ['reyn', 'will'], 'in', 10), [['accident', cam('close', 'reyn', 'push', 0)], ['fight', cam('wide', ['reyn', 'will'], 'out', 10)]],
  card={'big': 'FOAM FIGHT', 'sub': 'AT THE OFFICE', 'at': 0, 'color': 'lemon'}, fx='shake')
b('hook', MB2, "The first big toy company said: no thanks. We make board games. Not balls.",
  [c('mbboss', [-5.0, -3.4], 'cross', ['laugh', 'no', 'smug', 'games']), c('reyn', [-3.6, -2.6], 'present', ['shock', 'no'], prop=FB(ORA), face=-1, enter=[0, -0.8])],
  cam('mid', ['mbboss', 'reyn'], 'in', 20, focus='mbboss'), [['no', cam('close', 'mbboss', 'push', 10)]],
  card={'big': 'NO THANKS', 'at': 'no', 'color': 'berry'}, fx='shake')
b('hook', PB2, "The second company said yes. But only to the ball. Nothing else.",
  [c('simmons', [-5.0, -3.4], 'present', ['thumbs', 'yes', 'point', 'ball'], prop=FB(YEL)), c('reyn', [-3.6, -2.6], 'surprised', ['confused', 'only'], face=-1, enter=[0, -0.8])],
  cam('mid', ['simmons', 'reyn'], 'in', 15, focus='simmons'), [['ball', cam('close', 'simmons', 'push', 10)]],
  card={'big': 'ONLY THE BALL', 'at': 'only', 'color': 'mint'}, fx='shake')
b('hook', HOME, "And in one year, they sold four million of them. Because finally, you couldn't break anything.",
  [c('kid', [-1.4, -3.6], 'cheer', ['present', 'million', 'dance', 'anything'], prop=FB(RED)), c('mom', [0.8, -3.6], 'clap', ['laugh', 'anything'], face=-1)],
  cam('wide', ['kid', 'mom'], 'crane', 0), [['million', cam('mid', 'kid', 'in', 10)], ['anything', cam('close', 'mom', 'push', -10)]],
  card={'big': '4 MILLION', 'sub': 'IN ONE YEAR', 'at': 'four', 'color': 'lemon'})
b('hook', LOT, "This is the true story of the Nerf ball. The toy that broke the biggest rule in every house.",
  [c('reyn', [-0.6, 0.0], 'proud', ['wink', 'Nerf', 'dance', 'rule'], prop=FB(ORA)), c('kid', [1.4, 0.0], 'excited', ['cheer', 'rule'], prop=FB(BLU), face=-1)],
  cam('wide', ['reyn', 'kid'], 'crane', 0), [['Nerf', cam('mid', 'reyn', 'in', 10)], ['rule', cam('close', 'kid', 'push', 0)]],
  card={'big': 'THE NERF BALL', 'sub': 'TRUE STORY', 'at': 'Nerf', 'color': 'mint'})

# ================= SETUP 1: Reyn and his team
b('setup', OFFICE, "Our story starts in Minnesota, in the United States, in nineteen sixty-eight. A man named Reyn Guyer has a very cool job. He invents toys and games.",
  [c('reyn', [-1.4, -3.4], 'wave', ['proud', 'Minnesota', 'point', 'sixty', 'present', 'invents'], prop='tablet', enter=[-6, -3.4])],
  cam('wide', 'reyn', 'truckR', 10), [['Minnesota', cam('mid', 'reyn', 'in', 15)], ['invents', cam('close', 'reyn', 'push', 0)]],
  card={'big': '1968', 'sub': 'MINNESOTA, USA', 'at': 'nineteen', 'color': 'lemon'})
b('setup', OFFICE, "You might know one of his games. Twister! The one where you tie yourself in knots on a giant plastic mat. Reyn helped invent it.",
  [c('reyn', [-1.4, -3.4], 'point', ['laugh', 'Twister', 'dance', 'knots', 'proud', 'invent'], prop='tablet'), c('norton', [0.6, -3.4], 'cheer', ['dance', 'knots'], face=-1, enter=[5, -3.4])],
  cam('mid', ['reyn', 'norton'], 'orbitL', 10, focus='reyn'), [['Twister', cam('close', 'reyn', 'push', 10)], ['knots', cam('mid', ['reyn', 'norton'], 'out', 10)]],
  card={'big': 'TWISTER', 'sub': 'HE HELPED INVENT IT', 'at': 'Twister', 'color': 'mint'})
b('setup', OFFICE, "Twister was a giant hit. Millions of families twisted themselves into knots. So when Reyn knocks on a toy company's door, at least people open it.",
  [c('reyn', [-1.4, -3.4], 'proud', ['cheer', 'giant', 'dance', 'knocks', 'wave', 'open'], prop='tablet'), c('norton', [0.6, -3.4], 'laugh', ['clap', 'open'], face=-1)],
  cam('mid', ['reyn', 'norton'], 'in', 10, focus='reyn'), [['giant', cam('close', 'reyn', 'push', 10)], ['open', cam('mid', ['reyn', 'norton'], 'out', 10)]],
  card={'big': 'MILLIONS SOLD', 'sub': 'TWISTER', 'at': 'Millions', 'color': 'lemon'})
b('setup', OFFICE, "Here's how that job works. An inventor comes up with an idea, shows it to a big toy company, and if the company loves it, the inventor gets paid every time one is sold.",
  [c('reyn', [-1.4, -3.4], 'pitch', ['think', 'idea', 'present', 'company', 'count', 'paid'], prop='paper'), c('norton', [0.6, -3.4], 'present', ['money', 'paid'], prop='money', face=-1)],
  cam('mid', ['reyn', 'norton'], 'in', 10, focus='reyn'), [['company', cam('close', 'reyn', 'push', 10)], ['paid', cam('close', 'norton', 'in', -10)]],
  card={'big': 'PAID PER SALE', 'at': 'paid', 'color': 'lemon'})
b('setup', OFFICE, "So Reyn now runs his own little idea company, called Winsor Concepts. He has a small team of creative friends, and a very special room.",
  [c('reyn', [-1.8, -3.4], 'present', ['proud', 'Winsor', 'point', 'team'], prop='tablet'), c('norton', [-0.2, -3.4], 'wave', ['cheer', 'team'], face=-1), c('marty', [1.6, -3.4], 'wave', ['thumbs', 'team'], face=-1, enter=[6, -3.4]), c('ken', [3.2, -3.4], 'clap', ['cheer', 'team'], face=-1, enter=[7, -3.4])],
  cam('wide', ['reyn', 'norton', 'marty', 'ken'], 'in', 10), [['Winsor', cam('mid', ['reyn', 'norton'], 'in', 10)], ['team', cam('wide', ['reyn', 'norton', 'marty', 'ken'], 'out', 0)]],
  card={'big': 'WINSOR CONCEPTS', 'sub': 'TOY IDEA TEAM', 'at': 'Winsor', 'color': 'sky'})
b('setup', OFFICE, "The room has eight walls. Reyn says that was so everyone could see everyone else's work. Every Monday morning, the whole team meets there to hand out new projects.",
  [c('reyn', [-1.8, -3.4], 'point', ['think', 'eight', 'present', 'Monday'], prop='paper'), c('norton', [-0.2, -3.4], 'think', ['nervous', 'Monday'], face=-1), c('marty', [1.6, -3.4], 'idle', ['nod', 'Monday'], face=-1)],
  cam('wide', ['reyn', 'norton', 'marty'], 'orbitR', 10), [['eight', cam('mid', 'reyn', 'in', 10)], ['Monday', cam('mid', ['norton', 'marty'], 'in', -10)]],
  card={'big': '8 WALLS', 'sub': 'THE IDEA ROOM', 'at': 'eight', 'color': 'lemon'})
b('setup', OFFICE, "But there's a problem. After eight months of work, the team has not come up with one single new idea that's ready to show anyone. Zero.",
  [c('reyn', [-1.8, -3.4], 'nervous', ['facepalm', 'problem', 'shrug', 'Zero'], prop='paper'), c('norton', [-0.2, -3.4], 'sad', ['facepalm', 'Zero'], face=-1)],
  cam('mid', ['reyn', 'norton'], 'in', 10, focus='reyn'), [['problem', cam('close', 'reyn', 'push', 10)], ['Zero', cam('mid', ['reyn', 'norton'], 'out', 10)]],
  card={'big': '8 MONTHS', 'sub': '0 NEW IDEAS', 'at': 'eight', 'color': 'berry'}, fx='shake')
b('setup', OFFICE, "Eight months of Monday meetings. Eight months of coffee. And all they have to show for it is a very tidy desk.",
  [c('reyn', [-1.8, -3.4], 'present', ['shrug', 'coffee', 'sad', 'tidy'], prop='coffee'), c('will', [-0.2, -3.4], 'bored', ['sleep', 'tidy'], face=-1, enter=[5, -3.4])],
  cam('mid', ['reyn', 'will'], 'orbitL', 10), [['coffee', cam('close', 'reyn', 'in', 10)], ['tidy', cam('mid', ['reyn', 'will'], 'out', 10)]])

b('setup', OFFICE, "Reyn is starting to worry. A small company with no ideas can't pay its bills for very long. If nothing changes soon, the whole team might need new jobs.",
  [c('reyn', [-1.8, -3.4], 'sad', ['think', 'worry', 'nervous', 'bills', 'facepalm', 'jobs'], prop='paper'), c('norton', [-0.2, -3.4], 'nervous', ['shrug', 'jobs'], face=-1)],
  cam('mid', ['reyn', 'norton'], 'in', 10, focus='reyn'), [['bills', cam('close', 'reyn', 'push', 10)], ['jobs', cam('mid', ['reyn', 'norton'], 'out', 10)]],
  card={'big': 'NO IDEAS = NO MONEY', 'at': 'bills', 'color': 'slate'})

# ================= SETUP 2: the foam fight
b('setup', LAB, "Then comes the day of the cavemen. One of the team, Norton Cross, has invented a caveman game. Players throw foam rocks at each other, like in a cartoon about the Stone Age.",
  [c('norton', [-1.4, -0.4], 'pitch', ['excited', 'cavemen', 'present', 'rocks', 'point', 'cartoon'], prop=FB(ROCK), enter=[-6, -0.4]), c('reyn', [1.2, -0.4], 'think', ['smile', 'rocks'], face=-1)],
  cam('wide', ['norton', 'reyn'], 'in', 10), [['cavemen', cam('mid', 'norton', 'in', 10)], ['rocks', cam('close', 'norton', 'push', 0)]],
  card={'big': 'CAVEMAN GAME', 'sub': 'THROW FOAM ROCKS', 'at': 'cavemen', 'color': 'lemon'})
b('setup', LAB, "Foam is a soft, squishy material, full of tiny air bubbles. Like a sponge, or the cushion on your sofa. Perfect for throwing a rock at someone's head, without hurting them.",
  [c('norton', [-1.4, -0.4], 'present', ['point', 'squishy', 'cheer', 'sponge', 'laugh', 'hurting'], prop=FB(ROCK)), c('marty', [1.2, -0.4], 'idle', ['nod', 'sponge'], prop=FB(ROCK), face=-1)],
  cam('mid', ['norton', 'marty'], 'orbitR', 10, focus='norton'), [['squishy', cam('close', 'norton', 'push', 0)], ['hurting', cam('mid', ['norton', 'marty'], 'out', 10)]],
  card={'big': 'FOAM', 'sub': 'SOFT. SQUISHY. SAFE.', 'at': 'Foam', 'color': 'sky'})
b('setup', LAB, "So the team stands around the table to test the game. And a young guy called Will Kruse picks up a foam rock. And instead of playing the game, he just throws it. Across the room.",
  [c('will', [-1.4, -0.4], 'present', ['point', 'Will', 'angry', 'throws', 'fall', 'Across'], prop=FB(ROCK), enter=[-6, -0.4]), c('marty', [1.2, -0.4], 'surprised', ['shock', 'Across'], face=-1), c('norton', [3.0, -0.4], 'think', ['confused', 'Across'], face=-1)],
  cam('wide', ['will', 'marty', 'norton'], 'in', 10), [['Will', cam('mid', 'will', 'in', 10)], ['throws', cam('mid', ['marty', 'norton'], 'truckL', 10)]],
  card={'big': 'WILL KRUSE', 'sub': 'THROWS A ROCK', 'at': 'Will', 'color': 'lemon'}, fx='shake')
b('setup', LAB, "Somebody throws one back. Then another. And another. Within a minute, the whole team is in an all-out foam battle. Grown-ups, ducking behind their desks.",
  [c('marty', [-1.8, -0.4], 'angry', ['cheer', 'back', 'fall', 'battle'], prop=FB(ROCK)), c('will', [0.2, -0.4], 'run', ['excited', 'another', 'angry', 'ducking'], prop=FB(ROCK), face=-1, move=[['another', [1.2, -0.4]]]), c('norton', [2.4, -0.4], 'scared', ['fall', 'ducking'], face=-1), c('reyn', [-0.8, -1.2], 'laugh', ['dance', 'battle'], prop=FB(ROCK))],
  cam('wide', ['marty', 'will', 'norton', 'reyn'], 'orbitL', 10), [['battle', cam('mid', ['will', 'norton'], 'in', 10)], ['ducking', cam('wide', ['marty', 'will', 'norton', 'reyn'], 'out', 0)]],
  card={'big': 'FOAM BATTLE!', 'at': 'battle', 'color': 'berry'}, fx='shake')
b('setup', LAB, "And right in the middle of the chaos, Reyn stops. Nothing is broken. Nobody is hurt. Everybody is laughing. And he has a thought.",
  [c('reyn', [-0.8, -0.6], 'think', ['surprised', 'stops', 'laugh', 'laughing', 'think', 'thought'], prop=FB(ROCK)), c('will', [1.4, -0.4], 'laugh', ['cheer', 'laughing'], face=-1)],
  cam('mid', ['reyn', 'will'], 'in', 10, focus='reyn'), [['stops', cam('close', 'reyn', 'push', 10)], ['thought', cam('extreme', 'reyn', 'push', 0)]],
  card={'big': 'NOTHING BROKEN', 'at': 'Nothing', 'color': 'mint'})
b('setup', LAB, "Reyn squeezes a foam rock in his hand. He drops it on the floor. It bounces off the desk, off the wall, and off Norton's head. Soft as a pillow. And Reyn starts to grin.",
  [c('reyn', [-1.0, -0.6], 'present', ['think', 'squeezes', 'laugh', 'bounces', 'wink', 'grin'], prop=FB(ROCK)), c('norton', [1.2, -0.6], 'surprised', ['shock', 'Norton', 'laugh', 'pillow'], face=-1)],
  cam('mid', ['reyn', 'norton'], 'orbitR', 10, focus='reyn'), [['squeezes', cam('close', 'reyn', 'push', 10)], ['grin', cam('extreme', 'reyn', 'push', 0)]],
  card={'big': 'SOFT AS A PILLOW', 'at': 'pillow', 'color': 'sky'})
b('setup', HOME, "Every kid knows the rule. No ball games in the house! Because balls knock over lamps, smash vases and crack windows. Every parent in the world has shouted it.",
  [c('mom', [-1.4, -3.6], 'angry', ['point', 'rule', 'slam', 'lamps', 'shout', 'shouted'], prop='coffee'), c('kid', [0.8, -3.6], 'scared', ['shrug', 'lamps'], prop='ball', face=-1, enter=[5, -3.6])],
  cam('mid', ['mom', 'kid'], 'in', 10, focus='mom'), [['rule', cam('close', 'mom', 'push', 10)], ['shouted', cam('mid', ['mom', 'kid'], 'out', 0)]],
  card={'big': 'NO BALLS INSIDE!', 'at': 'rule', 'color': 'berry'})
b('setup', HOME, "But a foam ball can't break a lamp. It can't smash a vase. It can't even wake up the dog. So what if you made a ball that was safe to throw indoors?",
  [c('kid', [-1.4, -3.6], 'present', ['think', 'lamp', 'laugh', 'dog', 'excited', 'indoors'], prop=FB(ORA)), c('mom', [0.8, -3.6], 'think', ['confused', 'indoors'], face=-1)],
  cam('mid', ['kid', 'mom'], 'orbitL', 10), [['lamp', cam('close', 'kid', 'push', 0)], ['indoors', cam('mid', ['kid', 'mom'], 'out', 10)]],
  card={'big': 'AN INDOOR BALL?', 'at': 'indoors', 'color': 'lemon'})
b('setup', LAB, "Reyn later said that his team had accidentally invented the world's first indoor ball. A ball you were allowed to throw in the house.",
  [c('reyn', [-1.0, -0.6], 'proud', ['present', 'accidentally', 'cheer', 'house'], prop=FB(ORA)), c('norton', [1.2, -0.6], 'clap', ['cheer', 'house'], face=-1)],
  cam('mid', ['reyn', 'norton'], 'in', 10, focus='reyn'), [['accidentally', cam('close', 'reyn', 'push', 10)], ['house', cam('wide', ['reyn', 'norton'], 'crane', 0)]],
  card={'big': 'FIRST INDOOR BALL', 'at': 'first', 'color': 'mint'}, fx='flash')
b('setup', SHOP, "So the team gets to work. They find foam makers, and buy foam in different thicknesses. Softer, harder, bouncier. Then they cut it into balls.",
  [c('reyn', [-1.4, -0.6], 'present', ['point', 'foam', 'count', 'thicknesses', 'type', 'balls'], prop=FB(ORA), enter=[-6, -0.6]), c('marty', [1.0, -0.6], 'type', ['present', 'balls'], prop=FB(YEL), face=-1)],
  cam('wide', ['reyn', 'marty'], 'in', 10), [['foam', cam('mid', 'reyn', 'in', 10)], ['balls', cam('close', 'marty', 'push', -10)]],
  card={'big': 'TEST BALLS', 'sub': 'SOFT. SOFTER. SOFTEST.', 'at': 'foam', 'color': 'sky'})
b('setup', SHOP, "How do you cut a ball out of foam? With a super-hot wire that glides through it like a hot knife through butter. And with scissors. Lots and lots of scissors.",
  [c('marty', [-1.4, -0.6], 'write', ['point', 'wire', 'present', 'butter', 'type', 'scissors'], prop=FB(RED)), c('reyn', [1.0, -0.6], 'idle', ['nod', 'butter', 'laugh', 'scissors'], prop=FB(BLU), face=-1)],
  cam('mid', ['marty', 'reyn'], 'orbitR', 10), [['wire', cam('close', 'marty', 'push', 10)], ['scissors', cam('mid', ['marty', 'reyn'], 'out', 10)]],
  card={'big': 'HOT WIRE', 'sub': '+ SCISSORS', 'at': 'wire', 'color': 'lemon'})
b('setup', LAB2, "Then they invent games for the new ball. Indoor basketball. Indoor dodgeball. Even indoor baseball. In the living room. With a foam ball. And no broken windows.",
  [c('will', [-1.8, -0.6], 'present', ['cheer', 'basketball', 'run', 'dodgeball', 'angry', 'baseball'], prop=FB(ORA), move=[['dodgeball', [-0.6, -0.6]]]), c('norton', [0.8, -0.6], 'scared', ['fall', 'dodgeball', 'laugh', 'windows'], prop=FB(YEL), face=-1), c('ken', [2.6, -0.6], 'clap', ['cheer', 'windows'], face=-1)],
  cam('wide', ['will', 'norton', 'ken'], 'truckR', 10), [['dodgeball', cam('mid', ['will', 'norton'], 'in', 10)], ['windows', cam('wide', ['will', 'norton', 'ken'], 'out', 0)]],
  card={'big': 'INDOOR SPORTS', 'at': 'basketball', 'color': 'mint'})

# ================= MOCK
b('mock', MB, "Now it's time to sell it. First stop: Milton Bradley, a famous game company in Massachusetts. Reyn knows them well. They sold his Twister.",
  [c('reyn', [-3.6, -2.6], 'present', ['wave', 'Milton', 'point', 'Twister'], prop=FB(ORA), face=-1, enter=[0, -0.8]), c('mbboss', [-5.0, -3.4], 'smug', ['cross', 'Twister'])],
  cam('mid', ['mbboss', 'reyn'], 'in', 20, focus='reyn'), [['Milton', cam('close', 'reyn', 'push', -10)], ['Twister', cam('mid', ['mbboss', 'reyn'], 'orbitR', 10)]],
  card={'big': 'MILTON BRADLEY', 'sub': 'FAMOUS GAME MAKER', 'at': 'Milton', 'color': 'sky'})
b('mock', MB2, "The bosses look at the foam balls. They look at the indoor games. And they say: sorry. We make board games and puzzles. A line of toys doesn't fit with us.",
  [c('mbboss', [-5.0, -3.4], 'cross', ['laugh', 'sorry', 'angry', 'puzzles', 'point', 'fit'], prop=FB(YEL)), c('mbexec', [-3.6, -2.6], 'smug', ['shrug', 'puzzles'], face=-1, enter=[0, -0.8]), c('reyn', [-1.6, -2.0], 'sad', ['shock', 'fit'], prop=FB(ORA), face=-1, enter=[3, -2.0])],
  cam('mid', ['mbboss', 'mbexec'], 'in', 15, focus='mbboss'), [['sorry', cam('close', 'mbboss', 'push', 10)], ['fit', cam('close', 'reyn', 'in', -10)]],
  card={'big': 'DOESN\'T FIT', 'sub': 'BOARD GAMES ONLY', 'at': 'fit', 'color': 'berry'}, fx='shake')
b('mock', MB2, "You can imagine what they were thinking. A ball that barely bounces? That looks like a sponge? Next, please!",
  [c('mbboss', [-5.0, -3.4], 'laugh', ['smug', 'barely', 'laugh', 'Next'], prop=FB(YEL)), c('mbexec', [-3.6, -2.6], 'laugh', ['clap', 'Next'], face=-1)],
  cam('mid', ['mbboss', 'mbexec'], 'orbitR', 10), [['barely', cam('close', 'mbboss', 'push', 10)], ['Next', cam('close', 'mbexec', 'in', -10)]],
  card={'big': 'A SPONGE?!', 'at': 'sponge', 'color': 'berry'})
b('mock', STORE, "And the toy store buyers were doubtful too. A ball made of foam? Who is going to pay money for that?",
  [c('buyer', [-1.2, -0.2], 'cross', ['shrug', 'doubtful', 'laugh', 'pay'], prop=FB(ORA)), c('reyn', [0.8, -0.4], 'nervous', ['sad', 'pay'], prop=FB(RED), face=-1, enter=[5, -0.4])],
  cam('mid', ['buyer', 'reyn'], 'in', 10, focus='buyer'), [['doubtful', cam('close', 'buyer', 'push', 10)], ['pay', cam('close', 'reyn', 'in', -10)]],
  card={'big': 'WHO WOULD PAY?', 'at': 'Who', 'color': 'slate'})

b('mock', STORE, "So Reyn leaves with his foam balls under his arm. One company has said no. The buyers are not sure. He needs someone who can see what he sees.",
  [c('reyn', [-1.2, -0.4], 'sad', ['walk', 'leaves', 'shrug', 'buyers', 'determined', 'needs'], prop=FB(ORA), move=[['leaves', [1.6, -0.4]]]), c('buyer', [1.0, -0.2], 'cross', ['shrug', 'buyers'], face=-1)],
  cam('wide', ['reyn', 'buyer'], 'truckR', 10), [['buyers', cam('mid', 'reyn', 'in', 10)], ['needs', cam('close', 'reyn', 'push', 0)]])

# ================= ESC 1: Parker Brothers
b('esc1', PB, "So Reyn tries the next company on his list: Parker Brothers. They're famous for Monopoly. The man in charge of new products there is called Henry Simmons.",
  [c('simmons', [-5.0, -3.4], 'smug', ['cross', 'Monopoly', 'wave', 'Henry'], prop='gamebox:#e8453c'), c('reyn', [-3.6, -2.6], 'wave', ['present', 'Henry'], prop=FB(ORA), face=-1, enter=[0, -0.8])],
  cam('mid', ['simmons', 'reyn'], 'in', 15, focus='simmons'), [['Monopoly', cam('close', 'simmons', 'push', 10)], ['Henry', cam('mid', ['simmons', 'reyn'], 'orbitL', 10)]], level=1,
  card={'big': 'PARKER BROTHERS', 'sub': 'THE MONOPOLY COMPANY', 'at': 'Parker', 'color': 'lemon'})
b('esc1', PB2, "Reyn shows them everything. The games. The rules. The ideas. And Parker Brothers says: no thanks to the games. But the ball? The ball, they like.",
  [c('reyn', [-3.6, -2.6], 'pitch', ['present', 'games', 'point', 'rules', 'shrug', 'ball'], prop='paper', face=-1), c('simmons', [-5.0, -3.4], 'cross', ['shake', 'games', 'thumbs', 'like'], prop=FB(YEL))],
  cam('mid', ['simmons', 'reyn'], 'orbitR', 15, focus='reyn'), [['games', cam('close', 'simmons', 'push', 10)], ['like', cam('close', 'simmons', 'in', 0)]], level=1,
  card={'big': 'THE BALL? YES.', 'at': 'ball', 'color': 'mint'})
b('esc1', PB2, "They test it in stores first. Just the ball, in a small square box. No board. No rules. A plain foam ball.",
  [c('simmons', [-5.0, -3.4], 'present', ['point', 'box', 'shrug', 'rules'], prop='gamebox:#ff8a3d'), c('reyn', [-3.6, -2.6], 'idle', ['nod', 'plain'], prop=FB(ORA), face=-1)],
  cam('mid', ['simmons', 'reyn'], 'in', 15, focus='simmons'), [['box', cam('close', 'simmons', 'push', 10)]], level=1,
  card={'big': 'JUST A BALL', 'sub': 'IN A SQUARE BOX', 'at': 'box', 'color': 'sky'})
b('esc1', PB2, "Think about how strange that is. Reyn arrived with a whole box of clever games. And the thing they wanted was the simplest object in the box.",
  [c('reyn', [-3.6, -2.6], 'confused', ['shrug', 'strange', 'present', 'games', 'laugh', 'simplest'], prop=FB(ORA), face=-1), c('simmons', [-5.0, -3.4], 'smug', ['clap', 'simplest'], prop=FB(YEL))],
  cam('mid', ['simmons', 'reyn'], 'in', 15, focus='reyn'), [['strange', cam('close', 'reyn', 'push', -10)], ['simplest', cam('close', 'simmons', 'in', 10)]], level=1)
b('esc1', STORE, "And the little foam ball starts selling. Like crazy. So Parker Brothers makes Reyn an offer. They want exclusive rights to his foam ideas.",
  [c('buyer', [-1.2, -0.2], 'surprised', ['shock', 'selling', 'cheer', 'crazy'], prop=FB(RED)), c('kid', [0.8, -0.4], 'excited', ['cheer', 'crazy'], prop=FB(BLU), face=-1, enter=[5, -0.4]), c('kid2', [2.4, -0.4], 'dance', ['cheer', 'offer'], prop=FB(YEL), face=-1, enter=[6, -0.4])],
  cam('wide', ['buyer', 'kid', 'kid2'], 'in', 10), [['selling', cam('mid', ['buyer', 'kid'], 'in', 10)], ['crazy', cam('close', 'buyer', 'push', 0)]], level=1,
  card={'big': 'SELLING FAST!', 'at': 'selling', 'color': 'lemon'})
b('esc1', PB3, "Exclusive means only one company is allowed to use them. Reyn has to decide. Say yes, and all his foam ideas go to just one toy company.",
  [c('reyn', [-3.6, -2.6], 'think', ['nervous', 'decide', 'confused', 'yes'], face=-1), c('simmons', [-5.0, -3.4], 'present', ['point', 'Exclusive', 'cross', 'yes'], prop='contract')],
  cam('mid', ['simmons', 'reyn'], 'in', 15, focus='reyn'), [['decide', cam('close', 'reyn', 'push', -10)], ['yes', cam('mid', ['simmons', 'reyn'], 'out', 10)]], level=1,
  card={'big': 'EXCLUSIVE', 'sub': 'ONLY ONE COMPANY', 'at': 'Exclusive', 'color': 'sky'})
b('esc1', PB3, "Reyn himself calls it a risky move. But he says yes. And later he said it turned out to be a pretty good choice.",
  [c('reyn', [-3.6, -2.6], 'write', ['proud', 'risky', 'cheer', 'good'], prop='contract', face=-1), c('simmons', [-5.0, -3.4], 'smug', ['clap', 'good'], prop=FB(YEL))],
  cam('mid', ['simmons', 'reyn'], 'orbitR', 15, focus='reyn'), [['risky', cam('close', 'reyn', 'push', -10)], ['good', cam('mid', ['simmons', 'reyn'], 'out', 10)]], level=1,
  card={'big': 'A RISKY YES', 'at': 'risky', 'color': 'lemon'}, fx='flash')
b('esc1', OFFICE, "Now the ball just needs a name. At the office, the team's silly nickname for it was the falsie-ball. Parker Brothers wisely wanted something better.",
  [c('reyn', [-1.8, -3.4], 'laugh', ['shrug', 'name', 'present', 'falsie', 'facepalm', 'better'], prop=FB(ORA)), c('marty', [0.4, -3.4], 'laugh', ['clap', 'falsie'], face=-1)],
  cam('mid', ['reyn', 'marty'], 'in', 10, focus='reyn'), [['falsie', cam('close', 'reyn', 'push', 10)], ['better', cam('mid', ['reyn', 'marty'], 'out', 10)]], level=1,
  card={'big': 'THE FALSIE-BALL?', 'sub': 'BAD NAME', 'at': 'falsie', 'color': 'berry'})
b('esc1', DESERT, "And somebody finds one. Off-road drivers, the people who race big trucks through mud and rocks, put foam-padded bars on their jeeps. They called them nerf bars.",
  [c('driver', [-1.0, -1.0], 'point', ['wave', 'Off', 'present', 'bars', 'cheer', 'nerf'], prop=FB(YEL), enter=[-6, -1.0])],
  cam('wide', 'driver', 'truckR', 10), [['bars', cam('mid', 'driver', 'in', 10)], ['nerf', cam('close', 'driver', 'push', 0)]], level=1,
  vehicles=[{'id': 'jeep', 'type': 'car', 'col': '#3a6b2a', 'from': [-45, 5], 'to': [45, 5], 'dur': 8, 'cruise': True}],
  card={'big': 'NERF BARS', 'sub': 'SOFT FOAM ON JEEPS', 'at': 'nerf', 'color': 'mint'})
b('esc1', DESERT, "Nerf. It sounds funny. It sounds soft. It sounds exactly like a foam ball. And so the new toy gets its name: the Nerf ball.",
  [c('driver', [-1.0, -1.0], 'laugh', ['dance', 'funny', 'present', 'soft', 'cheer', 'Nerf'], prop=FB(ORA))],
  cam('mid', 'driver', 'orbitL', 10), [['soft', cam('close', 'driver', 'push', 0)], ['Nerf', cam('mid', 'driver', 'out', 10)]], level=1,
  card={'big': 'NERF!', 'at': 'Nerf', 'color': 'lemon'}, fx='flash')

# ================= ESC 2: the launch
b('esc2', FACTORY, "The first Nerf ball is four inches wide, made from a squishy material called polyurethane foam. It comes in yellow, orange, red and blue. It hits stores around nineteen seventy.",
  [c('reyn', [-1.4, -0.6], 'present', ['proud', 'inches', 'point', 'yellow', 'cheer', 'seventy'], prop=FB(YEL), enter=[-6, -0.6]), c('marty', [1.0, -0.6], 'present', ['wave', 'orange', 'thumbs', 'blue'], prop=FB(BLU), face=-1)],
  cam('wide', ['reyn', 'marty'], 'in', 10), [['inches', cam('mid', 'reyn', 'in', 10)], ['seventy', cam('wide', ['reyn', 'marty'], 'crane', 0)]], level=2,
  card={'big': '4-INCH BALL', 'sub': 'YELLOW ORANGE RED BLUE', 'at': 'four', 'color': 'sky'})
b('esc2', STORE2, "And the box says it all. You can throw it indoors. It can't damage lamps or break windows. And then the most famous line of all: you can't hurt babies or old people.",
  [c('buyer', [-1.2, -0.2], 'present', ['point', 'indoors', 'thumbs', 'windows', 'laugh', 'babies'], prop='gamebox:#ff8a3d'), c('mom', [0.8, -0.4], 'laugh', ['clap', 'babies'], face=-1, enter=[5, -0.4])],
  cam('mid', ['buyer', 'mom'], 'in', 10, focus='buyer'), [['windows', cam('close', 'buyer', 'push', 10)], ['babies', cam('close', 'mom', 'in', -10)]], level=2,
  card={'big': 'CAN\'T HURT BABIES', 'sub': 'OR OLD PEOPLE', 'at': 'babies', 'color': 'lemon'}, fx='shake')
b('esc2', STORE2, "Honestly? That might be the funniest toy slogan of all time. But it was true. And parents got the message.",
  [c('mom', [-1.0, -0.4], 'laugh', ['think', 'Honestly', 'point', 'true', 'cheer', 'message'], prop=FB(RED)), c('buyer', [1.0, -0.2], 'surprised', ['shrug', 'message'], face=-1)],
  cam('mid', ['mom', 'buyer'], 'orbitR', 10), [['true', cam('close', 'mom', 'push', 10)]], level=2)
b('esc2', STORE2, "Remember, this was the late nineteen sixties. Nobody had ever seen a ball like it. It was the first ball made just for playing inside the house.",
  [c('buyer', [-1.0, -0.2], 'present', ['think', 'Remember', 'shrug', 'Nobody', 'point', 'inside'], prop=FB(YEL)), c('mom', [1.0, -0.4], 'surprised', ['clap', 'inside'], prop=FB(ORA), face=-1)],
  cam('mid', ['buyer', 'mom'], 'orbitL', 10), [['Nobody', cam('close', 'buyer', 'push', 10)], ['inside', cam('close', 'mom', 'in', -10)]], level=2)
b('esc2', HOME, "Suddenly, living rooms turned into stadiums. Kids played catch right next to the fancy lamp. And nothing broke. Not one single thing.",
  [c('kid', [-2.0, -3.6], 'present', ['cheer', 'stadiums', 'run', 'catch', 'dance', 'broke'], prop=FB(ORA), move=[['catch', [-1.2, -3.6]]]), c('kid2', [0.6, -3.6], 'excited', ['cheer', 'catch', 'jump', 'single'], prop=FB(BLU), face=-1), c('mom', [2.4, -3.6], 'clap', ['cheer', 'broke'], face=-1, enter=[6, -3.6])],
  cam('wide', ['kid', 'kid2', 'mom'], 'orbitL', 10), [['catch', cam('mid', ['kid', 'kid2'], 'in', 10)], ['broke', cam('wide', ['kid', 'kid2', 'mom'], 'out', 0)]], level=2,
  card={'big': 'NOTHING BROKE', 'at': 'broke', 'color': 'mint'})
b('esc2', PARK, "Kids did not need instructions. A ball needs no rules, no batteries and no board. You just pick it up, and throw it. And everybody knows how to play.",
  [c('kid', [-1.6, -0.6], 'present', ['cheer', 'instructions', 'point', 'batteries', 'run', 'throw'], prop=FB(ORA), move=[['throw', [-0.4, -0.6]]]), c('kid2', [1.2, -0.6], 'excited', ['jump', 'throw', 'clap', 'play'], prop=FB(BLU), face=-1)],
  cam('wide', ['kid', 'kid2'], 'orbitL', 10), [['batteries', cam('mid', 'kid', 'in', 10)], ['play', cam('wide', ['kid', 'kid2'], 'out', 0)]], level=2,
  card={'big': 'NO RULES NEEDED', 'at': 'rules', 'color': 'mint'})
b('esc2', NEWS, "In its first year, Parker Brothers sold more than four million Nerf balls.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'four', 'present', 'balls'], prop='mic', face=-1)],
  cam('mid', 'anchor', 'in', 10), [['four', cam('close', 'anchor', 'push', 0)]], level=2,
  card={'big': '4,000,000+', 'sub': 'BALLS IN YEAR ONE', 'at': 'four', 'color': 'lemon'}, fx='shake')
b('esc2', LOT, "Four million. That's about as many people as live in the whole city of Los Angeles. A ball for every single one of them. In just one year. For a toy that started as a mistake.",
  [c('reyn', [-1.0, 0.0], 'cheer', ['dance', 'million', 'present', 'Angeles', 'count', 'mistake'], prop=FB(ORA)), c('kid', [1.2, 0.0], 'dance', ['cheer', 'Angeles', 'jump', 'mistake'], prop=FB(RED), face=-1, enter=[6, 0]), c('kid2', [2.8, 0.0], 'excited', ['cheer', 'mistake'], prop=FB(BLU), face=-1, enter=[7, 0])],
  cam('wide', ['reyn', 'kid', 'kid2'], 'crane', 0), [['million', cam('mid', 'reyn', 'in', 10)], ['mistake', cam('wide', ['reyn', 'kid', 'kid2'], 'out', 0)]], level=2,
  card={'big': 'A BALL FOR EVERY PERSON', 'sub': 'IN LOS ANGELES', 'at': 'Angeles', 'color': 'mint'})
b('esc2', OFFICE, "And remember that Monday morning in the eight-sided room, with zero new ideas? Reyn's little team suddenly had the best idea of their lives.",
  [c('reyn', [-1.8, -3.4], 'proud', ['wink', 'Monday', 'laugh', 'zero', 'cheer', 'best'], prop=FB(ORA)), c('norton', [-0.2, -3.4], 'cheer', ['dance', 'best'], face=-1), c('will', [1.6, -3.4], 'excited', ['clap', 'best'], face=-1, enter=[6, -3.4])],
  cam('wide', ['reyn', 'norton', 'will'], 'in', 10), [['zero', cam('mid', 'reyn', 'in', 10)], ['best', cam('wide', ['reyn', 'norton', 'will'], 'crane', 0)]], level=2,
  card={'big': '0 IDEAS -> 1 HIT', 'at': 'zero', 'color': 'lemon'})

# ================= ESC 3: the growing family
b('esc3', STADIUM, "Next came a bigger ball, the Super Nerf Ball. Then the Nerf football. Reyn worked on that one with a real football player, Fred Cox, a kicker for the Minnesota Vikings.",
  [c('cox', [-1.2, 0.2], 'present', ['wave', 'football', 'cheer', 'Fred', 'proud', 'Vikings'], prop='football', enter=[-6, 0.2]), c('reyn', [1.2, 0.2], 'wave', ['thumbs', 'Fred'], prop=FB(ORA), face=-1)],
  cam('wide', ['cox', 'reyn'], 'crane', 0), [['football', cam('mid', 'cox', 'in', 10)], ['Vikings', cam('close', 'cox', 'push', 0)]], level=3,
  card={'big': 'NERF FOOTBALL', 'sub': 'WITH FRED COX', 'at': 'football', 'color': 'mint'})
b('esc3', STADIUM, "The Nerf football came out in nineteen seventy-two. And it's still sold today, more than fifty years later. Not bad for a toy that can't hurt anybody.",
  [c('cox', [-1.2, 0.2], 'dance', ['cheer', 'seventy', 'present', 'today', 'wink', 'hurt'], prop='football'), c('kid', [1.2, 0.2], 'run', ['jump', 'today', 'cheer', 'hurt'], prop=FB(RED), face=-1, enter=[6, 0.2])],
  cam('wide', ['cox', 'kid'], 'orbitR', 10), [['today', cam('mid', ['cox', 'kid'], 'in', 10)], ['hurt', cam('close', 'cox', 'push', 0)]], level=3,
  card={'big': '1972', 'sub': 'STILL SOLD TODAY', 'at': 'seventy', 'color': 'lemon'})
b('esc3', HOME, "Then there was the Nerfoop, a little basketball hoop for your bedroom door. Slam dunks, indoors, with no smashed ceiling lights.",
  [c('kid', [-1.6, -3.6], 'cheer', ['present', 'Nerfoop', 'run', 'dunks', 'jump', 'lights'], prop=FB(ORA), move=[['dunks', [-0.2, -3.6]]]), c('kid2', [1.0, -3.6], 'clap', ['cheer', 'lights'], face=-1)],
  cam('mid', ['kid', 'kid2'], 'orbitL', 10), [['dunks', cam('close', 'kid', 'push', 0)], ['lights', cam('wide', ['kid', 'kid2'], 'out', 0)]], level=3,
  card={'big': 'NERFOOP', 'sub': 'INDOOR SLAM DUNKS', 'at': 'Nerfoop', 'color': 'sky'})
b('esc3', PARK, "In nineteen eighty-nine, the Nerf family got a surprise. A pump-action toy that shot foam balls across the room. The Blast-A-Ball. The very first Nerf blaster.",
  [c('kid', [-1.6, -0.6], 'point', ['excited', 'surprise', 'present', 'pump', 'angry', 'blaster'], prop='soaker:#ff7eb6'), c('kid2', [1.0, -0.6], 'scared', ['fall', 'blaster'], face=-1, enter=[6, -0.6])],
  cam('mid', ['kid', 'kid2'], 'in', 10, focus='kid'), [['pump', cam('close', 'kid', 'push', 10)], ['blaster', cam('wide', ['kid', 'kid2'], 'out', 0)]], level=3,
  card={'big': '1989', 'sub': 'FIRST NERF BLASTER', 'at': 'eighty', 'color': 'lemon'}, fx='shake')
b('esc3', PARK, "In nineteen ninety-one came a bow and arrow, with soft foam arrows. And then a company called Hasbro took over the Nerf line, and the foam blasters just kept growing.",
  [c('kid', [-1.6, -0.6], 'determined', ['point', 'arrow', 'cheer', 'Hasbro', 'present', 'growing'], prop='soaker:#7fd3ff'), c('kid2', [1.0, -0.6], 'excited', ['cheer', 'growing'], prop='soaker:#ff8a3d', face=-1)],
  cam('wide', ['kid', 'kid2'], 'orbitR', 10), [['arrow', cam('mid', 'kid', 'in', 10)], ['growing', cam('mid', ['kid', 'kid2'], 'out', 10)]], level=3,
  card={'big': 'BOW + ARROW', 'sub': 'SOFT FOAM ARROWS', 'at': 'bow', 'color': 'mint'})
b('esc3', PARK, "Bigger. Faster. Louder. Backyards turned into battlefields, and Nerf wars became a thing. Foam darts flying in every direction. And everybody laughing, just like at that first foam fight.",
  [c('kid', [-2.0, -0.6], 'run', ['angry', 'Faster', 'slam', 'Louder', 'laugh', 'laughing'], prop='soakerfire:#ff7eb6', move=[['Louder', [-0.6, -0.6]]]), c('kid2', [1.4, -0.6], 'run', ['scared', 'battlefields', 'fall', 'darts', 'laugh', 'laughing'], prop='soaker:#ff8a3d', face=-1, move=[['battlefields', [0.2, -0.6]]]), c('mom', [3.0, -0.6], 'cheer', ['clap', 'laughing'], face=-1, enter=[7, -0.6])],
  cam('wide', ['kid', 'kid2', 'mom'], 'orbitL', 10), [['battlefields', cam('mid', ['kid', 'kid2'], 'in', 10)], ['laughing', cam('wide', ['kid', 'kid2', 'mom'], 'crane', 0)]], level=3,
  card={'big': 'NERF WARS', 'at': 'wars', 'color': 'berry'}, fx='shake')
b('esc3', LOT, "Today, Nerf is a giant family of foam toys. Balls, footballs, hoops, blasters, darts and more. All built on one simple idea: soft stuff is more fun to throw.",
  [c('reyn', [-1.0, 0.0], 'present', ['point', 'giant', 'count', 'blasters', 'cheer', 'throw'], prop=FB(ORA)), c('kid', [1.2, 0.0], 'dance', ['cheer', 'throw'], prop='soaker:#7fd3ff', face=-1, enter=[6, 0])],
  cam('wide', ['reyn', 'kid'], 'crane', 0), [['giant', cam('mid', 'reyn', 'in', 10)], ['throw', cam('close', 'kid', 'push', 0)]], level=3,
  card={'big': 'SOFT = FUN', 'at': 'soft', 'color': 'lemon'})
b('esc3', LAB, "And all of it, every blaster, every dart and every foam football, goes back to one afternoon. A caveman game, some foam rocks, and a team that was supposed to be working.",
  [c('reyn', [-1.0, -0.4], 'think', ['laugh', 'blaster', 'present', 'afternoon', 'wink', 'working'], prop=FB(ROCK)), c('will', [1.4, -0.4], 'laugh', ['dance', 'working'], prop=FB(ROCK), face=-1)],
  cam('mid', ['reyn', 'will'], 'in', 10, focus='reyn'), [['afternoon', cam('close', 'reyn', 'push', 0)], ['working', cam('wide', ['reyn', 'will'], 'out', 10)]], level=3,
  card={'big': 'ONE AFTERNOON', 'at': 'afternoon', 'color': 'sky'})
b('esc3', MUSEUM, "And in twenty twenty-three, the Nerf ball was inducted into the National Toy Hall of Fame. Right next to the teddy bear, the Frisbee and the Rubik's Cube.",
  [c('reyn', [-1.0, 0.0], 'proud', ['cheer', 'twenty', 'present', 'Hall', 'wave', 'Cube'], prop=FB(ORA), enter=[-6, 0]), c('anchor', [1.2, 0.0], 'clap', ['cheer', 'Cube'], face=-1)],
  cam('wide', ['reyn', 'anchor'], 'crane', 0), [['twenty', cam('mid', 'reyn', 'in', 10)], ['Cube', cam('close', 'reyn', 'push', 0)]], level=3,
  card={'big': 'TOY HALL OF FAME', 'sub': '2023', 'at': 'Hall', 'color': 'lemon'}, fx='flash')

# ================= YOU SEE
b('yousee', LAB, "You see, Reyn never set out to invent a ball. He was trying to invent a caveman game. The ball was a happy mistake, hiding inside a foam fight.",
  [c('reyn', [-1.0, -0.4], 'think', ['wink', 'ball', 'point', 'caveman', 'proud', 'mistake'], prop=FB(ROCK)), c('will', [1.4, -0.4], 'laugh', ['dance', 'fight'], prop=FB(ROCK), face=-1)],
  cam('mid', ['reyn', 'will'], 'in', 10, focus='reyn'), [['caveman', cam('close', 'reyn', 'push', 0)], ['mistake', cam('wide', ['reyn', 'will'], 'out', 10)]],
  card={'big': 'HAPPY MISTAKE', 'at': 'mistake', 'color': 'mint'})
b('yousee', PB2, "The company that said no was busy looking at board games. It never noticed that the best thing in the room wasn't on the table. It was flying through the air.",
  [c('simmons', [-5.0, -3.4], 'present', ['thumbs', 'noticed', 'point', 'air'], prop=FB(YEL)), c('mbexec', [-3.6, -2.6], 'confused', ['think', 'air'], face=-1, enter=[0, -0.8])],
  cam('mid', ['simmons', 'mbexec'], 'orbitR', 15), [['noticed', cam('close', 'simmons', 'push', 10)], ['air', cam('mid', ['simmons', 'mbexec'], 'out', 10)]])
b('yousee', PB2, "Parker Brothers did notice. They dropped the complicated stuff, and kept the one simple thing. A ball. That's the whole secret.",
  [c('simmons', [-5.0, -3.4], 'proud', ['present', 'simple', 'cheer', 'secret'], prop=FB(ORA))],
  cam('close', 'simmons', 'in', 10), [['simple', cam('mid', 'simmons', 'out', 10)]],
  card={'big': 'KEEP IT SIMPLE', 'at': 'simple', 'color': 'sky'})

b('yousee', LAB, "So next time something goes wrong, look closely. Sometimes the mistake is not the end of the idea. Sometimes the mistake is the idea.",
  [c('reyn', [-1.0, -0.4], 'wink', ['point', 'closely', 'present', 'Sometimes', 'proud', 'idea'], prop=FB(ORA)), c('will', [1.4, -0.4], 'clap', ['cheer', 'idea'], face=-1)],
  cam('mid', ['reyn', 'will'], 'in', 10, focus='reyn'), [['closely', cam('close', 'reyn', 'push', 0)], ['idea', cam('wide', ['reyn', 'will'], 'crane', 0)]],
  card={'big': 'THE MISTAKE = THE IDEA', 'at': 'mistake', 'color': 'mint'})

# ================= PAYOFF
b('payoff', HQ, "Remember Milton Bradley, the company that said a line of toys doesn't fit with us? In nineteen eighty-four, it was bought by a company called Hasbro.",
  [c('hasbro', [-1.0, 0.0], 'present', ['smug', 'Milton', 'point', 'eighty', 'proud', 'Hasbro'], prop='gamebox:#2b5fb8', enter=[-6, 0]), c('mbboss', [1.4, 0.0], 'sad', ['shrug', 'Hasbro'], face=-1, enter=[6, 0])],
  cam('mid', ['hasbro', 'mbboss'], 'in', 10, focus='hasbro'), [['eighty', cam('close', 'hasbro', 'push', 10)], ['Hasbro', cam('mid', ['hasbro', 'mbboss'], 'out', 10)]],
  card={'big': '1984', 'sub': 'HASBRO BUYS MILTON BRADLEY', 'at': 'eighty', 'color': 'slate'})
b('payoff', HQ, "And Parker Brothers, the company that said yes to the ball? In nineteen ninety-one, Hasbro bought that one too.",
  [c('hasbro', [-1.0, 0.0], 'smug', ['present', 'Parker', 'cheer', 'ninety'], prop=FB(ORA)), c('simmons', [1.4, 0.0], 'wave', ['shrug', 'too'], face=-1, enter=[6, 0])],
  cam('mid', ['hasbro', 'simmons'], 'orbitR', 10), [['ninety', cam('close', 'hasbro', 'push', 10)], ['too', cam('mid', ['hasbro', 'simmons'], 'out', 0)]],
  card={'big': '1991', 'sub': 'HASBRO BUYS PARKER TOO', 'at': 'ninety', 'color': 'lemon'})
b('payoff', HQ, "So today, the company that said no and the company that said yes are owned by the same people. And that company is the one that sells Nerf.",
  [c('mbboss', [-1.6, 0.0], 'sad', ['shrug', 'no', 'facepalm', 'Nerf'], prop=FB(YEL)), c('simmons', [0.0, 0.1], 'proud', ['thumbs', 'yes', 'cheer', 'Nerf'], prop=FB(ORA), face=-1), c('hasbro', [1.6, 0.0], 'laugh', ['dance', 'same', 'present', 'Nerf'], prop=FB(RED), face=-1)],
  cam('wide', ['mbboss', 'simmons', 'hasbro'], 'in', 10), [['yes', cam('mid', ['mbboss', 'simmons'], 'in', 10)], ['Nerf', cam('close', 'hasbro', 'push', 0)]],
  card={'big': 'SAME OWNER', 'sub': 'NO + YES = NERF', 'at': 'same', 'color': 'mint'}, fx='shake')
b('payoff', LAB, "And Reyn Guyer still has the very first ball, the one his team cut with scissors. He keeps it in a wooden box lined with black velvet. Like a crown jewel.",
  [c('reyn', [-1.0, -0.4], 'proud', ['wink', 'first', 'present', 'scissors', 'cheer', 'jewel'], prop=FB(ORA)), c('norton', [1.4, -0.4], 'clap', ['cheer', 'jewel'], face=-1, enter=[6, -0.4])],
  cam('mid', ['reyn', 'norton'], 'in', 10, focus='reyn'), [['scissors', cam('close', 'reyn', 'push', 10)], ['jewel', cam('wide', ['reyn', 'norton'], 'crane', 0)]],
  card={'big': 'THE FIRST BALL', 'sub': 'CUT WITH SCISSORS', 'at': 'first', 'color': 'lemon'})
b('payoff', LAB, "A ball that nobody wanted at first. From a game that flopped. Born in a fight that wasn't even supposed to happen. Four million sold in one year. Not bad for a foam fight.",
  [c('reyn', [-1.0, -0.4], 'proud', ['present', 'flopped', 'laugh', 'fight', 'cheer', 'Four'], prop=FB(ORA)), c('will', [1.4, -0.4], 'laugh', ['dance', 'fight', 'cheer', 'Four'], prop=FB(ROCK), face=-1)],
  cam('mid', ['reyn', 'will'], 'in', 10), [['flopped', cam('close', 'reyn', 'push', 0)], ['Four', cam('wide', ['reyn', 'will'], 'out', 10)]],
  card={'big': '4 MILLION', 'sub': 'FROM A FOAM FIGHT', 'at': 'Four', 'color': 'mint'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('reyn', [-1.6, 0.0], 'wave', prop=FB(ORA)), c('kid', [0.0, 0.1], 'wave', prop=FB(RED)), c('mbboss', [1.6, 0.2], 'facepalm', prop=FB(YEL), face=-1)],
  cam('wide', ['reyn', 'kid', 'mbboss'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'nerf_foam_fight', 'long': True,
  'highlight': ['Nerf', 'foam', 'ball', 'Reyn', 'Parker', 'Milton', 'Bradley', 'Hasbro', 'no', 'yes', 'million', 'four', 'indoors', 'fight', 'Twister', 'Monopoly'],
  'caps': [['nineteen sixty-eight', '1968'], ['nineteen eighty-nine', '1989'], ['nineteen ninety-one', '1991'], ['nineteen seventy-two', '1972'], ['nineteen eighty-four', '1984'],
           ['nineteen seventy', '1970'], ['twenty twenty-three', '2023'], ['four million', '4 million'], ['eight months', '8 months'], ['four inches', '4 inches']],
  'cast': CAST,
  'thumb': {'top': 'A FOAM FIGHT MADE', 'big': '4 MILLION', 'pill': 'NERF BALLS IN 1 YEAR', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'reyn', 'pose': 'present', 'prop': 'foamball:#ff8a3d', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
# map poses the renderer does not know to ones it does
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle'}
for x in B:
    for ce in x['cast']:
        ce['pose'] = FIX.get(ce['pose'], ce['pose'])
        if ce.get('then'):
            ce['then'] = [FIX.get(w, w) if i % 2 == 0 else w for i, w in enumerate(ce['then'])]
# sanity: every trigger word must occur in the beat's sentence
import re
bad = 0
for i, x in enumerate(B):
    say = x['say'].lower()
    for ce in x['cast']:
        for w in (ce.get('then') or [])[1::2]:
            if w.lower() not in say: print('beat', i, ce['id'], 'then word not in say:', w); bad += 1
    for w, _ in (x.get('cams') or []):
        if w.lower() not in say: print('beat', i, 'cams word not in say:', w); bad += 1
    cd = x.get('card')
    if cd and isinstance(cd.get('at'), str) and cd['at'].lower() not in say: print('beat', i, 'card at not in say:', cd['at']); bad += 1
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
