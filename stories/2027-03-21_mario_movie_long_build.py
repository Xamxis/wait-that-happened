import json, sys, re
B = []
_n = [0]
def words(say):
    out = []
    for m in re.finditer(r"[A-Za-z']+", say):
        w = m.group(0).strip("'")
        if len(w) >= 4: out.append(w)
    return out
def spread(say, k, off=0.0):
    ws = words(say)
    if not ws: return []
    idx = []
    for i in range(k):
        j = int(len(ws) * (0.12 + off + (0.78 * (i + 0.5) / k)))
        j = min(max(j, 0), len(ws) - 1)
        if j not in idx: idx.append(j)
    return [ws[j] for j in idx]
def c(id, at, poses, say, off=0.0, **kw):
    """poses: list, first = initial pose, rest = changes spread over the sentence"""
    d = {'id': id, 'at': at, 'pose': poses[0]}
    if len(poses) > 1:
        ws = spread(say, len(poses) - 1, off)
        th = []
        for p, w in zip(poses[1:], ws): th += [p, w]
        d['then'] = th
    d.update(kw); return d
SHOTS = ['in', 'orbitL', 'orbitR', 'truckR', 'in', 'orbitL', 'truckL', 'crane']
def b(part, loc, say, cast, card=None, cams=None, cam=None, **kw):
    i = len(B); ids = [x['id'] for x in cast]
    w = words(say)
    k1 = w[len(w) // 3] if len(w) > 3 else None
    k2 = w[(2 * len(w)) // 3] if len(w) > 5 else None
    yaw = [10, -10, 15, -15, 5, -5][i % 6]
    camd = cam or {'shot': 'wide' if len(ids) > 2 else 'mid', 'on': ids if len(ids) > 1 else ids[0], 'move': SHOTS[i % len(SHOTS)], 'yaw': yaw}
    if len(ids) > 1 and 'focus' not in camd: camd['focus'] = ids[0]
    if cams is None:
        cams = []
        if k1: cams.append([k1, {'shot': 'close', 'on': ids[0], 'move': 'push', 'yaw': yaw}])
        if k2: cams.append([k2, {'shot': 'mid' if len(ids) > 1 else 'close', 'on': ids if len(ids) > 1 else ids[0], 'move': 'out', 'yaw': -yaw}])
    d = {'part': part, 'loc': loc, 'cam': camd, 'cast': cast, 'say': say}
    if cams: d['cams'] = cams
    if card:
        card = dict(card)
        if 'at' not in card: card['at'] = w[0] if w else 0
        d['card'] = card
    d.update(kw); B.append(d)
# Generator for the 2027-03-07 long video (Star Wars: Lucas keeps the toy rights, Fox thinks it won), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread E.
# python3 stories/2027-03-07_star_wars_rights_long_build.py <out.json>
def beat(part, loc, say, specs, card=None, **kw):
    cast = []
    for k, s in enumerate(specs):
        id, x, z, poses = s[0], s[1], s[2], s[3]
        o = dict(s[4]) if len(s) > 4 else {}
        if k == 1 and 'face' not in o: o['face'] = -1
        cast.append(c(id, [x, z], poses, say, **o))
    b(part, loc, say, cast, card=card, **kw)
POS = {'lab': [(-1.4, -0.4), (1.2, -0.4)], 'garage': [(-1.4, -0.4), (1.2, -0.4)], 'startup': [(-1.4, -0.4), (1.2, -0.4)], 'factory': [(-1.4, -0.4), (1.2, -0.4)],
       'museum': [(-1.0, -0.4), (1.4, -0.4)], 'boardroom': [(-1.4, -3.0), (0.8, -3.0)], 'lot': [(-1.4, 0.0), (1.4, 0.0)], 'newsroom': [(0.7, -0.5), (-1.2, -0.5)],
       'concert': [(-1.4, -0.4), (1.2, -0.4)], 'supermarket': [(-2.4, -1.0), (1.2, -1.0)], 'living': [(-1.4, -3.6), (0.8, -3.6)], 'park': [(-1.4, 0.0), (1.4, 0.0)], 'desert': [(-1.4, 0.0), (1.4, 0.0)]}
def K(big, at, color='sky', sub=None):
    d = {'big': big, 'at': at, 'color': color}
    if sub: d['sub'] = sub
    return d
def D(part, loc, say, a, b=None, card=None, **kw):
    ps = POS[loc['type']]
    specs = []
    for k, s in enumerate([a, b] if b else [a]):
        o = dict(s[2]) if len(s) > 2 else {}
        if o.pop('in', False): o['enter'] = [6, ps[k][1]]
        specs.append((s[0], ps[k][0], ps[k][1], s[1], o))
    beat(part, loc, say, specs, card=card, **kw)

# Generator for the 2027-03-21 long video "Super Mario Bros.: the 1993 flop and the 2023 hit", 3D "cine" style, landscape. Made 2026-12-24/25 as stock (Vorrat), Lang-Thread I.
# python3 stories/2027-03-21_mario_movie_long_build.py <out.json>
POS['town'] = [(-1.4, 0.0), (1.4, 0.0)]; POS['diner'] = [(-1.4, -0.4), (1.2, -0.4)]
SLUG = 'mario_movie_flop_then_billion'
# ---------------- locations
CINEMA = {'type': 'concert', 'screen': 'SUPER MARIO BROS.', 'props': [{'type': 'popcornBucket', 'at': [-3.4, -1.6]}, {'type': 'popcornBucket', 'at': [3.4, -1.6]}]}
CINEMA2 = {'type': 'concert', 'screen': 'GAME OVER?', 'props': [{'type': 'popcornBucket', 'at': [-3.4, -1.6]}]}
CINEMA3 = {'type': 'concert', 'screen': 'MARIO IS BACK', 'props': [{'type': 'popcornBucket', 'at': [-3.4, -1.6]}, {'type': 'popcornBucket', 'at': [3.4, -1.6]}, {'type': 'balloons', 'at': [3.0, -1.8]}]}
PARTY = {'type': 'concert', 'screen': '$1 BILLION', 'props': [{'type': 'balloons', 'at': [-3.2, -1.6]}, {'type': 'balloons', 'at': [3.2, -1.6]}, {'type': 'giftBox', 'at': [2.8, -1.0]}]}
MARIOLAND = {'type': 'park', 'props': [{'type': 'mushroom', 'at': [-3.2, -1.4], 'size': 0.8}, {'type': 'pipes', 'at': [3.4, -1.6], 'len': 3}, {'type': 'mushroom', 'at': [2.6, -1.0], 'size': 0.5}]}
MARIOLAND2 = {'type': 'park', 'props': [{'type': 'mushroom', 'at': [-3.0, -1.2], 'size': 0.6}, {'type': 'mushroom', 'at': [3.0, -1.4], 'size': 0.9}, {'type': 'balloons', 'at': [0, -4]}]}
KIDS = {'type': 'park', 'props': [{'type': 'trampoline', 'at': [-3.4, -1.8]}, {'type': 'kite', 'at': [3.2, -2.0]}]}
ARCADE = {'type': 'diner', 'sign': 'ARCADE', 'props': [{'type': 'arcade', 'at': [-3.2, -2.2]}, {'type': 'arcade', 'at': [3.0, -2.2]}]}
NINT = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': 'MARIO'}
NINT2 = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': 'MARIO MOVIE?'}
NINT3 = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': 'NO BACKLASH'}
NINT4 = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': 'LET\'S TEAM UP'}
HOTEL = {'type': 'living', 'tv': False, 'wall': '#e8dcc4', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}
STUDIO = {'type': 'startup', 'sign': 'MOVIE STUDIO', 'board': 'MARIO?'}
STUDIO2 = {'type': 'startup', 'sign': 'MOVIE STUDIO', 'board': 'NO STORY'}
SCRIPT = {'type': 'startup', 'sign': 'WRITERS', 'board': ['SCRIPT', 'V9'], 'props': [{'type': 'bookStack', 'at': [-3.4, -1.4]}, {'type': 'trashBag', 'at': [3.2, -1.2]}]}
SCRIPT2 = {'type': 'startup', 'sign': 'WRITERS', 'board': ['NEW', 'PAGES'], 'props': [{'type': 'newspaperStack', 'at': [-3.4, -1.4]}, {'type': 'trashBag', 'at': [3.2, -1.2]}, {'type': 'trashBag', 'at': [-3.6, -0.8]}]}
SETS = {'type': 'factory', 'col': '#8f939c', 'text': 'DINOHATTAN', 'props': [{'type': 'constructionCrane', 'at': [-5, -7]}, {'type': 'pipes', 'at': [4, -3], 'len': 4}]}
SETS2 = {'type': 'factory', 'col': '#8f939c', 'text': 'SET', 'props': [{'type': 'scaffolding', 'at': [4, -4]}, {'type': 'dinoSkeleton', 'at': [-4.4, -5.0], 's': 0.8}, {'type': 'trafficCone', 'at': [-3, -1.2]}]}
LABDINO = {'type': 'lab', 'board': ['GOOMBA', '8 FT?'], 'props': [{'type': 'mushroom', 'at': [-3.2, -1.4], 'size': 0.6}, {'type': 'easel', 'at': [3.2, -1.8], 'ry': -0.3}]}
MUSEUM = {'type': 'museum', 'props': [{'type': 'dinoSkeleton', 'at': [0, -6.0], 's': 1.1}]}
NEWS = {'type': 'newsroom', 'screen': 'BOX OFFICE:\n4TH PLACE', 'sign': 'MOVIE NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': '$39 MILLION\nWORLDWIDE', 'sign': 'MOVIE NEWS'}
NEWS3 = {'type': 'newsroom', 'screen': '$500 MILLION!', 'sign': 'MOVIE NEWS'}
NEWS4 = {'type': 'newsroom', 'screen': '$1 BILLION!', 'sign': 'MOVIE NEWS'}
BIZ = {'type': 'boardroom', 'sign': 'MOVIE STUDIO', 'screen': 'WHAT WENT WRONG?'}
ILLUM = {'type': 'startup', 'sign': 'ILLUMINATION', 'board': 'MARIO'}
ILLUM2 = {'type': 'startup', 'sign': 'ILLUMINATION', 'board': 'MIYAMOTO\nSAYS YES'}
ANIM = {'type': 'lab', 'board': ['MARIO', 'CARTOON'], 'props': [{'type': 'easel', 'at': [-3.2, -1.8]}, {'type': 'easel', 'at': [3.2, -1.8], 'ry': -0.3}]}
LOT = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [-2.8, -1.4]}, {'type': 'mushroom', 'at': [2.8, -1.4], 'size': 0.6}]}
CAST = {
 'mario': {'preset': 'builder1', 'skin': '#f2c4a0', 'hair': '#3a2a1a', 'shirt': '#d8302a', 'outfit': 'overalls', 'overalls': '#2f6fd8', 'hat': {'type': 'cap', 'color': '#d8302a'}, 'mustache': True, 'beard': False, 'build': 'round', 'earrings': False, 'lashes': False},
 'luigi': {'preset': 'builder2', 'skin': '#e8b894', 'hair': '#2a1d12', 'shirt': '#2b9d5a', 'outfit': 'overalls', 'overalls': '#2f6fd8', 'hat': {'type': 'cap', 'color': '#2b9d5a'}, 'mustache': True, 'beard': False, 'build': 'slim', 'earrings': False, 'lashes': False},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'dress': '#ff7eb6'},
 'dad': {'preset': 'clerk2', 'skin': '#f5d0b0', 'shirt': '#e9e9ef', 'tie': '#2b9d5a'},
 'joffe': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#5a4a3a', 'shirt': '#ffffff', 'tie': '#ffd23f', 'beard': False, 'mustache': False, 'glasses': False, 'earrings': False, 'lashes': False},
 'nboss': {'preset': 'banker2', 'vest': '#e53935', 'tie': '#ffffff', 'hairStyle': 'bald', 'glasses': False, 'build': 'round', 'lashes': False, 'earrings': False},
 'nexec': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#3b2416', 'hairStyle': 'swoop', 'jacket': '#b32424', 'tie': '#1d1d24', 'mustache': False, 'beard': False},
 'miya': {'preset': 'inventor1', 'skin': '#f0c8a8', 'hair': '#4a4a52', 'hairStyle': 'swoop', 'glasses': True, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'prod': {'preset': 'ceo2', 'skin': '#e8b894', 'hair': '#2a1d12', 'hairStyle': 'slick', 'jacket': '#6b4de6', 'tie': '#ffffff', 'glasses': True, 'earrings': False, 'lashes': False},
 'w1': {'preset': 'coder1', 'hoodie': '#2f6fd8'},
 'w2': {'preset': 'coder2', 'hoodie': '#2fd6a3'},
 'w3': {'preset': 'student1', 'shirt': '#6b4de6', 'glasses': True},
 'dir1': {'preset': 'artist1', 'skin': '#f2c4a0', 'hair': '#2a1d12', 'hairStyle': 'spiky', 'beard': False, 'earrings': False, 'lashes': False},
 'dir2': {'preset': 'artist2', 'skin': '#e8b894', 'hair': '#5a3b22', 'hairStyle': 'bob', 'dress': '#3b8de6'},
 'actor': {'preset': 'clerk2', 'skin': '#f2c4a0', 'hair': '#3a2a1a', 'shirt': '#d8302a', 'mustache': True, 'beard': False, 'build': 'round'},
 'actor2': {'preset': 'clerk1', 'skin': '#e8b894', 'shirt': '#2b9d5a', 'mustache': True},
 'critic': {'preset': 'reporter1', 'jacket': '#4a4a58'},
 'anchor': {'preset': 'reporter2', 'jacket': '#ff4f7b'},
 'exec': {'preset': 'lawyer1', 'jacket': '#2b3a5a'},
 'meled': {'preset': 'ceo2', 'skin': '#f2c4a0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#1d1d24', 'tie': '#ffd23f', 'glasses': False, 'earrings': False, 'lashes': False, 'beard': False},
 'artist': {'preset': 'artist1', 'skin': '#d9a37e', 'hair': '#1d1433', 'hairStyle': 'curly', 'beard': False, 'earrings': False, 'lashes': False},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
D('hook', CINEMA, "The first Mario movie was a giant flop. And it scared Nintendo for decades.",
  ('kid', ['excited', 'cheer', 'shock', 'sad'], {'prop': 'popcorn'}), ('kid2', ['clap', 'surprised', 'cry'], {'in': True, 'prop': 'popcorn'}),
  card=K('GIANT FLOP', 0, 'berry', 'MARIO MOVIE, 1993'), fx='shake')
D('hook', NEWS2, "It cost more than forty million dollars to make. It earned about thirty-nine million. And its own star called it the worst thing he ever did.",
  ('anchor', ['talk', 'shock', 'present', 'shrug'], {'prop': 'cheque:$39 MILLION'}),
  card=K('COST $40M+. EARNED $39M.', 'forty', 'berry'))
D('hook', PARTY, "Then, thirty years later, a new Mario movie earned more than one billion dollars. How did that happen?",
  ('mario', ['cheer', 'dance', 'cheer', 'wave'], {'prop': 'trophy'}), ('luigi', ['clap', 'cheer', 'dance'], {'in': True}),
  card=K('$1 BILLION+', 'billion', 'mint', 'THE NEW MARIO MOVIE'), fx='shake')
D('hook', LOT, "This is the true story of two Mario movies. One was a mess. One was a monster hit. And in between, Nintendo learned a big lesson.",
  ('mario', ['wave', 'point', 'present', 'cheer'], {'prop': 'popcorn'}), ('luigi', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('TWO MARIO MOVIES', 'two', 'sky', 'TRUE STORY'))
# ================= SETUP
D('setup', MARIOLAND, "Let's start with a question. Do you know Mario? Of course you do. He is a plumber with a red cap and a big mustache, and he jumps on mushrooms.",
  ('mario', ['wave', 'point', 'present', 'cheer'], {'prop': 'redcap:#d8302a'}), ('luigi', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('MARIO', 'Mario', 'berry', 'PLUMBER. RED CAP. MUSTACHE.'))
D('setup', ARCADE, "Mario was born in video games, at a company called Nintendo in Japan. Then came Super Mario Bros. in nineteen eighty-five, and kids everywhere wanted to play.",
  ('kid', ['excited', 'cheer', 'dance', 'point'], {'prop': 'gamepad'}), ('kid2', ['excited', 'clap', 'cheer'], {'in': True, 'prop': 'handheld'}),
  card=K('SUPER MARIO BROS.', 'Super', 'lemon', '1985'))
D('setup', NINT, "By the early nineties, Mario was a superstar. Everyone in Hollywood wanted him on the big screen. But Nintendo was careful with its hero.",
  ('nboss', ['smug', 'proud', 'cross', 'think'], {'prop': 'trophy'}), ('nexec', ['present', 'point', 'shrug'], {'in': True, 'prop': 'paper'}),
  card=K('HOLLYWOOD CALLING', 'Hollywood', 'sky'))
D('setup', HOTEL, "Then a movie producer named Roland Joffé flew to Japan. He says he visited the Nintendo office every day, with a different kind of tea each time.",
  ('joffe', ['wave', 'present', 'point', 'cheer'], {'prop': 'coffee', 'enter': [-6, -3.6]}),
  card=K('A NEW TEA EVERY DAY', 'tea', 'lemon', 'ROLAND JOFFÉ'))
D('setup', NINT2, "His pitch was simple. You will get something original out of us. In the end, Nintendo's boss agreed to meet him. And then Nintendo said yes.",
  ('joffe', ['pitch', 'present', 'point', 'cheer'], {'prop': 'paper'}), ('nboss', ['think', 'nod', 'smile', 'thumbs'], {'in': True}),
  card=K('"SOMETHING ORIGINAL"', 'original', 'sky'))
D('setup', NINT2, "Joffé's company paid about two million dollars for the movie rights. Nintendo kept the toys. And here is the catch. Nintendo let the filmmakers do almost whatever they wanted.",
  ('joffe', ['count', 'present', 'cheer', 'wink'], {'prop': 'cheque:$2 MILLION'}), ('nexec', ['nod', 'shrug', 'wave'], {'in': True}),
  card=K('$2 MILLION', 'two', 'mint', 'FOR THE RIGHTS'))
D('setup', NINT2, "Quick word check. A license is like renting a character. Nintendo told the movie people: you may use Mario for a film, but he is still ours.",
  ('nboss', ['talk', 'point', 'present', 'cross'], {'prop': 'contract'}), ('joffe', ['nod', 'think', 'thumbs'], {'in': True}),
  card=K('LICENSE = RENTING MARIO', 'license', 'lemon', 'HE STILL BELONGS TO NINTENDO'))
D('setup', STUDIO, "A big Hollywood company, Disney, agreed to release the movie in cinemas. Famous actors signed up. A big budget, big hopes. What could possibly go wrong?",
  ('prod', ['wave', 'present', 'cheer', 'count'], {'prop': 'money'}), ('joffe', ['cheer', 'clap', 'wink'], {'in': True}),
  card=K('BIG STUDIO. BIG HOPES.', 'hopes', 'sky', 'DISNEY RELEASES IT'))
D('setup', STUDIO, "Remember one thing. Nobody from Nintendo would be in the room when the big decisions were made. That will matter very soon.",
  ('prod', ['talk', 'point', 'think', 'smug'], {'prop': 'tablet'}), ('joffe', ['nod', 'think', 'shrug'], {'in': True}),
  card=K('NO NINTENDO IN THE ROOM', 'room', 'berry'))
# ================= MOCK
D('mock', STUDIO2, "There was one problem. A Mario game has no real story. A plumber runs to the right, jumps on things, and saves a princess.",
  ('mario', ['run', 'jump', 'cheer', 'point'], {'prop': 'redcap:#d8302a'}), ('prod', ['confused', 'shrug', 'think'], {'in': True, 'prop': 'paper'}),
  card=K('NO STORY?!', 'story', 'lemon', 'JUST RUN AND JUMP'))
D('mock', STUDIO2, "One of the producers said it out loud. It comes from a video game that has no story. So the movie makers decided to invent a brand new one.",
  ('prod', ['talk', 'shrug', 'point', 'laugh'], {'prop': 'paper'}), ('joffe', ['think', 'nod', 'cheer'], {'in': True}),
  card=K('"A GAME THAT HAS NO STORY"', 'invent', 'berry'))
D('mock', SCRIPT, "They hired a writer. Then another. And another. In the end, at least nine writers worked on the script, and the pages never stopped changing.",
  ('w1', ['type', 'think', 'facepalm', 'type'], {'prop': 'laptop'}), ('w2', ['write', 'type', 'think'], {'in': True, 'prop': 'pen'}),
  card=K('9 WRITERS', 'nine', 'sky', 'AT LEAST'))
D('mock', SCRIPT2, "One writer wanted a magical story. Another wanted car races. A script that was too serious got a nickname that rhymes with Rain Man. And everyone was confused.",
  ('w2', ['pitch', 'point', 'angry', 'shrug'], {'prop': 'paper'}), ('w3', ['think', 'confused', 'facepalm'], {'in': True, 'prop': 'paper'}),
  card=K('SCRIPT CHAOS', 'confused', 'berry'))
D('mock', STUDIO2, "The movie got a funny cast. One actor played Mario. Another played Luigi. And a famous actor played King Koopa, a mean king of the dinosaurs.",
  ('actor', ['wave', 'point', 'cheer', 'proud'], {'prop': 'redcap:#d8302a'}), ('actor2', ['wave', 'clap', 'cheer'], {'in': True, 'prop': 'redcap:#2b9d5a'}),
  card=K('MARIO. LUIGI. KING KOOPA.', 'Koopa', 'sky', 'THE CAST'))
# ================= ESC 1: the chaotic shoot
D('esc1', STUDIO, "In the movie, Mario and Luigi are plumbers from Brooklyn. They find a secret door to a parallel world, where dinosaurs turned into people, and a king wants to take over.",
  ('mario', ['wave', 'point', 'present', 'scared'], {'prop': 'redcap:#d8302a'}), ('luigi', ['shock', 'surprised', 'scared'], {'in': True}),
  card=K('PLUMBERS FROM BROOKLYN', 'Brooklyn', 'lemon', 'A DOOR TO DINO WORLD'))
D('esc1', STUDIO,"The directors were Rocky Morton and Annabel Jankel. They had a bold idea. Their Mario world would be dark and strange, like a city from the future.",
  ('dir1', ['present', 'pitch', 'point', 'proud'], {'prop': 'paper'}), ('dir2', ['think', 'clap', 'cheer'], {'in': True, 'prop': 'tablet'}),
  card=K('A DARK MARIO WORLD', 'bold', 'sky', 'THE DIRECTORS'))
D('esc1', SETS, "They built it in North Carolina, in a huge studio. It was called Dinohattan. That's a New York City where dinosaurs had slowly turned into people.",
  ('dir1', ['point', 'present', 'cheer', 'proud'], {'prop': 'clapper'}), ('dir2', ['clap', 'point', 'cheer'], {'in': True}),
  card=K('DINOHATTAN', 'Dinohattan', 'lemon', 'DINOSAUR NEW YORK'))
D('esc1', LABDINO, "And the Goombas? In the games, they are cute little mushrooms. In this movie, they were tall lizard people with tiny heads. Kids who loved the game said: wait, what?",
  ('dir2', ['present', 'point', 'laugh', 'proud'], {'prop': 'sign:GOOMBA'}), ('kid', ['confused', 'shock', 'surprised', 'scared'], {'in': True}),
  card=K('TINY-HEAD GOOMBAS', 'tiny', 'berry', 'NOT CUTE'), fx='shake')
D('esc1', SETS2, "The filming was planned for ten weeks. It took about fifteen. The crew was hot, tired, and the sets kept growing. And the story kept changing.",
  ('dir1', ['facepalm', 'sad', 'cry', 'nervous'], {'prop': 'clapper'}), ('exec', ['angry', 'cross', 'point'], {'in': True, 'prop': 'paper'}),
  card=K('10 WEEKS -> 15 WEEKS', 'ten', 'lemon', 'OVER TIME'))
D('esc1', SETS2, "One star said the script had probably been rewritten five or six times before he even arrived. Another joked: every day is a new page.",
  ('actor', ['talk', 'shrug', 'laugh', 'point'], {'prop': 'paper'}), ('actor2', ['laugh', 'shrug', 'facepalm'], {'in': True, 'prop': 'paper'}),
  card=K('REWRITTEN 5-6 TIMES', 'rewritten', 'berry'))
D('esc1', STUDIO2, "And here is where it gets wild. Disney took over the movie only weeks before filming. New writers came in, and the cast found out the movie was not the one they signed up for.",
  ('actor', ['confused', 'shock', 'angry', 'shrug'], {'prop': 'paper'}), ('prod', ['smug', 'shrug', 'wave'], {'in': True, 'prop': 'paper'}),
  card=K('A DIFFERENT MOVIE', 'signed', 'berry', 'NEW WRITERS, NEW SCRIPT'))
D('esc1', STUDIO, "The directors said that new pages were written behind their backs. By the end, the movie they made did not match the one they had planned.",
  ('dir1', ['angry', 'cross', 'sad', 'facepalm'], {'prop': 'paper'}), ('dir2', ['sad', 'shrug', 'cry'], {'in': True}),
  card=K('NOT THEIR MOVIE', 'behind', 'berry'))
D('esc1', SETS, "Even Yoshi showed up, as a giant dinosaur puppet that needed a whole team to move. It was cool. It was weird. It was not a Mario game.",
  ('dir2', ['present', 'point', 'laugh', 'cheer'], {'prop': 'sign:YOSHI'}), ('luigi', ['surprised', 'excited', 'clap'], {'in': True}),
  card=K('YOSHI THE PUPPET', 'Yoshi', 'mint'))
D('esc1', STUDIO, "Later, one of the directors said the project started off brilliant and ended up a very miserable experience. Oof.",
  ('dir1', ['sad', 'think', 'cry', 'shrug'], {}), ('dir2', ['sad', 'facepalm', 'shrug'], {'in': True}),
  card=K('A MISERABLE EXPERIENCE', 'miserable', 'berry'))
# ================= ESC 2: release + box office
D('esc2', CINEMA, "On May twenty-eighth, nineteen ninety-three, the movie finally came to cinemas. Families bought popcorn and sat down, hoping for a Mario adventure.",
  ('dad', ['wave', 'present', 'cheer', 'point'], {'prop': 'popcorn'}), ('kid', ['excited', 'cheer', 'clap'], {'in': True, 'prop': 'popcorn'}),
  card=K('MAY 28, 1993', 'May', 'sky', 'OPENING DAY'))
D('esc2', CINEMA2, "But what they saw was dinosaurs, a gloomy city, and a plumber who did not do much plumbing. The kids looked at each other. This was not the game.",
  ('kid', ['confused', 'suspicious', 'sad', 'shrug'], {'prop': 'popcorn'}), ('dad', ['bored', 'sleep', 'shrug'], {'in': True, 'prop': 'popcorn'}),
  card=K('THIS IS NOT MARIO?', 'dinosaurs', 'lemon'))
D('esc2', NEWS, "Quick word check. Box office is the money a movie collects from cinema tickets. It is like the movie's report card. And this report card was not good.",
  ('anchor', ['talk', 'present', 'point', 'shrug'], {'prop': 'paper'}), ('critic', ['think', 'smug', 'cross'], {'in': True}),
  card=K('BOX OFFICE = REPORT CARD', 'report card', 'sky'))
D('esc2', NEWS, "On its opening weekend, the movie earned eight and a half million dollars. That was only fourth place, behind a mountain-climbing movie called Cliffhanger.",
  ('anchor', ['talk', 'point', 'shock', 'shrug'], {'prop': 'mic'}), ('critic', ['laugh', 'smug', 'cross'], {'in': True, 'prop': 'paper'}),
  card=K('4TH PLACE', 'fourth', 'berry', '$8.5 MILLION'), fx='shake')
D('esc2', NEWS, "Critics are the people who write reviews of movies. Most of them wrote bad reviews about this one. Some said it did not feel like Mario at all.",
  ('critic', ['talk', 'point', 'cross', 'laugh'], {'prop': 'paper'}), ('anchor', ['laugh', 'shrug', 'think'], {'in': True}),
  card=K('BAD REVIEWS', 'reviews', 'berry', 'NOT MARIO ENOUGH'))
D('esc2', MUSEUM, "And it got worse. Two weeks later, Jurassic Park opened, with dinosaurs that looked totally real. Next to those, the dinosaurs from Dinohattan had a hard time.",
  ('kid2', ['excited', 'point', 'cheer', 'scared'], {}), ('kid', ['shock', 'surprised', 'clap'], {'in': True}),
  card=K('JURASSIC PARK', 'Jurassic', 'mint', 'JUNE 11, 1993'))
D('esc2', NEWS2, "In the end, it earned about twenty-one million dollars in the United States, and about thirty-nine million around the world. It had cost more than forty million.",
  ('anchor', ['present', 'count', 'sad', 'shrug'], {'prop': 'cheque:$39 MILLION'}), ('critic', ['think', 'laugh', 'cross'], {'in': True}),
  card=K('$39M WORLDWIDE', 'thirty-nine', 'berry', 'COST: $40M+'))
D('esc2', BIZ, "That's like selling a lemonade for less money than the lemons cost. The studio bosses stared at the numbers and nobody said a word.",
  ('exec', ['sad', 'count', 'cry', 'facepalm'], {'prop': 'money'}), ('prod', ['sad', 'shrug', 'cry'], {'in': True, 'prop': 'paper'}),
  card=K('LEMONS COST MORE', 'lemonade', 'lemon'))
D('esc2', CINEMA2, "Years later, the actor who played Mario told a newspaper it was the worst thing he ever did. Not the nicest review for a movie's own star.",
  ('actor', ['sad', 'facepalm', 'shrug', 'sad'], {'prop': 'paper'}), ('critic', ['laugh', 'point', 'smug'], {'in': True, 'prop': 'mic'}),
  card=K('"THE WORST THING I EVER DID"', 'worst', 'berry', 'SAID IN 2007'))
D('esc2', NEWS, "The movie got a reputation as a famous flop. After that, movie studios got nervous about video games for a while. Some said: if Mario can't make it, who can?",
  ('anchor', ['talk', 'point', 'shock', 'shrug'], {'prop': 'mic'}), ('critic', ['laugh', 'smug', 'cross'], {'in': True}),
  card=K('IF MARIO CAN\'T, WHO CAN?', 'nervous', 'lemon'))
# ================= ESC 3: Nintendo's reaction
D('esc3', NINT3, "In Japan, Nintendo was watching. Mario's creator, Shigeru Miyamoto, explained the problem. Nintendo had only licensed Mario, so the people who made Mario had no say.",
  ('miya', ['talk', 'point', 'think', 'shrug'], {'prop': 'paper'}), ('nboss', ['sad', 'think', 'cross'], {'in': True}),
  card=K('ONLY A LICENSE', 'licensed', 'sky', 'NO SAY IN THE MOVIE'))
D('esc3', NINT3, "Miyamoto said Nintendo really did not want another backlash. A backlash is when lots of people get upset at once. So Nintendo kept Mario out of movies.",
  ('miya', ['nervous', 'cross', 'think', 'shrug'], {}), ('nexec', ['sad', 'nod', 'facepalm'], {'in': True, 'prop': 'paper'}),
  card=K('NO MORE BACKLASH', 'backlash', 'berry', 'MARIO STAYS HOME'))
D('esc3', STUDIO, "Even one of the directors said later that if Miyamoto had been a producer, the team would have worked together, and it would have been a different film.",
  ('dir1', ['talk', 'think', 'present', 'sad'], {'prop': 'paper'}), ('dir2', ['nod', 'think', 'shrug'], {'in': True}),
  card=K('"A DIFFERENT FILM"', 'different', 'sky', 'THE DIRECTOR, LATER'))
D('esc3', ARCADE, "For years, there was no new Mario movie. But did Mario care? No. He was busy racing in Mario Kart, throwing parties, and saving the princess again.",
  ('kid', ['excited', 'dance', 'cheer', 'point'], {'prop': 'gamepad'}), ('kid2', ['cheer', 'clap', 'dance'], {'in': True, 'prop': 'handheld'}),
  card=K('MARIO KART. MARIO PARTY.', 'Mario Kart', 'mint', 'STILL FAMOUS'))
D('esc3', MARIOLAND2, "Millions of kids grew up with Mario without any movie at all. The games were the heroes. And the old movie turned into a funny memory.",
  ('mario', ['cheer', 'dance', 'point', 'wave'], {'prop': 'gamepad'}), ('luigi', ['excited', 'clap', 'dance'], {'in': True}),
  card=K('GAMES = HEROES', 'heroes', 'mint'))
D('esc3', CINEMA, "A few people did keep a soft spot for the old movie. Some say it became a cult classic. That means a small group of fans really love it, flaws and all. One director even said: in that mess, there are jewels.",
  ('dad', ['laugh', 'cheer', 'point', 'clap'], {'prop': 'popcorn'}), ('kid', ['laugh', 'excited', 'cheer'], {'in': True, 'prop': 'popcorn'}),
  card=K('A CULT CLASSIC', 'cult', 'lemon', 'FOR A FEW FANS'))
# ================= YOUSEE
D('yousee', NINT3, "You see, the problem was never Mario. Mario was great. The problem was that the people making the movie changed almost everything, and the people who made Mario were not in the room.",
  ('miya', ['talk', 'point', 'present', 'proud'], {'prop': 'gamepad'}), ('nboss', ['nod', 'think', 'clap'], {'in': True}),
  card=K('NOT IN THE ROOM', 'room', 'sky', 'THE REAL PROBLEM'))
D('yousee', NINT3, "Miyamoto also said that copying the plot of a game would never work in a movie. In a game, you do the struggling yourself. In a movie, you just watch.",
  ('miya', ['talk', 'think', 'point', 'present'], {'prop': 'gamepad'}), ('nexec', ['think', 'nod', 'thumbs'], {'in': True}),
  card=K('YOU DO THE STRUGGLING', 'struggling', 'mint'))
D('yousee', STUDIO, "It's like a cook who gets a famous recipe, then throws away the eggs, the flour, and the sugar. The cake can look nice. But it won't taste like your favorite cake.",
  ('dir2', ['present', 'laugh', 'shrug', 'sad'], {'prop': 'cone'}), ('prod', ['laugh', 'point', 'think'], {'in': True}),
  card=K('SAME NAME, NEW RECIPE', 'recipe', 'lemon'))
# ================= ESC (comeback chapter, still esc3 arc)
D('esc3', NINT4, "Then, in two thousand seventeen, a new phone call came in. This time it was from Illumination, the company behind Despicable Me and the Minions. Its boss is Chris Meledandri.",
  ('meled', ['wave', 'present', 'pitch', 'cheer'], {'prop': 'phone'}), ('miya', ['think', 'nod', 'smile'], {'in': True}),
  card=K('ILLUMINATION', 'Illumination', 'sky', 'DESPICABLE ME + MINIONS'))
D('esc3', ILLUM, "His idea was different. A cartoon movie, made together with Nintendo. And this time, Miyamoto himself would work on it, as a producer.",
  ('meled', ['pitch', 'point', 'present', 'cheer'], {'prop': 'tablet'}), ('miya', ['think', 'point', 'nod', 'cheer'], {'in': True, 'prop': 'paper'}),
  card=K('MADE TOGETHER', 'together', 'mint', 'WITH MIYAMOTO'))
D('esc3', ILLUM2, "That meant Miyamoto could say no to anything that did not feel like Mario. If a scene was off, he could stop it. No more dinosaurs from Dinohattan.",
  ('miya', ['cross', 'point', 'thumbs', 'proud'], {'prop': 'sign:NO!'}), ('meled', ['laugh', 'nod', 'clap'], {'in': True}),
  card=K('MIYAMOTO CAN SAY NO', 'say no', 'mint'))
D('esc3', NINT4, "In November two thousand seventeen, the two companies announced their deal. Mario was finally ready for a second chance at the movies.",
  ('nboss', ['wave', 'proud', 'present', 'cheer'], {'prop': 'contract'}), ('meled', ['clap', 'cheer', 'thumbs'], {'in': True, 'prop': 'contract'}),
  card=K('NOVEMBER 2017', 'November', 'sky', 'THE DEAL IS ON'))
D('esc3', ANIM, "Two directors, Aaron Horvath and Michael Jelenic, led the team. The artists went to work. Chris Pratt would be the voice of Mario. Charlie Day would be Luigi. And Jack Black would be Bowser, the big spiky king of the Koopas.",
  ('artist', ['write', 'present', 'point', 'cheer'], {'prop': 'pen'}), ('mario', ['wave', 'excited', 'cheer'], {'in': True, 'prop': 'redcap:#d8302a'}),
  card=K('MARIO, LUIGI, BOWSER', 'Charlie', 'lemon', 'THE VOICES'))
D('esc3', ANIM, "They drew red caps, blue overalls, mushrooms, green pipes, and super bright colors. Everything looked the way kids remember it from the games.",
  ('artist', ['write', 'point', 'present', 'proud'], {'prop': 'pen'}), ('luigi', ['excited', 'clap', 'dance'], {'in': True}),
  card=K('JUST LIKE THE GAMES', 'games', 'mint'))
D('esc3', MARIOLAND, "There were even little jokes for fans, like the sounds of coins and the famous jump. If you know the game, you smile. If you don't, you still have fun.",
  ('mario', ['jump', 'cheer', 'dance', 'point'], {'prop': 'redcap:#d8302a'}), ('luigi', ['laugh', 'cheer', 'clap'], {'in': True}),
  card=K('JUMP! COIN!', 'coins', 'lemon', 'EASTER EGGS'))
# ================= PAYOFF
D('payoff', CINEMA3, "The new movie came out on April fifth, two thousand twenty-three. Kids and grown-ups lined up. This time the dads and moms laughed at the right parts.",
  ('dad', ['wave', 'cheer', 'laugh', 'dance'], {'prop': 'popcorn'}), ('kid2', ['excited', 'cheer', 'clap'], {'in': True, 'prop': 'popcorn'}),
  card=K('APRIL 5, 2023', 'April', 'sky', 'MARIO IS BACK'))
D('payoff', NEWS3, "In just a few weeks, it passed five hundred million dollars. That made it the biggest video game movie ever, beating films like Warcraft and Detective Pikachu.",
  ('anchor', ['talk', 'present', 'cheer', 'point'], {'prop': 'cheque:$500 MILLION'}), ('critic', ['shock', 'surprised', 'clap'], {'in': True}),
  card=K('$500 MILLION', 'five hundred', 'mint', 'BIGGEST GAME MOVIE EVER'), fx='shake')
D('payoff', NEWS4, "Then it passed one billion dollars. One billion. It was the first movie of the whole year to do that.",
  ('anchor', ['shock', 'present', 'cheer', 'dance'], {'prop': 'cheque:$1 BILLION'}), ('critic', ['scared', 'shock', 'cheer'], {'in': True}),
  card=K('$1 BILLION', 'billion', 'lemon', 'FIRST OF THE YEAR'), fx='shake')
D('payoff', PARTY, "In the end, it earned more than one point three billion dollars. That is more than thirty times as much as the old movie from nineteen ninety-three.",
  ('mario', ['cheer', 'dance', 'present', 'cheer'], {'prop': 'trophy'}), ('luigi', ['clap', 'cheer', 'dance'], {'in': True, 'prop': 'money'}),
  card=K('30X THE OLD MOVIE', 'thirty', 'mint', '$1.3 BILLION+'), fx='shake')
D('payoff', NINT4, "Same plumber. Same red cap. And a sequel followed. The big difference? This time, the people who made Mario helped make the movie.",
  ('miya', ['proud', 'present', 'cheer', 'thumbs'], {'prop': 'trophy'}), ('meled', ['clap', 'cheer', 'wave'], {'in': True}),
  card=K('SAME MARIO. NEW TEAM.', 'people', 'sky'))
D('payoff', LOT, "From a thirty-nine million dollar flop to a billion dollar hit. All because somebody finally asked the guy who invented the plumber.",
  ('mario', ['cheer', 'present', 'dance', 'cheer'], {'prop': 'popcorn'}), ('luigi', ['clap', 'cheer', 'dance'], {'in': True}),
  card=K('FLOP -> BILLION', 'flop', 'mint'), fx='shake')
D('outro', LOT, "Follow for more true stories like this.",
  ('mario', ['wave'], {'prop': 'popcorn'}), ('luigi', ['wave'], {}), cam={'shot': 'wide', 'on': ['mario', 'luigi'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': SLUG, 'long': True,
  'highlight': ['Mario', 'Nintendo', 'flop', 'movie', 'million', 'billion', 'Miyamoto', 'Dinohattan', 'Goombas', 'writers', 'Illumination', 'Yoshi', 'worst'],
  'caps': [['nineteen eighty-five', '1985'], ['nineteen ninety-three', '1993'], ['two thousand seventeen', '2017'], ['two thousand twenty-three', '2023'], ['two thousand seven', '2007'],
           ['two million dollars', '$2 million'], ['forty million dollars', '$40 million'], ['thirty-nine million dollars', '$39 million'], ['thirty-nine million', '$39 million'], ['twenty-one million dollars', '$21 million'], ['eight and a half million dollars', '$8.5 million'],
           ['five hundred million dollars', '$500 million'], ['one billion dollars', '$1 billion'], ['one point three billion dollars', '$1.3 billion'], ['one billion', '$1 billion'], ['ten weeks', '10 weeks'], ['fifteen', '15'], ['nine writers', '9 writers'],
           ['May twenty-eighth', 'May 28'], ['April fifth', 'April 5'], ['five or six', '5 or 6']],
  'cast': CAST,
  'thumb': {'top': 'THE MARIO MOVIE FLOP', 'big': '$39M -> $1.3B', 'pill': 'FLOP TO BILLION-DOLLAR HIT', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'mario', 'pose': 'cheer', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle', 'no': 'cross', 'yes': 'thumbs', 'wipe': 'sad', 'dream': 'think'}
for x in B:
    for ce in x['cast']:
        ce['pose'] = FIX.get(ce['pose'], ce['pose'])
        if ce.get('then'):
            ce['then'] = [FIX.get(w, w) if i % 2 == 0 else w for i, w in enumerate(ce['then'])]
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
if True:
    json.dump(story, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
