# Generator for the 2026-12-23 long video (Rubik's Cube: a month to solve, a 'fad' that came back), 3D "cine" style, landscape.
# python3 stories/2026-12-23_rubik_long_build.py <out.json>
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

# ---------------- locations
CLASS = {'type': 'school', 'board': '3D MOVEMENT\nHOW?'}
CLASS2 = {'type': 'school', 'board': '43 252 003\n274 489 856 000'}
HOME_N = {'type': 'living', 'tv': False, 'night': True, 'wall': '#c9b8a0'}
HOME = {'type': 'living', 'tv': False, 'wall': '#c9b8a0'}
WORKSHOP = {'type': 'garage', 'props': [{'type': 'toolbox', 'at': [2.4, -1.0]}, {'type': 'cardboardBox', 'at': [-2.4, -1.2]}]}
BUDAPEST = {'type': 'town', 'sign': 'TOY SHOP', 'window': 'MAGIC CUBE'}
CAFE = {'type': 'diner'}
FAIR = {'type': 'museum', 'sign': 'TOY FAIR 1979', 'props': [{'type': 'gameBoxStack', 'at': [-2.8, -1.4], 'n': 8, 'text': 'TOYS'}, {'type': 'gameBoxStack', 'at': [2.8, -1.4], 'n': 7, 'text': 'GAMES'}]}
IDEAL = {'type': 'boardroom', 'sign': 'IDEAL TOY', 'screen': 'LOST\n$15 MILLION'}
IDEAL2 = {'type': 'boardroom', 'sign': 'IDEAL TOY', 'screen': "RUBIK'S\nCUBE"}
BUDA_BOARD = {'type': 'boardroom', 'sign': 'BUDAPEST', 'screen': 'ORDER:\n1,000,000'}
FACTORY = {'type': 'factory', 'col': '#2a6fd8', 'text': 'CUBE FACTORY', 'props': [{'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'cardboardBox', 'at': [-3.4, -1.4], 's': 1.2}, {'type': 'conveyor', 'at': [0, -3.2]}]}
STORE = {'type': 'supermarket', 'sign': 'TOY STORE', 'props': [{'type': 'gameBoxStack', 'at': [-0.2, -1.8], 'n': 9, 'text': 'CUBE'}]}
NEWS = {'type': 'newsroom', 'screen': 'CUBE CRAZE!', 'sign': 'EVENING NEWS'}
NEWS82 = {'type': 'newsroom', 'screen': '"PASSE"\n"A FAD"', 'sign': 'NEWS 1982'}
BOOKS = {'type': 'supermarket', 'sign': 'BOOK SHOP', 'props': [{'type': 'gameBoxStack', 'at': [-0.2, -1.8], 'n': 8, 'text': 'BOOKS'}]}
WAREHOUSE = {'type': 'factory', 'col': '#5a6270', 'text': 'WAREHOUSE', 'props': [{'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'cardboardBox', 'at': [-3.4, -1.6], 's': 1.3}, {'type': 'cardboardBox', 'at': [2.8, -0.8], 's': 1.2}, {'type': 'cardboardBox', 'at': [3.2, -1.8], 's': 1.4}, {'type': 'pallet', 'at': [0, -2.6]}]}
ATTIC = {'type': 'garage', 'props': [{'type': 'cardboardBox', 'at': [-2.2, -1.0]}, {'type': 'cardboardBox', 'at': [-2.6, -1.6], 's': 1.2}]}
COMP = {'type': 'concert', 'screen': 'SPEED CUBING'}
COMP82 = {'type': 'concert', 'screen': 'BUDAPEST 1982\n22.95 s'}
COMPREC = {'type': 'concert', 'screen': 'NEW RECORD\n2.51 s'}
PARK = {'type': 'park', 'golden': True}
LOT = {'type': 'lot', 'props': [{'type': 'gameBoxStack', 'at': [-2.6, -1.2], 'n': 9, 'text': 'CUBE'}, {'type': 'gameBoxStack', 'at': [2.8, -1.4], 'n': 8, 'text': 'CUBE'}]}
OFFICE = {'type': 'startup', 'sign': 'SEVEN TOWNS', 'board': 'BRING IT\nBACK!'}

CAST = {
 'rubik': {'preset': 'teacher1', 'skin': '#f2c4a0', 'hair': '#2e211b', 'hairStyle': 'swoop', 'glasses': False, 'shirt': '#ffffff', 'vest': '#8a6a40', 'pants': '#4a3a30', 'mustache': True},
 'stud1': {'preset': 'student1', 'hairStyle': 'curly', 'hair': '#8a3a1a', 'shirt': '#2fd6a3'},
 'stud2': {'preset': 'student2', 'shirt': '#6b4de6'},
 'laczi': {'preset': 'banker1', 'skin': '#f5d0b0', 'hair': '#3a2418', 'hairStyle': 'slick', 'vest': '#c8352b', 'tie': '#ffd23f', 'build': 'slim', 'glasses': True},
 'waiter': {'preset': 'waiter1'},
 'kremer': {'preset': 'ceo1', 'skin': '#f0c8a8', 'hair': '#c8c8c8', 'hairStyle': 'curly', 'beard': True, 'jacket': '#2f6a4a', 'tie': '#ffd23f', 'glasses': True},
 'ideal': {'preset': 'lawyer1', 'skin': '#e9b48c', 'hair': '#6b4630', 'hairStyle': 'slick', 'beard': False, 'mustache': True, 'jacket': '#3a3356', 'tie': '#2f6fd8', 'build': 'round'},
 'official': {'preset': 'banker2', 'skin': '#f0c8a8', 'hair': '#2e211b', 'hairStyle': 'bald', 'lashes': False, 'earrings': None, 'freckles': False, 'vest': '#5a6270', 'tie': '#c8352b', 'build': 'round'},
 'clerk': {'preset': 'clerk2'},
 'fan': {'preset': 'gamer1', 'hat': {'type': 'cap', 'color': '#e03a3a'}, 'shirt': '#ffd23f'},
 'fan2': {'preset': 'tourist2', 'shirt': '#2a6fd8'},
 'critic': {'preset': 'reporter1', 'jacket': '#5a6270', 'tie': '#1d1d24', 'glasses': True},
 'anchor': {'preset': 'host2', 'jacket': '#2f6fd8'},
 'worker': {'preset': 'builder1', 'shirt': '#2a6fd8'},
 'speed': {'preset': 'gamer2', 'shirt': '#e03a3a', 'hat': {'type': 'headset', 'color': '#1d1d24'}},
 'champ': {'preset': 'coder1', 'skin': '#d8a07a', 'hair': '#1d1433', 'hairStyle': 'spiky', 'shirt': '#ffd23f', 'glasses': True},
 'judge': {'preset': 'referee1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', HOME_N, "The man who invented the Rubik's Cube couldn't solve it. For a whole month.",
  [c('rubik', [-3.4, -3.9], 'confused', ['facepalm', 'solve', 'cry', 'month'], prop='cube')],
  cam('mid', 'rubik', 'in', 18), [['solve', cam('close', 'rubik', 'push', 10)]],
  card={'big': '1 MONTH', 'sub': 'TO SOLVE HIS OWN TOY', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', STORE, "Then toy shops sold millions of them. Then a big newspaper called it a fad that was over.",
  [c('fan', [-1.2, -0.2], 'cheer', ['dance', 'millions', 'shock', 'newspaper'], prop='cube'), c('critic', [1.4, -0.2], 'smug', ['laugh', 'fad', 'point', 'over'], prop='paper', face=-1, enter=[6, -0.2], enterAt='newspaper')],
  cam('wide', ['fan', 'critic'], 'truckR', 10, focus='fan'), [['newspaper', cam('mid', 'critic', 'in', -10)], ['over', cam('close', 'critic', 'push', 0)]],
  card={'big': '"A FAD"', 'sub': 'SAID THE NEWSPAPER', 'at': 'fad', 'color': 'slate'})
b('hook', COMPREC, "Today, people solve it in less than three seconds. On stage. With the whole world watching.",
  [c('speed', [0.0, 0.2], 'type', ['cheer', 'three', 'proud', 'world'], prop='cube:solved'), c('judge', [-2.0, 0.6], 'shock', ['clap', 'stage'], face=1)],
  cam('wide', ['speed', 'judge'], 'in', 0, focus='speed'), [['three', cam('close', 'speed', 'push', 10)], ['world', cam('wide', ['speed', 'judge'], 'orbitR', 15)]],
  card={'big': 'UNDER 3 SECONDS', 'at': 'three', 'color': 'lemon'}, fx='flash')
b('hook', LOT, "And along the way, it turned a quiet teacher into a millionaire. This is the true story of the little cube that confused the planet. Twice.",
  [c('fan', [-1.2, 0.0], 'confused', ['dizzy', 'confused', 'laugh', 'Twice'], prop='cube'), c('fan2', [1.2, 0.0], 'scared', ['fall', 'Twice'], prop='cube', face=-1)],
  cam('wide', ['fan', 'fan2'], 'crane', 0), [['confused', cam('mid', ['fan', 'fan2'], 'in', 10)], ['Twice', cam('close', 'fan2', 'push', -10)]],
  card={'big': 'TWICE', 'at': 'Twice', 'color': 'berry'}, fx='shake')

# ================= SETUP 1: the teacher and the wooden blocks
b('setup', BUDAPEST, "Budapest, Hungary. Nineteen seventy-four. Meet Erno Rubik. He's a young teacher who teaches design and architecture.",
  [c('rubik', [-1.6, -1.2], 'wave', ['proud', 'teacher'], prop='book', enter=[-6, -1.2])],
  cam('wide', 'rubik', 'truckR', 10), [['Erno', cam('mid', 'rubik', 'in', 20)]],
  card={'big': 'ERNO RUBIK', 'sub': 'TEACHER, BUDAPEST', 'at': 'Erno', 'color': 'mint'})
b('setup', CLASS, "Architecture means designing buildings. And to design buildings, you have to imagine things in three dimensions. Up and down. Left and right. Front and back.",
  [c('rubik', [0.25, -4.5], 'point', ['present', 'Up', 'shrug', 'Left', 'point', 'Front'], prop='pen')],
  cam('wide', 'board', 'in', 0, h=2.2), [['Up', cam('mid', 'rubik', 'push', 10)], ['Front', cam('close', 'rubik', 'orbitL', 0)]],
  card={'big': '3 DIMENSIONS', 'sub': 'UP, SIDEWAYS, BACK', 'at': 'three', 'color': 'lemon'})
b('setup', CLASS, "His students find that really hard. So Erno wants a model. Something they can hold and twist in their hands to see how shapes move.",
  [c('stud1', [-1.4, -2.0], 'confused', ['facepalm', 'hard'], prop='book'), c('rubik', [0.25, -4.5], 'think', ['excited', 'model', 'present', 'twist'], prop='pen')],
  cam('mid', ['stud1', 'rubik'], 'in', 10, focus='stud1'), [['model', cam('close', 'rubik', 'push', 0)]])
b('setup', HOME, "So at home, he builds one. Out of little blocks of wood. Plus rubber bands, glue and paper clips.",
  [c('rubik', [-3.4, -3.9], 'type', ['count', 'wood', 'present', 'clips'], prop='cube:wood')],
  cam('mid', 'rubik', 'orbitR', 20), [['wood', cam('close', 'rubik', 'push', 10)], ['clips', cam('mid', 'rubik', 'out', 15)]],
  card={'big': 'WOOD + RUBBER BANDS', 'at': 'wood', 'color': 'slate'})
b('setup', HOME, "Lots of versions fall apart. Snap. Boing. But he keeps going. And finally, he makes a cube where every row can turn, and it still holds together.",
  [c('rubik', [-3.4, -3.9], 'shock', ['facepalm', 'Boing', 'determined', 'keeps', 'cheer', 'finally'], prop='cube:wood')],
  cam('close', 'rubik', 'in', 15), [['Boing', cam('mid', 'rubik', 'push', 20)], ['finally', cam('close', 'rubik', 'orbitL', 10)]], fx='shake')
b('setup', HOME, "Like a magic trick. You twist the top, and the top turns. You twist the side, and the side turns. Nothing falls off.",
  [c('rubik', [-3.4, -3.9], 'present', ['excited', 'top', 'wink', 'side', 'proud', 'Nothing'], prop='cube:wood')],
  cam('mid', 'rubik', 'truckL', 15), [['top', cam('extreme', 'rubik', 'push', 10)], ['Nothing', cam('mid', 'rubik', 'out', 20)]])
b('setup', HOME, "Then he paints each side a different color. White, red, blue, yellow, green and orange. Pretty. Neat. Solved.",
  [c('rubik', [-3.4, -3.9], 'present', ['count', 'White', 'proud', 'Solved'], prop='cube:solved')],
  cam('close', 'rubik', 'in', 20), [['Pretty', cam('mid', 'rubik', 'orbitR', 15)]],
  card={'big': '6 COLORS', 'at': 'White', 'color': 'mint'})
b('setup', HOME_N, "And then he does what everyone does with a new cube. He twists it. And twists it. And twists it some more. Until the colors are all mixed up.",
  [c('rubik', [-3.4, -3.9], 'type', ['excited', 'twists', 'laugh', 'more', 'nervous', 'mixed'], prop='cube')],
  cam('mid', 'rubik', 'in', 15), [['twists', cam('close', 'rubik', 'push', 10)], ['mixed', cam('extreme', 'rubik', 'in', 0)]])
b('setup', HOME_N, "Now, he just has to put it back. Easy, right? He built it.",
  [c('rubik', [-3.4, -3.9], 'smug', ['wink', 'Easy', 'proud', 'built'], prop='cube')],
  cam('close', 'rubik', 'orbitL', 10),
  card={'big': 'EASY, RIGHT?', 'at': 'Easy', 'color': 'lemon'})
b('setup', HOME_N, "Wrong. He turns one side right, and three other sides go wrong. He fixes those, and the first one breaks again.",
  [c('rubik', [-3.4, -3.9], 'confused', ['angry', 'three', 'type', 'fixes', 'facepalm', 'breaks'], prop='cube')],
  cam('mid', 'rubik', 'push', 20), [['three', cam('close', 'rubik', 'in', 10)], ['breaks', cam('mid', 'rubik', 'out', 15)]],
  card={'big': 'WRONG', 'at': 'Wrong', 'color': 'berry'}, fx='shake')
b('setup', HOME_N, "Imagine inventing a game, and then losing at it. Every single day. To yourself. That's Erno right now.",
  [c('rubik', [-3.4, -3.9], 'angry', ['slam', 'losing', 'cry', 'yourself', 'facepalm', 'Erno'], prop='cube')],
  cam('close', 'rubik', 'orbitR', 15), [['losing', cam('mid', 'rubik', 'push', 10)], ['Erno', cam('close', 'rubik', 'in', 0)]])
b('setup', HOME_N, "Days go by. Then weeks. The inventor of the cube cannot beat his own cube.",
  [c('rubik', [-3.4, -3.9], 'sleep', ['type', 'weeks', 'cry', 'cannot'], prop='cube')],
  cam('mid', 'rubik', 'orbitR', 15), [['weeks', cam('close', 'rubik', 'push', 0)]],
  card={'big': 'WEEKS...', 'at': 'weeks', 'color': 'slate'})
b('setup', HOME, "It takes him about a month. And when it's finally solved, he said later, it was very emotional.",
  [c('rubik', [-3.4, -3.9], 'surprised', ['cheer', 'solved', 'cry', 'emotional'], prop='cube:solved')],
  cam('close', 'rubik', 'in', 15), [['solved', cam('mid', 'rubik', 'crane', 15)]],
  card={'big': 'SOLVED!', 'sub': 'AFTER ABOUT A MONTH', 'at': 'solved', 'color': 'mint'}, fx='flash')
b('setup', CLASS2, "Why so hard? Because the cube can be mixed up in about forty-three quintillion different ways.",
  [c('rubik', [0.25, -4.5], 'point', ['shock', 'forty-three'], prop='cube')],
  cam('wide', 'board', 'in', 0, h=2.2), [['forty-three', cam('mid', 'rubik', 'push', 10)]],
  card={'big': '43 QUINTILLION', 'sub': 'WAYS TO MIX IT UP', 'at': 'forty-three', 'color': 'lemon'})
b('setup', CLASS2, "That's a forty-three with eighteen zeros. If you made one twist every second, you'd need way, way longer than the universe has existed to try them all.",
  [c('stud2', [-1.4, -2.0], 'dizzy', ['fall', 'universe'], prop='cube'), c('rubik', [0.25, -4.5], 'count', ['shrug', 'universe'], prop='pen')],
  cam('mid', ['stud2', 'rubik'], 'in', 10, focus='stud2'), [['zeros', cam('close', 'rubik', 'push', 0)], ['universe', cam('close', 'stud2', 'in', -10)]])
b('setup', CLASS2, "And here's something wild. Every single one of those mixed-up cubes can be solved in twenty moves or fewer. Scientists proved that in twenty ten, using a giant pile of computers.",
  [c('stud1', [-1.4, -2.0], 'surprised', ['count', 'twenty', 'cheer', 'proved'], prop='cube'), c('rubik', [0.25, -4.5], 'point', ['proud', 'computers'], prop='laptop')],
  cam('mid', ['stud1', 'rubik'], 'orbitL', 10, focus='stud1'), [['twenty', cam('close', 'stud1', 'push', 10)], ['computers', cam('close', 'rubik', 'in', 0)]],
  card={'big': '20 MOVES', 'sub': 'ALWAYS ENOUGH', 'at': 'twenty', 'color': 'mint'})
b('setup', CLASS, "Erno calls it the Magic Cube. He brings it to class, and his students love it. They pass it around. They argue about it. Nobody can put it back.",
  [c('rubik', [0.25, -4.5], 'present', ['proud', 'love'], prop='cube:solved'), c('stud1', [-1.4, -2.0], 'excited', ['type', 'pass', 'angry', 'argue'], prop='cube'), c('stud2', [1.6, -2.0], 'laugh', ['confused', 'Nobody'], prop='cube', face=-1)],
  cam('wide', ['rubik', 'stud1', 'stud2'], 'in', 0, h=2.0), [['students', cam('mid', ['stud1', 'stud2'], 'orbitR', 10)], ['Nobody', cam('close', 'stud2', 'push', -10)]],
  card={'big': 'MAGIC CUBE', 'at': 'Magic', 'color': 'mint'})

# ================= SETUP 2: Hungary, the cafe, the fair
b('setup', WORKSHOP, "In nineteen seventy-five, he gets a patent. That's an official paper that says: this is my invention.",
  [c('rubik', [-0.8, -0.6], 'present', ['proud', 'official'], prop='contract')],
  cam('mid', 'rubik', 'in', 10), [['official', cam('close', 'rubik', 'push', 0)]],
  card={'big': 'PATENT', 'sub': '"THIS IS MY INVENTION"', 'at': 'patent', 'color': 'mint'})
b('setup', BUDAPEST, "And in nineteen seventy-seven, the Magic Cube finally shows up in toy shops in Budapest.",
  [c('fan2', [-1.6, -1.2], 'excited', ['point', 'shows', 'cheer', 'Budapest'], prop='cube', enter=[-6, -1.2])],
  cam('wide', 'fan2', 'truckR', 10), [['shows', cam('mid', 'fan2', 'in', 15)]],
  card={'big': '1977', 'sub': 'IN BUDAPEST SHOPS', 'at': 'seventy-seven', 'color': 'lemon'})
b('setup', BUDAPEST, "But here's the problem. Back then, Hungary is a closed country. It's very hard to sell things to the rest of the world. So the cube is stuck there.",
  [c('fan2', [-1.6, -1.2], 'sad', ['shrug', 'closed', 'cry', 'stuck'], prop='cube'), c('official', [1.2, -1.0], 'cross', ['angry', 'closed', 'smug', 'stuck'], face=-1, enter=[6, -1.0], enterAt='problem')],
  cam('mid', ['fan2', 'official'], 'in', 10, focus='official'), [['closed', cam('close', 'official', 'push', -10)], ['stuck', cam('close', 'fan2', 'in', 15)]],
  card={'big': 'STUCK', 'sub': 'IN HUNGARY', 'at': 'stuck', 'color': 'slate'})
b('setup', CAFE, "Then comes a lucky moment. A businessman named Tibor Laczi is sitting in a cafe. And he sees the waiter playing with a strange little cube.",
  [c('laczi', [-2.2, -2.4], 'idle', ['surprised', 'waiter', 'point', 'strange'], prop='coffee'), c('waiter', [0.2, -2.2], 'type', ['laugh', 'strange'], prop='cube', face=-1, enter=[5, -2.2])],
  cam('mid', ['laczi', 'waiter'], 'in', 10, focus='laczi'), [['waiter', cam('close', 'waiter', 'push', -10)], ['strange', cam('close', 'laczi', 'in', 15)]],
  card={'big': 'TIBOR LACZI', 'sub': 'BUSINESSMAN', 'at': 'Tibor', 'color': 'mint'})
b('setup', CAFE, "He buys it right there, for about one dollar. He doesn't even know how it works. But he knows one thing. People everywhere would want this.",
  [c('laczi', [-2.2, -2.4], 'count', ['present', 'buys', 'confused', 'works', 'excited', 'everywhere'], prop='money'), c('waiter', [0.2, -2.2], 'present', ['wave', 'buys'], prop='cube', face=-1)],
  cam('mid', ['laczi', 'waiter'], 'orbitR', 10), [['buys', cam('close', 'laczi', 'push', 10)], ['everywhere', cam('mid', 'laczi', 'in', 15)]],
  card={'big': '~$1', 'sub': 'FROM A WAITER', 'at': 'dollar', 'color': 'lemon'})
b('setup', CAFE, "Think about that. One of the biggest toys of the century, discovered by a guy drinking coffee, in the hands of a waiter.",
  [c('laczi', [-2.2, -2.4], 'present', ['wink', 'coffee', 'laugh', 'waiter'], prop='cube'), c('waiter', [0.2, -2.2], 'shrug', ['wave', 'waiter'], prop='coffee', face=-1)],
  cam('mid', ['laczi', 'waiter'], 'orbitL', 10, focus='laczi'), [['coffee', cam('close', 'laczi', 'push', 10)], ['waiter', cam('close', 'waiter', 'in', -10)]])
b('setup', FAIR, "So in nineteen seventy-nine, Laczi takes the cube to a giant toy fair in Nuremberg, Germany. A toy fair is like a huge market where toy makers show their new toys to shops.",
  [c('laczi', [-1.2, 0.2], 'pitch', ['present', 'giant', 'wave', 'shops'], prop='cube', enter=[-6, 0.2])],
  cam('establish', 'laczi', 'out', 0), [['giant', cam('wide', 'laczi', 'orbitR', 10)], ['shops', cam('mid', 'laczi', 'in', 10)]],
  card={'big': 'TOY FAIR', 'sub': 'NUREMBERG, 1979', 'at': 'Nuremberg', 'color': 'lemon'})
b('setup', FAIR, "But his little cube doesn't get a big shiny stand. One man who was there later said it was just a small thing, in a backwater section of the fair.",
  [c('laczi', [-1.2, 0.2], 'sad', ['shrug', 'shiny', 'present', 'backwater'], prop='cube')],
  cam('mid', 'laczi', 'truckL', 15), [['shiny', cam('close', 'laczi', 'push', 10)], ['backwater', cam('wide', 'laczi', 'out', -10)]],
  card={'big': '"A SMALL THING"', 'sub': 'IN A QUIET CORNER', 'at': 'small', 'color': 'slate'})
b('setup', FAIR, "A backwater section is the quiet corner where hardly anyone walks by. Next to the coat room. Probably.",
  [c('laczi', [-1.2, 0.2], 'bored', ['sleep', 'Probably'], prop='cube')],
  cam('close', 'laczi', 'orbitL', 10), [['Probably', cam('mid', 'laczi', 'out', 0)]])

# ================= MOCK: who wants a toy nobody can solve?
b('mock', FAIR, "And honestly? A toy that almost nobody can solve? Many people back then thought that sounded like a terrible idea.",
  [c('laczi', [-1.2, 0.2], 'present', ['nervous', 'terrible'], prop='cube'), c('fan2', [1.4, 0.4], 'laugh', ['shrug', 'terrible'], prop='cube', face=-1, enter=[6, 0.4])],
  cam('mid', ['laczi', 'fan2'], 'in', 10, focus='fan2'), [['terrible', cam('close', 'laczi', 'push', 10)]],
  card={'big': 'NOBODY CAN SOLVE IT?', 'at': 'nobody', 'color': 'berry'})
b('mock', FAIR, "One writer later called the cube a hard sell. Think about it. You buy a toy, you mess it up in ten seconds, and then you can never fix it again.",
  [c('fan2', [1.4, 0.4], 'type', ['laugh', 'ten', 'cry', 'never'], prop='cube', face=-1), c('laczi', [-1.2, 0.2], 'facepalm', ['nervous', 'never'], prop='cube')],
  cam('mid', ['fan2', 'laczi'], 'orbitR', 10, focus='fan2'), [['ten', cam('close', 'fan2', 'push', -10)], ['never', cam('close', 'laczi', 'in', 10)]],
  card={'big': 'A HARD SELL', 'at': 'hard', 'color': 'slate'})
b('mock', FAIR, "Most people walk right past. But one person walking through that quiet corner stops. He picks up the cube. And he can't put it down.",
  [c('kremer', [1.4, 0.4], 'think', ['surprised', 'stops', 'type', 'picks', 'excited', 'down'], prop='cube', face=-1, enter=[6, 0.4]), c('laczi', [-1.2, 0.2], 'nervous', ['excited', 'down'])],
  cam('wide', ['kremer', 'laczi'], 'in', 10, focus='kremer'), [['stops', cam('mid', 'kremer', 'in', -10)], ['down', cam('close', 'kremer', 'push', 0)]])
b('mock', FAIR, "His name is Tom Kremer, a British toy expert. And he thinks: this is it.",
  [c('kremer', [1.4, 0.4], 'proud', ['point', 'this'], prop='cube', face=-1), c('laczi', [-1.2, 0.2], 'cheer', ['clap', 'this'])],
  cam('mid', ['kremer', 'laczi'], 'in', 15, focus='kremer'), [['this', cam('close', 'kremer', 'push', 0)]],
  card={'big': 'TOM KREMER', 'sub': 'TOY EXPERT', 'at': 'Tom', 'color': 'mint'})
b('mock', FAIR, "Kremer later said the cube challenges you with simplicity. It looks easy. You can hold it in one hand. But inside, it hides an enormous puzzle.",
  [c('kremer', [1.4, 0.4], 'present', ['count', 'hold', 'wink', 'enormous'], prop='cube', face=-1)],
  cam('close', 'kremer', 'orbitL', -10), [['hold', cam('extreme', 'kremer', 'push', 0)], ['enormous', cam('mid', 'kremer', 'out', 0)]],
  card={'big': 'LOOKS EASY', 'sub': 'IS NOT', 'at': 'easy', 'color': 'lemon'})

# ================= ESC 1: the million-cube order
b('esc1', IDEAL, "Kremer takes the cube to an American toy company called Ideal Toy. And Ideal needs a hit. Badly. The year before, it had lost fifteen million dollars.",
  [c('ideal', [-5.0, -3.4], 'sad', ['cry', 'fifteen'], prop='paper'), c('kremer', [-3.6, -2.6], 'present', ['wink', 'hit'], prop='cube', face=-1, enter=[0, -1.0])],
  cam('mid', ['ideal', 'kremer'], 'in', 20, focus='ideal'), [['hit', cam('close', 'kremer', 'push', -10)], ['fifteen', cam('close', 'ideal', 'in', 15)]], level=1,
  card={'big': '-$15 MILLION', 'sub': 'IDEAL TOY, YEAR BEFORE', 'at': 'fifteen', 'color': 'berry'})
b('esc1', IDEAL, "The Ideal bosses twist the cube. They get stuck. They get angry. And they love it.",
  [c('ideal', [-5.0, -3.4], 'type', ['confused', 'stuck', 'angry', 'angry', 'excited', 'love'], prop='cube'), c('kremer', [-3.6, -2.6], 'smug', ['laugh', 'love'], face=-1)],
  cam('close', 'ideal', 'in', 15), [['stuck', cam('mid', ['ideal', 'kremer'], 'orbitR', 10)], ['love', cam('close', 'ideal', 'push', 0)]])
b('esc1', BUDA_BOARD, "So the Ideal people fly all the way to Budapest. After five days of tough talks, they place an order. Not for a thousand cubes. Not for ten thousand. For one million.",
  [c('ideal', [-5.0, -3.4], 'write', ['count', 'thousand', 'cheer', 'million'], prop='contract'), c('official', [-3.6, -2.6], 'cross', ['shock', 'million', 'dizzy', 'million'], face=-1)],
  cam('mid', ['ideal', 'official'], 'in', 20), [['five', cam('close', 'ideal', 'push', 10)], ['million', cam('close', 'official', 'in', -15)]], level=1,
  card={'big': '1,000,000 CUBES', 'at': 'million', 'color': 'lemon'}, fx='shake')
b('esc1', FACTORY, "One million cubes. From a country that had trouble selling anything abroad. The factories have to work like crazy.",
  [c('worker', [-1.4, 0.0], 'run', ['type', 'crazy'], prop='cube', move=[['country', [0.8, 0.0]]]), c('rubik', [1.8, 0.2], 'surprised', ['proud', 'crazy'], prop='cube:solved', face=-1)],
  cam('wide', ['worker', 'rubik'], 'truckR', 10), [['country', cam('mid', 'worker', 'in', 10)], ['crazy', cam('close', 'rubik', 'push', -10)]], level=1)
b('esc1', FACTORY, "And a cube isn't easy to make. Each one has twenty-six little pieces that all have to turn smoothly and fit perfectly. If one piece is off, the whole thing gets stuck.",
  [c('worker', [0.8, 0.0], 'count', ['present', 'twenty-six', 'shock', 'stuck'], prop='cube'), c('rubik', [1.8, 0.2], 'think', ['nervous', 'stuck'], prop='cube:solved', face=-1)],
  cam('mid', ['worker', 'rubik'], 'in', 10, focus='worker'), [['twenty-six', cam('close', 'worker', 'push', 0)], ['stuck', cam('close', 'rubik', 'in', -10)]], level=1,
  card={'big': '26 PIECES', 'at': 'twenty-six', 'color': 'lemon'})
b('esc1', IDEAL2, "There's just one more thing. The name. Ideal thinks Magic Cube sounds too much like other toys. So they give it the inventor's name instead. The Rubik's Cube.",
  [c('ideal', [-5.0, -3.4], 'think', ['shrug', 'Magic', 'cheer', 'Rubik'], prop='cube:solved'), c('kremer', [-3.6, -2.6], 'thumbs', ['clap', 'Rubik'], face=-1)],
  cam('mid', ['ideal', 'kremer'], 'in', 15), [['Magic', cam('close', 'ideal', 'push', 10)], ['Rubik', cam('mid', ['ideal', 'kremer'], 'orbitL', 10)]], level=1,
  card={'big': "RUBIK'S CUBE", 'sub': 'NEW NAME', 'at': 'Rubik', 'color': 'mint'})
b('esc1', HOME, "Erno Rubik, the quiet teacher, suddenly has his name on a toy for the whole world.",
  [c('rubik', [-3.4, -3.9], 'embarrassed', ['surprised', 'name', 'proud', 'world'], prop='cube:solved')],
  cam('mid', 'rubik', 'orbitR', 20), [['name', cam('close', 'rubik', 'push', 10)]], level=1)

# ================= ESC 2: the craze
b('esc2', STORE, "In May nineteen eighty, Ideal starts selling the cube. For about eight dollars. And then, it explodes.",
  [c('clerk', [1.4, -0.2], 'present', ['count', 'eight'], prop='cube', face=-1), c('fan', [-1.4, -0.2], 'excited', ['run', 'explodes'], prop='money', enter=[-6, -0.2], enterAt='explodes', run=True)],
  cam('wide', ['clerk', 'fan'], 'in', 10, focus='clerk'), [['eight', cam('close', 'clerk', 'push', -10)], ['explodes', cam('wide', ['clerk', 'fan'], 'orbitR', 10)]], level=2,
  card={'big': '$8', 'sub': 'MAY 1980', 'at': 'eight', 'color': 'lemon'}, fx='flash')
b('esc2', STORE, "Kids want one. Parents want one. Teachers, bus drivers, grandmas. Everybody is twisting.",
  [c('fan', [-1.4, -0.2], 'type', ['dance', 'Parents'], prop='cube'), c('fan2', [1.4, -0.2], 'type', ['laugh', 'grandmas', 'cheer', 'Everybody'], prop='cube', face=-1, enter=[6, -0.2])],
  cam('mid', ['fan', 'fan2'], 'truckL', 10), [['Parents', cam('close', 'fan2', 'push', -10)], ['Everybody', cam('wide', ['fan', 'fan2'], 'crane', 0)]], level=2)
b('esc2', STORE, "People twist it on the bus. At work. In class, when the teacher isn't looking. You can hear clicking everywhere. Click, click, click.",
  [c('fan', [-1.4, -0.2], 'type', ['wink', 'teacher', 'excited', 'Click'], prop='cube'), c('clerk', [1.4, -0.2], 'type', ['laugh', 'clicking', 'dance', 'Click'], prop='cube', face=-1)],
  cam('mid', ['fan', 'clerk'], 'orbitR', 10), [['teacher', cam('close', 'fan', 'push', 10)], ['Click', cam('wide', ['fan', 'clerk'], 'out', 0)]], level=2,
  card={'big': 'CLICK CLICK CLICK', 'at': 'Click', 'color': 'mint'})
b('esc2', NEWS, "The cube wins toy of the year awards in Germany, France, Britain and America. It's on TV. It's in commercials. It's everywhere.",
  [c('anchor', [1.6, -0.6], 'talk', ['point', 'awards', 'excited', 'everywhere'], prop='mic', face=-1), c('fan', [-1.6, -0.6], 'cheer', ['present', 'everywhere'], prop='trophy')],
  cam('mid', ['anchor', 'fan'], 'in', 10, focus='anchor'), [['awards', cam('close', 'fan', 'push', 10)], ['everywhere', cam('wide', ['anchor', 'fan'], 'out', 0)]], level=2,
  card={'big': 'TOY OF THE YEAR', 'sub': '4 COUNTRIES', 'at': 'awards', 'color': 'mint'})
b('esc2', NEWS, "Soon there's even a cartoon show on TV called Rubik, the Amazing Cube. Where the cube is the hero. A toy puzzle, starring in its own cartoon.",
  [c('anchor', [1.6, -0.6], 'present', ['laugh', 'hero', 'point', 'starring'], prop='cube:solved', face=-1), c('fan', [-1.6, -0.6], 'excited', ['dance', 'hero', 'cheer', 'cartoon'], prop='popcorn')],
  cam('mid', ['anchor', 'fan'], 'orbitL', 10, focus='anchor'), [['hero', cam('close', 'fan', 'push', 10)], ['starring', cam('close', 'anchor', 'in', -10)]], level=2,
  card={'big': 'ITS OWN CARTOON', 'at': 'cartoon', 'color': 'mint'})
b('esc2', IDEAL2, "By the summer of nineteen eighty-one, more than ten million have been sold. And Ideal, the company that was losing money? The cube is pulling it back up.",
  [c('ideal', [-5.0, -3.4], 'count', ['dance', 'ten', 'cheer', 'pulling'], prop='money'), c('kremer', [-3.6, -2.6], 'proud', ['clap', 'pulling'], prop='cube', face=-1)],
  cam('mid', ['ideal', 'kremer'], 'in', 20), [['ten', cam('close', 'ideal', 'push', 10)], ['pulling', cam('mid', ['ideal', 'kremer'], 'crane', 10)]], level=2,
  card={'big': '10 MILLION+', 'sub': 'BY SUMMER 1981', 'at': 'ten', 'color': 'lemon'})
b('esc2', BOOKS, "But here's the funny part. Almost nobody can solve it. So people buy books. Books that just explain how to solve the cube.",
  [c('fan2', [-1.2, -0.2], 'confused', ['facepalm', 'nobody', 'run', 'books'], prop='cube', move=[['books', [0.4, -0.2]]]), c('clerk', [1.6, -0.2], 'present', ['smug', 'explain'], prop='book', face=-1)],
  cam('wide', ['fan2', 'clerk'], 'in', 10, focus='fan2'), [['nobody', cam('close', 'fan2', 'push', 10)], ['explain', cam('mid', 'clerk', 'in', -10)]], level=2,
  card={'big': 'HOW TO SOLVE IT', 'sub': 'THE BOOKS', 'at': 'books', 'color': 'mint'})
b('esc2', BOOKS, "And those books become bestsellers. In one New York Times list, cube books held first, second and fourth place. A toy made the most popular books in America.",
  [c('clerk', [1.6, -0.2], 'count', ['shock', 'first', 'cheer', 'America'], prop='book', face=-1), c('fan2', [-0.6, -0.2], 'type', ['excited', 'America'], prop='book')],
  cam('mid', ['clerk', 'fan2'], 'orbitR', 10), [['first', cam('close', 'clerk', 'push', -10)], ['America', cam('wide', ['clerk', 'fan2'], 'out', 0)]], level=2,
  card={'big': '#1, #2, #4', 'sub': 'BESTSELLER LIST', 'at': 'first', 'color': 'lemon'})
b('esc2', HOME, "And Erno Rubik? He becomes the first self-made millionaire in Hungary.",
  [c('rubik', [-3.4, -3.9], 'shock', ['count', 'millionaire', 'embarrassed', 'Hungary'], prop='money')],
  cam('close', 'rubik', 'in', 15), [['millionaire', cam('mid', 'rubik', 'orbitR', 15)]], level=2,
  card={'big': 'MILLIONAIRE', 'sub': "HUNGARY'S FIRST SELF-MADE", 'at': 'millionaire', 'color': 'lemon'}, fx='flash')
b('esc2', COMP82, "There's even a world championship. In Budapest, in nineteen eighty-two. The winner solves the cube in about twenty-three seconds. Remember that number.",
  [c('champ', [0.0, 0.2], 'type', ['cheer', 'winner', 'proud', 'Remember'], prop='cube:solved'), c('judge', [-2.0, 0.6], 'point', ['clap', 'winner'], face=1)],
  cam('wide', ['champ', 'judge'], 'in', 0, focus='champ'), [['winner', cam('mid', 'champ', 'push', 10)], ['Remember', cam('close', 'champ', 'in', 0)]], level=2,
  card={'big': '22.95 SECONDS', 'sub': 'WORLD CHAMPION 1982', 'at': 'twenty-three', 'color': 'mint'})
b('esc2', LOT, "Between nineteen eighty and nineteen eighty-three, around two hundred million cubes are sold. It's one of the biggest toy crazes ever. Nothing can stop it. Right?",
  [c('fan', [-1.2, 0.0], 'dance', ['cheer', 'two'], prop='cube'), c('fan2', [1.2, 0.0], 'dance', ['wink', 'Right'], prop='cube', face=-1)],
  cam('wide', ['fan', 'fan2'], 'crane', 0), [['two', cam('mid', ['fan', 'fan2'], 'in', 10)], ['Right', cam('close', 'fan2', 'push', -10)]], level=2,
  card={'big': '~200 MILLION', 'sub': '1980 TO 1983', 'at': 'two', 'color': 'lemon'})

# ================= MOCK 2 / the crash
b('mock', NEWS82, "Here's the crazy part. In nineteen eighty-two, the New York Times writes that the cube has become passe. That means old news. Uncool. And it calls it a fad.",
  [c('critic', [1.6, -0.6], 'smug', ['laugh', 'passe', 'point', 'fad'], prop='paper', face=-1), c('fan', [-1.6, -0.6], 'shock', ['sad', 'Uncool'], prop='cube')],
  cam('mid', ['critic', 'fan'], 'in', 10, focus='critic'), [['passe', cam('close', 'critic', 'push', -10)], ['fad', cam('close', 'fan', 'in', 10)]],
  card={'big': '"PASSE"', 'sub': 'NEW YORK TIMES, 1982', 'at': 'passe', 'color': 'slate'}, fx='shake')
b('mock', NEWS82, "A fad is something everyone loves for a short time, and then forgets. Like a dance move from last summer.",
  [c('critic', [1.6, -0.6], 'dance', ['laugh', 'forgets', 'bored', 'summer'], face=-1), c('fan', [-1.6, -0.6], 'facepalm', ['shrug', 'summer'], prop='cube')],
  cam('mid', ['critic', 'fan'], 'orbitR', 15), [['forgets', cam('close', 'critic', 'push', -10)], ['summer', cam('close', 'fan', 'in', 10)]],
  card={'big': 'FAD', 'sub': 'LOVED. THEN FORGOTTEN.', 'at': 'fad', 'color': 'slate'})
b('mock', NEWS82, "And to be fair, lots of people had given up. Some even cheated. They peeled off the stickers and stuck them back on in the right places. Solved!",
  [c('fan', [-1.6, -0.6], 'wink', ['type', 'peeled', 'cheer', 'Solved'], prop='cube:solved'), c('critic', [1.6, -0.6], 'facepalm', ['laugh', 'Solved'], prop='paper', face=-1)],
  cam('mid', ['fan', 'critic'], 'in', 10, focus='fan'), [['peeled', cam('close', 'fan', 'push', 10)], ['Solved', cam('mid', ['fan', 'critic'], 'orbitL', 10)]],
  card={'big': 'CHEATING!', 'sub': 'MOVE THE STICKERS', 'at': 'cheated', 'color': 'berry'})
b('mock', WAREHOUSE, "And this time, the newspaper is right. People stop buying. Shops are stuck with cubes nobody wants.",
  [c('worker', [-1.4, 0.0], 'sad', ['shrug', 'stop', 'cry', 'nobody'], prop='cube'), c('clerk', [1.2, 0.0], 'facepalm', ['sad', 'nobody'], face=-1)],
  cam('wide', ['worker', 'clerk'], 'in', 10), [['stop', cam('mid', 'worker', 'in', 10)], ['nobody', cam('close', 'clerk', 'push', -10)]])
b('mock', WAREHOUSE, "Kremer's son later said the cube went from the world's greatest fad to zero. Thousands of cubes were piled up in warehouses.",
  [c('worker', [-1.4, 0.0], 'run', ['slam', 'zero', 'sad', 'piled'], prop='cube', move=[['zero', [-2.4, -0.4]]]), c('kremer', [1.4, 0.2], 'cry', ['facepalm', 'Thousands'], face=-1, enter=[6, 0.2])],
  cam('wide', ['worker', 'kremer'], 'orbitR', 10), [['zero', cam('mid', 'kremer', 'in', -10)], ['piled', cam('establish', ['worker', 'kremer'], 'rise', 0)]],
  card={'big': 'FAD TO ZERO', 'sub': 'PILES IN WAREHOUSES', 'at': 'zero', 'color': 'berry'}, fx='shake')
b('mock', ATTIC, "All over the world, cubes go into drawers. Into toy boxes. Into dusty attics. Mixed up and forgotten.",
  [c('fan2', [-0.8, -0.4], 'bored', ['sad', 'attics', 'sleep', 'forgotten'], prop='cube', move=[['drawers', [-2.0, -0.8]]])],
  cam('mid', 'fan2', 'truckL', 10), [['attics', cam('wide', 'fan2', 'out', 0)], ['forgotten', cam('close', 'fan2', 'push', 10)]],
  card={'big': 'FORGOTTEN', 'at': 'forgotten', 'color': 'slate'})
b('mock', ATTIC, "Game over for the Magic Cube. That's what everyone thinks. But it gets weird.",
  [c('fan2', [-2.0, -0.8], 'sleep', ['surprised', 'weird'], prop='cube')],
  cam('close', 'fan2', 'in', 10), [['weird', cam('mid', 'fan2', 'orbitR', 10)]],
  card={'big': 'GAME OVER?', 'at': 'Game', 'color': 'berry'})

# ================= ESC 3: the comeback
b('esc3', OFFICE, "Years later, Tom Kremer gets the rights to the cube back for his own company. In two thousand, he starts selling it again. To a whole new generation.",
  [c('kremer', [-1.4, -1.0], 'write', ['proud', 'thousand', 'present', 'generation'], prop='contract', enter=[-6, -1.0]), c('fan', [1.4, -1.0], 'excited', ['cheer', 'generation'], prop='cube', face=-1)],
  cam('wide', ['kremer', 'fan'], 'in', 10, focus='kremer'), [['thousand', cam('close', 'kremer', 'push', 10)], ['generation', cam('mid', ['kremer', 'fan'], 'orbitL', 10)]], level=3,
  card={'big': 'IT\'S BACK', 'sub': '2000', 'at': 'thousand', 'color': 'mint'})
b('esc3', LOT, "And this time, kids have something their parents never had. The internet. Videos that show you, step by step, how to solve it.",
  [c('fan', [-1.2, 0.0], 'type', ['surprised', 'internet', 'present', 'step'], prop='tablet'), c('fan2', [1.2, 0.0], 'type', ['excited', 'solve'], prop='cube', face=-1)],
  cam('mid', ['fan', 'fan2'], 'in', 10, focus='fan'), [['internet', cam('close', 'fan', 'push', 10)], ['solve', cam('close', 'fan2', 'in', -10)]], level=3,
  card={'big': 'STEP BY STEP', 'at': 'step', 'color': 'lemon'})
b('esc3', LOT, "Suddenly, solving the cube isn't just possible. It's a race. Who can do it the fastest?",
  [c('fan', [-1.2, 0.0], 'type', ['determined', 'race'], prop='cube'), c('fan2', [1.2, 0.0], 'type', ['cheer', 'fastest'], prop='cube:solved', face=-1)],
  cam('wide', ['fan', 'fan2'], 'orbitR', 10), [['race', cam('mid', ['fan', 'fan2'], 'in', 0)], ['fastest', cam('close', 'fan2', 'push', -10)]], level=3,
  card={'big': 'RACE!', 'at': 'race', 'color': 'berry'}, fx='shake')
b('esc3', COMP, "This is called speedcubing. There are official competitions all over the world, with judges and timers. Players even train their fingers like athletes.",
  [c('speed', [0.0, 0.2], 'type', ['determined', 'judges', 'proud', 'athletes'], prop='cube'), c('judge', [-2.0, 0.6], 'point', ['clap', 'timers'], face=1)],
  cam('establish', ['speed', 'judge'], 'out', 0), [['judges', cam('mid', 'judge', 'in', 10)], ['athletes', cam('close', 'speed', 'push', 0)]], level=3,
  card={'big': 'SPEEDCUBING', 'at': 'speedcubing', 'color': 'mint'})
b('esc3', COMP, "To make it fair, every player gets the cube mixed up in exactly the same way. A computer picks the moves. Then the timer starts.",
  [c('judge', [-2.0, 0.6], 'type', ['present', 'computer', 'point', 'timer'], prop='cube', face=1), c('speed', [0.0, 0.2], 'determined', ['excited', 'timer'], prop='cube')],
  cam('mid', ['judge', 'speed'], 'in', 10, focus='judge'), [['computer', cam('close', 'judge', 'push', 10)], ['timer', cam('close', 'speed', 'in', 0)]], level=3,
  card={'big': 'SAME SCRAMBLE', 'sub': 'FOR EVERYONE', 'at': 'same', 'color': 'mint'})
b('esc3', COMP, "Some of them even solve it blindfolded. They look at the cube, cover their eyes, and twist it back from memory. Without peeking.",
  [c('speed', [0.0, 0.2], 'think', ['type', 'cover', 'wink', 'peeking'], prop='cube'), c('judge', [-2.0, 0.6], 'suspicious', ['shock', 'peeking'], face=1)],
  cam('mid', ['speed', 'judge'], 'orbitR', 10, focus='speed'), [['cover', cam('close', 'speed', 'push', 0)], ['peeking', cam('close', 'judge', 'in', 15)]], level=3,
  card={'big': 'BLINDFOLDED', 'at': 'blindfolded', 'color': 'lemon'})
b('esc3', COMP, "Remember the world champion from nineteen eighty-two? About twenty-three seconds? Today, that wouldn't even come close to winning.",
  [c('champ', [-1.6, 0.4], 'proud', ['shock', 'Today', 'cry', 'close'], prop='cube:solved', face=1), c('speed', [1.2, 0.2], 'smug', ['wink', 'close'], prop='cube:solved', face=-1)],
  cam('mid', ['champ', 'speed'], 'in', 10, focus='champ'), [['Today', cam('close', 'champ', 'push', 10)], ['close', cam('close', 'speed', 'in', -10)]], level=3,
  card={'big': '23 SECONDS?', 'sub': 'TOO SLOW TODAY', 'at': 'twenty-three', 'color': 'slate'})
b('esc3', COMPREC, "In twenty twenty-six, the world record dropped below three seconds for the first time. Then it dropped again. To two point five one seconds.",
  [c('speed', [0.0, 0.2], 'type', ['cheer', 'three', 'dance', 'five'], prop='cube:solved'), c('judge', [-2.0, 0.6], 'shock', ['fall', 'five'], face=1)],
  cam('wide', ['speed', 'judge'], 'in', 0, focus='speed'), [['three', cam('close', 'speed', 'push', 10)], ['five', cam('close', 'judge', 'in', 15)]], level=3,
  card={'big': '2.51 SECONDS', 'sub': 'WORLD RECORD, 2026', 'at': 'five', 'color': 'lemon'}, fx='flash')
b('esc3', COMPREC, "Two and a half seconds. That's faster than it takes you to say: Rubik's Cube, Rubik's Cube.",
  [c('speed', [0.0, 0.2], 'wink', ['present', 'Rubik'], prop='cube:solved'), c('judge', [-2.0, 0.6], 'dizzy', ['laugh', 'Rubik'], face=1)],
  cam('close', 'speed', 'orbitL', 10), [['Rubik', cam('mid', ['speed', 'judge'], 'out', 0)]], level=3)
b('esc3', NEWS, "And the cube that was a fad that was over? More than five hundred million have been sold. It's called the best-selling puzzle toy ever.",
  [c('anchor', [1.6, -0.6], 'talk', ['shock', 'five', 'cheer', 'best-selling'], prop='mic', face=-1), c('critic', [-1.6, -0.6], 'embarrassed', ['facepalm', 'best-selling'], prop='paper')],
  cam('mid', ['anchor', 'critic'], 'in', 10, focus='anchor'), [['five', cam('close', 'anchor', 'push', -10)], ['best-selling', cam('close', 'critic', 'in', 10)]], level=3,
  card={'big': '500 MILLION+', 'sub': 'CUBES SOLD', 'at': 'five', 'color': 'lemon'}, fx='shake')

# ================= YOU SEE
b('yousee', CLASS, "You see, everybody thought the hard part was the problem. A toy you can't solve? Who wants that?",
  [c('rubik', [0.25, -4.5], 'shrug', ['present', 'problem', 'think', 'Who'], prop='cube')],
  cam('mid', 'rubik', 'in', 10), [['problem', cam('close', 'rubik', 'push', 0)]])
b('yousee', CLASS, "But the hard part was the whole point. The cube is a puzzle you can always get better at. First you solve one side. Then two layers. Then the whole thing. Then faster.",
  [c('rubik', [0.25, -4.5], 'present', ['count', 'one', 'proud', 'whole', 'excited', 'faster'], prop='cube:solved'), c('stud1', [-1.4, -2.0], 'type', ['cheer', 'whole'], prop='cube')],
  cam('mid', ['rubik', 'stud1'], 'orbitR', 10, focus='rubik'), [['one', cam('close', 'stud1', 'push', 10)], ['faster', cam('mid', ['rubik', 'stud1'], 'in', 0)]],
  card={'big': 'THE HARD PART', 'sub': 'WAS THE POINT', 'at': 'point', 'color': 'mint'})
b('yousee', CLASS, "And people keep finding new ways to play. There are cubes with two by two pieces, seven by seven, even robots that solve a cube in less than half a second.",
  [c('stud2', [-1.4, -2.0], 'present', ['excited', 'seven', 'shock', 'robots'], prop='cube'), c('rubik', [0.25, -4.5], 'laugh', ['clap', 'robots'], prop='cube:solved')],
  cam('mid', ['stud2', 'rubik'], 'orbitR', 10, focus='stud2'), [['seven', cam('close', 'stud2', 'push', 10)], ['robots', cam('close', 'rubik', 'in', 0)]],
  card={'big': 'ROBOTS: < 0.5 s', 'at': 'robots', 'color': 'lemon'})
b('yousee', PARK, "And Erno Rubik? He never planned to make a famous toy. He just wanted to help his students understand how things move.",
  [c('rubik', [-1.0, 0.0], 'proud', ['wave', 'never', 'present', 'students'], prop='cube:solved', enter=[-6, 0.0])],
  cam('wide', 'rubik', 'in', 10), [['never', cam('mid', 'rubik', 'orbitR', 10)], ['students', cam('close', 'rubik', 'push', 0)]])

# ================= PAYOFF
b('payoff', NEWS82, "So the newspaper that called it a passe fad? It was right for a few years. And wrong for the next forty.",
  [c('critic', [1.6, -0.6], 'smug', ['shock', 'wrong', 'facepalm', 'forty'], prop='paper', face=-1)],
  cam('mid', 'critic', 'in', 10), [['wrong', cam('close', 'critic', 'push', 0)]],
  card={'big': 'WRONG FOR 40 YEARS', 'at': 'forty', 'color': 'berry'}, fx='shake')
b('payoff', COMPREC, "The man who invented the cube needed a whole month to solve it. Today, people do it in less time than a sneeze.",
  [c('rubik', [-2.0, 0.6], 'shock', ['dizzy', 'month', 'clap', 'sneeze'], prop='cube', face=1, enter=[-6, 0.6]), c('speed', [0.6, 0.2], 'type', ['wink', 'sneeze'], prop='cube:solved', face=-1)],
  cam('mid', ['rubik', 'speed'], 'in', 15, focus='rubik'), [['month', cam('close', 'rubik', 'push', 10)], ['sneeze', cam('close', 'speed', 'in', -10)]],
  card={'big': '1 MONTH vs 2.5 s', 'at': 'sneeze', 'color': 'lemon'}, fx='flash')
b('outro', LOT, "Follow for more true stories like this.",
  [c('rubik', [-1.6, 0.0], 'wave', prop='cube:solved'), c('speed', [0.0, 0.1], 'wave', prop='cube'), c('critic', [1.6, 0.2], 'facepalm', prop='paper', face=-1)],
  cam('wide', ['rubik', 'speed', 'critic'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'rubiks_cube_month', 'long': True,
  'highlight': ['month', 'Rubik', 'Magic', 'fad', 'passe', 'million', 'solve', 'solved', 'Kremer', 'Laczi', 'quintillion', 'seconds', 'three', 'zero', 'wrong', 'speedcubing'],
  'caps': [['nineteen seventy-four', '1974'], ['nineteen seventy-five', '1975'], ['nineteen seventy-seven', '1977'], ['nineteen seventy-nine', '1979'],
           ['nineteen eighty-one', '1981'], ['nineteen eighty-two', '1982'], ['nineteen eighty-three', '1983'], ['nineteen eighty', '1980'],
           ['forty-three quintillion', '43 quintillion'], ['fifteen million dollars', '$15 million'], ['one million', '1 million'], ['ten million', '10 million'],
           ['eight dollars', '$8'], ['one dollar', '$1'], ['two hundred million', '200 million'], ['five hundred million', '500 million'],
           ['twenty-three seconds', '23 seconds'], ['two point five one seconds', '2.51 seconds'], ['twenty twenty-six', '2026'], ['two thousand', '2000'],
           ['three seconds', '3 seconds'], ['ten seconds', '10 seconds'], ['five days', '5 days'], ['twenty moves', '20 moves'], ['twenty ten', '2010'], ['twenty-six', '26'], ['half a second', '0.5 seconds']],
  'cast': CAST,
  'thumb': {'top': 'THE INVENTOR NEEDED', 'big': '1 MONTH', 'pill': 'TO SOLVE HIS OWN CUBE', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'rubik', 'pose': 'confused', 'prop': 'cube', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
