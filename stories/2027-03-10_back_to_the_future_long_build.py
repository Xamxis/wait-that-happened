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
# Generator for the 2027-03-10 long video "Google for sale" (Excite said no to $1M), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread F.
# python3 stories/2027-03-10_google_for_sale_long_build.py <out.json>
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
# Generator for the 2027-03-10 long video "Back to the Future" (script rejected 40+ times), 3D "cine" style, landscape. Made 2026-12-25 as stock (Vorrat), Lang-Thread F (replaces the Google topic, which was already a Short).
# python3 stories/2027-03-10_back_to_the_future_long_build.py <out.json>
POS['museum'] = [(-1.0, -0.4), (1.4, -0.4)]
POS['school'] = [(-1.4, -0.4), (1.2, -0.4)]
POS['diner'] = [(-1.4, -0.4), (1.2, -0.4)]
POS['town'] = [(-1.4, 0.0), (1.4, 0.0)]
def LAB(board, extra=None): return {'type': 'lab', 'board': board, 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}] + (extra or [])}
DELOR = {'id': 'delorean', 'type': 'sports', 'col': '#c4c8d0', 'from': [4.2, -3.2], 'to': [4.2, -3.2], 'ry': 3.4}
WRITE = LAB('THE IDEA', [{'type': 'paintingFrame', 'at': [3.0, -1.2]}])
FRIDGE = LAB('TIME MACHINE?', [{'type': 'fridge', 'at': [3.0, -1.2]}])
DISNEY = {'type': 'boardroom', 'sign': 'DISNEY', 'screen': 'TOO AWKWARD'}
COL = {'type': 'boardroom', 'sign': 'COLUMBIA', 'screen': 'NOT NAUGHTY ENOUGH'}
STUDIO = {'type': 'boardroom', 'sign': 'A BIG STUDIO', 'screen': 'NO.'}
STUDIO2 = {'type': 'boardroom', 'sign': 'A BIG STUDIO', 'screen': 'TIME TRAVEL FLOPS'}
UNI = {'type': 'boardroom', 'sign': 'UNIVERSAL', 'screen': 'YES!'}
UNI2 = {'type': 'boardroom', 'sign': 'UNIVERSAL', 'screen': 'SPACEMAN FROM PLUTO?'}
UNI3 = {'type': 'boardroom', 'sign': 'UNIVERSAL', 'screen': 'JULY 3, 1985'}
SET = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [-2.6, -1.6]}, {'type': 'toolbox', 'at': [2.4, -1.0]}], 'night': True}
SET2 = {'type': 'garage', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.6]}, {'type': 'skateboard', 'at': [2.4, -1.0]}]}
TOWN55 = {'type': 'town', 'sign': 'HILL VALLEY 1955', 'golden': True}
DINER = {'type': 'diner'}
HOME = {'type': 'living', 'tv': False, 'wall': '#e8d9bd', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'armchair', 'at': [-5.6, -5.4]}]}
CINEMA = {'type': 'concert', 'screen': 'BACK TO THE FUTURE'}
CINEMA2 = {'type': 'concert', 'screen': '$381 MILLION'}
NEWS = {'type': 'newsroom', 'screen': 'JULY 3, 1985', 'sign': 'MOVIE NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': '$381 MILLION', 'sign': 'MOVIE NEWS'}
LOT = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [-2.8, -1.4]}]}
CAST = {
 'gale': {'preset': 'inventor1', 'skin': '#f2c4a0', 'hair': '#4a3320', 'hairStyle': 'swoop', 'beard': True, 'glasses': True, 'shirt': '#3b8de6', 'earrings': False, 'lashes': False, 'mustache': False},
 'zem': {'preset': 'founder1', 'skin': '#f5d0b0', 'hair': '#2a1d12', 'hairStyle': 'spiky', 'jacket': '#2b9d5a', 'tie': None, 'beard': False, 'glasses': False, 'earrings': False, 'lashes': False, 'mustache': False},
 'disney': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#1d3f8f', 'tie': '#ffffff', 'mustache': False, 'beard': False},
 'exec': {'preset': 'lawyer1', 'skin': '#d9a37e', 'jacket': '#4a4a58', 'tie': '#e8453c'},
 'exec2': {'preset': 'banker2', 'skin': '#f5d0b0', 'jacket': '#5a3b7a', 'tie': '#ffd23f'},
 'sheinberg': {'preset': 'ceo1', 'skin': '#e8b894', 'hair': '#3a3a3a', 'hairStyle': 'slick', 'jacket': '#2f6fd8', 'tie': '#ff4f7b', 'beard': False, 'mustache': True},
 'spiel': {'preset': 'coder1', 'skin': '#f2c4a0', 'hair': '#4a3320', 'hairStyle': 'swoop', 'beard': True, 'glasses': False, 'shirt': '#e9e9ef', 'hat': {'type': 'cap', 'color': '#2b6fd8'}},
 'marty': {'preset': 'student1', 'skin': '#f2c4a0', 'hair': '#5a3b22', 'hairStyle': 'swoop', 'vest': '#e8453c', 'shirt': '#e9e9ef'},
 'doc': {'preset': 'scientist1', 'skin': '#f5d0b0', 'hair': '#e9e9ef', 'hairStyle': 'afro', 'beard': False, 'glasses': True},
 'stoltz': {'preset': 'student2', 'skin': '#e8b894', 'hair': '#3a2a1a', 'hairStyle': 'slick', 'shirt': '#3b8de6'},
 'fox': {'preset': 'student1', 'skin': '#f2c4a0', 'hair': '#5a3b22', 'hairStyle': 'swoop', 'vest': '#e8453c', 'shirt': '#e9e9ef'},
 'crew': {'preset': 'builder2', 'skin': '#d9a37e', 'shirt': '#ff8a3d'},
 'lorraine': {'preset': 'teacher2', 'dress': '#ff7eb6'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#3b8de6'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}
SCR = 'paper'

# ================= HOOK
D('hook', DISNEY, "Disney said no to Back to the Future. So did a lot of other studios. About forty times.",
  ('disney', ['cross', 'angry', 'laugh', 'smug'], {}), ('gale', ['sad', 'present', 'shrug'], {'in': True, 'prop': SCR}),
  card=K('FORTY NOS', 0, 'berry', 'BACK TO THE FUTURE'), fx='shake')
D('hook', CINEMA2, "Today it's one of the most loved movies ever. It earned about three hundred eighty million dollars. And it almost had a different name: Spaceman from Pluto.",
  ('kid', ['cheer', 'jump', 'dance', 'excited'], {'prop': 'popcorn'}), ('kid2', ['clap', 'cheer', 'dance'], {'in': True, 'prop': 'popcorn'}),
  card=K('SPACEMAN FROM PLUTO?', 'Spaceman', 'lemon', '$380 MILLION'))
D('hook', FRIDGE, "Buckle up. This is the true story of a time machine that was almost a fridge, and a hero who was almost played by someone else.",
  ('zem', ['present', 'point', 'excited', 'cheer'], {}), ('gale', ['laugh', 'wink', 'present'], {'in': True}),
  card=K('A FRIDGE?!', 'fridge', 'sky'))

# ================= SETUP
D('setup', WRITE, "It starts with two friends, Bob Gale and Robert Zemeckis. They wrote movies together. One day, Bob visited his parents and found his dad's old high school yearbook.",
  ('gale', ['present', 'point', 'think', 'wink'], {'prop': 'book'}), ('zem', ['idle', 'think', 'nod'], {'in': True}),
  card=K('THE YEARBOOK', 'yearbook', 'sky', 'BOB GALE'))
D('setup', WRITE, "He wondered something funny. If I went to school with my dad, would we have been friends? That question gave them an idea for a movie.",
  ('gale', ['think', 'confused', 'point', 'cheer'], {'prop': 'book'}), ('zem', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('WOULD WE BE FRIENDS?', 'friends', 'lemon'))
D('setup', WRITE, "Robert Zemeckis loved the idea for his own reason. His mom's stories about growing up never matched. So what was the truth? He wanted to see it for himself.",
  ('zem', ['think', 'confused', 'point', 'laugh'], {}), ('gale', ['laugh', 'wink', 'clap'], {'in': True}),
  card=K('WHAT REALLY HAPPENED?', 'truth', 'lemon'))
D('setup', WRITE, "Bob and Robert loved the idea. They worked on it for months, writing page after page. That's called a script. It's the text that tells actors what to say and do.",
  ('zem', ['type', 'point', 'present', 'cheer'], {'prop': 'laptop'}), ('gale', ['write', 'think', 'cheer'], {'in': True, 'prop': 'pen'}),
  card=K('WHAT IS A SCRIPT?', 'script', 'sky'))
D('setup', TOWN55, "A teenager named Marty travels back to nineteen fifty-five. And he meets his mom and dad, when they were his age.",
  ('marty', ['wave', 'point', 'confused', 'surprised'], {}), ('lorraine', ['idle', 'talk', 'wave'], {'in': True}),
  card=K('BACK TO 1955', 'fifty-five', 'sky'))
D('setup', TOWN55, "Marty is seventeen in nineteen eighty-five. His best friend is Doc Brown, a wild-haired scientist who builds the time machine. Thirty years earlier, Marty's parents were teenagers too.",
  ('doc', ['present', 'point', 'pitch', 'excited'], {}), ('marty', ['wave', 'idle', 'cheer'], {'in': True}),
  card=K('30 YEARS EARLIER', 'Thirty', 'sky'))
D('setup', DINER, "There's a big problem. His teenage mom falls for Marty, instead of his dad. And if his parents never get together, Marty will never be born.",
  ('lorraine', ['excited', 'dance', 'wink', 'cheer'], {}), ('marty', ['scared', 'shock', 'nervous'], {'in': True}),
  card=K('NEVER BORN?!', 'born', 'berry'))
D('setup', FRIDGE, "In the first drafts, the time machine was not a car. It was a refrigerator. You climbed inside, and got sent to an atomic bomb test. Yes, really. Imagine opening the fridge for a snack, and ending up in the past.",
  ('doc', ['present', 'point', 'pitch', 'cheer'], {}), ('marty', ['confused', 'shock', 'think'], {'in': True}),
  card=K('A TIME-TRAVEL FRIDGE', 'refrigerator', 'lemon'))

# ================= MOCK
D('mock', COL, "First, in September nineteen eighty, they pitched it to Columbia Pictures. Its boss, Frank Price, had liked their earlier movie. So they were hopeful.",
  ('exec2', ['present', 'point', 'think', 'smug'], {}), ('zem', ['pitch', 'excited', 'cheer'], {'in': True}),
  card=K('COLUMBIA PICTURES', 'September', 'sky', 'SEPT 1980'))
D('mock', COL, "Bob and Robert didn't give up. They rewrote the story, again and again, trying to make every studio boss happy.",
  ('gale', ['write', 'type', 'sad', 'determined'], {'prop': 'pen'}), ('zem', ['type', 'think', 'nod'], {'in': True, 'prop': 'laptop'}),
  card=K('REWRITE. REWRITE.', 'rewrote', 'sky'))
D('mock', COL, "They finished a first draft in February nineteen eighty-one. The boss asked for big changes. Later he liked the second draft, but he never said yes.",
  ('exec2', ['think', 'shrug', 'cross', 'idle'], {'prop': SCR}), ('gale', ['sad', 'write', 'nervous'], {'in': True, 'prop': 'pen'}),
  card=K('"MAYBE... NO."', 'February', 'berry'))
D('mock', STUDIO, "A studio is a company that pays for movies. A movie can cost millions of dollars. So studio bosses are careful, and they say no a lot.",
  ('exec', ['present', 'count', 'point', 'cross'], {'prop': 'money'}), ('exec2', ['nod', 'cross', 'shrug'], {'in': True}),
  card=K('MOVIES COST MILLIONS', 'millions', 'sky'))
D('mock', STUDIO, "The writers took the script from studio to studio. And the answers came back. No. No. And no again.",
  ('exec', ['cross', 'bored', 'laugh', 'smug'], {}), ('gale', ['sad', 'present', 'shrug'], {'in': True, 'prop': SCR}),
  card=K('NO. NO. NO.', 'studio', 'berry'))
D('mock', COL, "One studio said it wasn't naughty enough. Other teen comedies at the time were loud and rude. This one felt too sweet to them.",
  ('exec2', ['cross', 'smug', 'point', 'laugh'], {'prop': SCR}), ('zem', ['sad', 'confused', 'facepalm'], {'in': True}),
  card=K('"TOO SWEET"', 'naughty', 'berry'))
D('mock', STUDIO2, "Another said time-travel movies don't make money. A few had flopped before. So why would this one be different?",
  ('exec', ['shrug', 'cross', 'bored', 'laugh'], {}), ('gale', ['sad', 'nervous', 'facepalm'], {'in': True}),
  card=K('TIME TRAVEL FLOPS', 'flopped', 'berry'))
D('mock', DISNEY, "And Disney? Disney thought the plot, where Marty's mom falls for him, was just too awkward for a Disney movie.",
  ('disney', ['cross', 'angry', 'slam', 'laugh'], {'prop': SCR}), ('zem', ['sad', 'embarrassed', 'facepalm'], {'in': True}),
  card=K('"TOO AWKWARD"', 'awkward', 'berry', 'DISNEY'), fx='shake')
D('mock', STUDIO, "In all, the script was turned down more than forty times, between nineteen eighty-one and nineteen eighty-four. Some studios even said no twice.",
  ('exec', ['laugh', 'cross', 'count', 'smug'], {}), ('exec2', ['clap', 'laugh', 'cheer'], {'in': True}),
  card=K('40+ REJECTIONS', 'forty', 'lemon', '1981 - 1984'))
D('mock', STUDIO, "Imagine hearing forty no's. If you got one every school day, you'd be hearing no for eight weeks straight.",
  ('exec', ['laugh', 'cross', 'bored', 'smug'], {}), ('gale', ['sad', 'cry', 'facepalm'], {'in': True}),
  card=K('8 WEEKS OF NO', 'school', 'berry', '40 SCHOOL DAYS'))
D('mock', WRITE, "Zemeckis later wrote that he was depressed. He worried his movie career was over. Imagine working this hard on something, and hearing nobody wants it.",
  ('zem', ['sad', 'cry', 'facepalm', 'think'], {}), ('gale', ['sad', 'shrug', 'idle'], {'in': True}),
  card=K('"MY CAREER IS OVER?"', 'depressed', 'berry'))
D('mock', WRITE, "Then in nineteen eighty-four, Zemeckis directed another adventure movie, Romancing the Stone. It was a big hit. Suddenly, people in Hollywood wanted to listen to him.",
  ('zem', ['cheer', 'jump', 'dance', 'proud'], {}), ('gale', ['clap', 'cheer', 'dance'], {'in': True}),
  card=K('A BIG HIT!', 'hit', 'mint', 'ROMANCING THE STONE'))

# ================= ESC 1: Universal + the title
D('esc1', UNI, "Their friend, the famous director Steven Spielberg, loved the script. He had a company at Universal. At last, a studio said yes.",
  ('spiel', ['cheer', 'present', 'thumbs', 'proud'], {'prop': SCR}), ('gale', ['jump', 'cheer', 'dance'], {'in': True}),
  card=K('YES!', 'yes', 'mint', 'UNIVERSAL'), level=1, fx='shake')
D('esc1', UNI, "Spielberg's film company is called Amblin Entertainment. It made family movies, and it needed a movie like this one. Together, they started planning the big adventure.",
  ('spiel', ['present', 'point', 'cheer', 'proud'], {}), ('gale', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('AMBLIN ENTERTAINMENT', 'Amblin', 'sky'), level=1)
D('esc1', UNI, "Spielberg let Zemeckis direct the movie himself. It was the first movie from Spielberg's company that Spielberg didn't direct.",
  ('spiel', ['point', 'present', 'proud', 'thumbs'], {}), ('zem', ['jump', 'cheer', 'dance'], {'in': True}),
  card=K('ZEMECKIS DIRECTS', 'direct', 'mint'), level=1)
D('esc1', UNI, "The boss of Universal, Sid Sheinberg, had notes. Professor Brown became Doc Brown. Marty's mom was named Lorraine, after his wife. And a pet chimpanzee became a dog.",
  ('sheinberg', ['present', 'point', 'pitch', 'cheer'], {'prop': 'pen'}), ('zem', ['think', 'nod', 'laugh'], {'in': True}),
  card=K('DOC. LORRAINE. A DOG.', 'chimpanzee', 'sky'), level=1)
D('esc1', UNI2, "Then he wrote a memo. Change the title, he said. Call it Spaceman from Pluto.",
  ('sheinberg', ['write', 'present', 'proud', 'point'], {'prop': 'paper'}), ('gale', ['shock', 'confused', 'facepalm'], {'in': True}),
  card=K('SPACEMAN FROM PLUTO', 'title', 'lemon'), level=1, fx='shake')
D('esc1', UNI2, "Bob and Robert hated it. But they were scared to tell the boss. What could they do?",
  ('zem', ['scared', 'nervous', 'facepalm', 'think'], {}), ('gale', ['nervous', 'shrug', 'sad'], {'in': True}),
  card=K('SCARED TO SAY NO', 'scared', 'berry'), level=1)
D('esc1', UNI2, "Steven Spielberg wrote back instead. Hi Sid, thanks for your most humorous memo. We all got a big laugh out of it. Keep them coming.",
  ('spiel', ['write', 'smug', 'wink', 'laugh'], {'prop': 'paper'}), ('sheinberg', ['confused', 'think', 'nervous'], {'in': True}),
  card=K('"KEEP \'EM COMING"', 'humorous', 'lemon', 'SPIELBERG REPLIES'), level=1)
D('esc1', UNI, "Sheinberg got the joke. The title stayed Back to the Future. Phew.",
  ('sheinberg', ['embarrassed', 'laugh', 'shrug', 'facepalm'], {}), ('spiel', ['smug', 'cheer', 'clap'], {'in': True}),
  card=K('TITLE SAVED', 'title', 'mint'), level=1)

# ================= ESC 2: DeLorean + Marty swap
D('esc2', FRIDGE, "Next, the time machine. A fridge? Spielberg worried that kids would copy it, climb inside, and get stuck. Fridge doors can be hard to open from the inside. Time for a new plan.",
  ('spiel', ['present', 'point', 'scared', 'cross'], {}), ('kid', ['excited', 'point', 'nervous'], {'in': True}),
  card=K('NO FRIDGES!', 'worried', 'berry', 'KIDS COULD GET STUCK'), level=2)
D('esc2', SET2, "So they picked a car instead. The DeLorean, a silver sports car with doors that swing up like wings.",
  ('doc', ['present', 'point', 'cheer', 'proud'], {}), ('marty', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('THE DELOREAN', 'DeLorean', 'sky', 'DOORS LIKE WINGS'), level=2, vehicles=[DELOR])
D('esc2', TOWN55, "To people in nineteen fifty-five, it would look like a spaceship landing on their street. A perfect time machine.",
  ('doc', ['shock', 'point', 'cheer', 'excited'], {}), ('lorraine', ['scared', 'shock', 'wave'], {'in': True}),
  card=K('A SPACESHIP?!', 'spaceship', 'lemon'), level=2, vehicles=[DELOR])
D('esc2', SET2, "Even Doc Brown's dog had a different start. His name is Einstein. But in early drafts, he was a chimpanzee named Shemp.",
  ('doc', ['present', 'point', 'laugh', 'cheer'], {}), ('kid', ['laugh', 'point', 'clap'], {'in': True}),
  card=K('EINSTEIN THE DOG', 'Einstein', 'sky', 'WAS A CHIMP: SHEMP'), level=2, vehicles=[DELOR])
D('esc2', SET, "Filming began in November nineteen eighty-four. The actor playing Marty was Eric Stoltz. He worked hard, and the crew filmed scene after scene.",
  ('stoltz', ['present', 'point', 'think', 'determined'], {}), ('crew', ['type', 'idle', 'cheer'], {'in': True, 'prop': 'clapper'}),
  card=K('FILMING BEGINS', 'November', 'sky', 'NOV 1984'), level=2)
D('esc2', SET, "After about five weeks, the director watched the footage and decided something was wrong. Eric just wasn't right for Marty.",
  ('zem', ['think', 'confused', 'shake', 'sad'], {'prop': 'clapper'}), ('stoltz', ['nervous', 'sad', 'idle'], {'in': True}),
  card=K('NOT RIGHT FOR MARTY', 'wrong', 'berry', 'AFTER 5 WEEKS'), level=2)
D('esc2', SET, "So they changed actors. The star they had wanted from the start was Michael J. Fox. But he was busy starring in a TV show, Family Ties.",
  ('fox', ['wave', 'point', 'think', 'shrug'], {}), ('zem', ['present', 'point', 'cheer'], {'in': True}),
  card=K('MICHAEL J. FOX', 'Michael', 'lemon', 'BUSY: FAMILY TIES'), level=2)
D('esc2', SET, "Michael started on January fifteenth, nineteen eighty-five. He said yes without even reading the script first.",
  ('fox', ['present', 'point', 'cheer', 'wink'], {}), ('crew', ['clap', 'cheer', 'wave'], {'in': True, 'prop': 'clapper'}),
  card=K('JAN 15, 1985', 'January', 'lemon', 'NEW MARTY'), level=2)
D('esc2', HOME, "So Michael did both. He filmed his TV show in the day. Then he drove to the movie set, and filmed at night.",
  ('fox', ['type', 'dance', 'bored', 'cheer'], {'prop': 'laptop'}), ('lorraine', ['clap', 'cheer', 'wave'], {'in': True}),
  card=K('TV BY DAY, MOVIE BY NIGHT', 'night', 'sky'), level=2)
D('esc2', HOME, "For about two months, he slept only five hours a night. He must have been so tired. But the movie got its Marty.",
  ('fox', ['sleep', 'cry', 'sad', 'surprised'], {}), ('lorraine', ['laugh', 'clap', 'cheer'], {'in': True}),
  card=K('5 HOURS OF SLEEP', 'hours', 'mint'), level=2)
D('esc2', SET, "Everything Eric had already filmed had to be shot again with Michael. That took weeks, and a lot of tired people.",
  ('crew', ['type', 'angry', 'facepalm', 'sad'], {'prop': 'clapper'}), ('zem', ['present', 'point', 'shrug'], {'in': True}),
  card=K('SHOOT IT ALL AGAIN', 'again', 'berry'), level=2)
D('esc2', UNI3, "Changing actors cost about three million dollars or more, and weeks of reshooting. In the end, the movie cost nineteen million dollars.",
  ('sheinberg', ['facepalm', 'sad', 'count', 'shrug'], {'prop': 'money'}), ('exec', ['shock', 'cry', 'sad'], {'in': True}),
  card=K('$3 MILLION EXTRA', 'million', 'berry', 'TOTAL: $19 MILLION'), level=2)

# ================= ESC 3: release
D('esc2', SET2, "Filming finally wrapped on April twenty-sixth, nineteen eighty-five, after one hundred seven days of work.",
  ('zem', ['cheer', 'jump', 'dance', 'clap'], {}), ('gale', ['clap', 'cheer', 'dance'], {'in': True}),
  card=K('107 DAYS OF FILMING', 'wrapped', 'mint'), level=2, vehicles=[DELOR])
D('esc3', UNI3, "Sheinberg wanted more days in the busy summer. So he moved the release date. Back to the Future would open on July third, nineteen eighty-five.",
  ('sheinberg', ['point', 'present', 'proud', 'cheer'], {}), ('exec', ['nod', 'think', 'nervous'], {'in': True}),
  card=K('JULY 3, 1985', 'July', 'lemon'), level=3)
D('esc3', UNI3, "The date kept moving, too. First May, then June, then July, then August. Waiting for a movie is hard, even for the studio.",
  ('exec', ['think', 'shrug', 'point', 'nervous'], {}), ('sheinberg', ['count', 'think', 'cross'], {'in': True}),
  card=K('MAY. JUNE. JULY...', 'moving', 'sky'), level=3)
D('esc3', UNI3, "He guessed those extra days could be worth around forty million dollars. Studio bosses really do count every day.",
  ('sheinberg', ['count', 'present', 'cheer', 'wink'], {'prop': 'money'}), ('exec', ['think', 'nod', 'clap'], {'in': True}),
  card=K('~$40 MILLION', 'forty', 'lemon', 'FROM EXTRA DAYS'), level=3)
D('esc3', CINEMA, "On opening weekend, in about fourteen hundred theaters, it earned eleven point three million dollars. A good start. But the best part was still to come.",
  ('kid', ['cheer', 'jump', 'dance', 'excited'], {'prop': 'popcorn'}), ('kid2', ['clap', 'cheer', 'wave'], {'in': True, 'prop': 'popcorn'}),
  card=K('$11.3 MILLION', 'eleven', 'mint', 'OPENING WEEKEND'), level=3)
D('esc3', CINEMA, "Word spread. Kids told their friends. Parents went too. People wanted to see Marty race a clock tower, and a DeLorean hit eighty-eight miles per hour.",
  ('kid2', ['talk', 'point', 'cheer', 'dance'], {}), ('kid', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('88 MPH!', 'eighty-eight', 'sky'), level=3)
D('esc3', NEWS2, "By the end of the year, it had earned about three hundred eighty million dollars around the world. It was the biggest movie of nineteen eighty-five.",
  ('anchor', ['talk', 'shock', 'present', 'cheer'], {'prop': 'cheque:$381 MILLION'}),
  card=K('$381 MILLION', 'eighty', 'lemon', 'BIGGEST OF 1985'), level=3, fx='shake')
D('esc3', NEWS2, "That's about twenty times what it cost to make. Remember all those no's? They suddenly looked a bit silly.",
  ('anchor', ['talk', 'point', 'laugh', 'wink'], {'prop': 'paper'}),
  card=K('20 TIMES THE COST', 'twenty', 'mint'), level=3)

# ================= YOU SEE
D('yousee', STUDIO, "You see, the studios looked at other movies. Rude comedies were selling tickets. Time travel looked risky. They played it safe.",
  ('exec', ['present', 'point', 'cross', 'smug'], {}), ('exec2', ['nod', 'cross', 'shrug'], {'in': True}),
  card=K('THEY PLAYED IT SAFE', 'safe', 'sky'))
D('yousee', STUDIO, "Here's the funny part. The thing that scared them, a mom falling for her own son, was the thing people couldn't stop talking about.",
  ('exec2', ['shock', 'point', 'think', 'facepalm'], {}), ('exec', ['confused', 'shrug', 'laugh'], {'in': True}),
  card=K('SCARY = FUNNY', 'talking', 'lemon'))
D('yousee', STUDIO, "A studio's whole job is guessing what people will like. And guessing is hard. Even smart bosses guess wrong, and that's okay.",
  ('exec', ['think', 'shrug', 'point', 'laugh'], {}), ('exec2', ['nod', 'shrug', 'laugh'], {'in': True}),
  card=K('GUESSING IS HARD', 'guessing', 'sky'))
D('yousee', WRITE, "But the writers had a simple question. What if you met your parents when they were teenagers? Everyone in the audience had parents.",
  ('gale', ['pitch', 'point', 'present', 'wink'], {}), ('zem', ['clap', 'cheer', 'thumbs'], {'in': True}),
  card=K('MEET YOUR PARENTS', 'parents', 'lemon'))
D('yousee', WRITE, "That idea was easy to explain, and fun to picture. And that is why it worked, even after forty no's.",
  ('zem', ['present', 'proud', 'cheer', 'point'], {}), ('gale', ['laugh', 'clap', 'dance'], {'in': True}),
  card=K('EASY TO PICTURE', 'picture', 'mint'))

# ================= PAYOFF
D('payoff', CINEMA2, "Kids still buy tickets for re-releases, and families still watch it together on movie night. Not bad for a script that nobody wanted.",
  ('kid', ['cheer', 'present', 'dance', 'excited'], {'prop': 'popcorn'}), ('kid2', ['clap', 'cheer', 'wave'], {'in': True, 'prop': 'popcorn'}),
  card=K('MOVIE NIGHT HIT', 'together', 'mint'))
D('payoff', CINEMA2, "The film led to two sequels, in nineteen eighty-nine and nineteen ninety. The DeLorean became one of the most famous cars in movie history.",
  ('kid', ['cheer', 'jump', 'dance', 'cheer'], {}), ('kid2', ['clap', 'dance', 'cheer'], {'in': True}),
  card=K('2 SEQUELS', 'sequels', 'mint'), fx='shake')
D('payoff', NEWS2, "Spaceman from Pluto sounds fun, honestly. But can you imagine kids shouting, great Scott, in a movie with that title?",
  ('anchor', ['talk', 'laugh', 'point', 'wink'], {'prop': 'paper'}),
  card=K('SPACEMAN FROM PLUTO?', 'Spaceman', 'lemon'))
D('payoff', SET, "And Eric Stoltz? In twenty ten, some of his old scenes finally showed up on the Blu-ray, for fans to watch. Funny to see a different Marty.",
  ('stoltz', ['wave', 'present', 'laugh', 'shrug'], {}), ('fox', ['laugh', 'clap', 'cheer'], {'in': True}),
  card=K('THE OTHER MARTY', 'Stoltz', 'sky', 'SEEN IN 2010'))
D('payoff', SET2, "And that fridge idea? Gone forever. Even Marty is glad he didn't have to climb into a refrigerator to save his family.",
  ('marty', ['laugh', 'present', 'cheer', 'wink'], {}), ('doc', ['clap', 'laugh', 'cheer'], {'in': True}),
  card=K('NO FRIDGE. THANKS.', 'fridge', 'lemon'), vehicles=[DELOR])
D('payoff', DISNEY, "The studios that said no, forty times, sat and watched a movie they could have made turn into a legend.",
  ('disney', ['sad', 'facepalm', 'cry', 'shrug'], {}), ('exec', ['sad', 'cry', 'facepalm'], {'in': True}),
  card=K('THEY SAID NO', 'forty', 'berry'))
D('payoff', CINEMA, "Studios said no more than forty times. Audiences said yes, again and again.",
  ('gale', ['proud', 'cheer', 'dance', 'present'], {'prop': SCR}), ('zem', ['clap', 'cheer', 'dance'], {'in': True}),
  card=K('40 NOS. THEN A LEGEND.', 'Audiences', 'mint'), fx='shake')
D('outro', LOT, "Follow for more true stories like this.",
  ('gale', ['wave'], {'prop': SCR}), ('zem', ['wave'], {}), cam={'shot': 'wide', 'on': ['gale', 'zem'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'back_to_the_future_forty_nos', 'long': True,
  'highlight': ['Back', 'Future', 'Disney', 'forty', 'million', 'DeLorean', 'Spielberg', 'Spaceman', 'Pluto', 'fridge', 'no', 'Fox', 'Marty'],
  'caps': [['twenty ten', '2010'], ['nineteen eighty-one', '1981'], ['nineteen eighty-four', '1984'], ['nineteen eighty-five', '1985'], ['nineteen eighty-nine', '1989'], ['nineteen ninety', '1990'], ['nineteen fifty-five', '1955'],
           ['three hundred eighty million dollars', '$380 million'], ['eleven point three million dollars', '$11.3 million'], ['nineteen million dollars', '$19 million'], ['three million dollars', '$3 million'], ['eighty-eight', '88'], ['forty', '40']],
  'cast': CAST,
  'thumb': {'top': 'REJECTED 40 TIMES', 'big': '40 NOS', 'pill': 'BACK TO THE FUTURE', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'disney', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle', 'no': 'cross', 'yes': 'thumbs'}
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
json.dump(story, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
