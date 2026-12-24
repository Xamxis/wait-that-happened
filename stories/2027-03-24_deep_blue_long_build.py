# Generator for the 2027-03-24 long video (Deep Blue vs Kasparov: "as smart as an alarm clock", the glitch, the rematch), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread J.
# python3 stories/2027-03-24_deep_blue_long_build.py <out.json>
import json, sys, re
B = []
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
def T(part, loc, say, *casts, card=None, **kw):
    cast = [c(a[0], a[1], a[2], say, **a[3]) for a in casts]
    b(part, loc, say, cast, card=card, **kw)
def A(id, at, poses, **kw): return (id, at, poses, kw)

CH = 'chess'
CH2 = 'chess:#3a6ea5'
# ---------------- locations
SCHOOL = {'type': 'school', 'board': 'CHESS CLUB'}
STAGE = {'type': 'concert', 'screen': 'KASPAROV\nvs DEEP BLUE'}
STAGE2 = {'type': 'concert', 'screen': 'NEW YORK 1997\nREMATCH'}
STAGE3 = {'type': 'concert', 'screen': 'GAME 6'}
LAB = {'type': 'lab', 'board': 'DEEP BLUE', 'props': [{'type': 'serverRack', 'at': [3.0, -2.2]}, {'type': 'serverRack', 'at': [4.0, -2.2]}]}
LAB2 = {'type': 'lab', 'board': '200 MILLION\nPER SECOND', 'props': [{'type': 'serverRack', 'at': [3.0, -2.2]}, {'type': 'serverRack', 'at': [4.0, -2.2]}, {'type': 'oldComputer', 'at': [-3.4, -1.6]}]}
IBM = {'type': 'boardroom', 'sign': 'IBM', 'screen': 'BEAT KASPAROV'}
IBM2 = {'type': 'boardroom', 'sign': 'IBM', 'screen': 'NO REMATCH'}
NEWS = {'type': 'newsroom', 'screen': 'COMPUTER BEATS\nCHESS CHAMPION', 'sign': 'WORLD NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': '3½ - 2½', 'sign': 'WORLD NEWS'}
NEWS3 = {'type': 'newsroom', 'screen': 'DEEP BLUE\nDISMANTLED', 'sign': 'WORLD NEWS'}
HALL = {'type': 'airport', 'dest': 'HAMBURG'}
LIVING = {'type': 'living', 'tv': False, 'wall': '#e8e0d0', 'props': [{'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'lampFloor', 'at': [-3.4, -5.0]}]}
PARK = {'type': 'park'}
MUSEUM = {'type': 'museum', 'sign': 'COMPUTER HISTORY', 'props': [{'type': 'serverRack', 'at': [2.4, -1.8]}]}
TOWN = {'type': 'town', 'sign': 'NEW YORK', 'night': True}
COURT = {'type': 'courtroom'}
LOT = {'type': 'lot', 'props': [{'type': 'serverRack', 'at': [3.2, -1.4]}]}

CAST = {
 'kas': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#2a1d12', 'hairStyle': 'slick', 'jacket': '#2f3a55', 'tie': '#ffd23f', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'hsu': {'preset': 'coder1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'spiky', 'shirt': '#3b8de6', 'glasses': True, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'campbell': {'preset': 'inventor2', 'skin': '#f5d0b0', 'hair': '#8a6a3a', 'hairStyle': 'swoop', 'jacket': '#4a4a58', 'tie': '#ffffff', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'gm': {'preset': 'teacher1', 'skin': '#d9a37e', 'hair': '#2a1d12', 'hairStyle': 'swoop', 'glasses': True, 'shirt': '#e8a33d', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'boss': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#1f4fa8', 'tie': '#ffffff', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'kid': {'preset': 'student1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'spiky', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student1', 'skin': '#b9805a', 'hair': '#1d1d24', 'hairStyle': 'curly', 'shirt': '#2fa050'},
 'fan': {'preset': 'grandpa1', 'skin': '#f2c4a0'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
T('hook', STAGE, "He called a supercomputer as smart as an alarm clock.",
  A('kas', [-1.2, -0.4], ['smug', 'laugh', 'cross', 'laugh'], prop='chess'), A('hsu', [1.2, -0.4], ['nervous', 'sad', 'facepalm'], face=-1),
  card={'big': 'ALARM CLOCK?!', 'sub': 'SAID THE CHESS CHAMPION', 'at': 0, 'color': 'lemon'}, fx='shake')
T('hook', STAGE, "Then that alarm clock beat him at chess, in front of the whole world. And he said the computer must have cheated.",
  A('kas', [-1.2, -0.4], ['shock', 'angry', 'slam', 'facepalm'], prop='chess'), A('campbell', [1.2, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='chess:#3a6ea5'),
  card={'big': 'BEATEN BY A COMPUTER', 'at': 'beat', 'color': 'berry'})
T('hook', LAB, "This is the true story of Garry Kasparov, the best chess player of his time, and a computer called Deep Blue.",
  A('kas', [-1.4, -0.4], ['proud', 'present', 'point', 'cheer'], prop='chess'), A('hsu', [1.0, -0.4], ['excited', 'type', 'wave'], face=-1, prop='laptop'),
  card={'big': 'KASPAROV VS DEEP BLUE', 'sub': 'TRUE STORY', 'at': 'Garry', 'color': 'lemon'})
T('hook', LAB, "And a strange glitch that may have changed the whole match.",
  A('campbell', [-1.2, -0.4], ['think', 'point', 'surprised', 'shock'], prop='tablet'), A('hsu', [1.2, -0.4], ['type', 'confused', 'nervous'], face=-1, prop='laptop'),
  card={'big': 'THE GLITCH', 'at': 'glitch', 'color': 'berry'}, fx='flash')

# ================= SETUP
T('setup', SCHOOL, "Let's start with chess. It is a game for two players. Each side gets sixteen pieces on a board with sixty-four squares. Trap the other player's king, and you win.",
  A('kid', [-1.4, -0.4], ['present', 'point', 'think', 'cheer'], prop='chess'), A('kid2', [1.0, -0.4], ['think', 'idle', 'point'], face=-1, prop='chess:#3a6ea5'),
  card={'big': '64 SQUARES', 'sub': '16 PIECES EACH', 'at': 'sixty-four', 'color': 'sky'})
T('setup', SCHOOL, "The secret of chess is thinking ahead. If I move here, you move there, then I move here. The more moves ahead you can see, the better you play.",
  A('kid', [-1.4, -0.4], ['think', 'point', 'present', 'excited'], prop='chess'), A('kid2', [1.0, -0.4], ['think', 'shock', 'confused', 'point'], face=-1, prop='chess:#3a6ea5'),
  card={'big': 'THINK AHEAD', 'at': 'ahead', 'color': 'mint'})
T('setup', STAGE, "Nobody in the world thought ahead better than Garry Kasparov. In nineteen eighty-five, he became world champion at just twenty-two years old. At that time, he was the youngest champion ever.",
  A('kas', [-1.2, -0.4], ['wave', 'proud', 'cheer', 'present'], prop='trophy', enter=[-6, -0.4]), A('fan', [1.4, -0.4], ['clap', 'cheer', 'clap'], face=-1),
  card={'big': 'WORLD CHAMPION AT 22', 'sub': 'GARRY KASPAROV, 1985', 'at': 'champion', 'color': 'lemon'})
T('setup', HALL, "He was so good that he did not fear computers. In nineteen eighty-seven in Hamburg, he played thirty-two chess computers at the same time. And he won every single game.",
  A('kas', [-1.2, -0.4], ['cheer', 'present', 'point', 'dance'], prop='chess'), A('hsu', [1.2, -0.4], ['shock', 'sad', 'facepalm'], face=-1, prop='laptop'),
  card={'big': '32 COMPUTERS', 'sub': 'HE WON ALL 32', 'at': 'thirty-two', 'color': 'berry'}, fx='flash')
T('setup', LAB, "Meanwhile, a student at Carnegie Mellon University named Feng-hsiung Hsu was building chess chips. Chips are the tiny brains inside computers. His chess machines got stronger and stronger.",
  A('hsu', [-1.4, -0.4], ['type', 'present', 'excited', 'cheer'], prop='laptop'), A('campbell', [1.0, -0.4], ['think', 'point', 'clap'], face=-1),
  card={'big': 'CHESS CHIPS', 'sub': 'FENG-HSIUNG HSU', 'at': 'chips', 'color': 'sky'})
T('setup', IBM, "In nineteen eighty-nine, the big computer company IBM hired Hsu and his friends Murray Campbell and Thomas Anantharaman. Their job was simple to say, and super hard to do: build a machine that beats the world chess champion.",
  A('boss', [-1.2, -0.4], ['talk', 'present', 'point', 'cheer'], prop='contract'), A('hsu', [1.0, -0.4], ['nervous', 'excited', 'think'], face=-1), A('campbell', [2.8, -0.4], ['idle', 'think', 'nervous'], face=-1),
  card={'big': 'IBM: BEAT THE CHAMPION', 'sub': '1989', 'at': 'hired', 'color': 'lemon'})
T('setup', LAB, "Their early machine was called Deep Thought. That name comes from a giant fictional computer in a funny science-fiction book, The Hitchhiker's Guide to the Galaxy. In the book, that computer needs millions of years to answer one question.",
  A('hsu', [-1.4, -0.4], ['talk', 'laugh', 'present', 'point'], prop='laptop'), A('campbell', [1.0, -0.4], ['laugh', 'clap', 'think'], face=-1, prop='book'),
  card={'big': 'DEEP THOUGHT', 'sub': 'NAMED AFTER A BOOK', 'at': 'fictional', 'color': 'lemon'})
T('setup', LAB, "And Deep Thought was no joke. In nineteen eighty-eight, it beat Bent Larsen, a famous Danish grandmaster. A grandmaster is a chess player with the highest title there is. Computers were getting scary good.",
  A('campbell', [-1.4, -0.4], ['cheer', 'present', 'clap', 'dance'], prop='tablet'), A('hsu', [1.0, -0.4], ['excited', 'cheer', 'clap'], face=-1, prop='laptop'),
  card={'big': 'BEATS A GRANDMASTER', 'sub': '1988', 'at': 'Larsen', 'color': 'sky'})
T('setup', STAGE, "That same year, their early computer, called Deep Thought, played Kasparov in a two-game match. Kasparov won both games. IBM went back to the drawing board.",
  A('kas', [-1.2, -0.4], ['laugh', 'cheer', 'smug', 'clap'], prop='chess'), A('campbell', [1.2, -0.4], ['sad', 'facepalm', 'cry'], face=-1, prop='chess:#3a6ea5'),
  card={'big': 'KASPAROV 2 – 0', 'sub': 'DEEP THOUGHT, 1989', 'at': 'both', 'color': 'mint'})
T('setup', LAB, "How does a computer play chess? It tries a move. Then it tries every answer to that move. Then every answer to that answer, again and again, like a giant tree with branches. At the end of each branch, it gives a score, and it picks the best one.",
  A('hsu', [-1.4, -0.4], ['talk', 'present', 'point', 'think'], prop='laptop'), A('campbell', [1.0, -0.4], ['point', 'type', 'cheer'], face=-1, prop='tablet'),
  card={'big': 'MOVE → ANSWER → ANSWER', 'sub': 'A GIANT TREE OF MOVES', 'at': 'giant', 'color': 'mint'})
T('setup', LAB, "Then they renamed the machine Deep Blue and kept upgrading it. By nineteen ninety-six, Deep Blue could look at about one hundred million chess positions every second. A position is just one picture of the board.",
  A('hsu', [-1.4, -0.4], ['type', 'present', 'point', 'cheer'], prop='laptop'), A('campbell', [1.0, -0.4], ['present', 'excited', 'clap'], face=-1, prop='tablet'),
  card={'big': '100 MILLION PER SECOND', 'sub': 'POSITIONS', 'at': 'hundred', 'color': 'sky'})

# ================= MOCK
T('mock', STAGE, "Kasparov was not worried. Later he called Deep Blue an alien opponent. And he joked that it was about as intelligent as your alarm clock.",
  A('kas', [-1.2, -0.4], ['smug', 'laugh', 'cross', 'laugh'], prop='chess'), A('gm', [1.4, -0.4], ['laugh', 'clap', 'idle'], face=-1),
  card={'big': '"AS SMART AS AN ALARM CLOCK"', 'at': 'alarm', 'color': 'berry'}, fx='shake')
T('mock', STAGE, "And a computer has some big advantages. It never gets nervous. It never gets hungry or sleepy. It never sighs, and nobody can stare it down across the table. A funny kind of opponent.",
  A('kas', [-1.2, -0.4], ['think', 'cross', 'smug', 'idle'], prop='chess'), A('hsu', [1.2, -0.4], ['idle', 'type', 'wave'], face=-1, prop='laptop'),
  card={'big': 'NEVER NERVOUS', 'at': 'nervous', 'color': 'sky'})
T('mock', STAGE, "February tenth, nineteen ninety-six. Philadelphia. A six-game match, with four hundred thousand dollars for the winner. Kasparov sits down across from the Deep Blue team. Everyone expects him to win.",
  A('kas', [-1.2, -0.4], ['think', 'smug', 'present', 'idle'], prop='chess', enter=[-6, -0.4]), A('hsu', [1.2, -0.4], ['nervous', 'type', 'think'], face=-1, prop='laptop'),
  card={'big': 'FEB 10, 1996', 'sub': 'PHILADELPHIA · $400,000 PRIZE', 'at': 'February', 'color': 'sky'})
T('mock', STAGE, "Game one starts. And Deep Blue wins! It is the first time a computer ever beats a reigning world champion in a normal tournament game.",
  A('hsu', [-1.2, -0.4], ['cheer', 'dance', 'clap', 'jump' if False else 'cheer'], prop='laptop'), A('kas', [1.2, -0.4], ['shock', 'sad', 'dizzy', 'facepalm'], face=-1, prop='chess'),
  card={'big': 'COMPUTER WINS!', 'sub': 'FIRST TIME EVER', 'at': 'wins', 'color': 'lemon'}, fx='flash')
T('mock', STAGE, "Here is the odd part. In that game, Deep Blue pushes a little pawn to a square where it can be captured. Kasparov was amazed. He later called it a wonderful and extremely human move.",
  A('hsu', [-1.2, -0.4], ['present', 'type', 'cheer', 'wink'], prop='laptop'), A('kas', [1.2, -0.4], ['surprised', 'think', 'shock', 'confused'], face=-1, prop='chess'),
  card={'big': '"EXTREMELY HUMAN"', 'sub': 'ABOUT A COMPUTER MOVE', 'at': 'pawn', 'color': 'lemon'})
T('mock', NEWS, "The news spreads fast. A computer just beat the best chess player on the planet. Well, one game of it, anyway. Newspapers around the world print the story.",
  A('anchor', [0.7, -0.5], ['talk', 'shock', 'point', 'present'], face=-1, prop='paper'),
  card={'big': 'COMPUTER BEATS CHAMPION', 'at': 'beat', 'color': 'sky'})
T('mock', STAGE, "Kasparov was shaken. He later wrote that he could smell a new kind of intelligence across the table. Not an alarm clock. Something new.",
  A('kas', [-1.2, -0.4], ['think', 'scared', 'confused', 'surprised'], prop='chess'), A('campbell', [1.2, -0.4], ['smug', 'proud', 'wink'], face=-1),
  card={'big': '"A NEW KIND OF INTELLIGENCE"', 'at': 'smell', 'color': 'berry'})

# ================= ESC1: 1996 comeback
T('esc1', STAGE, "But Kasparov is a champion. He studied the machine and found its weak spots. Deep Blue was brilliant at calculating, but it could be stiff and not very flexible.",
  A('kas', [-1.2, -0.4], ['think', 'point', 'excited', 'cheer'], prop='chess'), A('gm', [1.4, -0.4], ['talk', 'point', 'think'], face=-1),
  card={'big': 'FINDING ITS WEAK SPOTS', 'at': 'weak', 'color': 'mint'}, level=1)
T('esc1', STAGE, "He changed his opening a little, and suddenly Deep Blue could not find a plan. Kasparov decided its intelligence was a weird kind, an inflexible kind. And he used that to win the match.",
  A('kas', [-1.2, -0.4], ['present', 'point', 'smug', 'cheer'], prop='chess'), A('campbell', [1.2, -0.4], ['confused', 'nervous', 'facepalm'], face=-1, prop='tablet'),
  card={'big': 'NO PLAN!', 'sub': 'THE MACHINE GETS STUCK', 'at': 'plan', 'color': 'mint'}, level=1)
T('esc1', STAGE, "Kasparov won three games, drew two more, and took the match four to two. Afterwards, he joked that it made him think he still had a few years left.",
  A('kas', [-1.2, -0.4], ['cheer', 'clap', 'dance', 'proud'], prop='trophy'), A('hsu', [1.2, -0.4], ['sad', 'nervous', 'shrug'], face=-1),
  card={'big': 'KASPAROV WINS 4 – 2', 'at': 'four', 'color': 'mint'}, level=1)
T('esc1', IBM, "So IBM asked for a rematch. And this time, they wanted to be ready. The team had one year to make Deep Blue much, much stronger.",
  A('boss', [-1.2, -0.4], ['talk', 'slam', 'point', 'cheer'], prop='paper'), A('hsu', [1.0, -0.4], ['nervous', 'think', 'excited'], face=-1),
  card={'big': 'ONE YEAR TO UPGRADE', 'at': 'rematch', 'color': 'sky'}, level=1)
T('esc1', LAB2, "First, speed. The new Deep Blue could check about two hundred million positions every second. That is twice as fast as the one before. It filled two tall cabinets with thirty processors and four hundred eighty special chess chips.",
  A('hsu', [-1.4, -0.4], ['present', 'point', 'type', 'cheer'], prop='laptop'), A('campbell', [0.6, -0.4], ['present', 'clap', 'excited'], face=-1, prop='tablet'),
  card={'big': '200 MILLION PER SECOND', 'sub': '480 CHESS CHIPS', 'at': 'speed', 'color': 'lemon'}, level=1)
T('esc1', LAB2, "Second, chess knowledge. They hired a real grandmaster, Joel Benjamin, to teach the machine. Its opening book held over four thousand positions and seven hundred thousand grandmaster games.",
  A('gm', [-1.4, -0.4], ['talk', 'present', 'point', 'think'], prop='chess'), A('hsu', [0.6, -0.4], ['type', 'think', 'cheer'], face=-1, prop='laptop'),
  card={'big': '700,000 GAMES', 'sub': 'IN ITS MEMORY', 'at': 'grandmaster', 'color': 'sky'}, level=1)
T('esc1', LAB2, "It also got a cheat sheet for the end of the game. When only a few pieces are left, Deep Blue knew the perfect answer for every position with five pieces or fewer. No guessing, no mistakes.",
  A('campbell', [-1.4, -0.4], ['present', 'point', 'type', 'cheer'], prop='tablet'), A('hsu', [0.6, -0.4], ['clap', 'excited', 'point'], face=-1, prop='laptop'),
  card={'big': 'PERFECT ENDINGS', 'sub': '5 PIECES OR FEWER', 'at': 'cheat', 'color': 'lemon'}, level=1)
T('esc1', LOT, "Now think about what that means. In the three minutes Deep Blue had for one move, it could look at around a hundred billion positions. A person might manage a few moves a minute. It was like racing a rocket on a bicycle.",
  A('kid', [-1.4, 0.0], ['think', 'surprised', 'shock', 'cheer'], prop='chess'), A('kid2', [1.0, 0.0], ['excited', 'point', 'laugh'], face=-1, prop='chess:#3a6ea5'),
  card={'big': '100 BILLION', 'sub': 'POSITIONS PER MOVE', 'at': 'billion', 'color': 'mint'}, level=1)

# ================= ESC2: 1997 rematch games 1-2
T('esc2', TOWN, "May third, nineteen ninety-seven, New York City. The rematch begins. Six games again. This time, the winner gets seven hundred thousand dollars.",
  A('kas', [-1.0, 0.0], ['wave', 'present', 'proud', 'idle'], prop='chess', enter=[-6, 0.0]), A('hsu', [1.4, 0.0], ['wave', 'nervous', 'idle'], face=-1, prop='laptop', enter=[6, 0.0]),
  card={'big': 'MAY 3, 1997', 'sub': 'NEW YORK · REMATCH', 'at': 'May', 'color': 'sky'}, level=2)
T('esc2', STAGE2, "Game one goes to Kasparov. He wins in forty-five moves. But something very weird happens near the end, on move forty-four.",
  A('kas', [-1.2, -0.4], ['cheer', 'clap', 'proud', 'point'], prop='chess'), A('hsu', [1.2, -0.4], ['sad', 'confused', 'nervous'], face=-1, prop='laptop'),
  card={'big': 'MOVE 44', 'sub': 'SOMETHING WEIRD HAPPENS', 'at': 'weird', 'color': 'lemon'}, level=2)
T('esc2', STAGE2, "Deep Blue is losing. And suddenly it makes a strange rook move that seems to make no sense at all. Why would a super-smart computer do that?",
  A('kas', [-1.2, -0.4], ['confused', 'think', 'surprised', 'shock'], prop='chess'), A('campbell', [1.2, -0.4], ['nervous', 'confused', 'facepalm'], face=-1, prop='tablet'),
  card={'big': 'A SENSELESS MOVE?', 'at': 'strange', 'color': 'berry'}, level=2)
T('esc2', LAB, "Years later, the team's Murray Campbell said a bug probably caused it. According to a story told in the book The Signal and the Noise, the computer got stuck and just picked a move at random.",
  A('campbell', [-1.4, -0.4], ['talk', 'point', 'shrug', 'laugh'], prop='tablet'), A('hsu', [1.0, -0.4], ['type', 'facepalm', 'laugh'], face=-1, prop='laptop'),
  card={'big': 'A BUG!', 'sub': 'A RANDOM MOVE', 'at': 'bug', 'color': 'lemon'}, level=2, fx='shake')
T('esc2', STAGE2, "But Kasparov did not know that. He thought: a machine this strong must have seen something deeper than I can. Maybe it is far better than I thought. And that thought followed him into game two.",
  A('kas', [-1.2, -0.4], ['think', 'nervous', 'scared', 'sad'], prop='chess'), A('gm', [1.4, -0.4], ['talk', 'point', 'think'], face=-1),
  card={'big': 'IS IT THAT GOOD?', 'at': 'deeper', 'color': 'berry'}, level=2)
T('esc2', STAGE2, "In game two, Deep Blue plays a quiet, clever pawn move. Grandmaster Yasser Seirawan later calls it an incredibly refined move. Kasparov can hardly believe a computer thought of it.",
  A('hsu', [-1.2, -0.4], ['cheer', 'present', 'point', 'excited'], prop='laptop'), A('kas', [1.2, -0.4], ['shock', 'scared', 'angry', 'confused'], face=-1, prop='chess'),
  card={'big': '"INCREDIBLY REFINED"', 'at': 'clever', 'color': 'lemon'}, level=2)
T('esc2', STAGE2, "Kasparov is rattled. After the forty-fifth move, he gives up and resigns. Later, experts found that he may have been able to save a draw. He gave up too soon.",
  A('kas', [-1.2, -0.4], ['sad', 'facepalm', 'cry', 'sad'], prop='chess'), A('campbell', [1.2, -0.4], ['cheer', 'clap', 'surprised'], face=-1),
  card={'big': 'HE RESIGNS', 'sub': 'MAYBE IT WAS A DRAW', 'at': 'gives', 'color': 'berry'}, level=2, fx='shake')
T('esc2', STAGE2, "Then Kasparov gets angry. He says IBM must have cheated. Maybe a human grandmaster secretly helped the computer on that move. He demands a rematch, to find out the truth.",
  A('kas', [-1.2, -0.4], ['angry', 'slam', 'point', 'cross'], prop='chess'), A('boss', [1.2, -0.4], ['cross', 'shrug', 'smug'], face=-1),
  card={'big': '"YOU CHEATED!"', 'sub': 'SAID KASPAROV', 'at': 'cheated', 'color': 'berry'}, level=2, fx='shake')
T('esc2', IBM2, "IBM said no. The team said the computer played all by itself, and nobody secretly helped. Kasparov later took back his claim. But that night, he was furious.",
  A('boss', [-1.2, -0.4], ['cross', 'talk', 'shrug', 'smug'], prop='paper'), A('kas', [1.0, -0.4], ['angry', 'point', 'cross'], face=-1),
  card={'big': 'IBM SAYS: NO CHEATING', 'at': 'itself', 'color': 'sky'}, level=2)

# ================= ESC3: games 3-6
T('esc3', STAGE2, "Games three, four and five are all draws. In a draw, neither player wins. Kasparov is tired. Deep Blue never gets tired. It just keeps calculating.",
  A('kas', [-1.2, -0.4], ['sad', 'think', 'dizzy', 'facepalm'], prop='chess'), A('hsu', [1.2, -0.4], ['type', 'idle', 'wave'], face=-1, prop='laptop'),
  card={'big': '3 DRAWS IN A ROW', 'at': 'draws', 'color': 'sky'}, level=3)
T('esc3', STAGE2, "The score is one and a half to one and a half. Everything depends on game six, played on May eleventh. Millions of people are watching the news.",
  A('kid', [-1.4, -0.4], ['excited', 'point', 'nervous'], face=1), A('kid2', [1.0, -0.4], ['nervous', 'clap', 'excited'], face=-1),
  card={'big': 'SCORE: 2½ – 2½', 'sub': 'GAME 6 DECIDES', 'at': 'game', 'color': 'lemon'}, level=3)
T('esc3', STAGE3, "Kasparov plays a sneaky opening called the Caro-Kann. And on move eight, Deep Blue does something nobody expects. It sacrifices a knight, which means it gives away a piece on purpose to get a better position.",
  A('hsu', [-1.2, -0.4], ['present', 'point', 'cheer', 'excited'], prop='laptop'), A('kas', [1.2, -0.4], ['surprised', 'shock', 'scared', 'confused'], face=-1, prop='chess'),
  card={'big': 'KNIGHT SACRIFICE', 'sub': 'MOVE 8', 'at': 'sacrifices', 'color': 'berry'}, level=3, fx='shake')
T('esc3', STAGE3, "Kasparov is trapped. His position falls apart move by move. After only nineteen moves, he stands up and resigns. Later he said, I lost my fighting spirit.",
  A('kas', [-1.2, -0.4], ['sad', 'cry', 'facepalm', 'sad'], prop='chess'), A('gm', [1.4, -0.4], ['shock', 'sad', 'idle'], face=-1),
  card={'big': 'GAME OVER: 19 MOVES', 'sub': '"I LOST MY FIGHTING SPIRIT"', 'at': 'nineteen', 'color': 'berry'}, level=3)
T('esc3', STAGE3, "Even the experts in the hall were surprised. Grandmaster John Fedorowicz said that everybody was shocked Kasparov resigned, because his position did not even look lost. The champion simply could not take any more.",
  A('gm', [-1.4, -0.4], ['talk', 'shock', 'shrug', 'think'], prop='chess'), A('kid', [1.0, -0.4], ['surprised', 'confused', 'shock'], face=-1),
  card={'big': '"IT DIDN\'T LOOK LOST"', 'sub': 'GRANDMASTER FEDOROWICZ', 'at': 'surprised', 'color': 'sky'}, level=3)
T('esc3', STAGE3, "Final score: Deep Blue three and a half, Kasparov two and a half. For the first time ever, a computer beats a reigning world champion in a whole match under normal tournament rules.",
  A('hsu', [-1.2, -0.4], ['cheer', 'dance', 'clap', 'cheer'], prop='laptop'), A('campbell', [1.2, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='tablet'),
  card={'big': '3½ – 2½', 'sub': 'FIRST MATCH WIN FOR A COMPUTER', 'at': 'Final', 'color': 'lemon'}, level=3, fx='flash')
T('esc3', NEWS2, "Newspapers and TV stations around the world cover it. For many people, it feels like the moment machines became smarter than humans. For the Deep Blue team, it is the best day of their lives.",
  A('anchor', [0.7, -0.5], ['talk', 'shock', 'present', 'cheer'], face=-1, prop='tablet'),
  card={'big': 'MACHINE BEATS MAN', 'at': 'Newspapers', 'color': 'sky'}, level=3)
T('esc3', IBM, "The Deep Blue team won seven hundred thousand dollars. Kasparov got four hundred thousand. And one more thing: some people said that was the point for IBM, to get the whole world talking about its name.",
  A('boss', [-1.2, -0.4], ['count', 'cheer', 'present', 'smug'], prop='cheque:$700,000'), A('hsu', [1.0, -0.4], ['cheer', 'clap', 'wink'], face=-1),
  card={'big': '$700,000', 'sub': 'FOR THE WINNERS', 'at': 'dollars', 'color': 'lemon'}, level=3)
T('esc3', IBM2, "Kasparov wanted another match. IBM said no. Then it took Deep Blue apart and never played it again. The champion never got his rematch.",
  A('kas', [-1.2, -0.4], ['point', 'angry', 'sad', 'cry'], prop='chess'), A('boss', [1.0, -0.4], ['cross', 'shrug', 'smug'], face=-1),
  card={'big': 'NO REMATCH', 'sub': 'DEEP BLUE TAKEN APART', 'at': 'apart', 'color': 'berry'}, level=3, fx='shake')

# ================= YOU SEE
T('yousee', LAB, "You see, Deep Blue did not think like a person. It had no feelings and no plan. It simply checked more moves than any human ever could, and picked the one with the best score.",
  A('hsu', [-1.4, -0.4], ['talk', 'present', 'point', 'type'], prop='laptop'), A('campbell', [0.8, -0.4], ['think', 'idle', 'point'], face=-1, prop='tablet'),
  card={'big': 'MORE MOVES CHECKED', 'at': 'person', 'color': 'sky'}, level=3)
T('yousee', LAB, "And here is the funny thing. Deep Blue could not do anything except chess. It could not play checkers. It could not tell a joke. It could not even say hello. It was a one-trick champion.",
  A('campbell', [-1.4, -0.4], ['talk', 'shrug', 'laugh', 'point'], prop='tablet'), A('hsu', [1.0, -0.4], ['laugh', 'clap', 'wave'], face=-1, prop='laptop'),
  card={'big': 'ONLY CHESS', 'at': 'checkers', 'color': 'sky'}, level=3)
T('yousee', LAB2, "And it was never really just a machine against a man. Behind the machine stood a whole team of scientists and grandmasters. Kasparov was playing against all of them at once.",
  A('hsu', [-1.4, -0.4], ['present', 'point', 'cheer', 'clap'], prop='laptop'), A('gm', [0.6, -0.4], ['present', 'proud', 'wave'], face=-1), A('campbell', [2.4, -0.4], ['clap', 'cheer', 'wave'], face=-1),
  card={'big': 'A WHOLE TEAM', 'at': 'team', 'color': 'mint'}, level=3)

# ================= PAYOFF
T('payoff', COURT, "Many years later, Kasparov changed his mind. In twenty sixteen, he said he now had more respect for the Deep Blue team. And he added that today's chess programs are far stronger than Deep Blue ever was.",
  A('kas', [-1.2, -0.4], ['talk', 'shrug', 'think', 'proud'], prop='chess'), A('hsu', [1.0, -0.4], ['smile' if False else 'wave', 'proud', 'clap'], face=-1, prop='laptop'),
  card={'big': 'RESPECT', 'sub': 'KASPAROV, 2016', 'at': 'changed', 'color': 'lemon'})
T('payoff', COURT, "He also said something very honest. Looking at the games again, he felt that neither he nor Deep Blue had played all that well by today's standards. Both of them made mistakes. Only one of them got angry about it.",
  A('kas', [-1.2, -0.4], ['talk', 'shrug', 'laugh', 'think'], prop='chess'), A('gm', [1.0, -0.4], ['laugh', 'clap', 'idle'], face=-1),
  card={'big': 'BOTH MADE MISTAKES', 'at': 'honest', 'color': 'mint'})
T('payoff', LIVING, "Today, free chess programs on a normal computer or phone play better than Deep Blue did. Kids all over the world can practice against them for free, at any hour. The old champion's biggest rival now lives in your pocket.",
  A('kid', [-1.4, -3.6], ['cheer', 'present', 'point', 'excited'], prop='tablet'), A('kid2', [0.8, -3.6], ['think', 'clap', 'surprised'], face=-1, prop='chess:#3a6ea5'),
  card={'big': 'STRONGER THAN DEEP BLUE', 'sub': 'ON A PHONE', 'at': 'free', 'color': 'mint'})
T('payoff', MUSEUM, "And Deep Blue? Pieces of it are in museums now. One rack of its computers stands in the Computer History Museum in California. Another is in the National Museum of American History.",
  A('kid', [-1.4, -0.4], ['present', 'point', 'excited', 'wave'], prop='chess'), A('kid2', [0.4, -0.4], ['surprised', 'point', 'clap'], face=-1),
  card={'big': 'NOW IN MUSEUMS', 'at': 'museums', 'color': 'sky'})
T('payoff', MUSEUM, "A computer that Kasparov once compared to an alarm clock turned out to be a wake-up call for the whole world. And the world has been awake ever since.",
  A('kas', [-1.2, -0.4], ['proud', 'present', 'laugh', 'wave'], prop='chess'), A('hsu', [1.0, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='laptop'),
  card={'big': 'THE ALARM CLOCK', 'sub': 'THAT WOKE UP THE WORLD', 'at': 'alarm', 'color': 'lemon'}, fx='shake')
b('outro', MUSEUM, "Follow for more true stories like this.",
  [c('kas', [-1.6, -0.4], ['wave'], "Follow", prop='chess'), c('hsu', [0.0, -0.3], ['wave'], "Follow", prop='laptop'), c('campbell', [1.6, -0.2], ['cheer'], "Follow", face=-1)],
  cam={'shot': 'wide', 'on': ['kas', 'hsu', 'campbell'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'deep_blue_alarm_clock_beat_kasparov', 'long': True,
  'highlight': ['Kasparov', 'Deep Blue', 'alarm', 'chess', 'IBM', 'computer', 'bug', 'cheated', 'champion', 'million', 'billion', 'resigns', 'rematch', 'Deep Thought'],
  'caps': [['nineteen eighty-five', '1985'], ['nineteen eighty-seven', '1987'], ['nineteen eighty-nine', '1989'], ['nineteen ninety-six', '1996'], ['nineteen ninety-seven', '1997'], ['twenty sixteen', '2016'],
           ['four hundred thousand dollars', '$400,000'], ['seven hundred thousand dollars', '$700,000'], ['four hundred thousand', '$400,000'],
           ['one hundred million', '100 million'], ['two hundred million', '200 million'], ['a hundred billion', '100 billion'], ['four hundred eighty', '480'], ['seven hundred thousand', '700,000'],
           ['sixty-four', '64'], ['thirty-two', '32'], ['sixteen', '16'], ['thirty processors', '30 processors'], ['forty-five', '45'], ['nineteen moves', '19 moves'], ['forty-four', '44'], ['three and a half', '3½'], ['two and a half', '2½'], ['one and a half', '1½']],
  'cast': CAST,
  'thumb': {'top': 'SMART AS AN', 'big': 'ALARM CLOCK?', 'pill': 'KASPAROV VS DEEP BLUE', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'kas', 'pose': 'shock', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle', 'no': 'cross', 'yes': 'thumbs', 'idea': 'excited'}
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
