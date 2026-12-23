# Generator for Reserve batch 3 (6 normal Shorts, 09.-16.03.2027), 3D "cine" style, vertical, medium 35-50 s. Made 2026-12-23.
# python3 stories/2027-03-reserve3_build.py <jobs root>   -> <root>/<DATE>-1/story.json
import json, sys, os
ROOT = sys.argv[1]

def mk():
    return []
def b(B, part, loc, say, cast, cam, cams=None, card=None, **kw):
    d = {'part': part, 'loc': loc, 'cam': cam, 'cast': cast, 'say': say}
    if cams: d['cams'] = cams
    if card: d['card'] = card
    d.update(kw); B.append(d)
UP = {'cheer': 'proud', 'excited': 'proud', 'dance': 'proud', 'jump': 'proud', 'clap': 'proud', 'wave': 'proud'}
def c(id, at, pose='idle', then=None, **kw):
    hold = bool(kw.get('prop'))
    if hold: pose = UP.get(pose, pose)
    d = {'id': id, 'at': at, 'pose': pose}
    if then: d['then'] = [UP.get(w, w) if hold and i % 2 == 0 else w for i, w in enumerate(then)]
    d.update(kw); return d
def cam(shot, on, move='in', yaw=0, **kw):
    d = {'shot': shot, 'on': on, 'move': move, 'yaw': yaw}
    if shot == 'mid' and isinstance(on, list) and len(on) > 1: kw['dist'] = max(kw.get('dist', 0), 8.0 if len(on) == 2 else 9.5)
    d.update(kw); return d
def clean(cast):
    return {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in cast.items()}
def save(date, slug, B, cast, caps, highlight, extra=None):
    s = {'style': 'cine', 'slug': slug, 'length': 'medium', 'highlight': highlight, 'caps': caps, 'cast': clean(cast), 'beats': B}
    if extra: s.update(extra)
    d = os.path.join(ROOT, date + '-1'); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(date, slug, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')

YEL, RED, BLUE, GREY, MINT, PINK = '#ffd23f', '#e03a3a', '#2f6fd8', '#9a9aa6', '#2fd6a3', '#ff7eb6'

# =====================================================================  1) 09.03. Donkey Kong vs Universal
B = mk()
ARC = {'type': 'diner', 'props': [{'type': 'arcade', 'at': [-3.2, -2.8], 'ry': .3}, {'type': 'arcade', 'at': [3.3, -2.8], 'ry': -.3}, {'type': 'jukebox', 'at': [0, -5]}]}
UNI = {'type': 'startup', 'sign': 'UNIVERSAL', 'board': ['KING KONG', 'IS OURS!']}
NINO = {'type': 'startup', 'sign': 'NINTENDO', 'board': ['OLD', 'PAPERS?'], 'props': [{'type': 'filingCabinet', 'at': [-3.4, -2.2]}, {'type': 'filingCabinet', 'at': [3.4, -2.2]}]}
ARCH = {'type': 'lab', 'board': ['1975', 'COURT'], 'props': [{'type': 'filingCabinet', 'at': [-3.4, -1.8]}, {'type': 'bookStack', 'at': [3.0, -1.6]}]}
CRT = {'type': 'courtroom'}
b(B, 'hook', ARC, "Hollywood sued Nintendo over a gorilla game. And lost.",
  [c('lawyer', [-0.9, -1.0], 'present', ['shock', 'gorilla', 'cheer', 'lost'], prop='contract', face=1),
   c('kid', [1.0, -1.0], 'excited', ['cheer', 'gorilla', 'dance', 'lost'], prop='gamepad', face=-1)],
  cam('mid', ['lawyer', 'kid'], 'in', 12, focus='lawyer', dist=5.5), [['gorilla', cam('close', 'kid', 'push', -10)], ['lost', cam('mid', ['lawyer', 'kid'], 'orbitL', 5)]],
  card={'big': 'SUED!', 'sub': 'OVER A GORILLA', 'at': 0, 'color': 'berry'}, fx='shake')
b(B, 'setup', ARC, "In nineteen eighty-two, Nintendo's arcade hit Donkey Kong had a giant ape throwing barrels.",
  [c('kid', [-0.4, -1.0], 'excited', ['cheer', 'ape', 'wave', 'barrels'], prop='gamepad', face=1, enter=[-7, 0]),
   c('kid2', [1.2, -1.0], 'clap', ['cheer', 'giant', 'dance', 'barrels'], face=-1, enter=[7, 0])],
  cam('mid', ['kid', 'kid2'], 'push', -12, focus='kid', dist=5.5), [['ape', cam('low', ['kid', 'kid2'], 'rise', 8)]],
  card={'big': '1982', 'sub': 'DONKEY KONG', 'at': 'nineteen', 'color': 'lemon'})
b(B, 'mock', UNI, "But Universal, the big movie studio, yelled: that's our King Kong! Stop it!",
  [c('ubig', [-1.0, -1.4], 'angry', ['point', 'yelled', 'slam', 'stop'], prop='contract', face=1, enter=[-7, 0]),
   c('nin', [1.0, -1.4], 'nervous', ['shock', 'King', 'scared', 'stop'], face=-1)],
  cam('mid', ['ubig', 'nin'], 'in', 14, focus='ubig', dist=5), [['King', cam('close', 'ubig', 'push', 10)], ['stop', cam('close', 'nin', 'in', -10)]],
  card={'big': 'STOP IT!', 'sub': "THAT'S OUR KING KONG", 'at': 'King', 'color': 'berry'}, fx='shake')
b(B, 'esc1', NINO, "Nintendo's lawyers didn't panic. They dug through old court papers.",
  [c('lawyer', [-0.8, -1.6], 'think', ['write', 'dug', 'count', 'papers'], prop='paper', face=1, enter=[-7, 0]),
   c('nin', [0.9, -1.6], 'point', ['think', 'panic', 'present', 'papers'], prop='paper', face=-1, move=[['dug', [0.5, -1.2]]])],
  cam('mid', ['lawyer', 'nin'], 'orbitR', 10, focus='lawyer', dist=5), [['dug', cam('close', 'lawyer', 'push', 12)]],
  card={'big': 'OLD PAPERS', 'at': 'dug', 'color': 'slate'}, level=1)
b(B, 'esc2', ARCH, "And bingo! In nineteen seventy-five, Universal itself told a court that King Kong's story was free for everyone.",
  [c('lawyer', [-0.8, -1.4], 'present', ['shock', 'bingo', 'cheer', 'free'], prop='paper', face=1),
   c('nin', [0.9, -1.4], 'surprised', ['cheer', 'bingo', 'clap', 'everyone'], face=-1, enter=[7, 0])],
  cam('mid', ['lawyer', 'nin'], 'in', -12, focus='lawyer', dist=5), [['nineteen', cam('close', 'lawyer', 'push', 10)], ['free', cam('mid', ['lawyer', 'nin'], 'orbitL', 8)]],
  card={'big': '1975', 'sub': 'KING KONG = FREE TO USE', 'at': 'nineteen', 'color': 'lemon'}, level=2)
b(B, 'esc3', CRT, "In December nineteen eighty-three, the judge sided with Nintendo. Universal even had to pay about one point eight million dollars.",
  [c('judge', [0.0, -3.4], 'slam', ['point', 'sided', 'cross', 'dollars'], face=1),
   c('ubig', [-1.8, -1.2], 'sad', ['facepalm', 'Universal', 'cry', 'dollars'], prop='money', face=1),
   c('lawyer', [1.8, -1.2], 'cheer', ['dance', 'sided', 'clap', 'dollars'], face=-1)],
  cam('mid', ['judge', 'ubig', 'lawyer'], 'in', 10, focus='judge', dist=7), [['Universal', cam('close', 'ubig', 'push', -10)], ['million', cam('mid', ['ubig', 'lawyer'], 'orbitR', 6)]],
  card={'big': '$1.8 MILLION', 'sub': 'UNIVERSAL PAID NINTENDO', 'at': 'one', 'color': 'mint'}, level=3, fx='shake')
b(B, 'payoff', ARC, "Hollywood chased the gorilla. The gorilla won.",
  [c('kid', [-0.9, -1.0], 'cheer', ['dance', 'chased', 'wave', 'won'], prop='gamepad', face=1),
   c('ubig', [1.1, -1.0], 'fall', ['cry', 'chased', 'facepalm', 'won'], prop='contract', face=-1)],
  cam('mid', ['kid', 'ubig'], 'in', 10, focus='kid', dist=5.5), [['gorilla', cam('close', 'ubig', 'push', -10)]],
  card={'big': 'GORILLA WINS', 'at': 'gorilla', 'color': 'lemon'}, level=3)
b(B, 'outro', ARC, "", [c('kid', [-0.9, -1.0], 'wave', prop='gamepad', face=1), c('ubig', [1.1, -1.0], 'facepalm', face=-1)],
  cam('full', ['kid', 'ubig'], 'out', 0, dist=7), endcard='NEW TRUE STORY TOMORROW')
CAST = {
 'lawyer': {'preset': 'lawyer1', 'jacket': '#2f6fd8', 'tie': '#ffd23f'},
 'kid': {'preset': 'gamer1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#2fd6a3'},
 'ubig': {'preset': 'ceo1', 'jacket': '#3a3356', 'tie': '#e03a3a', 'hairStyle': 'slick', 'build': 'round'},
 'nin': {'preset': 'founder1', 'jacket': '#e03a3a'},
 'judge': {'preset': 'judge1'},
}
save('2027-03-09', 'donkey_kong_universal', B, CAST,
     [['nineteen eighty-two', '1982'], ['nineteen seventy-five', '1975'], ['December nineteen eighty-three', 'DEC 1983'], ['one point eight million dollars', '$1.8 MILLION']],
     ['gorilla', 'King Kong', 'Universal', 'lost', 'bingo', 'free', 'one point eight million', 'won'])

# =====================================================================  2) 11.03. Sonic movie redesign
B = mk()
PARK = {'type': 'park', 'props': [{'type': 'balloons', 'at': [3.4, -3]}, {'type': 'flowerBed', 'at': [-3.4, -3]}]}
TRAIL = {'type': 'newsroom', 'screen': 'SONIC\nTRAILER', 'sign': 'MOVIE NEWS'}
STUDIO = {'type': 'startup', 'sign': 'MOVIE STUDIO', 'board': ['CHANGE', 'SONIC']}
LAB = {'type': 'lab', 'board': ['NEW', 'SONIC'], 'props': [{'type': 'easel', 'at': [-3.2, -1.8]}, {'type': 'easel', 'at': [3.2, -1.8], 'ry': -.3}]}
NEWS2 = {'type': 'newsroom', 'screen': 'NEW SONIC\nFANS LOVE IT', 'sign': 'MOVIE NEWS'}
PREM = {'type': 'concert', 'screen': 'SONIC\nIN CINEMAS'}
b(B, 'hook', PARK, "Fans hated Sonic's face so much, the movie got delayed.",
  [c('fanA', [-0.9, -1.0], 'scared', ['shock', 'hated', 'facepalm', 'delayed'], prop='hedgetoy:ugly', face=1),
   c('fanB', [1.0, -1.0], 'surprised', ['disgust', 'hated', 'cry', 'delayed'], face=-1)],
  cam('mid', ['fanA', 'fanB'], 'in', 12, focus='fanA', dist=5.5), [['face', cam('close', 'fanA', 'push', -8)], ['delayed', cam('mid', ['fanA', 'fanB'], 'orbitL', 6)]],
  card={'big': 'TOO SCARY?!', 'sub': 'SONIC MOVIE', 'at': 0, 'color': 'berry'}, fx='shake')
b(B, 'setup', TRAIL, "In April twenty-nineteen, the first trailer for the Sonic movie came out. Sonic looked strange, almost like a person.",
  [c('anchor', [-0.4, -1.6], 'present', ['point', 'trailer', 'shock', 'person'], prop='hedgetoy:ugly', face=1, enter=[-7, 0])],
  cam('mid', 'anchor', 'push', 10, focus='anchor', dist=5), [['strange', cam('close', 'anchor', 'push', -12)]],
  card={'big': 'APRIL 2019', 'sub': 'FIRST TRAILER', 'at': 'April', 'color': 'lemon'})
b(B, 'mock', PARK, "Fans everywhere laughed and made jokes online.",
  [c('fanA', [-1.0, -1.0], 'laugh', ['phone', 'laughed', 'laugh', 'online'], prop='phone', face=1, enter=[-7, 0]),
   c('fanB', [1.0, -1.0], 'laugh', ['point', 'laughed', 'dance', 'online'], face=-1, enter=[7, 0])],
  cam('mid', ['fanA', 'fanB'], 'orbitR', 12, focus='fanA', dist=5), [['jokes', cam('close', 'fanA', 'push', 10)]],
  card={'big': 'LOL!', 'sub': 'FANS WERE NOT HAPPY', 'at': 'laughed', 'color': 'berry'}, fx='shake')
b(B, 'esc1', STUDIO, "The director, Jeff Fowler, listened. He promised to change Sonic.",
  [c('fowler', [-0.8, -1.6], 'present', ['type', 'listened', 'thumbs', 'change'], prop='hedgetoy:ugly', face=1, enter=[-7, 0]),
   c('exec', [0.9, -1.6], 'nervous', ['think', 'director', 'shrug', 'change'], face=-1)],
  cam('mid', ['fowler', 'exec'], 'in', 10, focus='fowler', dist=5), [['promised', cam('close', 'fowler', 'push', 12)]],
  card={'big': "WE'LL FIX IT", 'at': 'promised', 'color': 'mint'}, level=1)
b(B, 'esc2', LAB, "That meant redrawing Sonic for the whole movie. So it came out three months later: in February instead of November.",
  [c('artist', [-0.9, -1.4], 'write', ['type', 'redrawing', 'cheer', 'November'], prop='pen', face=1, enter=[-7, 0]),
   c('fowler', [1.0, -1.4], 'present', ['point', 'whole', 'thumbs', 'February'], prop='hedgetoy', face=-1)],
  cam('mid', ['artist', 'fowler'], 'in', -12, focus='artist', dist=5), [['three', cam('close', 'fowler', 'push', 10)], ['February', cam('mid', ['artist', 'fowler'], 'orbitL', 6)]],
  card={'big': '3 MONTHS', 'sub': 'NOVEMBER TO FEBRUARY', 'at': 'three', 'color': 'lemon'}, level=2)
b(B, 'esc3', NEWS2, "Here's the crazy part: the new Sonic had big eyes and a cute look, and fans loved him.",
  [c('anchor', [-0.9, -1.6], 'cheer', ['present', 'crazy', 'wave', 'loved'], prop='hedgetoy', face=1),
   c('fanA', [0.9, -1.6], 'excited', ['cheer', 'eyes', 'dance', 'loved'], face=-1, enter=[7, 0])],
  cam('mid', ['anchor', 'fanA'], 'in', 10, focus='anchor', dist=5), [['eyes', cam('close', 'anchor', 'push', -10)], ['loved', cam('mid', ['anchor', 'fanA'], 'orbitR', 6)]],
  card={'big': 'FANS LOVE IT', 'at': 'loved', 'color': 'mint'}, level=3)
b(B, 'payoff', PREM, "The movie made over three hundred million dollars. Sonic ran away with it.",
  [c('fowler', [-1.0, -1.2], 'cheer', ['dance', 'made', 'wave', 'it'], prop='hedgetoy', face=1, enter=[-7, 0], run=True),
   c('fanA', [1.0, -1.2], 'dance', ['cheer', 'million', 'clap', 'it'], face=-1)],
  cam('mid', ['fowler', 'fanA'], 'in', 10, focus='fowler', dist=5.5), [['ran', cam('wide', ['fowler', 'fanA'], 'crane', 0)]],
  card={'big': '$300 MILLION', 'at': 'three', 'color': 'lemon'}, level=3, fx='flash')
b(B, 'outro', PARK, "", [c('fanA', [-0.9, -1.0], 'wave', prop='hedgetoy', face=1), c('fanB', [1.0, -1.0], 'cheer', face=-1)],
  cam('full', ['fanA', 'fanB'], 'out', 0, dist=7), endcard='NEW TRUE STORY TOMORROW')
CAST = {
 'fanA': {'preset': 'student1', 'shirt': '#2f6fd8'},
 'fanB': {'preset': 'gamer2', 'shirt': '#ff4f7b'},
 'anchor': {'preset': 'reporter1', 'jacket': '#6b4de6'},
 'fowler': {'preset': 'coder1', 'shirt': '#2fd6a3'},
 'exec': {'preset': 'ceo1', 'jacket': '#3a3356', 'tie': '#ffd23f'},
 'artist': {'preset': 'artist2', 'dress': '#ff8a3d'},
}
save('2027-03-11', 'sonic_movie_redesign', B, CAST,
     [['twenty-nineteen', '2019'], ['three months', '3 MONTHS'], ['three hundred million dollars', '$300 MILLION']],
     ['Sonic', 'hated', 'delayed', 'promised', 'three months', 'loved', 'three hundred million', 'ran'])

# =====================================================================  3) 12.03. Pokemon nearly bankrupt Game Freak
B = mk()
FOREST = {'type': 'park', 'props': [{'type': 'mushroom', 'at': [-3.2, -2.4]}, {'type': 'log', 'at': [3.2, -2.2]}, {'type': 'flowerBed', 'at': [0, -4]}]}
GF = {'type': 'startup', 'sign': 'GAME FREAK', 'board': ['6 YEARS', '?!']}
GFN = {'type': 'startup', 'sign': 'GAME FREAK', 'board': ['NO MONEY', ':(']}
SHOP = {'type': 'supermarket', 'sign': 'GAME SHOP', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.6]}, {'type': 'cardboardBox', 'at': [2.8, -1.6]}]}
STAD = {'type': 'stadium', 'score': 'POKEMON'}
b(B, 'hook', GFN, "This game almost bankrupted its makers. Now everyone plays it.",
  [c('tajiri', [-0.9, -1.4], 'sad', ['present', 'bankrupted', 'cheer', 'plays'], prop='handheld', face=1),
   c('kid', [1.0, -1.4], 'excited', ['cheer', 'bankrupted', 'dance', 'plays'], prop='handheld', face=-1, enter=[7, 0])],
  cam('mid', ['tajiri', 'kid'], 'in', 12, focus='tajiri', dist=5), [['bankrupted', cam('close', 'tajiri', 'push', -10)], ['plays', cam('mid', ['tajiri', 'kid'], 'orbitL', 6)]],
  card={'big': 'POKEMON', 'sub': 'ALMOST WENT BROKE', 'at': 0, 'color': 'lemon'}, fx='shake')
b(B, 'setup', FOREST, "Satoshi Tajiri loved catching bugs as a kid. His friends even called him Dr. Bug.",
  [c('tajiri', [-0.6, -1.0], 'excited', ['point', 'catching', 'laugh', 'Dr'], face=1, enter=[-7, 0]),
   c('pal', [1.0, -1.0], 'laugh', ['wave', 'friends', 'clap', 'Dr'], face=-1)],
  cam('mid', ['tajiri', 'pal'], 'push', 10, focus='tajiri', dist=5), [['bugs', cam('close', 'tajiri', 'push', -10)]],
  card={'big': 'DR. BUG', 'at': 'Dr', 'color': 'mint'})
b(B, 'esc1', GF, "He dreamed up a game about catching creatures. Making it took nearly six years, and the money almost ran out.",
  [c('tajiri', [-0.8, -1.6], 'type', ['think', 'creatures', 'count', 'out'], prop='handheld', face=1),
   c('pal', [0.9, -1.6], 'count', ['sad', 'six', 'shrug', 'out'], prop='money', face=-1, enter=[7, 0])],
  cam('mid', ['tajiri', 'pal'], 'orbitR', 10, focus='tajiri', dist=5), [['six', cam('close', 'pal', 'push', -10)]],
  card={'big': '6 YEARS', 'sub': 'MONEY RUNNING OUT', 'at': 'six', 'color': 'slate'}, level=1)
b(B, 'esc2', GFN, "Pay came late, and five workers quit. Tajiri took no salary at all.",
  [c('tajiri', [-0.8, -1.4], 'sad', ['facepalm', 'late', 'shrug', 'salary'], face=1),
   c('pal', [0.9, -1.4], 'wave', ['angry', 'quit', 'run', 'salary'], face=-1, move=[['quit', [4.5, -1.4]]])],
  cam('mid', ['tajiri', 'pal'], 'in', -10, focus='tajiri', dist=5), [['quit', cam('wide', ['tajiri', 'pal'], 'out', 0)]],
  card={'big': 'NO SALARY', 'sub': '5 WORKERS QUIT', 'at': 'five', 'color': 'berry'}, level=2, fx='shake')
b(B, 'esc3', SHOP, "In nineteen ninety-six it finally came out, but sold slowly. Then a contest for a secret creature, Mew, got over seventy-eight thousand entries.",
  [c('kid', [-0.9, -1.4], 'excited', ['point', 'slowly', 'cheer', 'entries'], prop='handheld', face=1),
   c('tajiri', [0.9, -1.4], 'surprised', ['shrug', 'slowly', 'jump', 'entries'], prop='paper', face=-1, enter=[7, 0])],
  cam('mid', ['kid', 'tajiri'], 'in', 12, focus='kid', dist=5), [['Mew', cam('close', 'tajiri', 'push', -10)], ['entries', cam('mid', ['kid', 'tajiri'], 'orbitL', 6)]],
  card={'big': '78,000+', 'sub': 'ENTRIES FOR MEW', 'at': 'seventy-eight', 'color': 'lemon'}, level=3)
b(B, 'payoff', STAD, "Today hundreds of millions of games have sold. Not bad for Dr. Bug.",
  [c('tajiri', [-1.0, -1.2], 'cheer', ['dance', 'millions', 'proud', 'Bug'], prop='handheld', face=1),
   c('kid', [1.0, -1.2], 'dance', ['cheer', 'sold', 'clap', 'Bug'], prop='handheld', face=-1)],
  cam('mid', ['tajiri', 'kid'], 'in', 10, focus='tajiri', dist=5.5), [['Bug', cam('wide', ['tajiri', 'kid'], 'crane', 0)]],
  card={'big': 'HUNDREDS OF MILLIONS', 'at': 'hundreds', 'color': 'lemon'}, level=3, fx='flash')
b(B, 'outro', GFN, "", [c('tajiri', [-0.9, -1.4], 'wave', prop='handheld', face=1), c('kid', [1.0, -1.4], 'cheer', prop='handheld', face=-1)],
  cam('full', ['tajiri', 'kid'], 'out', 0, dist=7), endcard='NEW TRUE STORY TOMORROW')
CAST = {
 'tajiri': {'preset': 'founder1', 'shirt': '#ff8a3d', 'hairStyle': 'spiky', 'glasses': False},
 'pal': {'preset': 'coder2', 'shirt': '#6b4de6'},
 'kid': {'preset': 'gamer1', 'shirt': '#ffd23f'},
}
save('2027-03-12', 'pokemon_almost_broke', B, CAST,
     [['six years', '6 YEARS'], ['nineteen ninety-six', '1996'], ['seventy-eight thousand', '78,000']],
     ['bankrupted', 'Dr. Bug', 'six years', 'quit', 'Mew', 'seventy-eight thousand', 'hundreds of millions'])

# =====================================================================  4) 13.03. Mickey Mortimer
B = mk()
STAT = {'type': 'station', 'props': [{'type': 'bookStack', 'at': [3.2, -1.8]}]}
TRAIN = {'type': 'station', 'night': True}
HOME2 = {'type': 'living', 'tv': False, 'wall': '#e8dcc0', 'props': [{'type': 'armchair', 'at': [-4.6, -5.4]}, {'type': 'lampFloor', 'at': [2.4, -5.0]}]}
DSTUDIO = {'type': 'startup', 'sign': 'STUDIO', 'board': ['MICKEY', 'MOUSE']}
CINEMA = {'type': 'concert', 'screen': 'STEAMBOAT\nWILLIE'}
COMIC = {'type': 'town', 'sign': 'COMICS', 'window': 'MINNIE\nAND UNCLE'}
b(B, 'hook', STAT, "Mickey Mouse was almost named Mortimer. Seriously.",
  [c('walt', [-0.9, -1.0], 'present', ['point', 'Mickey', 'smug', 'Seriously'], prop='mouse', face=1),
   c('lillian', [1.0, -1.0], 'disgust', ['shock', 'Mickey', 'cross', 'Seriously'], face=-1)],
  cam('mid', ['walt', 'lillian'], 'in', 12, focus='walt', dist=5.5), [['Mortimer', cam('close', 'lillian', 'push', -10)], ['Seriously', cam('mid', ['walt', 'lillian'], 'orbitL', 6)]],
  card={'big': 'MORTIMER?!', 'sub': 'MICKEY MOUSE', 'at': 0, 'color': 'lemon'}, fx='shake')
b(B, 'setup', TRAIN, "In nineteen twenty-eight, Walt Disney lost his star, Oswald the Lucky Rabbit. Legend says he sketched a new mouse on the train home.",
  [c('walt', [-0.6, -1.2], 'write', ['think', 'lost', 'write', 'train'], prop='mouse:sketch', face=1, enter=[-7, 0])],
  cam('mid', 'walt', 'push', 12, focus='walt', dist=5), [['Oswald', cam('close', 'walt', 'push', -10)], ['train', cam('wide', 'walt', 'crane', 0)]],
  card={'big': '1928', 'sub': 'A NEW MOUSE', 'at': 'nineteen', 'color': 'mint'})
b(B, 'mock', HOME2, "He called the mouse Mortimer. But his wife, Lillian, hated that name. For a mouse, she said, it sounded horrible.",
  [c('walt', [-1.0, -3.0], 'present', ['proud', 'Mortimer', 'nervous', 'horrible'], prop='mouse:sketch', face=1),
   c('lillian', [0.8, -3.0], 'cross', ['disgust', 'hated', 'angry', 'horrible'], face=-1, enter=[5, -2])],
  cam('mid', ['walt', 'lillian'], 'in', 20, focus='lillian', dist=5), [['hated', cam('close', 'lillian', 'push', -15)], ['horrible', cam('close', 'walt', 'in', 12)]],
  card={'big': 'HORRIBLE!', 'sub': 'LILLIAN DISLIKED IT', 'at': 'horrible', 'color': 'berry'}, fx='shake')
b(B, 'esc1', HOME2, "So Walt asked: what about Mickey? And she said, that sounds much better!",
  [c('walt', [-1.0, -3.0], 'point', ['think', 'Mickey', 'cheer', 'better'], prop='mouse:sketch', face=1),
   c('lillian', [0.8, -3.0], 'smug', ['think', 'Mickey', 'clap', 'better'], face=-1)],
  cam('mid', ['walt', 'lillian'], 'orbitR', 20, focus='walt', dist=5), [['better', cam('close', 'lillian', 'push', -12)]],
  card={'big': 'MICKEY!', 'at': 'Mickey', 'color': 'lemon'}, level=1)
b(B, 'esc2', CINEMA, "In November nineteen twenty-eight, the cartoon Steamboat Willie hit theaters in New York. Mickey Mouse was on his way.",
  [c('walt', [-1.0, -1.2], 'cheer', ['dance', 'November', 'wave', 'way'], prop='mouse', face=1, enter=[-7, 0]),
   c('fan', [1.0, -1.2], 'clap', ['cheer', 'Steamboat', 'dance', 'way'], face=-1, enter=[7, 0])],
  cam('mid', ['walt', 'fan'], 'in', 10, focus='walt', dist=5.5), [['theaters', cam('wide', ['walt', 'fan'], 'crane', 0)]],
  card={'big': 'NOV 1928', 'sub': 'STEAMBOAT WILLIE', 'at': 'November', 'color': 'lemon'}, level=2)
b(B, 'esc3', COMIC, "And Mortimer? He finally got a job: as Minnie Mouse's uncle.",
  [c('uncle', [-0.8, -1.0], 'wave', ['proud', 'Mortimer', 'point', 'uncle'], prop='mouse:#8a6a40', face=1, enter=[-7, 0]),
   c('fan', [1.0, -1.0], 'laugh', ['point', 'job', 'clap', 'uncle'], face=-1)],
  cam('mid', ['uncle', 'fan'], 'in', 10, focus='uncle', dist=5), [['job', cam('close', 'uncle', 'push', -10)]],
  card={'big': 'UNCLE MORTIMER', 'at': 'Mortimer', 'color': 'mint'}, level=3)
b(B, 'payoff', HOME2, "One wife's opinion saved the world from Mortimer Mouse.",
  [c('walt', [-1.0, -3.0], 'wave', ['shrug', 'wife', 'proud', 'Mouse'], prop='mouse', face=1),
   c('lillian', [0.8, -3.0], 'proud', ['smug', 'wife', 'cheer', 'Mouse'], face=-1)],
  cam('mid', ['walt', 'lillian'], 'in', 20, focus='lillian', dist=5), [['Mortimer', cam('close', 'lillian', 'push', -12)]],
  card={'big': 'PHEW!', 'at': 'Mortimer', 'color': 'lemon'}, level=3)
b(B, 'outro', HOME2, "", [c('walt', [-1.0, -3.0], 'wave', prop='mouse', face=1), c('lillian', [0.8, -3.0], 'cheer', face=-1)],
  cam('mid', ['walt', 'lillian'], 'out', 20, dist=6), endcard='NEW TRUE STORY TOMORROW')
CAST = {
 'walt': {'preset': 'artist1', 'hairStyle': 'slick', 'hair': '#3b2416', 'mustache': True, 'shirt': '#c8352b', 'beard': False, 'earrings': False, 'lashes': False},
 'lillian': {'preset': 'artist2', 'dress': '#2fd6a3'},
 'fan': {'preset': 'student2', 'shirt': '#ffd23f'},
 'uncle': {'preset': 'grandpa1', 'jacket': '#6b4de6'},
}
save('2027-03-13', 'mickey_mortimer_name', B, CAST,
     [['nineteen twenty-eight', '1928'], ['November nineteen twenty-eight', 'NOV 1928']],
     ['Mortimer', 'Lillian', 'hated', 'horrible', 'Mickey', 'Steamboat', 'uncle', 'wife'])

# =====================================================================  5) 15.03. Smash Bros secret prototype
B = mk()
GAR = {'type': 'garage', 'night': True, 'props': [{'type': 'workbench', 'at': [-2.4, -1.6]}, {'type': 'cardboardBox', 'at': [2.4, -1.4]}]}
OFFC = {'type': 'startup', 'sign': 'GAME STUDIO', 'board': ['FIGHT', 'GAME']}
SHOWR = {'type': 'startup', 'sign': 'NINTENDO', 'board': ['DRAGON KING', 'FIGHT GAME']}
SHOWR2 = {'type': 'startup', 'sign': 'NINTENDO', 'board': ['MARIO + DK', 'SAMUS + FOX']}
SHELF = {'type': 'supermarket', 'sign': 'GAME SHOP', 'props': [{'type': 'gameBoxStack', 'at': [-2.8, -1.6]}, {'type': 'gameBoxStack', 'at': [2.8, -1.6]}]}
b(B, 'hook', GAR, "He secretly built a game where Mario fights everyone.",
  [c('sakurai', [-0.9, -1.2], 'type', ['present', 'secretly', 'cheer', 'everyone'], prop='laptop', face=1),
   c('iwata', [1.0, -1.2], 'excited', ['point', 'secretly', 'dance', 'everyone'], prop='gamepad', face=-1)],
  cam('mid', ['sakurai', 'iwata'], 'in', 12, focus='sakurai', dist=5), [['Mario', cam('close', 'iwata', 'push', -10)], ['everyone', cam('mid', ['sakurai', 'iwata'], 'orbitL', 6)]],
  card={'big': 'SECRET!', 'sub': 'MARIO FIGHTS EVERYONE', 'at': 0, 'color': 'berry'}, fx='shake')
b(B, 'setup', OFFC, "In nineteen ninety-seven, game designer Masahiro Sakurai made a fighting game prototype. And he didn't ask Nintendo first.",
  [c('sakurai', [-0.7, -1.6], 'write', ['think', 'designer', 'nervous', 'first'], prop='paper', face=1, enter=[-7, 0]),
   c('boss', [1.0, -1.6], 'cross', ['suspicious', 'prototype', 'think', 'first'], face=-1)],
  cam('mid', ['sakurai', 'boss'], 'push', 10, focus='sakurai', dist=5), [['prototype', cam('close', 'sakurai', 'push', -10)]],
  card={'big': '1997', 'sub': 'NO PERMISSION ASKED', 'at': 'nineteen', 'color': 'lemon'})
b(B, 'esc1', GAR, "His friend Satoru Iwata helped, programming on weekends. Together they built it with made-up fighters first.",
  [c('iwata', [-0.9, -1.2], 'type', ['think', 'programming', 'dance', 'first'], prop='laptop', face=1, enter=[-7, 0]),
   c('sakurai', [1.0, -1.2], 'point', ['present', 'weekends', 'think', 'first'], prop='paper', face=-1)],
  cam('mid', ['iwata', 'sakurai'], 'orbitR', 10, focus='iwata', dist=5), [['weekends', cam('close', 'iwata', 'push', 12)]],
  card={'big': 'WEEKENDS', 'sub': 'SECRET TEAMWORK', 'at': 'weekends', 'color': 'slate'}, level=1)
b(B, 'mock', OFFC, "But it felt flat. Sakurai wanted Nintendo's own heroes. Some people worried Mario and Link shouldn't fight each other.",
  [c('sakurai', [-0.9, -1.6], 'pitch', ['point', 'heroes', 'nervous', 'fight'], prop='gamepad', face=1),
   c('boss', [1.0, -1.6], 'shock', ['cross', 'worried', 'angry', 'fight'], face=-1)],
  cam('mid', ['sakurai', 'boss'], 'in', 12, focus='sakurai', dist=5), [['worried', cam('close', 'boss', 'push', -10)]],
  card={'big': 'MARIO VS LINK?!', 'at': 'Mario', 'color': 'berry'}, level=2, fx='shake')
b(B, 'esc2', SHOWR2, "The prototype starred Mario, Donkey Kong, Samus and Fox. At the end of nineteen ninety-seven, he showed it to Nintendo.",
  [c('sakurai', [-0.9, -1.6], 'present', ['point', 'starred', 'nervous', 'Nintendo'], prop='laptop', face=1),
   c('boss', [1.0, -1.6], 'surprised', ['think', 'Samus', 'surprised', 'Nintendo'], face=-1)],
  cam('mid', ['sakurai', 'boss'], 'orbitL', 12, focus='sakurai', dist=5), [['Nintendo', cam('close', 'boss', 'push', -10)]],
  card={'big': 'MARIO + DK + SAMUS + FOX', 'at': 'Mario', 'color': 'lemon'}, level=2)
b(B, 'esc3', SHOWR, "And they said yes! In January nineteen ninety-nine, Super Smash Bros. came out, and sold over five million copies.",
  [c('boss', [-0.9, -1.6], 'cheer', ['clap', 'yes', 'dance', 'copies'], face=1),
   c('sakurai', [1.0, -1.6], 'dance', ['cheer', 'yes', 'wave', 'copies'], prop='gamepad', face=-1)],
  cam('mid', ['boss', 'sakurai'], 'in', 10, focus='boss', dist=5), [['five', cam('close', 'sakurai', 'push', -10)]],
  card={'big': '5 MILLION', 'sub': 'COPIES SOLD', 'at': 'five', 'color': 'mint'}, level=3, fx='flash')
b(B, 'payoff', SHELF, "Mario's first big brawl began as a secret.",
  [c('sakurai', [-0.9, -1.2], 'cheer', ['dance', 'brawl', 'proud', 'secret'], prop='gamepad', face=1),
   c('iwata', [1.0, -1.2], 'proud', ['cheer', 'brawl', 'wink', 'secret'], prop='gamepad', face=-1, enter=[7, 0])],
  cam('mid', ['sakurai', 'iwata'], 'in', 10, focus='sakurai', dist=5.5), [['secret', cam('close', 'iwata', 'push', -10)]],
  card={'big': 'IT WAS A SECRET', 'at': 'secret', 'color': 'lemon'}, level=3)
b(B, 'outro', SHELF, "", [c('sakurai', [-0.9, -1.2], 'wave', prop='gamepad', face=1), c('iwata', [1.0, -1.2], 'wink', face=-1)],
  cam('full', ['sakurai', 'iwata'], 'out', 0, dist=7), endcard='NEW TRUE STORY TOMORROW')
CAST = {
 'sakurai': {'preset': 'gamer1', 'shirt': '#2f6fd8', 'hairStyle': 'swoop', 'glasses': False},
 'iwata': {'preset': 'coder1', 'shirt': '#e03a3a', 'hairStyle': 'bald', 'glasses': True},
 'boss': {'preset': 'ceo1', 'jacket': '#3a3356', 'tie': '#ff8a3d'},
}
save('2027-03-15', 'smash_bros_secret_prototype', B, CAST,
     [['nineteen ninety-seven', '1997'], ['nineteen ninety-nine', '1999'], ['five million', '5 MILLION']],
     ['secretly', 'prototype', 'weekends', 'Mario', 'Samus', 'yes', 'five million', 'secret'])

# =====================================================================  6) 16.03. Fortnite Battle Royale free
B = mk()
EPIC = {'type': 'startup', 'sign': 'EPIC GAMES', 'board': ['SAVE THE', 'WORLD']}
EPIC2 = {'type': 'startup', 'sign': 'EPIC GAMES', 'board': ['2', 'MONTHS']}
EPIC3 = {'type': 'startup', 'sign': 'EPIC GAMES', 'board': ['FREE?', 'FREE!']}
LAUNCH = {'type': 'concert', 'screen': 'BATTLE\nROYALE'}
ARENA = {'type': 'stadium', 'score': '10 MILLION'}
b(B, 'hook', EPIC2, "Fortnite's most famous mode was built in two months.",
  [c('dev', [-0.9, -1.4], 'type', ['present', 'famous', 'cheer', 'months'], prop='laptop', face=1),
   c('dev2', [1.0, -1.4], 'excited', ['point', 'famous', 'dance', 'months'], prop='gamepad', face=-1)],
  cam('mid', ['dev', 'dev2'], 'in', 12, focus='dev', dist=5), [['built', cam('close', 'dev', 'push', -10)], ['months', cam('mid', ['dev', 'dev2'], 'orbitL', 6)]],
  card={'big': '2 MONTHS', 'sub': 'THAT FAST?!', 'at': 0, 'color': 'lemon'}, fx='shake')
b(B, 'setup', EPIC, "In July twenty-seventeen, Epic Games released Fortnite: Save the World. It was a forty-dollar game about fighting monsters.",
  [c('dev', [-0.7, -1.6], 'present', ['point', 'released', 'proud', 'monsters'], prop='gamepad', face=1, enter=[-7, 0]),
   c('boss', [1.0, -1.6], 'count', ['think', 'forty', 'smug', 'monsters'], prop='money', face=-1)],
  cam('mid', ['dev', 'boss'], 'push', 10, focus='dev', dist=5), [['forty', cam('close', 'boss', 'push', -10)]],
  card={'big': '$40', 'sub': 'SAVE THE WORLD', 'at': 'forty', 'color': 'mint'})
b(B, 'esc1', EPIC2, "Then a team started a last-player-standing mode called Battle Royale. They finished it in about two months.",
  [c('dev', [-0.9, -1.4], 'type', ['think', 'started', 'cheer', 'months'], prop='laptop', face=1),
   c('dev2', [1.0, -1.4], 'type', ['point', 'mode', 'dance', 'months'], prop='laptop', face=-1, enter=[7, 0])],
  cam('mid', ['dev', 'dev2'], 'orbitR', 10, focus='dev', dist=5), [['Battle', cam('close', 'dev2', 'push', -10)]],
  card={'big': 'LAST ONE STANDING', 'at': 'last', 'color': 'slate'}, level=1)
b(B, 'esc2', EPIC3, "At first, it was meant to stay inside the paid game. But two weeks before launch, Epic made it free for everyone.",
  [c('boss', [-0.9, -1.6], 'slam', ['think', 'paid', 'point', 'everyone'], prop='money', face=1),
   c('dev', [1.0, -1.6], 'cheer', ['surprised', 'paid', 'dance', 'everyone'], face=-1, enter=[7, 0])],
  cam('mid', ['boss', 'dev'], 'in', 12, focus='boss', dist=5), [['free', cam('close', 'dev', 'push', -10)]],
  card={'big': 'FREE!', 'sub': '2 WEEKS BEFORE LAUNCH', 'at': 'free', 'color': 'mint'}, level=2, fx='flash')
b(B, 'esc3', LAUNCH, "It launched on September twenty-sixth, twenty-seventeen. Within two weeks, over ten million people had jumped in.",
  [c('dev', [-0.9, -1.2], 'cheer', ['dance', 'launched', 'wave', 'jumped'], prop='gamepad', face=1),
   c('player', [1.0, -1.2], 'jump', ['cheer', 'weeks', 'dance', 'jumped'], prop='gamepad', face=-1, enter=[7, 0], run=True)],
  cam('mid', ['dev', 'player'], 'in', 10, focus='dev', dist=5.5), [['ten', cam('wide', ['dev', 'player'], 'crane', 0)]],
  card={'big': '10 MILLION', 'sub': 'PLAYERS IN 2 WEEKS', 'at': 'ten', 'color': 'lemon'}, level=3)
b(B, 'payoff', ARENA, "By June twenty-eighteen, over one hundred twenty-five million people had played. Two months of work, one giant crowd.",
  [c('dev', [-1.0, -1.2], 'cheer', ['dance', 'hundred', 'proud', 'crowd'], prop='laptop', face=1),
   c('dev2', [1.0, -1.2], 'dance', ['cheer', 'players', 'clap', 'crowd'], prop='gamepad', face=-1)],
  cam('mid', ['dev', 'dev2'], 'in', 10, focus='dev', dist=5.5), [['crowd', cam('wide', ['dev', 'dev2'], 'crane', 0)]],
  card={'big': '125 MILLION', 'sub': 'PLAYERS BY JUNE 2018', 'at': 'hundred', 'color': 'lemon'}, level=3, fx='flash')
b(B, 'outro', ARENA, "", [c('dev', [-1.0, -1.2], 'wave', prop='laptop', face=1), c('dev2', [1.0, -1.2], 'cheer', face=-1)],
  cam('full', ['dev', 'dev2'], 'out', 0, dist=7), endcard='NEW TRUE STORY TOMORROW')
CAST = {
 'dev': {'preset': 'coder1', 'shirt': '#6b4de6'},
 'dev2': {'preset': 'coder2', 'shirt': '#ff8a3d'},
 'boss': {'preset': 'ceo1', 'jacket': '#2f6fd8', 'tie': '#ffd23f'},
 'player': {'preset': 'gamer2', 'shirt': '#2fd6a3'},
}
save('2027-03-16', 'fortnite_battle_royale_free', B, CAST,
     [['twenty-seventeen', '2017'], ['forty-dollar', '$40'], ['ten million', '10 MILLION'], ['one hundred twenty-five million', '125 MILLION']],
     ['two months', 'Battle Royale', 'paid', 'free', 'ten million', 'hundred million', 'crowd'])
