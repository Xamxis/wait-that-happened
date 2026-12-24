# Generator for the 2027-03-14 long video (Disneyland: Walt's folly + the worst opening day), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread G.
# python3 stories/2027-03-14_disneyland_long_build.py <out.json>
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
FIG = 'soldier'
def beat(part, loc, say, specs, card=None, **kw):
    cast = []
    for k, s in enumerate(specs):
        id, x, z, poses = s[0], s[1], s[2], s[3]
        o = dict(s[4]) if len(s) > 4 else {}
        if k == 1 and 'face' not in o: o['face'] = -1
        cast.append(c(id, [x, z], poses, say, **o))
    b(part, loc, say, cast, card=card, **kw)
FIG = 'paper'
P1, P2 = (-1.4, -0.4), (1.2, -0.4)      # normal locations
R1, R2 = (-4.6, -3.4), (-2.8, -2.6)     # boardroom
L1, L2 = (-1.4, 0.0), (1.4, 0.0)        # open lots / parks
def p(id, pos, poses, **o): return (id, pos[0], pos[1], poses, o)
def beat(part, loc, say, specs, card=None, **kw):
    cast = []
    for k, s in enumerate(specs):
        id, x, z, poses = s[0], s[1], s[2], s[3]
        o = dict(s[4]) if len(s) > 4 else {}
        if k == 1 and 'face' not in o: o['face'] = -1
        cast.append(c(id, [x, z], poses, say, **o))
    b(part, loc, say, cast, card=card, **kw)
# ---------------- locations
OFFICE = {'type': 'startup', 'sign': 'DISNEY STUDIO', 'board': 'NEW PARK?'}
PARKLA = {'type': 'park', 'props': [{'type': 'balloons', 'at': [-3.2, -1.6]}, {'type': 'kite', 'at': [3.2, -1.4]}]}
GROVE = {'type': 'park', 'props': [{'type': 'stump', 'at': [-3.0, -1.4]}, {'type': 'ladder', 'at': [3.0, -1.2]}, {'type': 'woodFence', 'at': [0, -5]}]}
BANK = {'type': 'boardroom', 'sign': 'BANK', 'screen': 'NO LOAN'}
BANK2 = {'type': 'boardroom', 'sign': 'BANK', 'screen': 'DISNEYLAND?'}
ABC = {'type': 'boardroom', 'sign': 'ABC TV', 'screen': 'DISNEYLAND SHOW'}
HOUSE = {'type': 'living', 'tv': False, 'wall': '#f4efe2', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}
SITE = {'type': 'lot', 'props': [{'type': 'constructionCrane', 'at': [-5, -7]}, {'type': 'scaffolding', 'at': [4, -4]}, {'type': 'trafficCone', 'at': [-3, -1.2]}, {'type': 'trafficCone', 'at': [3, -1.2]}]}
SITE2 = {'type': 'lot', 'props': [{'type': 'forklift', 'at': [4, -3]}, {'type': 'cardboardBox', 'at': [-3, -1.2]}, {'type': 'ladder', 'at': [3, -1.2]}]}
MAIN = {'type': 'town', 'sign': 'MAIN STREET'}
MAIN2 = {'type': 'town', 'sign': 'MAIN STREET', 'golden': True}
CASTLE = {'type': 'castle', 'flag': 'DISNEYLAND', 'props': [{'type': 'castleTower', 'at': [0, -9], 's': 1.3}, {'type': 'balloons', 'at': [3.4, -1.6]}]}
GATE = {'type': 'lot', 'props': [{'type': 'flagPole', 'at': [-3.4, -1.6]}, {'type': 'balloons', 'at': [3.2, -1.4]}, {'type': 'kiosk', 'at': [0, -6]}]}
DINER = {'type': 'diner', 'sign': 'SOLD OUT'}
FOUNT = {'type': 'park', 'props': [{'type': 'fountain', 'at': [0, -6]}, {'type': 'vendingMachine', 'at': [3.6, -2.0]}]}
RIVER = {'type': 'harbour', 'props': [{'type': 'boat', 'at': [3.2, -3.0], 's': 1.3}]}
TV = {'type': 'newsroom', 'screen': 'LIVE: DISNEYLAND', 'sign': 'ABC TV'}
RIDES = {'type': 'park', 'props': [{'type': 'ferrisWheel', 'at': [-5, -9], 's': 0.7}, {'type': 'balloons', 'at': [3.2, -1.4]}, {'type': 'trafficCone', 'at': [-3, -1.2]}]}
KIDROOM = {'type': 'living', 'tv': False, 'wall': '#d9e4f5', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}
CAST = {
 'walt': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#2a1d12', 'hairStyle': 'slick', 'jacket': '#4a5a6a', 'shirt': '#ffffff', 'tie': '#c0392b', 'mustache': True, 'beard': False, 'glasses': False, 'earrings': False, 'lashes': False},
 'roy': {'preset': 'ceo1', 'skin': '#e8b894', 'hair': '#9a9aa6', 'hairStyle': 'bald', 'jacket': '#2f4f3a', 'tie': '#ffd23f', 'glasses': True, 'beard': False, 'mustache': False, 'build': 'round'},
 'banker': {'preset': 'banker1', 'skin': '#f2c4a0', 'vest': '#2b3a5a', 'tie': '#2f6fd8'},
 'banker2': {'preset': 'lawyer1', 'skin': '#d9a37e', 'jacket': '#4a4a58', 'tie': '#e8453c'},
 'owner': {'preset': 'investor2', 'skin': '#f5d0b0'},
 'abc': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#4a3320', 'hairStyle': 'slick', 'jacket': '#6b4de6', 'tie': '#ffffff', 'glasses': True, 'beard': False, 'mustache': False},
 'worker': {'preset': 'builder1', 'skin': '#f5d0b0', 'hair': '#4a3320', 'shirt': '#ff8a3d', 'beard': False, 'earrings': False, 'lashes': False},
 'worker2': {'preset': 'builder2', 'skin': '#d9a37e', 'shirt': '#2b9d5a'},
 'fake': {'preset': 'clerk2', 'skin': '#d9a37e', 'shirt': '#3a3a48', 'hat': {'type': 'cap', 'color': '#222222'}},
 'host': {'preset': 'host1', 'skin': '#f2c4a0'},
 'host2': {'preset': 'host2', 'skin': '#e8b894'},
 'cam': {'preset': 'cameraman1'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'dress': '#ff7eb6'},
 'mom': {'preset': 'teacher2', 'dress': '#3b8de6'},
 'dad': {'preset': 'clerk2', 'skin': '#f5d0b0', 'shirt': '#e9e9ef', 'tie': '#2b9d5a'},
 'guest': {'preset': 'tourist2'},
 'guest2': {'preset': 'grandpa1'},
 'cook': {'preset': 'chef1'},
 'captain': {'preset': 'captain1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
beat('hook', CASTLE, "The happiest place on Earth once had the worst opening day ever.",
  [p('walt', L1, ['cheer', 'present', 'cheer', 'facepalm'], prop='paper'), p('kid', L2, ['excited', 'cheer', 'sad'], prop='balloon')],
  card={'big': 'WORST OPENING DAY', 'sub': 'DISNEYLAND, 1955', 'at': 0, 'color': 'lemon'}, fx='shake')
beat('hook', MAIN, "Fake tickets. Melting streets. Dry water fountains. And a riverboat that tilted.",
  [p('guest', L1, ['sad', 'shock', 'fall', 'angry'], prop='paper'), p('dad', L2, ['wipe', 'angry', 'facepalm'], prop='sign:HOT!')],
  card={'big': 'FAKE TICKETS', 'sub': 'STICKY STREETS. NO WATER.', 'at': 'Fake', 'color': 'berry'})
beat('hook', BANK, "Bankers said the whole thing would ruin Walt Disney. Then three point six million people came in one year.",
  [p('banker', R1, ['laugh', 'smug', 'cross', 'facepalm'], prop='money'), p('walt', R2, ['idle', 'smug', 'cheer', 'laugh'], prop='cheque:$17 MILLION')],
  card={'big': '3.6 MILLION GUESTS', 'sub': 'IN YEAR ONE', 'at': 'million', 'color': 'mint'})
beat('hook', CASTLE, "This is the true story of Disneyland. And how one messy day turned into a legend.",
  [p('walt', L1, ['wave', 'point', 'present', 'cheer'], prop='paper'), p('kid2', L2, ['excited', 'clap', 'cheer'], prop='balloon')],
  card={'big': 'DISNEYLAND', 'sub': 'TRUE STORY', 'at': 'Disneyland', 'color': 'sky'})
# ================= SETUP
beat('setup', OFFICE, "Here is a question for you. Could you build a giant park in just one year? Walt tried. And the story gets wilder from here.",
  [p('walt', P1, ['pitch', 'point', 'present', 'cheer'], prop='paper', enter=[-6, -0.4]), p('roy', P2, ['confused', 'shrug', 'laugh'], enter=[6, -0.4])],
  card={'big': 'A PARK IN ONE YEAR?', 'at': 'question', 'color': 'sky'})
beat('setup', OFFICE, "Our story starts in California, with a man who drew cartoons. Walt Disney was already famous. His mouse, Mickey, was loved all over the world.",
  [p('walt', P1, ['wave', 'proud', 'point', 'cheer'], prop='pen', enter=[-6, -0.4]), p('roy', P2, ['idle', 'clap', 'laugh'], enter=[6, -0.4])],
  card={'big': 'WALT DISNEY', 'sub': 'MICKEY MOUSE', 'at': 'California', 'color': 'sky'})
beat('setup', OFFICE, "He had even made Snow White, the first full-length cartoon movie. People called that a folly, too. A folly is a silly idea that is sure to fail. But it was a giant hit.",
  [p('walt', P1, ['talk', 'point', 'present', 'cheer'], prop='clapper'), p('roy', P2, ['think', 'nod', 'clap', 'cheer'])],
  card={'big': 'A FOLLY?', 'sub': 'FOLLY = SILLY IDEA', 'at': 'folly', 'color': 'lemon'})
beat('setup', PARKLA, "On weekends, Walt took his two young daughters to a park in Los Angeles. It had an old merry-go-round.",
  [p('walt', L1, ['wave', 'idle', 'point', 'smile'], enter=[-6, 0.0]), p('kid2', L2, ['excited', 'cheer', 'dance'], prop='balloon', enter=[6, 0.0])],
  card={'big': 'LOS ANGELES', 'sub': 'THE OLD MERRY-GO-ROUND', 'at': 'Angeles', 'color': 'sky'})
beat('setup', PARKLA, "In those days, most amusement parks were mainly for kids. The grown-ups waited on benches, bored, holding everybody's coats.",
  [p('mom', L1, ['sad', 'think', 'shrug', 'facepalm'], prop='bag'), p('dad', L2, ['sad', 'sleep', 'think'], face=-1, prop='coffee')],
  card={'big': 'PARENTS = BORED', 'sub': 'RIDES WERE FOR KIDS', 'at': 'benches', 'color': 'berry'})
beat('setup', PARKLA, "The girls rode the horses, round and round. And Walt sat on a bench and watched, just like all the other parents.",
  [p('kid2', L1, ['dance', 'cheer', 'excited'], prop='balloon'), p('walt', L2, ['think', 'idle', 'sad', 'think'], face=-1)],
  card={'big': 'ROUND AND ROUND', 'sub': 'PARENTS JUST WATCH', 'at': 'horses', 'color': 'mint'})
beat('setup', PARKLA, "That is when the idea popped into his head. What if there was a clean, friendly place where kids and grown-ups could have fun together?",
  [p('walt', L1, ['think', 'surprised', 'point', 'cheer'], prop='paper'), p('mom', L2, ['clap', 'laugh', 'cheer'], enter=[6, 0.0])],
  card={'big': 'FUN FOR EVERYONE', 'sub': 'KIDS + GROWN-UPS', 'at': 'idea', 'color': 'lemon'})
beat('setup', OFFICE, "Walt wanted something different. A park with stories inside it, where you walk into a movie, instead of just watching one.",
  [p('walt', P1, ['think', 'pitch', 'point', 'excited'], prop='clapper'), p('roy', P2, ['confused', 'think', 'surprised'])],
  card={'big': 'WALK INTO A MOVIE', 'at': 'stories', 'color': 'mint'})
beat('setup', OFFICE, "He called it Disneyland. A whole land with a castle, jungle boats, spaceships, and a real train that circles the whole park.",
  [p('walt', P1, ['pitch', 'point', 'present', 'excited'], prop='paper'), p('roy', P2, ['confused', 'surprised', 'think'], prop='paper')],
  card={'big': 'DISNEYLAND', 'sub': 'CASTLE. BOATS. SPACESHIPS. TRAIN.', 'at': 'called', 'color': 'sky'})
beat('setup', GROVE, "First he needed land. He picked a hundred sixty acres of orange trees in a town called Anaheim. That's more than a hundred football fields.",
  [p('walt', L1, ['point', 'present', 'wave', 'cheer'], prop='paper'), p('worker', L2, ['idle', 'confused', 'shrug'], prop='shovel', enter=[6, 0.0])],
  card={'big': '160 ACRES', 'sub': '100+ FOOTBALL FIELDS', 'at': 'acres', 'color': 'lemon'})
beat('setup', GROVE, "Where there were orange trees, he would build a castle. Where there were oranges, he would build a rocket.",
  [p('walt', L1, ['dream', 'point', 'excited', 'cheer'], prop='paper'), p('worker', L2, ['confused', 'laugh', 'shrug'], prop='shovel')],
  card={'big': 'ORANGES -> ROCKETS', 'at': 'castle', 'color': 'mint'})
# ================= MOCK
beat('mock', BANK, "So Walt went to see the bankers. A bank lends money, if it believes you will pay it back. These bankers thought the project would lead to ruin.",
  [p('banker', R1, ['cross', 'shake', 'wave', 'cross'], prop='money'), p('walt', R2, ['pitch', 'sad', 'facepalm'], prop='paper')],
  card={'big': '"IT WILL RUIN HIM"', 'sub': 'THE BANKERS', 'at': 'ruin', 'color': 'berry'})
beat('mock', BANK, "Imagine asking a bank for millions to build something nobody had ever built. A castle and rockets, next to a jungle river, in an orange grove. Of course they stared.",
  [p('banker', R1, ['think', 'confused', 'laugh', 'facepalm'], prop='paper'), p('banker2', R2, ['laugh', 'shrug', 'cross'], face=-1, prop='money')],
  card={'big': 'A CASTLE IN AN ORANGE GROVE?', 'at': 'Imagine', 'color': 'berry'})
beat('mock', OFFICE, "Even Walt's big brother and business partner, Roy, thought it was too risky. And Roy was the one who handled the money.",
  [p('roy', P1, ['cross', 'shake', 'sad', 'cross'], prop='money'), p('walt', P2, ['pitch', 'sad', 'shrug'], prop='paper')],
  card={'big': 'EVEN ROY WORRIED', 'sub': 'THE MONEY BROTHER', 'at': 'Roy', 'color': 'berry'})
beat('mock', PARKLA, "Some people in Hollywood called it Walt's folly. An amusement park owner scoffed, why would a cartoon guy run a park?",
  [p('owner', L1, ['laugh', 'smug', 'cross', 'laugh'], prop='popcorn'), p('walt', L2, ['sad', 'think', 'determined'], prop='paper')],
  card={'big': '"WALT\'S FOLLY"', 'at': 'folly', 'color': 'berry'})
beat('mock', OFFICE, "Walt just smiled. He believed the park would work, even if nobody else did. And he started making plans anyway.",
  [p('walt', P1, ['smug', 'determined', 'point', 'wink'], prop='paper'), p('roy', P2, ['sad', 'shrug', 'think'], face=-1)],
  card={'big': 'HE KEPT GOING', 'at': 'smiled', 'color': 'sky'})
beat('esc1', HOUSE, "So Walt sold his holiday house. He also borrowed money against his life insurance. He was betting everything he had.",
  [p('walt', P1, ['sad', 'present', 'point', 'determined'], prop='sign:FOR SALE'), p('roy', P2, ['shock', 'facepalm', 'nervous'], prop='contract')],
  card={'big': 'ALL IN', 'sub': 'HOUSE SOLD + INSURANCE LOAN', 'at': 'house', 'color': 'lemon'}, level=1)
beat('esc1', ABC, "Then Roy had a smart idea. Walt would make a weekly TV show called Disneyland. In return, the TV company ABC would help pay for the park.",
  [p('roy', R1, ['pitch', 'point', 'present', 'cheer'], prop='contract'), p('abc', R2, ['think', 'nod', 'thumbs', 'cheer'], prop='money')],
  card={'big': 'TV SHOW = PARK MONEY', 'sub': 'ABC SAYS YES', 'at': 'smart', 'color': 'mint'}, level=1)
beat('esc1', ABC, "ABC became a partner, with about a third of the park. And the show worked like a weekly advertisement for the park.",
  [p('abc', R1, ['present', 'cheer', 'clap', 'laugh'], prop='cheque:ABC'), p('walt', R2, ['wink', 'proud', 'cheer'], prop='contract')],
  card={'big': 'ABC OWNS 1/3', 'sub': 'A WEEKLY AD', 'at': 'third', 'color': 'sky'}, level=1)
beat('esc1', TV, "The show started in October nineteen fifty-four. Every week, kids at home watched Walt show them the park being built.",
  [p('walt', (0.7, -0.5), ['talk', 'present', 'point', 'wave'], prop='paper', face=-1)],
  card={'big': 'OCTOBER 1954', 'sub': 'THE DISNEYLAND TV SHOW', 'at': 'October', 'color': 'lemon'}, level=1)
# ================= ESC 2: building
beat('esc1', SITE, "From the first orange tree pulled out to opening day, it took exactly one year and one day. Try cleaning your room that fast!",
  [p('worker', L1, ['cheer', 'point', 'present', 'dance'], prop='shovel', enter=[-6, 0.0]), p('worker2', L2, ['excited', 'cheer', 'clap'], prop='toolbox', enter=[6, 0.0])],
  card={'big': '1 YEAR + 1 DAY', 'at': 'orange', 'color': 'lemon'}, level=1)
beat('esc2', SITE, "In July nineteen fifty-four, the bulldozers rolled in, and the orange trees came out. Walt had just one year to finish.",
  [p('worker', L1, ['point', 'present', 'cheer', 'excited'], prop='shovel', enter=[-6, 0.0]), p('worker2', L2, ['idle', 'sad', 'wipe'], prop='toolbox', enter=[6, 0.0])],
  card={'big': 'ONE YEAR', 'sub': 'JULY 1954', 'at': 'bulldozers', 'color': 'lemon'}, level=2)
beat('esc2', SITE, "The whole park cost seventeen million dollars. That was a giant pile of money in nineteen fifty-five. So Walt had to hurry, and hurry, and hurry.",
  [p('walt', L1, ['count', 'present', 'point', 'nervous'], prop='cheque:$17 MILLION'), p('roy', L2, ['shock', 'facepalm', 'nervous'], prop='money', face=-1)],
  card={'big': '$17 MILLION', 'at': 'seventeen', 'color': 'lemon'}, level=2)
beat('esc2', SITE2, "Then came trouble number one. A strike. Plumbers and asphalt workers stopped working. That means no pipes and no fresh road, right when everything was due.",
  [p('worker', L1, ['angry', 'slam', 'cross', 'angry'], prop='sign:STRIKE'), p('worker2', L2, ['cross', 'shrug', 'sad'], prop='sign:STRIKE')],
  card={'big': 'STRIKE!', 'sub': 'PLUMBERS + ASPHALT CREWS', 'at': 'strike', 'color': 'berry'}, level=2)
beat('esc2', SITE2, "Workers raced the clock. They painted and planted until the last minute. Some weeds were still sticking out along the boat rides.",
  [p('worker', L1, ['point', 'run', 'present', 'cheer'], prop='crayon'), p('worker2', L2, ['idle', 'excited', 'wipe'], prop='shovel')],
  card={'big': 'RACING THE CLOCK', 'at': 'painted', 'color': 'lemon'}, level=2)
beat('esc2', OFFICE, "Walt had told everyone the date on TV. July seventeenth, nineteen fifty-five. He could not move it. Millions of people were already watching.",
  [p('walt', P1, ['nervous', 'point', 'present', 'determined'], prop='paper'), p('roy', P2, ['shake', 'sad', 'facepalm'], face=-1)],
  card={'big': 'JULY 17, 1955', 'sub': 'THE DATE CAN\'T MOVE', 'at': 'July', 'color': 'sky'}, level=2)
beat('esc2', GATE, "The plan was a big opening party. About fifteen thousand special guests were invited, workers, reporters, and famous friends. Each one got a ticket.",
  [p('walt', L1, ['wave', 'present', 'cheer', 'proud'], prop='paper'), p('guest', L2, ['wave', 'excited', 'cheer'], prop='paper', enter=[6, 0.0])],
  card={'big': '15,000 INVITED', 'sub': 'ONE TICKET EACH', 'at': 'fifteen', 'color': 'mint'}, level=2)
beat('esc2', GATE, "But some sneaky people had a plan of their own.",
  [p('fake', L1, ['smug', 'point', 'wink', 'laugh'], prop='paper'), p('walt', L2, ['idle', 'confused', 'think'], prop='paper')],
  card={'big': 'BUT...', 'at': 'sneaky', 'color': 'berry'}, level=2)
# ================= ESC 3: opening day
beat('esc3', GATE, "Counterfeiters made fake tickets and sold them. Counterfeit means fake, but looking real. Thousands of people showed up with them.",
  [p('fake', L1, ['present', 'count', 'smug', 'cheer'], prop='paper'), p('guest', L2, ['cheer', 'present', 'dance'], prop='paper', enter=[6, 0.0])],
  card={'big': 'FAKE TICKETS', 'sub': 'COUNTERFEIT = LOOKS REAL', 'at': 'Counterfeiters', 'color': 'berry'}, level=3, fx='shake')
beat('esc3', GATE, "Think about it. Thousands of people, all with perfect-looking tickets, all walking through the gate, all thinking, today is my lucky day.",
  [p('guest', L1, ['cheer', 'present', 'dance', 'wave'], prop='paper'), p('guest2', L2, ['cheer', 'clap', 'wave'], prop='paper', enter=[6, 0.0])],
  card={'big': 'LUCKY DAY?', 'at': 'perfect', 'color': 'mint'}, level=3)
beat('esc3', MAIN, "By morning, the highway was jammed for seven miles. Families sat in hot cars for hours. Some kids even had to go to the bathroom on the roadside.",
  [p('dad', L1, ['sad', 'angry', 'facepalm', 'angry'], prop='phone'), p('kid', L2, ['sad', 'dizzy', 'cry'])],
  card={'big': '7 MILES OF TRAFFIC', 'at': 'highway', 'color': 'berry'}, level=3,
  vehicles=[{'id': 'c1', 'type': 'car', 'col': '#2f6fd8', 'from': [-30, 6], 'to': [30, 6], 'dur': 24, 'cruise': True}, {'id': 'c2', 'type': 'car', 'col': '#e8453c', 'from': [-34, 8], 'to': [26, 8], 'dur': 24, 'cruise': True}])
beat('esc3', MAIN, "Seven miles is longer than a hundred football fields in a row. Imagine your car crawling that whole way, in the summer sun.",
  [p('dad', L1, ['sad', 'angry', 'facepalm', 'sleep'], prop='phone'), p('mom', L2, ['sad', 'angry', 'shrug'], face=-1)],
  card={'big': '100+ FOOTBALL FIELDS', 'sub': 'OF CARS', 'at': 'Seven', 'color': 'sky'}, level=3,
  vehicles=[{'id': 'c3', 'type': 'car', 'col': '#ffd23f', 'from': [-30, 6], 'to': [30, 6], 'dur': 26, 'cruise': True}])
beat('esc3', GATE, "Inside, the park was planned for fifteen thousand guests. In the end, about twenty-eight thousand people got in. That's almost double.",
  [p('walt', L1, ['shock', 'count', 'facepalm', 'nervous'], prop='paper'), p('guest', L2, ['cheer', 'clap', 'excited'], enter=[6, 0.0]), p('guest2', (3.2, 0.3), ['wave', 'cheer', 'clap'], face=-1, enter=[8, 0.3])],
  card={'big': '28,000 GUESTS', 'sub': 'PLANNED: 15,000', 'at': 'twenty-eight', 'color': 'lemon'}, level=3)
beat('esc3', GATE, "Twenty-eight thousand people is like filling a big soccer stadium, with a castle in the middle.",
  [p('guest', L1, ['shock', 'point', 'cheer', 'clap'], prop='paper'), p('kid', L2, ['excited', 'cheer', 'dance'], face=-1, enter=[6, 0.0])],
  card={'big': 'A FULL STADIUM', 'at': 'soccer', 'color': 'lemon'}, level=3)
beat('esc3', GATE, "One clever guy even put a ladder against the fence. He charged five dollars a person to climb over. Sneaky, but not very legal.",
  [p('fake', L1, ['present', 'point', 'smug', 'count'], prop='money'), p('guest', L2, ['excited', 'cheer', 'point'], prop='money', enter=[6, 0.0])],
  card={'big': '$5 TO CLIMB IN', 'at': 'ladder', 'color': 'lemon'}, level=3)
beat('esc3', MAIN2, "Then there was the heat. It hit almost one hundred degrees. And the fresh asphalt on Main Street turned soft and sticky, like warm chewing gum.",
  [p('guest', L1, ['sad', 'wipe', 'fall', 'dizzy'], prop='paper'), p('mom', L2, ['sad', 'angry', 'facepalm'], prop='sign:HOT!')],
  card={'big': '100 DEGREES', 'sub': 'STICKY STREETS', 'at': 'heat', 'color': 'berry'}, level=3)
beat('esc3', MAIN2, "That is about thirty-eight degrees Celsius. Hot enough to melt your ice cream in seconds.",
  [p('kid', L1, ['sad', 'cry', 'angry'], prop='cone'), p('mom', L2, ['sad', 'wipe', 'shrug'], face=-1)],
  card={'big': '38 DEGREES CELSIUS', 'at': 'Celsius', 'color': 'berry'}, level=3)
beat('esc3', MAIN2, "Women's high heels sank into the tar. So people hopped and wobbled and struggled up Main Street. The street wanted to keep their shoes.",
  [p('mom', L1, ['fall', 'scared', 'angry', 'facepalm']), p('guest', L2, ['shock', 'laugh', 'dizzy'])],
  card={'big': 'STUCK IN THE TAR', 'at': 'heels', 'color': 'berry'}, level=3, fx='shake')
beat('esc3', DINER, "People got hungry and thirsty. But the snack stands and restaurants ran out of food and drinks. Within hours, the shelves were empty.",
  [p('cook', (-1.4, -1.2), ['shock', 'facepalm', 'cry', 'slam'], prop='sign:SOLD OUT'), p('dad', (1.2, -1.2), ['sad', 'angry', 'shrug'], enter=[6, -1.2])],
  card={'big': 'RAN OUT OF FOOD', 'at': 'hungry', 'color': 'berry'}, level=3)
beat('esc3', FOUNT, "And water? A plumbers' strike left many drinking fountains dry. Walt had to pick: working toilets, or working fountains.",
  [p('walt', L1, ['think', 'present', 'point', 'nervous']), p('kid', L2, ['sad', 'cry', 'shrug'], face=-1)],
  card={'big': 'TOILETS OR FOUNTAINS?', 'sub': 'THE STRIKE FORCED A CHOICE', 'at': 'plumbers', 'color': 'sky'}, level=3)
beat('esc3', FOUNT, "He picked the toilets. Some reporters grumbled that he wanted to sell more soda. Walt said the strike left him no choice. Honestly, you'd have picked toilets too.",
  [p('walt', L1, ['nod', 'present', 'shrug', 'wink'], prop='sodabottle'), p('guest', L2, ['angry', 'laugh', 'shrug'], face=-1, prop='sodabottle')],
  card={'big': 'TOILETS WIN', 'at': 'picked', 'color': 'mint'}, level=3)
# rides + TV
beat('esc3', CASTLE, "Now the rides. Some were not finished yet. Rocket to the Moon was closed. So were Peter Pan's Flight and Dumbo.",
  [p('worker', L1, ['shrug', 'sad', 'present', 'facepalm'], prop='sign:CLOSED'), p('kid', L2, ['sad', 'shock', 'cry'])],
  card={'big': 'RIDES CLOSED', 'sub': 'ROCKET. PETER PAN. DUMBO.', 'at': 'rides', 'color': 'berry'}, level=3)
beat('esc3', CASTLE, "But some rides did open, like the King Arthur Carousel, the spinning Mad Tea Party, and Mr. Toad's Wild Ride. Kids lined up for those, and had a blast.",
  [p('kid', L1, ['cheer', 'dance', 'jump', 'excited'], prop='balloon'), p('kid2', L2, ['excited', 'clap', 'cheer'], face=-1, enter=[6, 0.0])],
  card={'big': 'SOME RIDES OPENED!', 'sub': 'CAROUSEL. TEACUPS. MR. TOAD.', 'at': 'carousel', 'color': 'mint'}, level=3)
beat('esc3', RIDES, "Then a gas leak forced workers to close Fantasyland and some other parts for a while. Safety first!",
  [p('worker', L1, ['shock', 'point', 'present', 'run'], prop='sign:CLOSED'), p('guest', L2, ['scared', 'run', 'shock'])],
  card={'big': 'GAS LEAK', 'sub': 'PARTS OF THE PARK CLOSED', 'at': 'gas', 'color': 'berry'}, level=3, fx='shake')
beat('esc3', RIVER, "The Mark Twain riverboat was packed. So many guests crowded aboard that it leaned to one side. Everybody had to hold on.",
  [p('captain', (-1.4, -0.4), ['shock', 'point', 'nervous', 'facepalm']), p('guest', (1.2, -0.4), ['scared', 'wave', 'dizzy'], face=-1)],
  card={'big': 'THE LEANING BOAT', 'at': 'riverboat', 'color': 'sky'}, level=3)
beat('esc3', TV, "And all of this was live on TV. Three hosts, Art Linkletter, Bob Cummings, and Ronald Reagan, talked for ninety minutes.",
  [p('host', (-0.8, -0.5), ['talk', 'point', 'present', 'wave'], prop='mic'), p('host2', (0.9, -0.5), ['idle', 'nod', 'wave'], face=-1)],
  card={'big': '90 MINUTES LIVE', 'sub': 'ON TV', 'at': 'live', 'color': 'sky'}, level=3)
beat('esc3', TV, "Live means no do-overs. If someone trips, the whole country sees it right away.",
  [p('cam', (-1.4, -0.5), ['point', 'nervous', 'wave']), p('host', (1.0, -0.5), ['talk', 'shock', 'laugh'], face=-1, prop='mic')],
  card={'big': 'LIVE = NO DO-OVERS', 'at': 'Live', 'color': 'sky'}, level=3)
beat('esc3', TV, "Millions watched. About seventy million people, by one estimate. That is nearly half of the whole country.",
  [p('host', (-0.8, -0.5), ['present', 'shock', 'point', 'cheer'], prop='mic'), p('host2', (0.9, -0.5), ['shock', 'clap', 'cheer'], face=-1)],
  card={'big': '70 MILLION VIEWERS', 'sub': 'NEARLY HALF OF AMERICA', 'at': 'seventy', 'color': 'lemon'}, level=3, fx='shake')
beat('esc3', TV, "On screen, it was a mess. People tripped over cables. Hosts messed up their lines. Everything happened at the same time.",
  [p('cam', (-1.4, -0.5), ['shock', 'fall', 'sad', 'facepalm']), p('host', (1.0, -0.5), ['nervous', 'confused', 'facepalm'], face=-1, prop='mic')],
  card={'big': 'LIVE TV CHAOS', 'at': 'cables', 'color': 'berry'}, level=3)
beat('esc3', CASTLE, "In the middle of the chaos, Walt stepped up and made a speech. To all who come to this happy place, welcome. Disneyland is your land.",
  [p('walt', L1, ['talk', 'present', 'point', 'cheer'], prop='mic'), p('guest', L2, ['clap', 'cheer', 'wave'], enter=[6, 0.0])],
  card={'big': '"DISNEYLAND IS YOUR LAND"', 'at': 'speech', 'color': 'mint'}, level=3)
beat('esc3', CASTLE, "The park workers called it Black Sunday. For years, it was a day they wanted to forget.",
  [p('worker', L1, ['sad', 'facepalm', 'cry', 'shrug'], prop='shovel'), p('worker2', L2, ['sad', 'shake', 'sad'], prop='toolbox')],
  card={'big': 'BLACK SUNDAY', 'at': 'Black', 'color': 'berry'}, level=3)
beat('esc3', CASTLE, "Imagine planning the biggest party of your life, and then watching it go wrong on live TV. Walt could have hidden under his hat.",
  [p('walt', L1, ['facepalm', 'sad', 'think', 'nervous'], prop='paper'), p('roy', L2, ['sad', 'shrug', 'facepalm'], face=-1, enter=[6, 0.0])],
  card={'big': 'PARTY GONE WRONG', 'at': 'party', 'color': 'berry'}, level=3)
beat('esc3', CASTLE, "Walt told reporters, we will settle down and get this place running. He said it may take a month before everything goes smoothly.",
  [p('walt', L1, ['talk', 'point', 'present', 'determined'], prop='paper'), p('host', L2, ['idle', 'think', 'nod'], prop='mic', enter=[6, 0.0])],
  card={'big': '"IT MAY TAKE A MONTH"', 'at': 'settle', 'color': 'sky'}, level=3)
beat('esc3', BANK, "That night, the doubters felt very smart. See? A cartoon guy cannot run a park. The bankers were sure they had been right.",
  [p('banker', R1, ['laugh', 'smug', 'cross', 'laugh'], prop='money'), p('owner', R2, ['laugh', 'cheer', 'smug'], face=-1, prop='popcorn')],
  card={'big': 'THE DOUBTERS WIN?', 'at': 'doubters', 'color': 'berry'}, level=3)
# ================= YOU SEE + COMEBACK
beat('yousee', OFFICE, "But Walt did not give up. The very next morning, he met with his team. They talked about the crowds, the traffic, and the snacks.",
  [p('walt', P1, ['talk', 'point', 'present', 'determined'], prop='paper'), p('roy', P2, ['think', 'nod', 'clap'], face=-1, prop='tablet')],
  card={'big': 'FIX IT FAST', 'sub': 'CROWDS. TRAFFIC. SNACKS.', 'at': 'morning', 'color': 'mint'})
beat('yousee', OFFICE, "He even invited the reporters back as his guests, to show them the fixed-up park. You see, Walt knew one bad day does not decide the story.",
  [p('walt', P1, ['wave', 'present', 'cheer', 'wink'], prop='paper'), p('host', P2, ['idle', 'clap', 'thumbs'], face=-1, prop='mic', enter=[6, -0.4])],
  card={'big': 'ONE BAD DAY', 'sub': 'NOT THE WHOLE STORY', 'at': 'reporters', 'color': 'sky'})
beat('yousee', OFFICE, "Walt asked everyone for honest ideas, and fixed what he could, one thing at a time. Each fix made the next day a little better.",
  [p('walt', P1, ['talk', 'point', 'think', 'cheer'], prop='paper'), p('worker', P2, ['nod', 'thumbs', 'cheer'], face=-1, prop='toolbox', enter=[6, -0.4])],
  card={'big': 'ONE FIX AT A TIME', 'at': 'honest', 'color': 'mint'})
beat('yousee', GATE, "By the next summer, Disneyland had seven more rides and ten more free exhibits. The unfinished parts were finally finished.",
  [p('worker', L1, ['present', 'cheer', 'dance', 'clap'], prop='sign:OPEN'), p('kid', L2, ['excited', 'cheer', 'dance'], enter=[6, 0.0])],
  card={'big': '+7 RIDES', 'sub': 'THE NEXT SUMMER', 'at': 'summer', 'color': 'mint'})
beat('yousee', MAIN, "And the crowds kept coming. After only seven weeks, one million people had visited. Walt's folly was a hit.",
  [p('guest', L1, ['cheer', 'dance', 'clap', 'wave'], prop='balloon'), p('mom', L2, ['clap', 'cheer', 'dance'], enter=[6, 0.0]), p('kid', (3.2, 0.3), ['excited', 'cheer', 'dance'], face=-1, enter=[8, 0.3])],
  card={'big': '1 MILLION GUESTS', 'sub': 'IN 7 WEEKS', 'at': 'million', 'color': 'lemon'}, fx='shake')
beat('yousee', MAIN, "A million guests is like every person in a big city, all buying a ticket to a place that people had called a folly.",
  [p('guest', L1, ['laugh', 'point', 'cheer', 'clap'], prop='balloon'), p('guest2', L2, ['laugh', 'clap', 'cheer'], face=-1, enter=[6, 0.0])],
  card={'big': 'A WHOLE CITY', 'sub': 'IN A "FOLLY"', 'at': 'city', 'color': 'lemon'})
beat('yousee', MAIN2, "By the end of July, more than twenty thousand guests came through the gates every single day.",
  [p('guest', L1, ['cheer', 'wave', 'clap', 'dance'], prop='balloon'), p('dad', L2, ['clap', 'cheer', 'dance'], enter=[6, 0.0]), p('kid2', (3.2, 0.3), ['excited', 'cheer'], face=-1, enter=[8, 0.3])],
  card={'big': '20,000 PER DAY', 'at': 'thousand', 'color': 'mint'})
beat('yousee', CASTLE, "In the first year, about three point six million people visited. That is more than the people in many whole countries.",
  [p('walt', L1, ['cheer', 'present', 'proud', 'wink'], prop='paper'), p('kid', L2, ['clap', 'cheer', 'dance'], prop='balloon', enter=[6, 0.0])],
  card={'big': '3.6 MILLION', 'sub': 'IN THE FIRST YEAR', 'at': 'first', 'color': 'lemon'})
beat('yousee', BANK2, "Remember the bankers who said it would lead to ruin? Somewhere, a banker is still thinking about that loan he said no to.",
  [p('banker', R1, ['sad', 'think', 'facepalm', 'cry'], prop='money'), p('banker2', R2, ['sad', 'shrug', 'facepalm'], face=-1, prop='paper')],
  card={'big': 'ONE BIG "NO"', 'at': 'bankers', 'color': 'berry'})
beat('yousee', OFFICE, "It's like baking a giant birthday cake when the oven breaks and the guests arrive early. Still, it can turn out to be the best cake ever.",
  [p('walt', P1, ['present', 'laugh', 'point', 'cheer'], prop='cone'), p('roy', P2, ['laugh', 'clap', 'cheer'], face=-1)],
  card={'big': 'OVEN BROKE. CAKE WON.', 'at': 'birthday', 'color': 'mint'})
beat('yousee', OFFICE, "You see, the doubters only saw the risk. Walt saw the smiles. A mess on opening day couldn't beat a good idea.",
  [p('walt', P1, ['talk', 'point', 'smile', 'cheer'], prop='paper'), p('roy', P2, ['clap', 'laugh', 'cheer'], face=-1)],
  card={'big': 'RISK vs SMILES', 'at': 'smiles', 'color': 'mint'})
# ================= PAYOFF
beat('payoff', CASTLE, "Today, Disneyland is still open, more than seventy years later. And Disney parks stand in Florida, Paris, Tokyo, Hong Kong, and Shanghai.",
  [p('walt', L1, ['wave', 'proud', 'present', 'cheer'], prop='paper'), p('kid2', L2, ['excited', 'clap', 'cheer'], prop='balloon', enter=[6, 0.0])],
  card={'big': '70+ YEARS LATER', 'sub': 'STILL OPEN', 'at': 'still', 'color': 'sky'})
beat('payoff', CASTLE, "And the weekly TV show? It kept running for many years. One park, one show, and one mouse. The folly had grown into a whole empire.",
  [p('walt', L1, ['wave', 'proud', 'point', 'cheer'], prop='paper'), p('kid', L2, ['excited', 'clap', 'cheer'], face=-1, prop='balloon', enter=[6, 0.0])],
  card={'big': 'FOLLY -> EMPIRE', 'at': 'show', 'color': 'sky'})
beat('payoff', MAIN2, "People still tell the stories of that sticky, thirsty, crowded Sunday. The fake tickets, the tarred shoes, and the leaning boat.",
  [p('guest', L1, ['laugh', 'point', 'present', 'laugh'], prop='paper'), p('guest2', L2, ['laugh', 'clap', 'cheer'], face=-1, enter=[6, 0.0])],
  card={'big': 'PARK LEGENDS', 'at': 'stories', 'color': 'lemon'})
beat('payoff', CASTLE, "The worst opening day ever. And the happiest place on Earth.",
  [p('walt', L1, ['cheer', 'present', 'dance', 'cheer'], prop='paper'), p('kid', L2, ['cheer', 'dance', 'cheer'], prop='balloon')],
  card={'big': 'WORST DAY, HAPPIEST PLACE', 'at': 'worst', 'color': 'mint'}, fx='shake')
beat('outro', CASTLE, "Follow for more true stories like this.",
  [p('walt', (-1.6, 0.0), ['wave'], prop='paper'), p('kid', (0.0, 0.1), ['wave'], prop='balloon'), p('banker', (1.6, 0.2), ['facepalm'], face=-1, prop='money')],
  cam={'shot': 'wide', 'on': ['walt', 'kid', 'banker'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'disneyland_worst_opening_day', 'long': True,
  'highlight': ['Disneyland', 'Walt', 'folly', 'fake', 'tickets', 'million', 'Black', 'Sunday', 'strike', 'asphalt', 'bankers', 'ruin', 'seventeen', 'twenty-eight', 'seventy'],
  'caps': [['nineteen fifty-five', '1955'], ['nineteen fifty-four', '1954'], ['seventeen million dollars', '$17 million'], ['three point six million', '3.6 million'], ['hundred sixty acres', '160 acres'],
           ['fifteen thousand', '15,000'], ['twenty-eight thousand', '28,000'], ['five dollars', '$5'], ['seventy million', '70 million'], ['twenty thousand', '20,000'], ['one hundred degrees', '100 degrees'], ['seven miles', '7 miles'],
           ['July seventeenth', 'July 17'], ['ninety minutes', '90 minutes'], ['one million', '1 million'], ['seven weeks', '7 weeks']],
  'cast': CAST,
  'thumb': {'top': 'WORST OPENING DAY', 'big': '28,000', 'pill': 'DISNEYLAND ALMOST FAILED', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'banker', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle', 'no': 'cross', 'yes': 'thumbs', 'wipe': 'sad', 'dream': 'think', 'run': 'run'}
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
