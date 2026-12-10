# Generator for the 3 teaser Shorts of the 2026-12-23 Rubik's Cube long video (vertical, cine).
# python3 stories/2026-12-23_rubik_teasers_build.py <jobs root>   -> <root>/2026-12-23-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_rubik_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-23_rubik_long_build.py')).read())
FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'rubik_' + name, 'length': 'teaser', 'teaser_for': '2026-12-23_1_rubiks_cube_month',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
CAPS = story['caps']
B.clear()
# ---------------- T1: the inventor couldn't solve his own cube
b('hook', HOME_N, "The inventor of the Rubik's Cube couldn't solve it.",
  [c('rubik', [-3.4, -3.9], 'confused', ['facepalm', 'solve'], prop='cube')],
  cam('mid', 'rubik', 'in', 18), [['solve', cam('close', 'rubik', 'push', 10)]],
  card={'big': "COULDN'T SOLVE IT", 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', CLASS, "Nineteen seventy-four, Budapest. Teacher Erno Rubik builds a wooden model to show his students how shapes move.",
  [c('rubik', [0.25, -4.5], 'present', ['point', 'students', 'proud', 'move'], prop='cube:wood', enter=[3, -4.5]), c('stud1', [-1.4, -2.0], 'confused', ['excited', 'move'], prop='book')],
  cam('mid', ['rubik', 'stud1'], 'in', 10, focus='rubik'), [['students', cam('close', 'stud1', 'push', 10)], ['move', cam('close', 'rubik', 'in', 0)]],
  card={'big': '1974', 'sub': 'A WOODEN MODEL', 'at': 'Nineteen', 'color': 'lemon'})
b('mock', HOME_N, "He paints the sides, twists it a few times, and tries to put it back. Easy, right? He built it.",
  [c('rubik', [-3.4, -3.9], 'type', ['smug', 'Easy', 'wink', 'built'], prop='cube')],
  cam('mid', 'rubik', 'orbitR', 15), [['Easy', cam('close', 'rubik', 'push', 10)]],
  card={'big': 'EASY, RIGHT?', 'at': 'Easy', 'color': 'lemon'})
b('esc1', HOME_N, "Wrong. Fix one side, and three others break. Days go by. Then weeks.",
  [c('rubik', [-3.4, -3.9], 'angry', ['slam', 'three', 'cry', 'weeks'], prop='cube')],
  cam('close', 'rubik', 'in', 15), [['three', cam('mid', 'rubik', 'push', 20)], ['weeks', cam('close', 'rubik', 'orbitL', 10)]], level=1,
  card={'big': 'WEEKS...', 'at': 'weeks', 'color': 'slate'}, fx='shake')
b('esc2', CLASS2, "No wonder. The cube can be mixed up in about forty-three quintillion ways.",
  [c('stud2', [-1.4, -2.0], 'dizzy', ['fall', 'quintillion'], prop='cube', enter=[-5, -2.0]), c('rubik', [0.25, -4.5], 'point', ['shock', 'quintillion'], prop='cube')],
  cam('mid', ['stud2', 'rubik'], 'in', 10, focus='stud2'), [['quintillion', cam('close', 'stud2', 'push', 10)]], level=2,
  card={'big': '43 QUINTILLION', 'at': 'forty-three', 'color': 'lemon'})
b('esc3', HOME, "It took him about a month. When it finally clicked, he said it was very emotional.",
  [c('rubik', [-3.4, -3.9], 'surprised', ['cheer', 'clicked', 'cry', 'emotional'], prop='cube:solved')],
  cam('mid', 'rubik', 'crane', 15), [['clicked', cam('close', 'rubik', 'push', 10)]], level=3,
  card={'big': '1 MONTH', 'at': 'month', 'color': 'mint'}, fx='flash')
b('payoff', COMPREC, "Today, the world record is two point five one seconds. His own puzzle, solved faster than he can say its name.",
  [c('speed', [0.0, 0.2], 'type', ['cheer', 'seconds', 'wink', 'name'], prop='cube:solved'), c('rubik', [-2.0, 0.6], 'shock', ['dizzy', 'name'], prop='cube', face=1, enter=[-6, 0.6])],
  cam('mid', ['speed', 'rubik'], 'in', 10, focus='speed'), [['seconds', cam('close', 'speed', 'push', 10)], ['name', cam('close', 'rubik', 'in', 15)]],
  card={'big': '2.51 SECONDS', 'at': 'two', 'color': 'lemon'}, fx='shake')
outro(COMPREC, [c('speed', [0.6, 0.2], 'wave', prop='cube:solved'), c('rubik', [-1.2, 0.6], 'facepalm', prop='cube', face=1)], ['speed', 'rubik'])
make('2026-12-23-t1', {'highlight': ['solve', 'Wrong', 'weeks', 'quintillion', 'month', 'emotional', 'seconds', 'name'], 'caps': CAPS})

# ---------------- T2: the biggest number – a fad that 'was over'
b('hook', NEWS82, "A newspaper called the Rubik's Cube a fad. Then it sold five hundred million.",
  [c('critic', [1.6, -0.6], 'smug', ['laugh', 'fad', 'shock', 'hundred'], prop='paper', face=-1)],
  cam('mid', 'critic', 'in', 10), [['fad', cam('close', 'critic', 'push', -10)]],
  card={'big': '500 MILLION', 'sub': 'THE "FAD"', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', STORE, "In May nineteen eighty, the cube hits American toy shops for about eight dollars. And it explodes.",
  [c('fan', [-1.4, -0.2], 'run', ['excited', 'explodes'], prop='money', enter=[-6, -0.2], run=True), c('clerk', [1.4, -0.2], 'present', ['cheer', 'explodes'], prop='cube', face=-1)],
  cam('wide', ['fan', 'clerk'], 'in', 10, focus='clerk'), [['eight', cam('close', 'clerk', 'push', -10)], ['explodes', cam('mid', 'fan', 'in', 10)]],
  card={'big': '$8', 'sub': 'MAY 1980', 'at': 'eight', 'color': 'lemon'})
b('mock', NEWS82, "But in nineteen eighty-two, the New York Times calls it passe. Old news. A fad.",
  [c('critic', [1.6, -0.6], 'laugh', ['point', 'passe', 'smug', 'fad'], prop='paper', face=-1), c('fan', [-1.6, -0.6], 'sad', ['shock', 'fad'], prop='cube')],
  cam('mid', ['critic', 'fan'], 'in', 10, focus='critic'), [['passe', cam('close', 'critic', 'push', -10)], ['fad', cam('close', 'fan', 'in', 10)]],
  card={'big': '"PASSE"', 'sub': 'NEW YORK TIMES 1982', 'at': 'passe', 'color': 'slate'})
b('esc1', WAREHOUSE, "And for a while, it's true. Sales crash. Thousands of cubes pile up in warehouses.",
  [c('worker', [-1.4, 0.0], 'run', ['sad', 'crash', 'cry', 'pile'], prop='cube', move=[['crash', [-2.4, -0.4]]]), c('kremer', [1.4, 0.2], 'facepalm', ['cry', 'pile'], face=-1, enter=[6, 0.2])],
  cam('wide', ['worker', 'kremer'], 'in', 10), [['crash', cam('mid', 'worker', 'in', 10)], ['pile', cam('close', 'kremer', 'push', -10)]], level=1,
  card={'big': 'CRASH', 'at': 'crash', 'color': 'berry'}, fx='shake')
b('esc2', COMP, "But then kids find videos online that teach them how to solve it. And speedcubing is born.",
  [c('fan2', [-1.6, 0.4], 'type', ['surprised', 'videos', 'cheer', 'born'], prop='tablet', enter=[-6, 0.4]), c('speed', [0.6, 0.2], 'type', ['determined', 'speedcubing'], prop='cube', face=-1)],
  cam('mid', ['fan2', 'speed'], 'orbitR', 10, focus='fan2'), [['videos', cam('close', 'fan2', 'push', 10)], ['speedcubing', cam('close', 'speed', 'in', -10)]], level=2,
  card={'big': 'SPEEDCUBING', 'at': 'speedcubing', 'color': 'mint'})
b('esc3', NEWS, "More than five hundred million cubes sold. The best-selling puzzle toy ever.",
  [c('anchor', [1.6, -0.6], 'talk', ['shock', 'five', 'cheer', 'best-selling'], prop='mic', face=-1), c('fan', [-1.6, -0.6], 'dance', ['present', 'best-selling'], prop='cube:solved')],
  cam('mid', ['anchor', 'fan'], 'in', 10, focus='anchor'), [['five', cam('close', 'anchor', 'push', -10)], ['best-selling', cam('close', 'fan', 'in', 10)]], level=3,
  card={'big': '500 MILLION+', 'at': 'five', 'color': 'lemon'}, fx='flash')
b('payoff', NEWS82, "So the fad that was over? It just took a little break. About twenty years.",
  [c('critic', [1.6, -0.6], 'embarrassed', ['facepalm', 'break', 'cry', 'twenty'], prop='paper', face=-1), c('fan', [-1.6, -0.6], 'wink', ['present', 'twenty'], prop='cube:solved', enter=[-6, -0.6])],
  cam('mid', ['critic', 'fan'], 'in', 10, focus='critic'), [['break', cam('close', 'critic', 'push', -10)], ['twenty', cam('close', 'fan', 'in', 10)]],
  card={'big': 'JUST A BREAK', 'at': 'break', 'color': 'mint'})
outro(NEWS82, [c('fan', [-1.4, -0.6], 'wave', prop='cube:solved'), c('critic', [1.4, -0.6], 'facepalm', prop='paper', face=-1)], ['fan', 'critic'])
make('2026-12-23-t2', {'highlight': ['fad', 'million', 'passe', 'crash', 'speedcubing', 'best-selling', 'break'], 'caps': CAPS + [['twenty years', '20 years']]})

# ---------------- T3: side story – a waiter in a cafe
b('hook', CAFE, "The Rubik's Cube was discovered in a waiter's hands.",
  [c('waiter', [0.2, -2.2], 'type', ['laugh', 'waiter'], prop='cube', face=-1), c('laczi', [-2.2, -2.4], 'surprised', ['point', 'hands'], prop='coffee')],
  cam('mid', ['waiter', 'laczi'], 'in', 10, focus='waiter'), [['hands', cam('close', 'laczi', 'push', 10)]],
  card={'big': 'A WAITER?!', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', BUDAPEST, "In the late nineteen-seventies, the Magic Cube was stuck in Hungary. A closed country that hardly sold anything abroad.",
  [c('fan2', [-1.6, -1.2], 'sad', ['shrug', 'stuck'], prop='cube', enter=[-6, -1.2]), c('official', [1.2, -1.0], 'cross', ['angry', 'closed'], face=-1)],
  cam('mid', ['fan2', 'official'], 'in', 10, focus='official'), [['stuck', cam('close', 'fan2', 'push', 10)], ['closed', cam('close', 'official', 'in', -10)]],
  card={'big': 'STUCK IN HUNGARY', 'at': 'stuck', 'color': 'slate'})
b('mock', CAFE, "Then businessman Tibor Laczi sat in a cafe and saw a waiter twisting a strange cube.",
  [c('laczi', [-2.2, -2.4], 'idle', ['surprised', 'waiter', 'point', 'strange'], prop='coffee'), c('waiter', [0.2, -2.2], 'type', ['laugh', 'strange'], prop='cube', face=-1, enter=[5, -2.2])],
  cam('mid', ['laczi', 'waiter'], 'in', 10, focus='laczi'), [['waiter', cam('close', 'waiter', 'push', -10)], ['strange', cam('close', 'laczi', 'in', 15)]],
  card={'big': 'TIBOR LACZI', 'at': 'Tibor', 'color': 'mint'})
b('esc1', CAFE, "He bought it on the spot. For about one dollar. He couldn't even solve it.",
  [c('laczi', [-2.2, -2.4], 'count', ['present', 'bought', 'confused', 'solve'], prop='money'), c('waiter', [0.2, -2.2], 'present', ['wave', 'bought'], prop='cube', face=-1)],
  cam('mid', ['laczi', 'waiter'], 'orbitR', 10), [['dollar', cam('close', 'laczi', 'push', 10)]], level=1,
  card={'big': '~$1', 'at': 'dollar', 'color': 'lemon'})
b('esc2', FAIR, "He took it to a giant toy fair in Germany. There, a British toy expert, Tom Kremer, picked it up and couldn't put it down.",
  [c('laczi', [-1.2, 0.2], 'pitch', ['present', 'giant', 'cheer', 'down'], prop='cube', enter=[-6, 0.2]), c('kremer', [1.4, 0.4], 'think', ['excited', 'down'], prop='cube', face=-1, enter=[6, 0.4], enterAt='Kremer')],
  cam('wide', ['laczi', 'kremer'], 'in', 10, focus='laczi'), [['Kremer', cam('mid', 'kremer', 'in', -10)], ['down', cam('close', 'kremer', 'push', 0)]], level=2,
  card={'big': 'TOM KREMER', 'sub': 'TOY EXPERT', 'at': 'Tom', 'color': 'mint'})
b('esc3', BUDA_BOARD, "Soon an American toy company ordered one million cubes.",
  [c('ideal', [-5.0, -3.4], 'write', ['cheer', 'million'], prop='contract'), c('official', [-3.6, -2.6], 'shock', ['dizzy', 'million'], face=-1)],
  cam('mid', ['ideal', 'official'], 'in', 20), [['million', cam('close', 'official', 'in', -15)]], level=3,
  card={'big': '1,000,000 CUBES', 'at': 'million', 'color': 'lemon'}, fx='shake')
b('payoff', LOT, "More than five hundred million later, not bad for a one-dollar toy from a waiter.",
  [c('laczi', [-1.2, 0.0], 'proud', ['present', 'million', 'wink', 'waiter'], prop='cube:solved'), c('waiter', [1.2, 0.0], 'shock', ['dance', 'waiter'], prop='coffee', face=-1, enter=[6, 0.0])],
  cam('wide', ['laczi', 'waiter'], 'crane', 0), [['million', cam('mid', 'laczi', 'in', 10)], ['waiter', cam('close', 'waiter', 'push', -10)]],
  card={'big': '500 MILLION+', 'at': 'five', 'color': 'lemon'}, fx='flash')
outro(LOT, [c('laczi', [-1.0, 0.0], 'wave', prop='cube:solved'), c('waiter', [1.0, 0.0], 'wave', prop='cube', face=-1)], ['laczi', 'waiter'])
make('2026-12-24-t3', {'highlight': ['waiter', 'stuck', 'dollar', 'Kremer', 'million'], 'caps': CAPS + [['nineteen-seventies', '1970s'], ['one-dollar', '$1']]})
