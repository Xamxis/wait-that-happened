# Generator for the 2027-02-28 long video (Airbnb: air mattresses, rejected by investors, saved by $40 cereal), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread C.
# python3 stories/2027-02-28_airbnb_long_build.py <out.json>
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

def T(part, loc, say, a, b2=None, card=None, **kw):
    cast = [c(a[0], a[1], a[2], say, **a[3])]
    if b2: cast.append(c(b2[0], b2[1], b2[2], say, **b2[3]))
    b(part, loc, say, cast, card=card, **kw)
def A(id, at, poses, **kw): return (id, at, poses, kw)

AB = 'airbed'
def CB(col, txt): return 'cbox:%s:%s' % (col, txt)
OB = CB('#3b8de6', "OBAMA O'S")
MC = CB('#e8453c', "CAP'N McCAIN'S")
# ---------------- locations
FLAT = {'type': 'living', 'tv': False, 'wall': '#e8e0d0', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'cardboardBox', 'at': [-5.6, -5.0]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}
FLAT2 = {'type': 'living', 'tv': False, 'wall': '#e8e0d0', 'props': [{'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'cardboardBox', 'at': [3.4, -5.0]}]}
HOTEL = {'type': 'town', 'sign': 'NO VACANCY'}
CONF = {'type': 'museum', 'sign': 'DESIGN CONFERENCE'}
SFSTART = {'type': 'startup', 'sign': 'SAN FRANCISCO', 'board': 'AIRBED & BREAKFAST'}
CAFE = {'type': 'diner'}
BOARD = {'type': 'boardroom', 'sign': 'INVESTORS', 'screen': 'NO THANKS'}
BOARD2 = {'type': 'boardroom', 'sign': 'SEQUOIA', 'screen': '$600,000'}
DENVER = {'type': 'stadium', 'score': 'DENVER 2008'}
STREET = {'type': 'town', 'sign': '$40 CEREAL'}
PRINT = {'type': 'factory', 'text': 'CEREAL BOXES'}
YC = {'type': 'startup', 'sign': 'Y COMBINATOR', 'board': 'DEMO DAY'}
NYC = {'type': 'town', 'sign': 'NEW YORK'}
NEWS = {'type': 'newsroom', 'screen': 'AIRBNB\n$68 → $144', 'sign': 'MONEY NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'MORE THAN\nMARRIOTT + HILTON', 'sign': 'MONEY NEWS'}
NEWS3 = {'type': 'newsroom', 'screen': '8.5 MILLION\nGUESTS', 'sign': 'MONEY NEWS'}
LOT = {'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [2.8, -1.4]}]}
MUSEUM = {'type': 'museum', 'sign': 'HALL OF FAME', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
AIRPORT = {'type': 'airport', 'dest': 'SAN FRANCISCO'}
SUPER = {'type': 'supermarket', 'sign': 'CEREAL AISLE', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}]}

CAST = {
 'brian': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#3a2a1a', 'hairStyle': 'swoop', 'shirt': '#2fd6a3', 'glasses': False, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'joe': {'preset': 'founder2', 'skin': '#e8b894', 'hair': '#2a1d12', 'hairStyle': 'curly', 'shirt': '#ff8a3d', 'glasses': True, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'nathan': {'preset': 'coder1', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'spiky', 'shirt': '#6b4de6', 'glasses': True, 'beard': False, 'earrings': False, 'lashes': False},
 'inv1': {'preset': 'investor1', 'skin': '#f5d0b0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#3a3a48', 'tie': '#e8453c', 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'inv2': {'preset': 'investor2', 'skin': '#d9a37e', 'hair': '#2a1d12', 'hairStyle': 'swoop', 'jacket': '#4a4a58', 'tie': '#ffd23f', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'inv3': {'preset': 'banker1', 'skin': '#f2c4a0', 'hair': '#c8a060', 'hairStyle': 'slick', 'jacket': '#1d3f8f', 'tie': '#ffffff', 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'guest': {'preset': 'clerk2', 'skin': '#b9805a', 'hair': '#1d1d24', 'hairStyle': 'swoop', 'shirt': '#e8a33d', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'graham': {'preset': 'inventor1', 'skin': '#f5d0b0', 'hair': '#c9c9d0', 'hairStyle': 'swoop', 'glasses': True, 'shirt': '#2b5fb8', 'beard': False, 'mustache': False, 'outfit': None, 'earrings': False, 'lashes': False},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'host': {'preset': 'teacher2', 'dress': '#ff7eb6'},
 'fan': {'preset': 'student1', 'shirt': '#3b8de6'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
T('hook', STREET, "A forty-dollar cereal box saved a billion-dollar company. No, really.",
  A('brian', [-1.0, 0.0], ['cheer', 'present', 'cheer', 'dance'], prop=OB), A('joe', [1.4, 0.0], ['excited', 'present', 'cheer'], prop=MC, face=-1),
  card={'big': '$40 CEREAL', 'sub': 'SAVED A COMPANY', 'at': 0, 'color': 'lemon'}, fx='shake')
T('hook', BOARD, "Because every investor had just said no. Again and again and again.",
  A('inv1', [-5.0, -3.4], ['laugh', 'cross', 'laugh', 'slam'], prop='paper'), A('brian', [-3.4, -2.4], ['sad', 'nervous', 'sad'], face=-1),
  card={'big': 'NO. NO. NO.', 'sub': 'SAID THE INVESTORS', 'at': 'again', 'color': 'berry'})
T('hook', FLAT, "Their idea? Let strangers sleep on air mattresses in your home. Everybody said it was a terrible plan.",
  A('brian', [-1.4, -3.6], ['present', 'pitch', 'point', 'cheer'], prop=AB), A('joe', [0.8, -3.6], ['wave', 'excited', 'clap'], prop=AB, face=-1),
  card={'big': 'AIR MATTRESSES', 'sub': 'IN STRANGERS\' HOMES', 'at': 'mattresses', 'color': 'sky'})
T('hook', LOT, "This is the true story of how Airbnb almost never happened.",
  A('brian', [-1.0, 0.0], ['proud', 'wink', 'present', 'cheer'], prop=AB), A('joe', [1.4, 0.0], ['excited', 'cheer', 'dance'], prop=AB, face=-1),
  card={'big': 'AIRBNB', 'sub': 'TRUE STORY', 'at': 'Airbnb', 'color': 'mint'})

# ================= SETUP 1: the apartment
T('setup', FLAT, "San Francisco, October two thousand seven. Two friends, Brian Chesky and Joe Gebbia, share an apartment. They are designers. And they are very, very broke.",
  A('brian', [-1.4, -3.6], ['wave', 'proud', 'sad', 'shrug'], enter=[-6, -3.6]), A('joe', [0.8, -3.6], ['wave', 'idle', 'sad', 'shrug'], face=-1, enter=[6, -3.6]),
  card={'big': 'OCTOBER 2007', 'sub': 'SAN FRANCISCO', 'at': 'October', 'color': 'sky'})
T('setup', FLAT, "Then comes the bad news. Their rent is going up to eleven hundred fifty dollars. And Brian has exactly one thousand dollars in the bank.",
  A('brian', [-1.4, -3.6], ['shock', 'count', 'sad', 'facepalm'], prop='money'), A('joe', [0.8, -3.6], ['surprised', 'think', 'nervous'], face=-1, prop='paper'),
  card={'big': 'RENT: $1,150', 'sub': 'BANK: $1,000', 'at': 'eleven', 'color': 'berry'}, fx='shake')
T('setup', HOTEL, "But wait. A giant design conference is coming to the city. Thousands of visitors. And every hotel in town is completely full.",
  A('guest', [-1.0, 0.0], ['sad', 'shrug', 'confused', 'angry'], prop='bag', enter=[-6, 0.0]), A('fan', [1.4, 0.0], ['shrug', 'sad', 'cry'], face=-1, prop='bag', enter=[6, 0.0]),
  card={'big': 'ALL HOTELS FULL', 'at': 'hotel', 'color': 'berry'})
T('setup', FLAT, "Brian and Joe look at each other. We have a floor. We have a living room. What if we rent it to visitors?",
  A('brian', [-1.4, -3.6], ['think', 'excited', 'point', 'cheer']), A('joe', [0.8, -3.6], ['confused', 'surprised', 'cheer', 'clap'], face=-1),
  card={'big': 'RENT THE FLOOR?', 'at': 'floor', 'color': 'lemon'}, fx='flash')
T('setup', FLAT, "Joe digs through the closet and finds three air mattresses from an old camping trip. Perfect! They blow them up, one by one. Huff. Puff. Huff.",
  A('joe', [-1.4, -3.6], ['think', 'present', 'cheer', 'laugh'], prop=AB), A('brian', [0.8, -3.6], ['idle', 'excited', 'dizzy', 'cheer'], face=-1, prop=AB),
  card={'big': '3 AIR MATTRESSES', 'at': 'three', 'color': 'sky'})
T('setup', FLAT2, "Next, they build a simple website. They call it AirBed and Breakfast. Because guests get an air bed, and in the morning, a free breakfast.",
  A('brian', [-1.4, -3.6], ['type', 'think', 'present', 'cheer'], prop='laptop'), A('joe', [0.8, -3.6], ['idle', 'point', 'excited'], face=-1, prop='coffee'),
  card={'big': 'AIRBED & BREAKFAST', 'at': 'AirBed', 'color': 'mint'})
T('setup', FLAT2, "The price is eighty dollars a night. That's cheaper than most hotels. And the room service is two very friendly designers.",
  A('joe', [-1.4, -3.6], ['present', 'count', 'laugh', 'wink'], prop='money'), A('brian', [0.8, -3.6], ['proud', 'clap', 'cheer'], face=-1, prop='coffee'),
  card={'big': '$80 A NIGHT', 'at': 'eighty', 'color': 'lemon'})
T('setup', FLAT, "And three real strangers book a bed! One of them, Amol, flies in all the way from Mumbai, India, and stays for five nights.",
  A('guest', [-1.4, -3.6], ['wave', 'present', 'cheer', 'laugh'], prop='bag', enter=[-6, -3.6]), A('brian', [0.8, -3.6], ['cheer', 'clap', 'excited'], face=-1, prop=AB),
  card={'big': '3 GUESTS', 'sub': 'ONE FROM MUMBAI', 'at': 'strangers', 'color': 'mint'}, fx='flash')
T('setup', FLAT, "The other two guests come from Boston and from Utah. Nobody knows anybody. Three strangers share one living room, and sleep on three blue air mattresses. What a party!",
  A('guest', [-1.4, -3.6], ['wave', 'present', 'laugh', 'dance'], prop='bag'), A('fan', [0.8, -3.6], ['wave', 'excited', 'clap', 'cheer'], face=-1, prop=AB),
  card={'big': 'BOSTON + UTAH + MUMBAI', 'at': 'Boston', 'color': 'sky'})
T('setup', FLAT, "Years later, Amol described it as a hack on both sides. A hack means a clever trick. He saved money, and they made rent. Everybody won.",
  A('guest', [-1.4, -3.6], ['talk', 'point', 'laugh', 'proud']), A('joe', [0.8, -3.6], ['laugh', 'clap', 'cheer'], face=-1, prop='money'),
  card={'big': '"A HACK ON BOTH SIDES"', 'at': 'hack', 'color': 'sky'})
T('setup', FLAT, "The guests are happy. Joe and Brian are happy. And a big thought pops up: maybe this could be a real business. Not just for one weekend.",
  A('brian', [-1.4, -3.6], ['excited', 'think', 'pitch', 'cheer']), A('joe', [0.8, -3.6], ['clap', 'excited', 'dance'], face=-1),
  card={'big': 'A REAL BUSINESS?', 'at': 'business', 'color': 'lemon'})
T('setup', SFSTART, "To build it properly, they need a computer whiz. In February two thousand eight, a friend named Nathan Blecharczyk joins them. Now there are three founders.",
  A('nathan', [-1.4, -0.4], ['wave', 'type', 'present', 'cheer'], prop='laptop', enter=[-6, -0.4]), A('brian', [0.2, -0.4], ['clap', 'cheer', 'proud'], face=-1, enter=[6, -0.4]), 
  card={'big': '3 FOUNDERS', 'sub': 'FEBRUARY 2008', 'at': 'February', 'color': 'mint'})

# ================= MOCK: investors
T('mock', CAFE, "Now they need money to grow. So they email about twenty investors. An investor is a person who gives money to a young company, and hopes it gets big.",
  A('brian', [-1.2, -0.4], ['type', 'pitch', 'present', 'point'], prop='laptop'), A('joe', [1.2, -0.4], ['idle', 'think', 'nod' if False else 'clap'], face=-1, prop='coffee'),
  card={'big': '20 INVESTORS', 'sub': 'EMAILED', 'at': 'twenty', 'color': 'sky'})
T('mock', CAFE, "Ten of them answer. Five agree to meet for coffee. Brian and Joe explain the plan: strangers will pay to sleep on an air mattress in someone's home.",
  A('brian', [-1.2, -0.4], ['pitch', 'present', 'point', 'cheer'], prop=AB), A('inv1', [1.2, -0.4], ['suspicious', 'cross', 'confused'], face=-1, prop='coffee'),
  card={'big': '5 COFFEE MEETINGS', 'at': 'coffee', 'color': 'lemon'})
T('mock', CAFE, "The investors look at each other. And they are not smiling. One of them even stands up in the middle of the meeting and walks out.",
  A('inv1', [-1.2, -0.4], ['cross', 'angry', 'run'], face=1, move=[['walks', [-6.0, -0.4]]]), A('brian', [1.2, -0.4], ['nervous', 'surprised', 'shock'], face=-1),
  card={'big': 'HE WALKED OUT', 'at': 'walks', 'color': 'berry'}, fx='shake')
T('mock', CAFE, "He didn't even finish his smoothie, Brian said later. Poor smoothie. Poor Brian.",
  A('brian', [-1.2, -0.4], ['facepalm', 'sad', 'laugh', 'shrug'], prop='coffee'), A('joe', [1.2, -0.4], ['sad', 'laugh', 'clap'], face=-1, prop='sodaglass' if False else 'coffee'),
  card={'big': 'HIS SMOOTHIE\nUNFINISHED', 'at': 'smoothie', 'color': 'lemon'})
T('mock', BOARD, "Others say no too, politely. Why would anyone sleep in a stranger's home? Who would let strangers into their home? Many never even write back.",
  A('inv2', [-5.0, -3.4], ['laugh', 'cross', 'smug', 'shrug'], prop='paper'), A('inv3', [-3.4, -2.4], ['laugh', 'confused', 'smug'], face=-1, prop='coffee'),
  card={'big': 'STRANGERS?!', 'sub': '"WHO WOULD DO THAT?"', 'at': 'strangers', 'color': 'berry'})
T('mock', BOARD, "Think about it. Your parents always say: never go home with strangers. And these two guys were saying: go sleep at a stranger's house! No wonder the investors laughed.",
  A('inv3', [-5.0, -3.4], ['laugh', 'cross', 'laugh', 'smug'], prop='coffee'), A('inv2', [-3.4, -2.4], ['laugh', 'point', 'laugh'], face=-1, prop='paper'),
  card={'big': 'NEVER GO HOME\nWITH STRANGERS!', 'at': 'parents', 'color': 'lemon'})
T('mock', BOARD, "When Joe counts up the answers, how many investors said yes? Zero. Not one.",
  A('joe', [-5.0, -3.4], ['count', 'sad', 'cry', 'facepalm'], prop='paper'), A('inv2', [-3.4, -2.4], ['laugh', 'smug', 'laugh'], face=-1),
  card={'big': '0 INVESTORS', 'sub': 'SAID YES', 'at': 'Zero', 'color': 'berry'}, fx='shake')
T('mock', FLAT2, "Even the name was a problem. AirBed and Breakfast sounded like a joke. One famous investor later wrote that he just couldn't picture air mattresses as the next hotel room.",
  A('brian', [-1.4, -3.6], ['sad', 'think', 'facepalm', 'shrug']), A('joe', [0.8, -3.6], ['think', 'confused', 'sad'], face=-1, prop=AB),
  card={'big': 'JUST A JOKE NAME?', 'at': 'joke', 'color': 'sky'})
T('mock', FLAT2, "So now our founders have a nice idea, a website, three air mattresses, and a big pile of rejections. Time for Plan B.",
  A('brian', [-1.4, -3.6], ['think', 'idle', 'determined', 'point'], prop='paper'), A('joe', [0.8, -3.6], ['sad', 'think', 'excited', 'cheer'], face=-1),
  card={'big': 'PLAN B', 'at': 'Plan', 'color': 'lemon'})

# ================= ESC1: Denver
T('esc1', DENVER, "Plan B is a big event. In August two thousand eight, a huge political convention takes place in Denver. About one hundred thousand people are expected.",
  A('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'cheer'], face=-1, prop='mic'),
  card={'big': '100,000 VISITORS', 'sub': 'DENVER, AUGUST 2008', 'at': 'hundred', 'color': 'sky'}, level=1)
T('esc1', DENVER, "But Denver has fewer than thirty thousand hotel rooms. Do the math! Tens of thousands of visitors with nowhere to sleep.",
  A('anchor', [0.7, -0.5], ['talk', 'shock', 'shrug', 'facepalm'], face=-1, prop='paper'),
  card={'big': '100,000 vs 30,000', 'sub': 'PEOPLE vs ROOMS', 'at': 'thirty', 'color': 'berry'}, level=1)
T('esc1', FLAT, "Perfect timing! On August eleventh, they launch their website for the whole world. Now people can find beds in Denver.",
  A('nathan', [-1.4, -3.6], ['type', 'excited', 'cheer', 'dance'], prop='laptop'), A('brian', [0.8, -3.6], ['clap', 'cheer', 'present'], face=-1, prop='laptop'),
  card={'big': 'LAUNCH DAY', 'sub': 'AUGUST 11, 2008', 'at': 'August', 'color': 'mint'}, fx='flash', level=1)
T('esc1', FLAT, "And a few people do book. But a few is not enough to pay the bills. The mattresses are ready. The money is not.",
  A('joe', [-1.4, -3.6], ['count', 'sad', 'shrug', 'facepalm'], prop='money'), A('nathan', [0.8, -3.6], ['type', 'confused', 'sad'], face=-1, prop='laptop'),
  card={'big': 'NOT ENOUGH', 'at': 'bills', 'color': 'berry'}, level=1)
T('esc1', FLAT2, "Soon the founders put everything on credit cards. Paul Graham, who helped them later, saw a whole binder full of maxed-out credit cards.",
  A('brian', [-1.4, -3.6], ['sad', 'present', 'facepalm', 'cry'], prop='cheque:MAXED OUT'), A('joe', [0.8, -3.6], ['nervous', 'sad', 'scared'], face=-1, prop='cheque:MAXED OUT'),
  card={'big': 'MAXED-OUT CARDS', 'sub': 'A WHOLE BINDER FULL', 'at': 'binder', 'color': 'berry'}, fx='shake', level=1)
T('esc1', FLAT2, "This is the moment where most people quit. The money is gone. The investors said no. But Brian and Joe look at the air mattresses, and think harder.",
  A('brian', [-1.4, -3.6], ['sad', 'think', 'determined', 'point'], prop=AB), A('joe', [0.8, -3.6], ['sad', 'think', 'excited'], face=-1),
  card={'big': 'DON\'T QUIT', 'at': 'quit', 'color': 'lemon'}, level=1)

# ================= ESC2: cereal
T('esc2', FLAT2, "Then comes the weirdest idea of all. It's election season. Everybody is talking about two men: Barack Obama and John McCain. Both want to be president.",
  A('joe', [-1.4, -3.6], ['think', 'point', 'present', 'excited'], prop='paper'), A('brian', [0.8, -3.6], ['confused', 'think', 'surprised'], face=-1),
  card={'big': 'ELECTION 2008', 'at': 'election', 'color': 'sky'}, level=2)
T('esc2', FLAT2, "Joe has a thought. What if we make our own cereal boxes for them? Funny ones! Collectors love limited editions!",
  A('joe', [-1.4, -3.6], ['excited', 'pitch', 'point', 'cheer'], prop=OB), A('brian', [0.8, -3.6], ['laugh', 'clap', 'excited'], face=-1, prop=MC),
  card={'big': 'CEREAL BOXES?!', 'at': 'cereal', 'color': 'lemon'}, fx='flash', level=2)
T('esc2', PRINT, "They design two boxes. One is called Obama O's. The other is called Cap'n McCain's. A funny cereal for each candidate.",
  A('brian', [-1.4, -0.4], ['present', 'point', 'cheer', 'proud'], prop=OB), A('joe', [1.2, -0.4], ['present', 'laugh', 'clap', 'cheer'], face=-1, prop=MC),
  card={'big': "OBAMA O'S", 'sub': "CAP'N McCAIN'S", 'at': 'design', 'color': 'berry'}, level=2)
T('esc2', PRINT, "Every box is a limited edition. They number them by hand, and put a little about their company on the box. Then comes the price: forty dollars!",
  A('brian', [-1.4, -0.4], ['write', 'present', 'count', 'cheer'], prop='pen'), A('joe', [1.2, -0.4], ['idle', 'write', 'shock', 'laugh'], face=-1, prop=OB),
  card={'big': 'LIMITED EDITION', 'sub': 'NUMBERED BY HAND', 'at': 'limited', 'color': 'lemon'}, level=2)
T('esc2', SUPER, "Forty dollars! For cereal! A normal box in a store costs about four dollars. Everybody thinks the founders have lost their minds.",
  A('fan', [-1.0, -0.4], ['shock', 'laugh', 'shrug', 'point'], prop='cereal'), A('host', [1.4, -0.4], ['confused', 'laugh', 'cross'], face=-1, prop='coffee'),
  card={'big': '$40 vs $4', 'sub': 'ONE BOX OF CEREAL', 'at': 'Forty', 'color': 'berry'}, level=2)
T('esc2', STREET, "But here's the crazy part. People bought them! Mostly at the big convention, from the founders themselves. Collectors wanted a funny election box.",
  A('brian', [-1.0, 0.0], ['pitch', 'present', 'cheer', 'dance'], prop=OB), A('fan', [1.4, 0.0], ['excited', 'count', 'cheer'], face=-1, prop='money'),
  card={'big': 'PEOPLE BOUGHT IT!', 'at': 'bought', 'color': 'mint'}, fx='flash', level=2)
T('esc2', STREET, "Joe sells one box. Then another. Then another. Cha-ching! The cash register would have been singing, if they had one.",
  A('joe', [-1.0, 0.0], ['present', 'count', 'cheer', 'dance'], prop=MC), A('guest', [1.4, 0.0], ['excited', 'clap', 'cheer'], face=-1, prop='money'),
  card={'big': 'CHA-CHING!', 'at': 'another', 'color': 'lemon'}, level=2)
T('esc2', FLAT2, "In the end, the cereal made about thirty thousand dollars. That was enough to pay the bills and keep the company alive.",
  A('brian', [-1.4, -3.6], ['count', 'cheer', 'dance', 'proud'], prop='money'), A('joe', [0.8, -3.6], ['cheer', 'clap', 'dance'], face=-1, prop='money'),
  card={'big': '$30,000', 'sub': 'FROM CEREAL', 'at': 'thirty', 'color': 'mint'}, fx='shake', level=2)

# ================= ESC3: Y Combinator and growth
T('esc3', YC, "Then they meet Paul Graham. He runs Y Combinator, a famous school that helps young companies get started. He listens to the plan. And he is not impressed.",
  A('graham', [-1.4, -0.4], ['cross', 'suspicious', 'confused', 'think']), A('brian', [1.2, -0.4], ['pitch', 'present', 'point', 'nervous'], face=-1, prop=AB),
  card={'big': 'Y COMBINATOR', 'sub': 'PAUL GRAHAM', 'at': 'Graham', 'color': 'sky'}, level=3)
T('esc3', YC, "Honestly, Graham later wrote, he didn't even like the idea that much. He asked the same question as everyone else: why would people live with strangers?",
  A('graham', [-1.4, -0.4], ['talk', 'shrug', 'confused', 'point']), A('joe', [1.2, -0.4], ['nervous', 'sad', 'think'], face=-1),
  card={'big': '"WE DIDN\'T EVEN LIKE\nTHE IDEA THAT MUCH"', 'at': 'Honestly', 'color': 'lemon'}, level=3)
T('esc3', YC, "Then Brian shows him the cereal box. Graham stares at it. If people will pay forty dollars for cereal, he says, maybe you can convince them to sleep in strangers' homes.",
  A('brian', [-1.4, -0.4], ['present', 'pitch', 'proud', 'cheer'], prop=OB), A('graham', [1.2, -0.4], ['surprised', 'think', 'laugh', 'point'], face=-1),
  card={'big': 'IF THEY BUY\n$40 CEREAL...', 'at': 'stares', 'color': 'mint'}, fx='flash', level=3)
T('esc3', YC, "In January two thousand nine, Y Combinator says yes! They give the team twenty thousand dollars. In return, they get six percent of the company.",
  A('graham', [-1.4, -0.4], ['present', 'count', 'proud', 'thumbs'], prop='cheque:$20,000'), A('brian', [1.2, -0.4], ['cheer', 'clap', 'dance'], face=-1),
  card={'big': '$20,000 FOR 6%', 'sub': 'JANUARY 2009', 'at': 'thousand', 'color': 'mint'}, fx='shake', level=3)
T('esc3', YC, "Graham says it was the founders' energy that won him over. And he gives them tough homework: go where your customers are, and meet every one of them.",
  A('graham', [-1.4, -0.4], ['talk', 'point', 'present', 'cheer']), A('joe', [1.2, -0.4], ['excited', 'write', 'nervous'], face=-1, prop='paper'),
  card={'big': 'MEET YOUR\nCUSTOMERS', 'at': 'energy', 'color': 'sky'}, level=3)
T('esc3', AIRPORT, "So Brian and Joe fly to New York City, where most of their hosts live. They knock on doors, say hello, and even sleep over at their hosts' homes.",
  A('brian', [-1.0, 0.0], ['run', 'wave', 'cheer', 'excited'], prop='bag', enter=[-6, 0.0]), A('joe', [1.4, 0.0], ['wave', 'excited', 'cheer'], face=-1, prop='bag', enter=[6, 0.0]),
  card={'big': 'NEW YORK CITY', 'sub': 'DOOR TO DOOR', 'at': 'York', 'color': 'sky'}, level=3)
T('esc3', FLAT, "At every home, they notice the same thing: the pictures of the rooms online need to look way better. Nobody wants to book a room they can't see.",
  A('host', [-1.4, -3.6], ['present', 'point', 'wave', 'laugh'], prop='tablet'), A('joe', [0.8, -3.6], ['think', 'point', 'excited'], face=-1),
  card={'big': 'BETTER PHOTOS!', 'at': 'pictures', 'color': 'lemon'}, level=3)
T('esc3', FLAT, "So they rent a fancy camera, and photograph the hosts' apartments themselves. Click! Click! Click! Many hosts actually needed the extra money to pay their rent.",
  A('brian', [-1.4, -3.6], ['present', 'point', 'excited', 'cheer'], prop='tablet'), A('host', [0.8, -3.6], ['wave', 'clap', 'cheer', 'proud'], face=-1),
  card={'big': 'CLICK!', 'sub': 'PRO PHOTOS', 'at': 'camera', 'color': 'sky'}, fx='flash', level=3)
T('esc3', NYC, "And it works! Their weekly earnings: four hundred sixty dollars in the first week of February. Eight hundred ninety-seven in the second. And fourteen hundred twenty-eight in the third.",
  A('brian', [-1.0, 0.0], ['count', 'excited', 'cheer', 'dance'], prop='money'), A('joe', [1.4, 0.0], ['clap', 'shock', 'cheer'], face=-1, prop='tablet'),
  card={'big': '$460 → $897 → $1,428', 'sub': 'WEEK BY WEEK', 'at': 'four', 'color': 'mint'}, fx='shake', level=3)
T('esc3', YC, "On February twenty-second, they reach what startups call ramen profitable. Four thousand dollars a month. Enough to pay rent and buy noodles. The company can finally feed itself!",
  A('brian', [-1.4, -0.4], ['cheer', 'dance', 'present', 'proud'], prop='cheque:RAMEN $$$'), A('graham', [1.2, -0.4], ['laugh', 'clap', 'thumbs'], face=-1),
  card={'big': 'RAMEN PROFITABLE', 'sub': '$4,000 A MONTH', 'at': 'ramen', 'color': 'lemon'}, level=3)
T('esc3', SFSTART, "By March two thousand nine, ten thousand people use the site, with twenty-five hundred places to stay. And they shorten the clumsy name to something simple: Airbnb.",
  A('nathan', [-1.4, -0.4], ['type', 'present', 'cheer', 'dance'], prop='laptop'), A('joe', [1.2, -0.4], ['present', 'cheer', 'clap'], face=-1, prop='laptop'),
  card={'big': 'AIRBNB', 'sub': '10,000 USERS', 'at': 'Airbnb', 'color': 'mint'}, fx='flash', level=3)
T('esc3', SFSTART, "Fun fact: the B and B in the name stands for bed and breakfast. And an air bed still sits in the middle of their story, even if the mattress is gone from the name.",
  A('joe', [-1.4, -0.4], ['present', 'point', 'laugh', 'wink'], prop=AB), A('nathan', [1.2, -0.4], ['type', 'laugh', 'clap'], face=-1, prop='laptop'),
  card={'big': 'AIR + B + B', 'sub': 'BED AND BREAKFAST', 'at': 'breakfast', 'color': 'mint'})
T('esc3', BOARD2, "A month later, the famous investment firm Sequoia gives them six hundred thousand dollars. Remember all those no's? They are slowly turning into yes's.",
  A('inv3', [-5.0, -3.4], ['present', 'pitch', 'point', 'proud'], prop='cheque:$600,000'), A('brian', [-3.4, -2.4], ['cheer', 'clap', 'dance'], face=-1),
  card={'big': '$600,000', 'sub': 'SEQUOIA SAYS YES', 'at': 'Sequoia', 'color': 'mint'}, fx='shake', level=3)

# ================= YOU SEE
T('yousee', FLAT, "You see, nobody believed that strangers would share homes. So the founders proved it, one host at a time. They stayed with hosts, wrote reviews, and took the photos themselves.",
  A('brian', [-1.4, -3.6], ['talk', 'point', 'present', 'proud'], prop='tablet'), A('host', [0.8, -3.6], ['wave', 'laugh', 'cheer'], face=-1, prop='coffee'),
  card={'big': 'ONE HOST AT A TIME', 'at': 'proved', 'color': 'sky'})
T('yousee', YC, "Graham told them it's better to have a hundred people who love you than a million who sort of like you. And the cereal was never really about cereal. It was about not quitting when the money ran out.",
  A('graham', [-1.4, -0.4], ['talk', 'point', 'think', 'present']), A('brian', [1.2, -0.4], ['think', 'proud', 'cheer'], face=-1, prop=OB),
  card={'big': '100 FANS > 1M FANS', 'at': 'hundred', 'color': 'lemon'})

# ================= PAYOFF
T('payoff', NEWS3, "Fast forward to October two thousand thirteen. Airbnb has served more than eight million guests, in more than thirty-four thousand cities, across one hundred ninety-two countries.",
  A('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'cheer'], face=-1, prop='paper'),
  card={'big': '8.5 MILLION GUESTS', 'sub': '192 COUNTRIES', 'at': 'million', 'color': 'mint'})
T('payoff', NEWS, "In two thousand fourteen, investors say Airbnb is worth about ten billion dollars. Ten billion! For renting out spare rooms and sofas.",
  A('anchor', [0.7, -0.5], ['talk', 'shock', 'point', 'cheer'], face=-1, prop='paper'),
  card={'big': '$10 BILLION', 'sub': '2014', 'at': 'billion', 'color': 'lemon'})
T('payoff', NEWS, "Then comes December tenth, two thousand twenty. Airbnb goes public on the stock market, which means anyone can buy a tiny piece of the company. The first price is sixty-eight dollars a share.",
  A('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'shrug'], face=-1, prop='paper'),
  card={'big': 'STOCK MARKET DAY', 'sub': '$68 A SHARE', 'at': 'December', 'color': 'sky'})
T('payoff', NEWS, "By the end of the day, one share costs about one hundred forty-four dollars. More than double! The shares have gone up one hundred twelve percent in a single day.",
  A('anchor', [0.7, -0.5], ['talk', 'shock', 'cheer', 'present'], face=-1, prop='tablet'),
  card={'big': '$68 → $144', 'sub': 'IN ONE DAY', 'at': 'double', 'color': 'mint'}, fx='shake')
T('payoff', NEWS2, "Worth means this: add up every share, and that is the price tag of the whole company. The price tag of three air mattresses and a cereal box, grown up.",
  A('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'laugh'], face=-1, prop='tablet'),
  card={'big': 'THE PRICE TAG', 'at': 'share', 'color': 'sky'})
T('payoff', NEWS2, "That makes the company worth almost one hundred billion dollars. More than Marriott and Hilton, two of the biggest hotel companies in the world, put together.",
  A('anchor', [0.7, -0.5], ['talk', 'point', 'shock', 'cheer'], face=-1, prop='paper'),
  card={'big': '~$100 BILLION', 'sub': '> MARRIOTT + HILTON', 'at': 'billion', 'color': 'lemon'}, fx='shake')
T('payoff', MUSEUM, "Today there are more than six million places to stay on Airbnb, in about one hundred thousand cities. All from three air mattresses in a living room.",
  A('brian', [-1.0, -0.4], ['proud', 'present', 'cheer', 'dance'], prop=AB), A('joe', [1.4, -0.4], ['clap', 'cheer', 'proud'], face=-1, prop='trophy', enter=[6, -0.4]),
  card={'big': '6 MILLION PLACES', 'at': 'million', 'color': 'sky'})
T('payoff', BOARD, "And the investors who walked out, who said no, who never wrote back? One of them wrote years later: we missed Airbnb even though we loved the team. Big mistake.",
  A('inv1', [-5.0, -3.4], ['facepalm', 'cry', 'sad', 'dizzy'], prop='paper'), A('inv2', [-3.4, -2.4], ['sad', 'facepalm', 'cry'], face=-1),
  card={'big': '"BIG MISTAKE"', 'sub': 'SAID ONE INVESTOR', 'at': 'wrote', 'color': 'berry'}, fx='shake')
T('payoff', FLAT, "In twenty twenty-three, Brian Chesky told the story again. The investors said no, he explained. But a forty-dollar box of cereal turned things around.",
  A('brian', [-1.4, -3.6], ['talk', 'present', 'proud', 'laugh'], prop=OB), A('joe', [0.8, -3.6], ['laugh', 'clap', 'cheer'], face=-1, prop=MC),
  card={'big': 'ONE BOX OF CEREAL', 'at': 'cereal', 'color': 'lemon'})
T('payoff', STREET, "Two friends. Three air mattresses. A binder full of maxed-out credit cards. And two boxes of cereal. That's all it took.",
  A('brian', [-1.0, 0.0], ['cheer', 'present', 'dance'], prop=OB), A('joe', [1.4, 0.0], ['cheer', 'clap', 'dance'], face=-1, prop=MC),
  card={'big': 'TWO BOXES OF CEREAL', 'at': 'cereal', 'color': 'mint'}, fx='shake')
T('payoff', LOT, "Turns out the cereal wasn't breakfast. It was the first bite of a hundred-billion-dollar idea.",
  A('brian', [-1.0, 0.0], ['proud', 'present', 'cheer', 'dance'], prop=OB), A('joe', [1.4, 0.0], ['cheer', 'dance', 'excited'], face=-1, prop=MC),
  card={'big': '$40 → $100 BILLION', 'at': 'breakfast', 'color': 'lemon'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('brian', [-1.6, 0.0], ['wave'], "Follow", prop=AB), c('joe', [0.0, 0.1], ['wave'], "Follow", prop=OB), c('inv1', [1.6, 0.2], ['facepalm'], "Follow", prop='paper', face=-1)],
  cam={'shot': 'wide', 'on': ['brian', 'joe', 'inv1'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'airbnb_air_mattress_cereal', 'long': True,
  'highlight': ['Airbnb', 'air', 'mattresses', 'cereal', 'investors', 'Obama', 'McCain', 'forty', 'million', 'billion', 'Graham', 'Combinator', 'strangers', 'credit', 'cards', 'Zero'],
  'caps': [['two thousand seven', '2007'], ['two thousand eight', '2008'], ['two thousand nine', '2009'], ['two thousand thirteen', '2013'], ['twenty twenty-three', '2023'], ['two thousand twenty', '2020'],
           ['eleven hundred fifty dollars', '$1,150'], ['one thousand dollars', '$1,000'], ['eighty dollars', '$80'], ['forty-dollar', '$40'], ['forty dollars', '$40'], ['four dollars', '$4'],
           ['thirty thousand dollars', '$30,000'], ['twenty thousand dollars', '$20,000'], ['six hundred thousand dollars', '$600,000'], ['four thousand dollars', '$4,000'],
           ['four hundred sixty dollars', '$460'], ['eight hundred ninety-seven', '$897'], ['fourteen hundred twenty-eight', '$1,428'], ['sixty-eight dollars', '$68'],
           ['one hundred forty-four dollars', '$144'], ['one hundred twelve percent', '112%'], ['one hundred ninety-two', '192'], ['thirty-four thousand', '34,000'],
           ['one hundred thousand', '100,000'], ['hundred-billion-dollar', '$100-billion'], ['one hundred billion', '100 billion'], ['six million', '6 million'], ['eight million', '8 million'],
           ['ten thousand', '10,000'], ['twenty-five hundred', '2,500'], ['thirty thousand hotel', '30,000 hotel'], ['six percent', '6%'], ['twenty investors', '20 investors'], ['one hundred ninety-two', '192']],
  'cast': CAST,
  'thumb': {'top': 'THEY SOLD CEREAL FOR', 'big': '$40 A BOX', 'pill': 'TO SAVE AIRBNB', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'brian', 'pose': 'present', 'prop': 'cbox:#3b8de6:OBAMA O\'S', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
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
