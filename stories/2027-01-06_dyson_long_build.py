# Generator for the 2027-01-06 long video (James Dyson, 5,127 prototypes), 3D "cine" style, landscape. Made 2026-12-10 as stock (Vorrat).
# python3 stories/2027-01-06_dyson_long_build.py <out.json>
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

YEL, PINK, GREY = '#ffd23f', '#ff7eb6', '#9a9aa6'
# ---------------- locations
HOME = {'type': 'living', 'tv': False, 'wall': '#e8dcc0', 'props': [{'type': 'armchair', 'at': [-4.6, -5.4]}, {'type': 'lampFloor', 'at': [2.4, -5.0]}]}
SHED = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [-2.4, -1.6]}, {'type': 'cardboardBox', 'at': [2.2, -1.2]}, {'type': 'cardboardBox', 'at': [2.6, -1.8], 's': 1.2}, {'type': 'toolbox', 'at': [-2.8, -0.8]}, {'type': 'cardboardBox', 'at': [2.9, -1.0], 's': .9}]}
SHED_N = {**SHED, 'night': True}
MILL = {'type': 'factory', 'col': '#8a6a40', 'text': 'SAWMILL', 'props': [{'type': 'log', 'at': [-3.0, -0.8]}, {'type': 'log', 'at': [-3.4, -1.4]}, {'type': 'pipes', 'at': [2.8, -2.2]}, {'type': 'oilDrum', 'at': [3.2, -0.6]}]}
SCHOOL = {'type': 'school', 'board': 'ART CLASS'}
BIGCO = {'type': 'boardroom', 'sign': 'BIG VACUUM CO.', 'screen': 'BAGS = MONEY'}
HOOVER = {'type': 'boardroom', 'sign': 'HOOVER', 'screen': 'NO BAG?\nNO THANKS'}
HOOVER2 = {'type': 'boardroom', 'sign': 'HOOVER', 'screen': 'TRIPLE VORTEX'}
HOOVER3 = {'type': 'boardroom', 'sign': 'HOOVER', 'screen': 'SALES DOWN'}
STORE = {'type': 'supermarket', 'sign': 'VACUUM BAGS', 'props': [{'type': 'trashBag', 'at': [-2.6, -1.4]}, {'type': 'trashBag', 'at': [-2.9, -1.8]}, {'type': 'cardboardBox', 'at': [2.6, -1.4]}]}
SHOP = {'type': 'supermarket', 'sign': 'ELECTRONICS', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'cardboardBox', 'at': [-2.9, -1.8], 's': 1.2}, {'type': 'washer', 'at': [2.7, -1.6]}]}
AIRPORT = {'type': 'airport', 'dest': 'TOKYO'}
TOKYO = {'type': 'town', 'sign': 'TOKYO', 'window': 'G-FORCE  NEW!', 'night': True}
JAPANCO = {'type': 'boardroom', 'sign': 'TOKYO', 'screen': 'G-FORCE\n~$2,000'}
MUSEUM = {'type': 'museum', 'sign': 'DESIGN PRIZE 1991', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
FACTORY = {'type': 'factory', 'col': '#6b4de6', 'text': 'DYSON', 'props': [{'type': 'conveyor', 'at': [0, -3.2]}, {'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'forklift', 'at': [4.2, -2.6], 'ry': -.6}]}
NEWS = {'type': 'newsroom', 'screen': 'UK BEST SELLER\nDYSON', 'sign': 'BUSINESS NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'HOOVER BOSS:\n"I DO REGRET..."', 'sign': 'TV INTERVIEW'}
COURT = {'type': 'courtroom'}
CASTLE = {'type': 'castle', 'flag': '#6b4de6'}
LOT = {'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [2.8, -1.4]}]}
BANK = {'type': 'hq', 'sign': 'BANK'}

CAST = {
 'dyson': {'preset': 'inventor2', 'skin': '#f5d0b0', 'hair': '#8a8a8a', 'hairStyle': 'swoop', 'glasses': True, 'shirt': '#3b4f7a', 'beard': False, 'mustache': False, 'outfit': None, 'earrings': False, 'lashes': False},
 'wife': {'preset': 'artist1', 'dress': '#2fd6a3'},
 'hboss': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#3b2416', 'hairStyle': 'slick', 'jacket': '#c8352b', 'tie': '#ffd23f', 'mustache': True, 'beard': False, 'build': 'round'},
 'hexec': {'preset': 'lawyer2', 'jacket': '#c8352b', 'tie': '#1d1d24'},
 'bigboss': {'preset': 'banker2', 'vest': '#2a5bd8', 'tie': '#ff8a3d', 'hairStyle': 'bald', 'glasses': True, 'build': 'round', 'lashes': False, 'earrings': False},
 'jboss': {'preset': 'ceo2', 'skin': '#f0c8a8', 'hair': '#1d1433', 'hairStyle': 'slick', 'jacket': '#2b3a5a', 'tie': '#ff7eb6', 'earrings': False, 'lashes': False},
 'rutter': {'preset': 'banker1', 'skin': '#f5d0b0', 'hair': '#6b4630', 'hairStyle': 'swoop', 'vest': '#c8352b', 'tie': '#3a3356', 'glasses': True},
 'judge': {'preset': 'judge2'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'shopper': {'preset': 'grandma1', 'dress': '#ff8a3d'},
 'shopper2': {'preset': 'student2', 'shirt': '#2fd6a3'},
 'worker': {'preset': 'builder2', 'shirt': '#6b4de6'},
 'banker': {'preset': 'banker1', 'vest': '#2e7d32', 'tie': '#ffd23f'},
 'queen': {'preset': 'queen1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', SHED, "One man built five thousand, one hundred and twenty-seven vacuum cleaners. Before one finally worked.",
  [c('dyson', [-1.0, -0.4], 'present', ['count', 'thousand', 'cheer', 'worked'], prop='vacuum:' + YEL)],
  cam('mid', 'dyson', 'in', 10), [['thousand', cam('close', 'dyson', 'push', 0)], ['worked', cam('wide', 'dyson', 'out', 10)]],
  card={'big': '5,127', 'sub': 'VACUUM CLEANERS', 'at': 0, 'color': 'lemon'}, fx='shake')
b('hook', HOOVER, "Then the biggest vacuum companies looked at his invention. And said: no thanks.",
  [c('hboss', [-5.0, -3.4], 'cross', ['laugh', 'no']), c('dyson', [-3.6, -2.6], 'present', ['shock', 'no'], prop='vacuum:' + YEL, face=-1, enter=[0, -0.8])],
  cam('mid', ['hboss', 'dyson'], 'in', 20, focus='hboss'), [['no', cam('close', 'hboss', 'push', 10)]],
  card={'big': 'NO THANKS', 'at': 'no', 'color': 'berry'}, fx='shake')
b('hook', HOOVER2, "Years later, one of them copied it. Lost in court. And had to pay four million pounds.",
  [c('hboss', [-5.0, -3.4], 'smug', ['present', 'copied', 'shock', 'Lost', 'cry', 'four'], prop='vacuum:' + GREY), c('judge', [-3.6, -2.6], 'angry', ['slam', 'Lost', 'point', 'four'], face=-1, enter=[0, -0.8], enterAt='Lost')],
  cam('mid', ['hboss', 'judge'], 'in', 15, focus='hboss'), [['Lost', cam('close', 'judge', 'push', -10)], ['four', cam('close', 'hboss', 'in', 10)]],
  card={'big': '£4 MILLION', 'sub': 'FOR COPYING', 'at': 'four', 'color': 'lemon'}, fx='shake')
b('hook', LOT, "This is the true story of James Dyson. The man who failed five thousand times, and then cleaned up.",
  [c('dyson', [-0.6, 0.0], 'proud', ['wink', 'failed', 'dance', 'cleaned'], prop='vacuum:' + YEL), c('wife', [1.4, 0.0], 'clap', ['cheer', 'cleaned'], face=-1)],
  cam('wide', ['dyson', 'wife'], 'crane', 0), [['failed', cam('mid', 'dyson', 'in', 10)], ['cleaned', cam('close', 'dyson', 'push', 0)]],
  card={'big': 'JAMES DYSON', 'sub': 'INVENTOR', 'at': 'James', 'color': 'mint'})

# ================= SETUP 1: the clogged bag
b('setup', HOME, "Let's go back to nineteen seventy-eight, in England. James Dyson is a young designer. And today, he's doing the housework.",
  [c('dyson', [-1.8, -3.6], 'wave', ['proud', 'designer', 'shrug', 'housework'], prop='vacuum:' + GREY, enter=[-6, -3.6])],
  cam('wide', 'dyson', 'truckR', 10), [['designer', cam('mid', 'dyson', 'in', 15)], ['housework', cam('close', 'dyson', 'push', 0)]],
  card={'big': '1978', 'sub': 'ENGLAND', 'at': 'nineteen', 'color': 'lemon'})
b('setup', HOME, "A designer is someone who invents how things look and how they work. Chairs, boats, gadgets. Anything.",
  [c('dyson', [-1.8, -3.6], 'pitch', ['point', 'look', 'count', 'Chairs', 'present', 'Anything'], prop='tablet')],
  cam('mid', 'dyson', 'orbitL', 15), [['Chairs', cam('close', 'dyson', 'push', 0)], ['Anything', cam('mid', 'dyson', 'out', 10)]])
b('setup', HOME, "Today, though, he's not inventing anything. He just wants a clean carpet. How hard can that be?",
  [c('dyson', [-1.8, -3.6], 'shrug', ['wink', 'clean', 'present', 'hard'], prop='vacuum:' + GREY), c('wife', [0.4, -3.6], 'laugh', ['point', 'hard'], prop='coffee', face=-1, enter=[5, -3.6])],
  cam('mid', ['dyson', 'wife'], 'in', 10, focus='dyson'), [['clean', cam('close', 'dyson', 'push', 10)], ['hard', cam('close', 'wife', 'in', -10)]])
b('setup', HOME, "He pushes his vacuum cleaner across the carpet. Back and forth. And nothing happens. The dust just sits there.",
  [c('dyson', [-1.8, -3.6], 'think', ['nervous', 'Back', 'confused', 'nothing', 'angry', 'dust'], prop='vacuum:' + GREY, move=[['Back', [0.2, -3.6]], ['forth', [-1.8, -3.6]]])],
  cam('wide', 'dyson', 'in', 10), [['nothing', cam('mid', 'dyson', 'push', 10)], ['dust', cam('close', 'dyson', 'in', 0)]],
  card={'big': 'NOTHING', 'sub': 'THE DUST STAYS', 'at': 'nothing', 'color': 'slate'})
b('setup', HOME, "Back then, almost every vacuum had a bag inside. The dirt goes into the bag. But as the bag fills up, the tiny holes in it get clogged with dust.",
  [c('dyson', [-1.8, -3.6], 'present', ['point', 'bag', 'disgust', 'clogged'], prop='vacuum:' + GREY), c('wife', [0.4, -3.6], 'think', ['nervous', 'clogged'], face=-1, enter=[5, -3.6], enterAt='dirt')],
  cam('mid', ['dyson', 'wife'], 'in', 10, focus='dyson'), [['bag', cam('close', 'dyson', 'push', 10)], ['clogged', cam('mid', ['dyson', 'wife'], 'orbitR', 10)]],
  card={'big': 'CLOGGED BAG', 'at': 'clogged', 'color': 'slate'})
b('setup', HOME, "And when the holes are clogged, the air can't flow. So the vacuum loses its suction. It's like trying to drink a milkshake through a squashed straw.",
  [c('dyson', [-1.8, -3.6], 'facepalm', ['angry', 'suction', 'think', 'milkshake'], prop='vacuum:' + GREY), c('wife', [0.4, -3.6], 'laugh', ['shrug', 'straw'], prop='coffee', face=-1)],
  cam('mid', ['dyson', 'wife'], 'orbitL', 10), [['suction', cam('close', 'dyson', 'in', 10)], ['straw', cam('close', 'wife', 'push', -10)]],
  card={'big': 'NO SUCTION', 'at': 'suction', 'color': 'berry'}, fx='shake')
b('setup', HOME, "Most people would just sigh and buy a new bag. But James Dyson gets angry. Why do we accept a machine that gets worse every time you use it?",
  [c('dyson', [-1.8, -3.6], 'angry', ['slam', 'angry', 'determined', 'accept'], prop='vacuum:' + GREY)],
  cam('close', 'dyson', 'in', 10), [['angry', cam('extreme', 'dyson', 'push', 0)], ['accept', cam('mid', 'dyson', 'orbitR', 10)]])
b('setup', HOME, "He opens the vacuum and looks inside. The bag isn't even full. It's just clogged. Stuffed with fine dust. Useless.",
  [c('dyson', [-1.8, -3.6], 'think', ['disgust', 'clogged', 'angry', 'Useless'], prop='bag')],
  cam('mid', 'dyson', 'in', 10), [['clogged', cam('close', 'dyson', 'push', 0)], ['Useless', cam('mid', 'dyson', 'orbitR', 10)]],
  card={'big': 'NOT EVEN FULL', 'at': 'full', 'color': 'slate'})
b('setup', MILL, "Then, at a sawmill, he sees something amazing. A giant metal cone, called a cyclone. It spins the air around super fast.",
  [c('dyson', [-1.2, 0.0], 'surprised', ['excited', 'amazing', 'point', 'cyclone', 'dizzy', 'spins'], enter=[-6, 0])],
  cam('wide', 'dyson', 'crane', 0), [['amazing', cam('mid', 'dyson', 'in', 15)], ['spins', cam('close', 'dyson', 'push', 0)]],
  card={'big': 'CYCLONE', 'sub': 'SPINNING AIR', 'at': 'cyclone', 'color': 'sky'})
b('setup', MILL, "And when the air spins, the dust and wood chips get flung out to the sides and drop down. The air gets clean. No bag. No filter clogging up.",
  [c('dyson', [-1.2, 0.0], 'think', ['dance', 'flung', 'cheer', 'No'], prop='paper'), c('worker', [1.2, 0.0], 'present', ['wave', 'drop', 'thumbs', 'No'], face=-1)],
  cam('mid', ['dyson', 'worker'], 'orbitR', 10, focus='dyson'), [['flung', cam('close', 'worker', 'in', -10)], ['No', cam('mid', ['dyson', 'worker'], 'in', 10)]])
b('setup', MILL, "Think of a merry-go-round. Spin it fast, and everything on it gets pushed to the edge. That's how a cyclone cleans air.",
  [c('dyson', [-1.2, 0.0], 'dance', ['point', 'edge', 'proud', 'cleans'], prop='vacuum:' + YEL)],
  cam('mid', 'dyson', 'orbitL', 15), [['edge', cam('close', 'dyson', 'push', 0)]],
  card={'big': 'SPIN = CLEAN', 'at': 'Spin', 'color': 'mint'})
b('setup', MILL, "And Dyson thinks: what if I put a tiny cyclone inside a vacuum cleaner? Then it would never lose suction.",
  [c('dyson', [-1.2, 0.0], 'think', ['excited', 'tiny', 'cheer', 'never'], prop='vacuum:' + YEL)],
  cam('close', 'dyson', 'in', 10), [['never', cam('mid', 'dyson', 'out', 10)]],
  card={'big': 'NO BAG!', 'sub': 'A VACUUM WITH A CYCLONE', 'at': 'cyclone', 'color': 'lemon'})

# ================= SETUP 2: 5,127 prototypes
b('setup', HOME, "He rushes home, grabs some cardboard and tape, and builds a tiny cyclone. He sticks it on his old vacuum. And it kind of works.",
  [c('dyson', [-1.8, -3.6], 'run', ['type', 'cardboard', 'present', 'sticks', 'cheer', 'works'], prop='vacuum:#c9a27a', enter=[-6, -3.6]), c('wife', [0.4, -3.6], 'surprised', ['clap', 'works'], face=-1)],
  cam('wide', ['dyson', 'wife'], 'truckR', 10), [['cardboard', cam('mid', 'dyson', 'in', 10)], ['works', cam('close', 'dyson', 'push', 0)]],
  card={'big': 'IT KIND OF WORKS', 'at': 'kind', 'color': 'lemon'})
b('setup', HOME, "Kind of. Getting from kind of works to really works? That's the hard part. And it's going to take a very, very long time.",
  [c('dyson', [-1.8, -3.6], 'nervous', ['think', 'really', 'shock', 'long'], prop='vacuum:#c9a27a')],
  cam('close', 'dyson', 'in', 10), [['long', cam('mid', 'dyson', 'out', 10)]])
b('setup', SHED, "So he gets to work. In a shed behind his house, he builds his first test model, called a prototype. Out of cardboard and tape.",
  [c('dyson', [-1.0, -0.4], 'type', ['present', 'prototype', 'proud', 'tape'], prop='vacuum:#c9a27a', enter=[-6, -0.4])],
  cam('wide', 'dyson', 'in', 10), [['prototype', cam('mid', 'dyson', 'in', 10)], ['tape', cam('close', 'dyson', 'push', 0)]],
  card={'big': 'PROTOTYPE #1', 'sub': 'CARDBOARD + TAPE', 'at': 'prototype', 'color': 'lemon'})
b('setup', SHED, "A prototype is a first try. A test version to see if an idea works. And his first one? It doesn't work.",
  [c('dyson', [-1.0, -0.4], 'present', ['think', 'test', 'shock', 'doesn'], prop='vacuum:#c9a27a')],
  cam('mid', 'dyson', 'orbitR', 10), [['doesn', cam('close', 'dyson', 'push', 0)]], fx='shake')
b('setup', SHED, "The dust leaks out. The cyclone isn't strong enough. The tiny bits of dust slip right through.",
  [c('dyson', [-1.0, -0.4], 'disgust', ['angry', 'strong', 'facepalm', 'slip'], prop='vacuum:#c9a27a')],
  cam('mid', 'dyson', 'in', 10), [['strong', cam('close', 'dyson', 'push', 0)]], fx='shake')
b('setup', SHED, "So he changes something and builds another one. It doesn't work either. Another one. Nope. Another. Still no.",
  [c('dyson', [-1.0, -0.4], 'type', ['facepalm', 'either', 'determined', 'Another', 'angry', 'Still'], prop='vacuum:' + GREY)],
  cam('mid', 'dyson', 'in', 10), [['either', cam('close', 'dyson', 'push', 10)], ['Nope', cam('wide', 'dyson', 'out', 0)], ['Still', cam('close', 'dyson', 'in', -10)]],
  card={'big': 'NOPE', 'at': 'Nope', 'color': 'berry'})
b('setup', SHED_N, "Day after day. Night after night. Month after month. Every prototype is a little better. But none of them is good enough.",
  [c('dyson', [-1.0, -0.4], 'sleep', ['type', 'Night', 'sad', 'none'], prop='vacuum:' + YEL)],
  cam('mid', 'dyson', 'orbitL', 15), [['Night', cam('close', 'dyson', 'push', 0)], ['none', cam('wide', 'dyson', 'out', 10)]],
  card={'big': 'MONTH AFTER MONTH', 'at': 'Month', 'color': 'slate'})
b('setup', SHED_N, "The shed slowly fills up with failed vacuums. Big ones. Small ones. Weird ones. Hundreds of them. Then thousands.",
  [c('dyson', [-1.0, -0.4], 'present', ['count', 'Big', 'confused', 'Weird', 'dizzy', 'thousands'], prop='vacuum:' + PINK)],
  cam('wide', 'dyson', 'orbitR', 10), [['Big', cam('mid', 'dyson', 'in', 10)], ['thousands', cam('wide', 'dyson', 'crane', 0)]],
  card={'big': 'THOUSANDS', 'sub': 'OF FAILED VACUUMS', 'at': 'thousands', 'color': 'slate'})
b('setup', SCHOOL, "Money is tight. His wife is an art teacher, and her salary keeps the family going while he tinkers in the shed.",
  [c('wife', [0.25, -4.5], 'point', ['proud', 'teacher', 'count', 'salary'], prop='money')],
  cam('wide', 'board', 'in', 0, h=2.2), [['salary', cam('mid', 'wife', 'push', 10)]],
  card={'big': 'ART TEACHER', 'sub': 'PAYS THE BILLS', 'at': 'teacher', 'color': 'mint'})
b('setup', SHED_N, "Neighbors probably think he's a bit crazy. A grown man, in a shed, building vacuum cleaners. Again. And again.",
  [c('dyson', [-1.0, -0.4], 'type', ['dizzy', 'crazy', 'determined', 'Again'], prop='vacuum:' + YEL), c('wife', [1.2, -0.4], 'suspicious', ['facepalm', 'Again'], prop='coffee', face=-1, enter=[6, -0.4])],
  cam('mid', ['dyson', 'wife'], 'in', 10, focus='wife'), [['crazy', cam('close', 'wife', 'push', -10)], ['Again', cam('close', 'dyson', 'in', 10)]])
b('setup', SHED, "It takes him about five years. And five thousand, one hundred and twenty-seven prototypes. That means five thousand, one hundred and twenty-six failures.",
  [c('dyson', [-1.0, -0.4], 'count', ['shock', 'twenty-six', 'proud', 'failures'], prop='vacuum:' + YEL)],
  cam('wide', 'dyson', 'crane', 0), [['twenty-seven', cam('mid', 'dyson', 'in', 10)], ['failures', cam('close', 'dyson', 'push', 0)]],
  card={'big': '5,126 FAILS', 'sub': 'IN ABOUT 5 YEARS', 'at': 'failures', 'color': 'berry'}, fx='shake')
b('setup', SHED, "If you built one prototype every single day, it would take you fourteen years. He just kept going.",
  [c('dyson', [-1.0, -0.4], 'determined', ['type', 'fourteen', 'proud', 'going'], prop='vacuum:' + YEL)],
  cam('mid', 'dyson', 'orbitR', 10), [['fourteen', cam('close', 'dyson', 'push', 0)]],
  card={'big': '14 YEARS', 'sub': 'AT ONE A DAY', 'at': 'fourteen', 'color': 'lemon'})
b('setup', SHED, "And then, finally, number five thousand, one hundred and twenty-seven works. It sucks up dust, and it never loses its suction. No bag at all.",
  [c('dyson', [-1.0, -0.4], 'present', ['cheer', 'works', 'dance', 'never', 'proud', 'bag'], prop='vacuum:' + YEL), c('wife', [1.2, -0.4], 'surprised', ['clap', 'works', 'cheer', 'bag'], face=-1, enter=[6, -0.4], enterAt='finally')],
  cam('mid', ['dyson', 'wife'], 'in', 10, focus='dyson'), [['works', cam('close', 'dyson', 'push', 10)], ['bag', cam('wide', ['dyson', 'wife'], 'crane', 0)]],
  card={'big': 'IT WORKS!', 'at': 'works', 'color': 'mint'}, fx='flash')

# ================= MOCK: the rejections
b('setup', SHED, "He did it. Five long years in a shed, and he finally has a vacuum that never gets clogged. He can't wait to show the world.",
  [c('dyson', [-1.0, -0.4], 'dance', ['proud', 'clogged', 'run', 'world'], prop='vacuum:' + YEL, move=[['world', [5, -0.4]]]), c('wife', [1.2, -0.4], 'cheer', ['wave', 'world'], face=-1)],
  cam('wide', ['dyson', 'wife'], 'in', 10), [['clogged', cam('mid', 'dyson', 'in', 10)], ['world', cam('wide', ['dyson', 'wife'], 'truckR', 0)]])
b('mock', BIGCO, "Now Dyson has the perfect vacuum. All he needs is a big company to build it and sell it. Easy, right?",
  [c('dyson', [-3.6, -2.6], 'present', ['proud', 'perfect', 'wink', 'Easy'], prop='vacuum:' + YEL, face=-1, enter=[0, -0.8]), c('bigboss', [-5.0, -3.4], 'bored', ['suspicious', 'Easy'])],
  cam('mid', ['bigboss', 'dyson'], 'in', 15, focus='dyson'), [['perfect', cam('close', 'dyson', 'push', -10)], ['Easy', cam('close', 'bigboss', 'in', 10)]])
b('mock', BIGCO, "Wrong. He takes it to the big vacuum makers. One after another. And one after another, they say no.",
  [c('bigboss', [-5.0, -3.4], 'cross', ['shrug', 'one', 'point', 'no']), c('dyson', [-3.6, -2.6], 'pitch', ['nervous', 'another', 'sad', 'no'], prop='vacuum:' + YEL, face=-1)],
  cam('mid', ['bigboss', 'dyson'], 'orbitR', 10), [['makers', cam('close', 'bigboss', 'push', 10)], ['no', cam('close', 'dyson', 'in', -10)]],
  card={'big': 'NO. NO. NO.', 'at': 'no', 'color': 'berry'}, fx='shake')
b('mock', BIGCO, "Some of them almost say yes. Meetings, handshakes, big promises. And then, at the last minute, the deal falls apart. Again.",
  [c('bigboss', [-5.0, -3.4], 'thumbs', ['wave', 'last', 'shrug', 'apart']), c('dyson', [-3.6, -2.6], 'excited', ['cheer', 'promises', 'shock', 'apart', 'sad', 'Again'], prop='contract', face=-1)],
  cam('mid', ['bigboss', 'dyson'], 'in', 15, focus='dyson'), [['handshakes', cam('close', 'bigboss', 'push', 10)], ['apart', cam('close', 'dyson', 'in', -10)]],
  card={'big': 'DEAL OFF', 'at': 'apart', 'color': 'berry'}, fx='shake')
b('mock', BIGCO, "Why? It's not because the vacuum is bad. It's because it's too good.",
  [c('bigboss', [-5.0, -3.4], 'nervous', ['smug', 'good']), c('dyson', [-3.6, -2.6], 'confused', ['shock', 'good'], prop='vacuum:' + YEL, face=-1)],
  cam('close', 'bigboss', 'in', 10), [['good', cam('mid', ['bigboss', 'dyson'], 'in', 15)]],
  card={'big': 'TOO GOOD', 'at': 'good', 'color': 'lemon'})
b('mock', STORE, "Here's the trick. Those companies don't just sell vacuums. They also sell the bags. And people have to buy new bags again and again. That's a lot of money.",
  [c('shopper', [-1.2, -0.6], 'count', ['sad', 'again', 'cry', 'money'], prop='money', enter=[-6, -0.6]), c('hexec', [0.6, -0.6], 'smug', ['present', 'bags', 'laugh', 'money'], prop='bag', face=-1)],
  cam('wide', ['shopper', 'hexec'], 'truckR', 10), [['bags', cam('mid', 'hexec', 'in', -10)], ['money', cam('close', 'shopper', 'push', 10)]],
  card={'big': 'BAGS = $$$', 'sub': 'AGAIN AND AGAIN', 'at': 'bags', 'color': 'lemon'})
b('mock', STORE, "It's like a printer company that makes most of its money from the ink. Why would you sell a machine that never needs ink again?",
  [c('hexec', [0.6, -0.6], 'laugh', ['point', 'ink', 'cross', 'never'], prop='bag', face=-1), c('shopper', [-1.2, -0.6], 'confused', ['shrug', 'never'])],
  cam('mid', ['hexec', 'shopper'], 'orbitL', 10), [['ink', cam('close', 'hexec', 'push', -10)]])
b('mock', BIGCO, "Dyson later said it simply. The companies weren't interested in new technology. They were too afraid.",
  [c('dyson', [-3.6, -2.6], 'shrug', ['think', 'interested', 'point', 'afraid'], prop='vacuum:' + YEL, face=-1), c('bigboss', [-5.0, -3.4], 'scared', ['nervous', 'afraid'])],
  cam('mid', ['bigboss', 'dyson'], 'in', 15), [['afraid', cam('close', 'bigboss', 'push', 10)]],
  card={'big': 'TOO AFRAID', 'at': 'afraid', 'color': 'slate'})
b('mock', HOOVER, "Even Hoover, the most famous vacuum company in Britain, doesn't take it. In Britain, people even call vacuuming hoovering.",
  [c('hboss', [-5.0, -3.4], 'laugh', ['cross', 'doesn', 'smug', 'hoovering'], prop='vacuum:' + GREY), c('hexec', [-3.6, -2.6], 'laugh', ['point', 'hoovering'], face=-1)],
  cam('mid', ['hboss', 'hexec'], 'in', 20, focus='hboss'), [['doesn', cam('close', 'hboss', 'push', 10)], ['hoovering', cam('mid', ['hboss', 'hexec'], 'orbitL', -10)]],
  card={'big': 'HOOVER', 'sub': 'SAYS NO', 'at': 'Hoover', 'color': 'berry'})
b('mock', HOOVER, "No bag? No money from bags. No thanks. Please leave. And take your weird vacuum with you.",
  [c('hboss', [-5.0, -3.4], 'point', ['slam', 'leave', 'wave', 'weird']), c('dyson', [-3.6, -2.6], 'sad', ['cry', 'leave'], prop='vacuum:' + YEL, face=-1, move=[['leave', [1.5, -0.8]]])],
  cam('mid', ['hboss', 'dyson'], 'in', 15), [['leave', cam('close', 'hboss', 'push', 10)], ['weird', cam('wide', ['hboss', 'dyson'], 'out', 0)]],
  card={'big': 'PLEASE LEAVE', 'at': 'leave', 'color': 'slate'}, fx='shake')

# ================= ESC 1: Japan
b('esc1', SHED_N, "Dyson is stuck. Years of work. A perfect machine. And nobody in Britain wants it.",
  [c('dyson', [-1.0, -0.4], 'sad', ['cry', 'nobody'], prop='vacuum:' + YEL)],
  cam('close', 'dyson', 'in', 10), [['nobody', cam('wide', 'dyson', 'out', 0)]], level=1,
  card={'big': 'STUCK', 'at': 'stuck', 'color': 'slate'})
b('esc1', AIRPORT, "So he looks somewhere else. Somewhere very far away. Japan.",
  [c('dyson', [-1.4, 0.6], 'determined', ['wave', 'far', 'excited', 'Japan'], prop='vacuum:' + PINK, enter=[-6, 0.6])],
  cam('wide', 'dyson', 'truckR', 10), [['far', cam('mid', 'dyson', 'in', 10)], ['Japan', cam('close', 'dyson', 'push', 0)]], level=1,
  card={'big': 'JAPAN', 'at': 'Japan', 'color': 'berry'})
b('esc1', JAPANCO, "In Japan, a company actually likes his idea. In nineteen eighty-six, they start selling his vacuum. It's called the G-Force. And it's bright pink.",
  [c('jboss', [-5.0, -3.4], 'excited', ['clap', 'likes', 'present', 'pink'], prop='vacuum:' + PINK), c('dyson', [-3.6, -2.6], 'surprised', ['cheer', 'pink'], face=-1)],
  cam('mid', ['jboss', 'dyson'], 'in', 20, focus='jboss'), [['G-Force', cam('close', 'jboss', 'push', 10)], ['pink', cam('mid', ['jboss', 'dyson'], 'orbitR', 10)]], level=1,
  card={'big': 'G-FORCE', 'sub': 'BRIGHT PINK', 'at': 'G-Force', 'color': 'berry'})
b('esc1', JAPANCO, "And it's not cheap. It costs about two thousand dollars. That's like buying a really nice laptop, just to clean your floor.",
  [c('jboss', [-5.0, -3.4], 'count', ['proud', 'thousand', 'present', 'floor'], prop='money'), c('dyson', [-3.6, -2.6], 'shock', ['dizzy', 'laptop'], prop='vacuum:' + PINK, face=-1)],
  cam('mid', ['jboss', 'dyson'], 'orbitL', 10), [['thousand', cam('close', 'jboss', 'push', 10)], ['laptop', cam('close', 'dyson', 'in', -10)]], level=1,
  card={'big': '~$2,000', 'sub': 'FOR A VACUUM', 'at': 'two', 'color': 'lemon'}, fx='shake')
b('esc1', TOKYO, "Imagine a bright pink vacuum cleaner sitting in a fancy shop window in Tokyo. Like a sports car. But for dust.",
  [c('shopper2', [-1.6, -1.2], 'surprised', ['point', 'pink', 'excited', 'dust'], enter=[-6, -1.2]), c('dyson', [0.4, -1.2], 'proud', ['present', 'sports', 'wink', 'dust'], prop='vacuum:' + PINK, face=-1)],
  cam('wide', ['shopper2', 'dyson'], 'in', 10), [['pink', cam('mid', 'dyson', 'in', -10)], ['dust', cam('close', 'shopper2', 'push', 10)]],
  card={'big': 'A SPORTS CAR', 'sub': 'FOR DUST', 'at': 'sports', 'color': 'berry'})
b('esc1', TOKYO, "But people in Japan love it. It's the fancy, futuristic gadget everybody wants.",
  [c('shopper2', [-1.6, -1.2], 'excited', ['dance', 'love'], prop='vacuum:' + PINK, enter=[-6, -1.2]), c('jboss', [0.4, -1.2], 'proud', ['cheer', 'everybody'], face=-1)],
  cam('wide', ['shopper2', 'jboss'], 'truckR', 10), [['love', cam('mid', 'shopper2', 'in', 10)], ['everybody', cam('close', 'jboss', 'push', -10)]], level=1)
b('esc1', TOKYO, "But here's the funny part. The G-Force is only sold in Japan, and not even under his name. Back home in Britain, still nobody knows who James Dyson is.",
  [c('dyson', [0.4, -1.2], 'shrug', ['wink', 'Japan', 'sad', 'nobody'], prop='vacuum:' + PINK, face=-1), c('shopper2', [-1.6, -1.2], 'confused', ['shrug', 'who'], prop='vacuum:' + PINK)],
  cam('mid', ['dyson', 'shopper2'], 'orbitL', 10), [['Japan', cam('close', 'dyson', 'push', -10)], ['nobody', cam('mid', ['dyson', 'shopper2'], 'out', 10)]], level=1,
  card={'big': 'ONLY IN JAPAN', 'at': 'Japan', 'color': 'slate'})
b('esc1', MUSEUM, "In nineteen ninety-one, the G-Force even wins a big design prize in Japan.",
  [c('dyson', [-1.2, 0.6], 'proud', ['cheer', 'prize'], prop='trophy'), c('jboss', [1.2, 0.6], 'clap', ['wave', 'prize'], face=-1)],
  cam('wide', ['dyson', 'jboss'], 'in', 0), [['prize', cam('mid', 'dyson', 'in', 10)]], level=1,
  card={'big': 'DESIGN PRIZE', 'sub': 'JAPAN, 1991', 'at': 'prize', 'color': 'mint'}, fx='flash')
b('esc1', BANK, "And every time a G-Force is sold, Dyson gets a little bit of money. That's called a licence. Little by little, he saves it all up.",
  [c('dyson', [-1.0, 0.0], 'count', ['excited', 'licence', 'proud', 'saves'], prop='money'), c('banker', [1.2, 0.0], 'present', ['thumbs', 'saves'], prop='bag', face=-1, enter=[6, 0])],
  cam('mid', ['dyson', 'banker'], 'in', 10, focus='dyson'), [['licence', cam('close', 'dyson', 'push', 10)], ['saves', cam('mid', ['dyson', 'banker'], 'orbitR', 10)]], level=1,
  card={'big': 'LICENCE', 'sub': 'MONEY FOR EVERY SALE', 'at': 'licence', 'color': 'mint'})

# ================= ESC 2: his own company
b('esc1', BANK, "A company in North America pays to use his idea too. The money isn't huge. But it's enough for one big, crazy plan.",
  [c('banker', [1.2, 0.0], 'count', ['present', 'America', 'thumbs', 'enough'], prop='money', face=-1), c('dyson', [-1.0, 0.0], 'think', ['determined', 'crazy', 'excited', 'plan'], prop='vacuum:' + YEL)],
  cam('mid', ['dyson', 'banker'], 'orbitL', 10), [['America', cam('close', 'banker', 'push', -10)], ['plan', cam('close', 'dyson', 'in', 10)]], level=1,
  card={'big': 'ONE CRAZY PLAN', 'at': 'plan', 'color': 'lemon'})
b('esc2', FACTORY, "And then he does something bold. If no company will build his vacuum, he'll build it himself.",
  [c('dyson', [-1.2, 0.0], 'determined', ['point', 'bold', 'slam', 'himself'], prop='vacuum:' + YEL, enter=[-6, 0])],
  cam('wide', 'dyson', 'crane', 0), [['bold', cam('mid', 'dyson', 'in', 10)], ['himself', cam('close', 'dyson', 'push', 0)]], level=2,
  card={'big': 'DO IT YOURSELF', 'at': 'himself', 'color': 'lemon'}, fx='shake')
b('esc2', FACTORY, "He starts his own company. And in nineteen ninety-three, the first Dyson vacuum goes on sale in Britain.",
  [c('dyson', [-1.2, 0.0], 'present', ['proud', 'company', 'cheer', 'sale'], prop='vacuum:' + YEL), c('worker', [1.0, 0.0], 'present', ['thumbs', 'sale'], prop='vacuum:' + YEL, face=-1, enter=[6, 0])],
  cam('mid', ['dyson', 'worker'], 'orbitR', 10), [['company', cam('close', 'dyson', 'push', 10)], ['sale', cam('wide', ['dyson', 'worker'], 'out', 0)]], level=2,
  card={'big': '1993', 'sub': 'THE FIRST DYSON', 'at': 'ninety-three', 'color': 'mint'})
b('esc2', FACTORY, "Remember the shed full of failed vacuums? Now there's a whole factory. With workers. And boxes. And his name on the wall.",
  [c('dyson', [-1.2, 0.0], 'proud', ['point', 'factory', 'present', 'name'], prop='vacuum:' + YEL), c('worker', [1.0, 0.0], 'cheer', ['wave', 'workers'], prop='vacuum:' + YEL, face=-1)],
  cam('wide', ['dyson', 'worker'], 'crane', 0), [['factory', cam('mid', 'dyson', 'in', 10)], ['name', cam('wide', ['dyson', 'worker'], 'orbitR', 10)]], level=2)
b('esc2', FACTORY, "Remember, all the big companies said nobody would buy a vacuum without a bag. Now it's time to find out who was right.",
  [c('dyson', [-1.2, 0.0], 'hips', ['point', 'nobody', 'determined', 'right'], prop='vacuum:' + YEL), c('worker', [1.0, 0.0], 'nervous', ['shrug', 'right'], prop='vacuum:' + YEL, face=-1)],
  cam('mid', ['dyson', 'worker'], 'in', 10), [['nobody', cam('close', 'dyson', 'push', 10)], ['right', cam('wide', ['dyson', 'worker'], 'crane', 0)]], level=2,
  card={'big': 'WHO WAS RIGHT?', 'at': 'right', 'color': 'slate'})
b('esc2', SHOP, "It looks different from every other vacuum. You can see right inside. A clear bin, where you can watch the dust spin around.",
  [c('shopper', [-1.2, -0.2], 'surprised', ['present', 'see', 'excited', 'spin'], prop='vacuum:' + YEL, enter=[-6, -0.2]), c('dyson', [0.6, -0.4], 'proud', ['point', 'clear'], face=-1)],
  cam('wide', ['shopper', 'dyson'], 'truckR', 10), [['clear', cam('close', 'shopper', 'push', 10)], ['spin', cam('mid', ['shopper', 'dyson'], 'orbitL', 10)]], level=2,
  card={'big': 'SEE-THROUGH', 'sub': 'WATCH THE DUST SPIN', 'at': 'clear', 'color': 'sky'})
b('esc2', SHOP, "And it's expensive. Much more expensive than the normal vacuums. Shops aren't sure anyone will buy it.",
  [c('shopper2', [0.6, -0.4], 'suspicious', ['shrug', 'anyone'], prop='money', face=-1), c('shopper', [-1.2, -0.2], 'think', ['nervous', 'expensive'], prop='vacuum:' + YEL)],
  cam('mid', ['shopper', 'shopper2'], 'in', 10), [['expensive', cam('close', 'shopper2', 'push', -10)]], level=2)
b('esc2', SHOP, "But people try it. And they see the dust swirling around in the clear bin. And they think: wow, that's how dirty my carpet was?",
  [c('shopper', [-1.2, -0.2], 'present', ['shock', 'swirling', 'disgust', 'dirty'], prop='vacuum:' + YEL), c('shopper2', [0.6, -0.4], 'shock', ['laugh', 'dirty'], face=-1)],
  cam('mid', ['shopper', 'shopper2'], 'orbitR', 10), [['swirling', cam('close', 'shopper', 'push', 10)], ['dirty', cam('close', 'shopper2', 'in', -10)]], level=2,
  card={'big': 'EWW!', 'sub': 'SO MUCH DUST', 'at': 'dirty', 'color': 'slate'}, fx='shake')
b('esc2', SHOP, "And best of all, no more bags. No running out to the shop for new ones. You just empty the bin and keep cleaning.",
  [c('shopper', [-1.2, -0.2], 'cheer', ['present', 'bags', 'dance', 'empty'], prop='vacuum:' + YEL), c('shopper2', [0.6, -0.4], 'present', ['laugh', 'bags'], prop='bag', face=-1, move=[['shop', [4.5, -0.4]]])],
  cam('wide', ['shopper', 'shopper2'], 'truckR', 10), [['bags', cam('mid', 'shopper', 'in', 10)], ['empty', cam('close', 'shopper', 'push', 0)]], level=2,
  card={'big': 'BYE BYE, BAGS', 'at': 'bags', 'color': 'mint'})
b('esc2', NEWS, "In less than two years, the Dyson becomes the best-selling vacuum cleaner in Britain. Number one.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'best-selling', 'cheer', 'one'], prop='paper', face=-1), c('dyson', [-1.6, -0.6], 'cheer', ['dance', 'one'], prop='vacuum:' + YEL, enter=[-6, -0.6])],
  cam('mid', ['anchor', 'dyson'], 'in', 10), [['best-selling', cam('close', 'dyson', 'push', 10)], ['one', cam('wide', ['anchor', 'dyson'], 'out', 0)]], level=2,
  card={'big': 'NUMBER 1', 'sub': 'IN BRITAIN', 'at': 'best-selling', 'color': 'mint'}, fx='flash')
b('esc2', NEWS, "The man that every big company said no to now has the most popular vacuum in the whole country.",
  [c('dyson', [-1.6, -0.6], 'proud', ['wink', 'no', 'cheer', 'country'], prop='vacuum:' + YEL), c('anchor', [0.7, -0.5], 'clap', ['present', 'country'], prop='paper', face=-1)],
  cam('mid', ['dyson', 'anchor'], 'orbitR', 10), [['no', cam('close', 'dyson', 'push', 10)]], level=2)
b('esc2', HOOVER3, "It sells more than the vacuums of the very companies that had turned him down.",
  [c('hboss', [-5.0, -3.4], 'shock', ['cry', 'turned'], prop='paper'), c('hexec', [-3.6, -2.6], 'nervous', ['facepalm', 'turned'], face=-1)],
  cam('mid', ['hboss', 'hexec'], 'in', 20, focus='hboss'), [['turned', cam('close', 'hboss', 'push', 10)]], level=2,
  card={'big': 'OUCH', 'at': 'turned', 'color': 'berry'}, fx='shake')
b('esc2', HOOVER3, "The bag business? Suddenly it doesn't look so smart anymore. People are throwing away their bags.",
  [c('hexec', [-3.6, -2.6], 'sad', ['cry', 'throwing'], prop='bag', face=-1), c('hboss', [-5.0, -3.4], 'facepalm', ['angry', 'smart'])],
  cam('mid', ['hboss', 'hexec'], 'orbitL', 10), [['throwing', cam('close', 'hexec', 'push', -10)]], level=2)

# ================= ESC 3: Hoover copies, court
b('esc3', HOOVER2, "So what does Hoover do now? Does it say sorry? Does it ask Dyson to work together? No. It makes its own vacuum with spinning cyclones.",
  [c('hboss', [-5.0, -3.4], 'think', ['suspicious', 'sorry', 'wink', 'own'], prop='vacuum:' + GREY), c('hexec', [-3.6, -2.6], 'present', ['laugh', 'cyclones'], prop='vacuum:' + GREY, face=-1)],
  cam('mid', ['hboss', 'hexec'], 'in', 15, focus='hboss'), [['sorry', cam('close', 'hboss', 'push', 10)], ['cyclones', cam('mid', ['hboss', 'hexec'], 'orbitR', 10)]], level=3,
  card={'big': 'A COPY?', 'at': 'own', 'color': 'berry'})
b('esc3', HOOVER2, "They call it the Triple Vortex. Dyson's vacuum has two cyclones. Hoover's has three. So it's totally different, right?",
  [c('hboss', [-5.0, -3.4], 'smug', ['count', 'Triple', 'present', 'three', 'wink', 'different'], prop='vacuum:' + GREY), c('hexec', [-3.6, -2.6], 'thumbs', ['laugh', 'different'], face=-1)],
  cam('mid', ['hboss', 'hexec'], 'orbitL', 10), [['Triple', cam('close', 'hboss', 'push', 10)], ['different', cam('close', 'hexec', 'in', -10)]], level=3,
  card={'big': 'TRIPLE VORTEX', 'sub': '2 + 1 = NEW?', 'at': 'Triple', 'color': 'slate'})
b('esc3', SHED, "Dyson doesn't think so. He has a patent on his idea. A patent is a paper that says: this invention is mine. Nobody else may copy it.",
  [c('dyson', [-1.0, -0.4], 'angry', ['present', 'patent', 'point', 'mine', 'slam', 'copy'], prop='contract')],
  cam('mid', 'dyson', 'in', 10), [['patent', cam('close', 'dyson', 'push', 0)], ['copy', cam('mid', 'dyson', 'orbitR', 10)]], level=3,
  card={'big': 'PATENT', 'sub': '"THIS IS MINE"', 'at': 'patent', 'color': 'mint'})
b('esc3', COURT, "So Dyson takes Hoover to court. The giant vacuum company against the man from the shed.",
  [c('dyson', [-1.6, 1.4], 'determined', ['point', 'court'], prop='vacuum:' + YEL, enter=[-6, 1.4]), c('hboss', [1.6, 1.4], 'smug', ['laugh', 'giant'], prop='vacuum:' + GREY, face=-1, enter=[6, 1.4])],
  cam('wide', ['dyson', 'hboss'], 'in', 0), [['giant', cam('mid', 'hboss', 'in', -10)], ['shed', cam('mid', 'dyson', 'in', 10)]], level=3,
  card={'big': 'DYSON vs HOOVER', 'at': 'court', 'color': 'berry'}, fx='shake')
b('esc3', COURT, "Hoover has lots of lawyers. Dyson has his patent, and thousands of old prototypes that prove the idea was his first.",
  [c('hboss', [1.6, 1.4], 'smug', ['cross', 'lawyers'], prop='briefcase', face=-1), c('dyson', [-1.6, 1.4], 'present', ['point', 'patent', 'proud', 'first'], prop='contract')],
  cam('mid', ['dyson', 'hboss'], 'orbitR', 10), [['lawyers', cam('close', 'hboss', 'push', -10)], ['first', cam('close', 'dyson', 'in', 10)]], level=3)
b('esc3', COURT, "And the judge decides. Hoover copied a key part of Dyson's invention. On purpose.",
  [c('judge', [0.0, -4.8], 'angry', ['slam', 'copied', 'point', 'purpose']), c('hboss', [1.6, 1.4], 'shock', ['scared', 'purpose'], prop='vacuum:' + GREY, face=-1)],
  cam('mid', 'judge', 'in', 10), [['copied', cam('wide', ['judge', 'hboss'], 'in', 0)], ['purpose', cam('close', 'hboss', 'push', -10)]], level=3,
  card={'big': 'COPIED!', 'sub': 'ON PURPOSE', 'at': 'copied', 'color': 'berry'}, fx='shake')
b('esc3', COURT, "In the end, Hoover has to pay Dyson four million pounds. For copying the vacuum it had once said no to.",
  [c('hboss', [1.6, 1.4], 'cry', ['fall', 'four'], prop='cheque:£4,000,000', face=-1), c('dyson', [-1.6, 1.4], 'surprised', ['cheer', 'four', 'wink', 'no'], prop='vacuum:' + YEL)],
  cam('wide', ['dyson', 'hboss'], 'in', 0), [['four', cam('close', 'hboss', 'push', -10)], ['no', cam('close', 'dyson', 'in', 10)]], level=3,
  card={'big': '£4,000,000', 'sub': 'HOOVER PAYS DYSON', 'at': 'four', 'color': 'lemon'}, fx='flash')
b('esc3', COURT, "Four million pounds. That's a mountain of money. All because they copied the vacuum they once sent out the door.",
  [c('hboss', [1.6, 1.4], 'cry', ['facepalm', 'copied'], prop='money', face=-1), c('dyson', [-1.6, 1.4], 'count', ['dance', 'mountain', 'wink', 'door'], prop='money')],
  cam('mid', ['dyson', 'hboss'], 'orbitR', 10), [['mountain', cam('close', 'dyson', 'push', 10)], ['door', cam('close', 'hboss', 'in', -10)]], level=3,
  card={'big': 'A MOUNTAIN', 'sub': 'OF MONEY', 'at': 'mountain', 'color': 'lemon'})
b('esc3', CASTLE, "And it keeps getting better for Dyson. In two thousand seven, the man from the shed is made a knight. Sir James Dyson.",
  [c('dyson', [-1.2, 0.4], 'proud', ['wave', 'knight', 'cheer', 'Sir'], prop='vacuum:' + YEL, enter=[-6, 0.4]), c('queen', [1.4, 0.4], 'present', ['clap', 'Sir'], face=-1)],
  cam('wide', ['dyson', 'queen'], 'crane', 0), [['knight', cam('mid', 'dyson', 'in', 10)], ['Sir', cam('close', 'dyson', 'push', 0)]], level=3,
  card={'big': 'SIR JAMES DYSON', 'sub': '2007', 'at': 'Sir', 'color': 'mint'}, fx='flash')
b('esc3', CASTLE, "A knight! For a vacuum cleaner! Not bad for a guy who started with cardboard and tape in a shed.",
  [c('dyson', [-1.2, 0.4], 'dance', ['present', 'vacuum', 'wink', 'shed'], prop='vacuum:#c9a27a'), c('queen', [1.4, 0.4], 'laugh', ['clap', 'shed'], face=-1)],
  cam('mid', ['dyson', 'queen'], 'orbitL', 10), [['vacuum', cam('close', 'dyson', 'push', 10)]], level=3,
  card={'big': 'A KNIGHT!', 'sub': 'FOR A VACUUM', 'at': 'knight', 'color': 'lemon'})
b('esc3', LOT, "Today, his company makes vacuums, hair dryers, fans and much more. And he is one of the richest people in Britain.",
  [c('dyson', [-1.0, 0.0], 'present', ['count', 'hair', 'dance', 'richest'], prop='vacuum:' + YEL), c('worker', [1.2, 0.0], 'present', ['cheer', 'richest'], prop='money', face=-1, enter=[6, 0])],
  cam('wide', ['dyson', 'worker'], 'in', 10), [['hair', cam('mid', 'dyson', 'in', 10)], ['richest', cam('close', 'dyson', 'push', 0)]], level=3,
  card={'big': 'BILLIONAIRE', 'at': 'richest', 'color': 'lemon'})

# ================= YOU SEE
b('yousee', SHED, "You see, Dyson didn't succeed because he was lucky. He succeeded because he failed. Over and over. And learned something every single time.",
  [c('dyson', [-1.0, -0.4], 'think', ['wink', 'failed', 'type', 'Over', 'proud', 'learned'], prop='vacuum:' + YEL)],
  cam('mid', 'dyson', 'in', 10), [['failed', cam('close', 'dyson', 'push', 0)], ['learned', cam('wide', 'dyson', 'out', 10)]],
  card={'big': 'FAIL. LEARN. REPEAT.', 'at': 'failed', 'color': 'mint'})
b('yousee', SHED, "Five thousand failures sounds terrible. But every failure told him one more thing that didn't work. So the next one could be a little better.",
  [c('dyson', [-1.0, -0.4], 'count', ['shrug', 'terrible', 'point', 'didn', 'proud', 'better'], prop='vacuum:' + GREY)],
  cam('mid', 'dyson', 'orbitR', 10), [['terrible', cam('close', 'dyson', 'push', 0)], ['better', cam('mid', 'dyson', 'in', 10)]])
b('yousee', HOOVER3, "And the big companies? They said no, not because the idea was bad, but because they were scared of losing their bag money.",
  [c('hboss', [-5.0, -3.4], 'scared', ['nervous', 'bad', 'cry', 'bag'], prop='bag'), c('hexec', [-3.6, -2.6], 'nervous', ['facepalm', 'bag'], face=-1)],
  cam('mid', ['hboss', 'hexec'], 'in', 15), [['scared', cam('close', 'hboss', 'push', 10)]],
  card={'big': 'SCARED', 'sub': 'OF LOSING BAG MONEY', 'at': 'scared', 'color': 'slate'})
b('yousee', HOOVER3, "They protected the bags. And lost the future.",
  [c('hboss', [-5.0, -3.4], 'present', ['sad', 'lost'], prop='bag')],
  cam('close', 'hboss', 'in', 10), [['lost', cam('mid', 'hboss', 'out', 10)]])

# ================= PAYOFF
b('yousee', SHOP, "Because once people saw a vacuum without a bag, they never wanted to go back.",
  [c('shopper', [-1.2, -0.2], 'cheer', ['dance', 'never'], prop='vacuum:' + YEL), c('shopper2', [0.6, -0.4], 'disgust', ['wave', 'back'], prop='bag', face=-1)],
  cam('mid', ['shopper', 'shopper2'], 'in', 10), [['never', cam('close', 'shopper2', 'push', -10)]])
b('payoff', NEWS2, "Years later, a Hoover boss named Mike Rutter was asked about it on British TV. And he said something amazing.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'Rutter'], prop='mic', face=-1), c('rutter', [-1.6, -0.6], 'nervous', ['think', 'amazing'], enter=[-6, -0.6])],
  cam('mid', ['anchor', 'rutter'], 'in', 10, focus='rutter'), [['Rutter', cam('close', 'rutter', 'push', 10)]],
  card={'big': 'HOOVER BOSS', 'sub': 'ON TV', 'at': 'Rutter', 'color': 'slate'})
b('payoff', NEWS2, "He said: I do regret that Hoover did not take the technology off Dyson.",
  [c('rutter', [-1.6, -0.6], 'sad', ['embarrassed', 'regret'], prop='vacuum:' + YEL)],
  cam('close', 'rutter', 'in', 10), [['regret', cam('extreme', 'rutter', 'push', 0)]],
  card={'big': '"I DO REGRET..."', 'at': 'regret', 'color': 'berry'})
b('payoff', NEWS2, "And then he explained why. Because if Hoover had bought it, it would have lain on the shelf and not been used.",
  [c('rutter', [-1.6, -0.6], 'shrug', ['present', 'bought', 'facepalm', 'shelf'], prop='vacuum:' + YEL), c('anchor', [0.7, -0.5], 'shock', ['fall', 'used'], face=-1)],
  cam('mid', ['rutter', 'anchor'], 'in', 10), [['shelf', cam('close', 'rutter', 'push', 10)], ['used', cam('wide', ['rutter', 'anchor'], 'out', 0)]],
  card={'big': 'ON THE SHELF', 'sub': 'NEVER USED', 'at': 'shelf', 'color': 'slate'}, fx='shake')
b('payoff', LOT, "So Hoover's only regret? Not that it missed a great idea. But that it didn't get the chance to hide it.",
  [c('hboss', [1.2, 0.0], 'smug', ['embarrassed', 'missed', 'facepalm', 'hide'], prop='bag', face=-1), c('dyson', [-1.0, 0.0], 'wink', ['laugh', 'hide'], prop='vacuum:' + YEL, enter=[-6, 0])],
  cam('mid', ['hboss', 'dyson'], 'in', 10, focus='hboss'), [['missed', cam('close', 'hboss', 'push', -10)], ['hide', cam('close', 'dyson', 'in', 10)]],
  card={'big': 'HIDE IT?!', 'at': 'hide', 'color': 'berry'}, fx='shake')
b('payoff', SHED, "Five thousand, one hundred and twenty-six failures. And one vacuum the biggest company in Britain wished it could have buried.",
  [c('dyson', [-1.0, -0.4], 'proud', ['count', 'failures', 'present', 'buried'], prop='vacuum:' + YEL)],
  cam('mid', 'dyson', 'in', 10), [['failures', cam('close', 'dyson', 'push', 0)], ['buried', cam('wide', 'dyson', 'crane', 0)]],
  card={'big': '1 WINNER', 'sub': 'AFTER 5,126 FAILS', 'at': 'buried', 'color': 'mint'})
b('outro', LOT, "Follow for more true stories like this.",
  [c('dyson', [-1.6, 0.0], 'wave', prop='vacuum:' + YEL), c('wife', [0.0, 0.1], 'wave'), c('hboss', [1.6, 0.2], 'facepalm', prop='bag', face=-1)],
  cam('wide', ['dyson', 'wife', 'hboss'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'dyson_5127_prototypes', 'long': True,
  'highlight': ['Dyson', 'Hoover', 'bag', 'bags', 'cyclone', 'prototype', 'failures', 'no', 'Japan', 'pink', 'copied', 'regret', 'shelf', 'four', 'million', 'suction'],
  'caps': [['five thousand, one hundred and twenty-seven', '5,127'], ['five thousand, one hundred and twenty-six', '5,126'], ['nineteen seventy-eight', '1978'], ['nineteen eighty-six', '1986'],
           ['nineteen ninety-one', '1991'], ['nineteen ninety-three', '1993'], ['two thousand seven', '2007'], ['two thousand dollars', '$2,000'], ['four million pounds', '£4 million'],
           ['fourteen years', '14 years'], ['five years', '5 years']],
  'cast': CAST,
  'thumb': {'top': 'HE FAILED 5,126 TIMES', 'big': '5,127', 'pill': 'THEN HOOVER HAD TO PAY HIM', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'dyson', 'pose': 'present', 'prop': 'vacuum:#ffd23f', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
