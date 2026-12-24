# Generator for the 2027-03-03 long video (Xbox: Microsoft tried to buy Nintendo, got laughed at, built the Xbox anyway), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread D.
# python3 stories/2027-03-03_xbox_nintendo_long_build.py <out.json>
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

GREEN = '#2fa050'
CON = 'console:' + GREEN
PAD = 'gamepad:' + GREEN
PAD2 = 'gamepad:#3b8de6'
# ---------------- locations
MS = {'type': 'startup', 'sign': 'MICROSOFT', 'board': 'DIRECTX BOX'}
MS2 = {'type': 'startup', 'sign': 'MICROSOFT', 'board': 'XBOX'}
NIN = {'type': 'startup', 'sign': 'NINTENDO', 'board': 'MARIO'}
BOARD = {'type': 'boardroom', 'sign': 'MICROSOFT', 'screen': 'WHAT ABOUT SONY?'}
KIDROOM = {'type': 'living', 'tv': False, 'wall': '#e8e0d0', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'cardboardBox', 'at': [-5.6, -5.0]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}
KIDROOM2 = {'type': 'living', 'tv': False, 'wall': '#e8e0d0', 'props': [{'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'cardboardBox', 'at': [3.4, -5.0]}]}
AIRPORT = {'type': 'airport', 'dest': 'SEATTLE'}
LAB = {'type': 'lab', 'board': 'DIRECTX BOX', 'props': [{'type': 'testTubes', 'at': [2.2, -1.6]}]}
JAPAN = {'type': 'diner'}
TOWN = {'type': 'town', 'sign': 'GAME STORE'}
STAGE = {'type': 'concert', 'screen': 'XBOX\nCES 2001'}
TOYS = {'type': 'videostore', 'sign': 'TOY STORE', 'poster': 'XBOX', 'poster2': 'NOV 15'}
TIMES = {'type': 'town', 'sign': 'TIMES SQUARE', 'night': True}
NEWS = {'type': 'newsroom', 'screen': 'XBOX\n24 MILLION', 'sign': 'GAME NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'GAMECUBE\n22 MILLION', 'sign': 'GAME NEWS'}
NEWS3 = {'type': 'newsroom', 'screen': 'PS2\n150+ MILLION', 'sign': 'GAME NEWS'}
NEWS4 = {'type': 'newsroom', 'screen': 'MINECRAFT\nON SWITCH', 'sign': 'GAME NEWS'}
LOT = {'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [2.8, -1.4]}]}
MUSEUM = {'type': 'museum', 'sign': 'GAMING HISTORY', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
FACTORY = {'type': 'factory', 'text': 'GREEN BOXES'}
STADIUM = {'type': 'stadium', 'score': 'FIFA + MADDEN'}
BUNGIE = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [-2.4, -1.6]}, {'type': 'toolbox', 'at': [-2.8, -0.8]}]}

CAST = {
 'blackley': {'preset': 'coder1', 'skin': '#f2c4a0', 'hair': '#3a2a1a', 'hairStyle': 'spiky', 'shirt': '#2fa050', 'glasses': False, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'bachus': {'preset': 'founder1', 'skin': '#e8b894', 'hair': '#6b4630', 'hairStyle': 'swoop', 'shirt': '#ffd23f', 'glasses': False, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'berkes': {'preset': 'inventor1', 'skin': '#f5d0b0', 'hair': '#9a9aa6', 'hairStyle': 'swoop', 'glasses': True, 'shirt': '#6b4de6', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'fries': {'preset': 'inventor2', 'skin': '#d9a37e', 'hair': '#2a1d12', 'hairStyle': 'swoop', 'jacket': '#4a4a58', 'tie': '#ffd23f', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'gates': {'preset': 'teacher1', 'skin': '#f5d0b0', 'hair': '#8a6a3a', 'hairStyle': 'swoop', 'glasses': True, 'shirt': '#6b8fcf', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'ballmer': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#2e211b', 'hairStyle': 'bald', 'beard': False, 'mustache': False, 'jacket': '#2b5fb8', 'tie': '#e8453c', 'earrings': False, 'lashes': False},
 'nin1': {'preset': 'banker1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'slick', 'jacket': '#e03a3a', 'tie': '#ffffff', 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'nin2': {'preset': 'lawyer1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'swoop', 'jacket': '#c72f2f', 'tie': '#ffd23f', 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'ea': {'preset': 'banker2', 'skin': '#f5d0b0', 'hair': '#c9c9d0', 'hairStyle': 'slick', 'jacket': '#2b5fb8', 'tie': '#ffffff', 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'square': {'preset': 'banker1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'swoop', 'jacket': '#3a3a48', 'tie': '#6b4de6', 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'midway': {'preset': 'ceo1', 'skin': '#d9a37e', 'hair': '#2a1d12', 'hairStyle': 'slick', 'jacket': '#8a3fd1', 'tie': '#ffd23f', 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'vp': {'preset': 'clerk1', 'skin': '#b9805a', 'hair': '#1d1d24', 'hairStyle': 'swoop', 'shirt': '#e8a33d', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'tester': {'preset': 'student1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'spiky', 'shirt': '#3b8de6'},
 'star': {'preset': 'coach1', 'skin': '#a8734f', 'hairStyle': 'bald', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False, 'shirt': '#1d1d24'},
 'kid': {'preset': 'student1', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'spiky', 'shirt': '#ff8a3d'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'fan': {'preset': 'gamer1', 'skin': '#d9a37e', 'hair': '#1d1d24', 'hairStyle': 'spiky', 'shirt': '#2fa050'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
T('hook', NIN, "Imagine walking into Nintendo, the Mario company, and asking: can we buy you? Microsoft really did that. And Nintendo laughed.",
  A('bachus', [-1.2, -0.4], ['present', 'pitch', 'sad', 'facepalm'], prop='contract'), A('nin1', [1.2, -0.4], ['laugh', 'cross', 'laugh', 'slam'], face=-1),
  card={'big': 'CAN WE BUY YOU?', 'sub': 'MICROSOFT ASKED NINTENDO', 'at': 0, 'color': 'lemon'}, fx='shake')
T('hook', NIN, "Not a little giggle. One Microsoft manager remembers it as an hour of somebody just laughing at you. A whole hour!",
  A('bachus', [-1.2, -0.4], ['sad', 'nervous', 'shrug', 'facepalm']), A('nin1', [1.2, -0.4], ['laugh', 'slam', 'laugh'], face=-1), A('nin2', [3.0, -0.4], ['laugh', 'clap', 'laugh'], face=-1, enter=[7, -0.4]),
  card={'big': 'AN HOUR OF LAUGHING', 'at': 'hour', 'color': 'berry'})
T('hook', LOT, "But Microsoft did not give up. It built its own game machine, a big green box, and put it in the stores. Many people in the game business thought that was a crazy idea.",
  A('blackley', [-1.0, 0.0], ['proud', 'present', 'cheer', 'dance'], prop=CON), A('bachus', [1.4, 0.0], ['excited', 'cheer', 'clap'], face=-1, prop=PAD),
  card={'big': 'THE GREEN BOX', 'at': 'green', 'color': 'mint'})
T('hook', LOT, "This is the true story of how the Xbox almost never happened.",
  A('blackley', [-1.0, 0.0], ['proud', 'wink', 'present', 'cheer'], prop=CON), A('bachus', [1.4, 0.0], ['excited', 'cheer', 'dance'], face=-1, prop=PAD),
  card={'big': 'XBOX', 'sub': 'TRUE STORY', 'at': 'Xbox', 'color': 'lemon'})

# ================= SETUP
T('setup', MS, "Let's go back to nineteen ninety-nine. Microsoft is gigantic. Almost every home computer in the world runs its software, called Windows. But game consoles are a different world. And Microsoft is not in it.",
  A('gates', [-1.2, -0.4], ['talk', 'present', 'shrug', 'think'], prop='laptop'), A('ballmer', [1.0, -0.4], ['cheer', 'point', 'shrug'], face=-1, enter=[6, -0.4]),
  card={'big': '1999', 'sub': 'MICROSOFT = WINDOWS', 'at': 'ninety-nine', 'color': 'sky'})
T('setup', KIDROOM, "Back then, millions of kids play on the Sony PlayStation. And Sony is about to launch an even stronger one, the PlayStation two. It plays games and movies, and it looks like the future.",
  A('kid', [-1.4, -3.6], ['cheer', 'present', 'excited', 'dance'], prop=PAD2), A('fan', [0.8, -3.6], ['excited', 'cheer', 'clap'], face=-1, prop=PAD2),
  card={'big': 'PLAYSTATION 2', 'sub': 'SONY, 1999', 'at': 'Sony', 'color': 'sky'})
T('setup', MS, "That makes Microsoft nervous. If families put a Sony box under the TV, will they still need a Microsoft computer? Maybe not! Time for a plan.",
  A('gates', [-1.2, -0.4], ['think', 'nervous', 'confused', 'point']), A('ballmer', [1.0, -0.4], ['shock', 'surprised', 'angry'], face=-1),
  card={'big': 'SONY IN THE LIVING ROOM', 'at': 'nervous', 'color': 'berry'})
T('setup', AIRPORT, "On a flight home from Boston, a Microsoft engineer named Seamus Blackley has an idea. What if Microsoft builds its own game console? A console is a computer made just for playing games on your TV.",
  A('blackley', [-1.0, 0.0], ['wave', 'think', 'excited', 'cheer'], prop='bag', enter=[-6, 0.0]),
  card={'big': 'BUILD A CONSOLE?', 'sub': 'SEAMUS BLACKLEY', 'at': 'Boston', 'color': 'lemon'}, fx='flash')
T('setup', LAB, "He teams up with friends: Kevin Bachus and Otto Berkes. Their sneaky plan: take a normal computer, hide Windows inside, and dress it up as a game machine.",
  A('blackley', [-2.6, -0.4], ['present', 'type', 'point', 'cheer'], prop='laptop'), A('bachus', [-0.6, -0.4], ['think', 'pitch', 'clap'], face=-1), A('berkes', [1.6, -0.4], ['idle', 'point', 'excited'], face=-1),
  card={'big': 'A PC IN DISGUISE', 'at': 'hide', 'color': 'mint'})
T('setup', LAB, "A Microsoft boss later describes it like this: a computer that was pretending to be a game console. They call the secret project the DirectX Box. DirectX is Microsoft's tool for making games run on Windows.",
  A('fries', [-1.4, -0.4], ['talk', 'present', 'laugh', 'wink']), A('blackley', [0.8, -0.4], ['present', 'point', 'cheer'], face=-1, prop=CON),
  card={'big': 'DIRECTX BOX', 'sub': 'SECRET NAME', 'at': 'DirectX', 'color': 'sky'})
T('setup', MS2, "Say it fast: DirectX Box. DirectX Box. Xbox! Everybody just starts calling it the Xbox. And the nickname sticks.",
  A('blackley', [-1.2, -0.4], ['talk', 'laugh', 'cheer', 'dance'], prop=CON), A('berkes', [1.0, -0.4], ['clap', 'excited', 'wink'], face=-1),
  card={'big': 'DIRECTX BOX → XBOX', 'at': 'Xbox', 'color': 'mint'})
T('setup', MS, "They pitch the plan to Ed Fries, who runs Microsoft's games. Then to Bill Gates himself, the famous founder. Gates likes it, because the machine uses Windows technology inside.",
  A('bachus', [-1.2, -0.4], ['pitch', 'present', 'point', 'cheer'], prop=CON), A('gates', [1.0, -0.4], ['think', 'idle', 'thumbs'], face=-1),
  card={'big': 'BILL GATES SAYS YES', 'at': 'Gates', 'color': 'lemon'})
T('setup', MS2, "But a game machine without games is just an expensive paperweight. So the team needs partners. Fast. And they have a bold idea: why not just buy the best game companies?",
  A('bachus', [-1.2, -0.4], ['think', 'shrug', 'idea' if False else 'excited', 'cheer'], prop='money'), A('fries', [1.0, -0.4], ['talk', 'point', 'think'], face=-1, prop=CON),
  card={'big': 'NO GAMES = NO XBOX', 'at': 'paperweight', 'color': 'berry'})

# ================= MOCK: Nintendo
T('mock', NIN, "In January two thousand, Nintendo's team visits Microsoft. Nintendo makes Mario and Zelda. It is one of the most loved game companies on Earth. And Microsoft wants it badly.",
  A('nin1', [-1.2, -0.4], ['wave', 'idle', 'present', 'proud'], enter=[-6, -0.4]), A('bachus', [1.0, -0.4], ['wave', 'cheer', 'pitch'], face=-1, enter=[6, -0.4]),
  card={'big': 'JANUARY 2000', 'sub': 'NINTENDO VISITS MICROSOFT', 'at': 'January', 'color': 'sky'})
T('mock', MS2, "Microsoft shows them the secret Xbox plans. And then comes the pitch. Microsoft will build the machines, and Nintendo can just make the games, like Mario.",
  A('bachus', [-1.2, -0.4], ['present', 'pitch', 'point', 'cheer'], prop=CON), A('nin1', [1.0, -0.4], ['think', 'suspicious', 'cross'], face=-1), A('nin2', [2.8, -0.4], ['cross', 'suspicious', 'confused'], face=-1),
  card={'big': 'YOU MAKE THE GAMES', 'sub': 'WE BUILD THE MACHINES', 'at': 'machines', 'color': 'lemon'})
T('mock', MS2, "Microsoft manager Bob McBreen explains why: Nintendo's hardware, he says, is weaker than the PlayStation's. In his words, it stunk. Not the most polite way to start a friendship.",
  A('vp', [-1.2, -0.4], ['talk', 'point', 'shrug', 'facepalm']), A('nin1', [1.0, -0.4], ['shock', 'angry', 'cross'], face=-1),
  card={'big': '"IT STUNK"', 'sub': 'ABOUT NINTENDO\'S MACHINES', 'at': 'stunk', 'color': 'berry'}, fx='shake')
T('mock', MS2, "And according to the people who were there, Steve Ballmer, Microsoft's boss, wanted to know one more thing: would Nintendo even consider being bought? Being acquired means a bigger company buys your whole company.",
  A('ballmer', [-1.2, -0.4], ['pitch', 'present', 'point', 'cheer'], prop='cheque:BUY NINTENDO'), A('nin1', [1.0, -0.4], ['surprised', 'shock', 'confused'], face=-1),
  card={'big': 'CAN WE BUY YOU?', 'at': 'bought', 'color': 'lemon'})
T('mock', NIN, "Think about it from Nintendo's side. It owns Mario, the most famous video game hero in the world. It is working on its own new console. So why would it hand its future to a computer company?",
  A('nin1', [-1.2, -0.4], ['think', 'smug', 'proud', 'cross'], prop=PAD2), A('nin2', [1.0, -0.4], ['talk', 'point', 'laugh'], face=-1),
  card={'big': 'NINTENDO HAS MARIO', 'at': 'Mario', 'color': 'sky'})
T('mock', NIN, "And Nintendo's answer? Kevin Bachus remembers it clearly. They just laughed. He says it was an hour of somebody just laughing at you.",
  A('nin1', [-1.2, -0.4], ['laugh', 'slam', 'laugh', 'dance']), A('nin2', [1.0, -0.4], ['laugh', 'clap', 'laugh'], face=-1), A('bachus', [2.8, -0.4], ['sad', 'facepalm', 'sad'], face=-1, enter=[7, -0.4]),
  card={'big': '60 MINUTES OF LAUGHING', 'at': 'laughed', 'color': 'berry'}, fx='shake')
T('mock', NIN, "Nintendo's boss in America at the time, Howard Lincoln, said later that nothing ever came of those talks. And Steve Ballmer, years afterwards? He only said he remembered loving their games.",
  A('nin1', [-1.2, -0.4], ['talk', 'shrug', 'smug'], prop='paper'), A('ballmer', [1.0, -0.4], ['think', 'wink', 'cheer'], face=-1, prop=PAD),
  card={'big': 'NOTHING CAME OF IT', 'at': 'nothing', 'color': 'sky'})
T('mock', MS2, "Ouch. So the Xbox team walks back to the office. One door is closed. But there are more doors, right? Right?",
  A('bachus', [-1.2, -0.4], ['sad', 'shrug', 'think', 'nervous']), A('blackley', [1.0, -0.4], ['nervous', 'confused', 'shrug'], face=-1),
  card={'big': 'DOOR #1: CLOSED', 'at': 'closed', 'color': 'berry'})

# ================= ESC1: more doors close
T('esc1', STADIUM, "Next up: Electronic Arts, or EA, the company behind soccer and football games kids play every day. Microsoft asks if EA wants to team up, or even join Microsoft. EA says no thanks.",
  A('bachus', [-1.2, 0.0], ['pitch', 'present', 'point', 'sad'], prop=CON), A('ea', [1.2, 0.0], ['cross', 'shrug', 'idle'], face=-1, prop='ball'),
  card={'big': 'DOOR #2: EA', 'sub': '"NO THANKS"', 'at': 'thanks', 'color': 'berry'}, level=1)
T('esc1', JAPAN, "Then there is Square, the Japanese studio behind Final Fantasy. In November nineteen ninety-nine, Ballmer flies to Japan for a dinner with Square's boss. Everybody smiles and shakes hands.",
  A('ballmer', [-1.2, -0.4], ['wave', 'cheer', 'present', 'clap'], enter=[-6, -0.4]), A('square', [1.2, -0.4], ['wave', 'idle', 'proud'], face=-1),
  card={'big': 'NOVEMBER 1999', 'sub': 'DINNER IN JAPAN', 'at': 'November', 'color': 'sky'}, level=1)
T('esc1', JAPAN, "They even sign a letter saying they plan to make a deal. But the next day, Square's banker calls with bad news: the price is too low. Deal over!",
  A('square', [-1.2, -0.4], ['write', 'present', 'phone', 'cross'], prop='contract'), A('ballmer', [1.2, -0.4], ['cheer', 'surprised', 'facepalm', 'shock'], face=-1),
  card={'big': 'DOOR #3: SQUARE', 'sub': '"PRICE TOO LOW"', 'at': 'price', 'color': 'berry'}, level=1, fx='shake')
T('esc1', MS2, "Midway, the company behind Mortal Kombat, is actually happy to be bought. But when Microsoft does the math, the deal does not make sense. Another door, shut.",
  A('midway', [-1.2, -0.4], ['cheer', 'present', 'shrug', 'sad'], prop='paper'), A('bachus', [1.0, -0.4], ['think', 'shake' if False else 'cross', 'sad'], face=-1, prop='tablet'),
  card={'big': 'DOOR #4: MIDWAY', 'at': 'math', 'color': 'berry'}, level=1)
T('esc1', MS2, "So now the score is: EA said no. Square said the price is too low. Midway did not add up. And Nintendo laughed for an hour. The Xbox team has zero big partners. Zero!",
  A('bachus', [-1.2, -0.4], ['count', 'sad', 'dizzy', 'facepalm'], prop='paper'), A('blackley', [1.0, -0.4], ['sad', 'nervous', 'cry'], face=-1, prop=CON),
  card={'big': '0 BIG PARTNERS', 'at': 'zero', 'color': 'berry'}, level=1, fx='shake')

# ================= ESC2: inside Microsoft
T('esc2', BOARD, "And it gets worse. The next problem is inside Microsoft. On February fourteenth, two thousand, nine top managers meet to decide the Xbox's fate. People later call it the Valentine's Day Massacre.",
  A('fries', [-5.0, -3.4], ['talk', 'nervous', 'present', 'think'], prop='paper'), A('vp', [-3.4, -2.4], ['idle', 'nervous', 'sad'], face=-1),
  card={'big': 'FEB 14, 2000', 'sub': 'VALENTINE\'S DAY MASSACRE', 'at': 'February', 'color': 'berry'}, level=2)
T('esc2', BOARD, "The meeting is planned for one hour. It lasts more than three. And Bill Gates arrives late, and he is not happy. He drops the papers on the table. The team has news he does not want to hear.",
  A('gates', [-5.0, -3.4], ['angry', 'slam', 'cross', 'angry'], prop='paper', enter=[-9, -3.4]), A('fries', [-3.4, -2.4], ['scared', 'nervous', 'sad'], face=-1),
  card={'big': '3+ HOURS', 'sub': 'PLANNED: 1 HOUR', 'at': 'three', 'color': 'lemon'}, level=2, fx='shake')
T('esc2', BOARD, "The news: the Xbox will not run Windows after all. Windows was the whole reason Gates liked the idea! He yells, and the room goes very quiet.",
  A('gates', [-5.0, -3.4], ['angry', 'shock', 'slam', 'cross']), A('fries', [-3.4, -2.4], ['scared', 'facepalm', 'sad'], face=-1), A('vp', [-1.8, -1.6], ['nervous', 'scared', 'idle'], face=-1),
  card={'big': 'NO WINDOWS!', 'at': 'Windows', 'color': 'berry'}, level=2, fx='shake')
T('esc2', BOARD, "Then a quiet vice president asks a simple question: what about Sony? If Microsoft does not build a console, Sony wins the living room. Everybody thinks about it. And then Gates and Ballmer say yes.",
  A('vp', [-3.4, -2.4], ['talk', 'point', 'think', 'present'], face=-1, prop='paper'), A('gates', [-5.0, -3.4], ['think', 'idle', 'thumbs']), A('ballmer', [-1.8, -1.6], ['think', 'cheer', 'clap'], face=-1, enter=[4, -1.6]),
  card={'big': '"WHAT ABOUT SONY?"', 'at': 'Sony', 'color': 'sky'}, level=2)
T('esc2', LAB, "Now the team needs a name for the box. The marketing people hate Xbox. Too nerdy, too strange. So they test lots of names with groups of players. Xbox is only on the list as an example of a bad name.",
  A('vp', [-2.2, -0.4], ['talk', 'point', 'shake' if False else 'cross', 'facepalm'], prop='tablet'), A('tester', [0.0, -0.4], ['think', 'idle', 'point'], face=-1), A('berkes', [2.0, -0.4], ['think', 'laugh', 'idle'], face=-1),
  card={'big': 'WORST NAME EVER?', 'sub': 'XBOX = THE BAD EXAMPLE', 'at': 'hate', 'color': 'lemon'}, level=2)
T('esc2', LAB, "And then the players choose it! The bad example wins. Xbox beats every name the marketing team came up with. So the name stays.",
  A('tester', [-1.2, -0.4], ['cheer', 'present', 'clap', 'dance'], prop='sign:XBOX'), A('vp', [1.0, -0.4], ['surprised', 'shock', 'facepalm', 'laugh'], face=-1),
  card={'big': 'XBOX WINS!', 'at': 'players', 'color': 'mint'}, level=2, fx='flash')
T('esc2', FACTORY, "Next, the controller. The American one is huge, with a big wide body and lots of buttons. Fans later nickname it the Duke. In Japan, testers say it is simply too big for their hands.",
  A('tester', [-1.2, 0.0], ['present', 'shrug', 'sad', 'cry'], prop=PAD), A('berkes', [1.2, 0.0], ['point', 'laugh', 'confused'], face=-1, prop=PAD),
  card={'big': 'THE DUKE', 'sub': 'TOO BIG?', 'at': 'huge', 'color': 'lemon'}, level=2)
T('esc2', FACTORY, "And the console itself? A big, heavy box in green and black. One of its designers joked that it looked like the Incredible Hulk. Inside, it even has a built-in hard drive, like a real computer.",
  A('berkes', [-1.2, 0.0], ['present', 'laugh', 'point', 'proud'], prop=CON), A('blackley', [1.2, 0.0], ['cheer', 'laugh', 'clap'], face=-1),
  card={'big': 'THE HULK BOX', 'at': 'Hulk', 'color': 'mint'}, level=2)

# ================= ESC3: Halo, launch, losses
T('esc3', BUNGIE, "But a console needs a hit game. So Microsoft buys a small studio called Bungie. Bungie is making a space shooter called Halo. A big green soldier, an alien enemy, and an enormous ring-shaped world.",
  A('fries', [-1.0, -0.4], ['present', 'point', 'cheer', 'clap']), A('midway', [1.2, -0.4], ['think', 'confused', 'cross'], face=-1),
  card={'big': 'HALO', 'sub': 'BY BUNGIE', 'at': 'Halo', 'color': 'mint'}, level=3)
T('esc3', MS2, "Not everybody likes that. Midway's boss leaves Kevin Bachus a voicemail, calling Microsoft the dumbest people in the industry for buying a PC game company. Ouch. Again.",
  A('midway', [-1.2, -0.4], ['phone', 'angry', 'slam', 'cross'], prop='phone'), A('bachus', [1.0, -0.4], ['sad', 'phone', 'facepalm'], face=-1, prop='phone'),
  card={'big': '"DUMBEST PEOPLE"', 'sub': 'SAID A RIVAL BOSS', 'at': 'voicemail', 'color': 'berry'}, level=3, fx='shake')
T('esc3', BUNGIE, "The Bungie team works day and night. Because without a hit like Halo, the Xbox has no star. Then comes the day everything gets shown to the world.",
  A('blackley', [-1.0, -0.4], ['type', 'think', 'cheer', 'dance'], prop='laptop'), A('berkes', [1.2, -0.4], ['type', 'excited', 'clap'], face=-1, prop='laptop'),
  card={'big': 'NO HIT = NO XBOX', 'at': 'night', 'color': 'sky'}, level=3)
T('esc3', STAGE, "January two thousand one, Las Vegas. Bill Gates shows the Xbox on a giant stage. And he brings a surprise guest: the wrestling superstar Dwayne The Rock Johnson!",
  A('gates', [-1.2, -1.0], ['present', 'wave', 'cheer', 'clap'], prop=CON), A('star', [1.4, -1.0], ['wave', 'cheer', 'dance', 'present'], face=-1, enter=[6, -1.0]),
  card={'big': 'GATES + THE ROCK', 'sub': 'LAS VEGAS, JAN 2001', 'at': 'Rock', 'color': 'lemon'}, level=3, fx='flash')
T('esc3', STAGE, "The crowd goes wild. Everyone learns the plan: the Xbox will come out that fall. And it will cost two hundred ninety-nine dollars. Now there is no turning back.",
  A('gates', [-1.2, -1.0], ['talk', 'present', 'proud', 'wave'], prop=CON), A('star', [1.4, -1.0], ['cheer', 'clap', 'dance'], face=-1),
  card={'big': '$299', 'sub': 'XBOX, FALL 2001', 'at': 'dollars', 'color': 'lemon'}, level=3)
T('esc3', TIMES, "November fifteenth, two thousand one. Launch night in New York's Times Square. Fans wait in line at a toy store. And Bill Gates himself sells the very first Xbox to a customer.",
  A('gates', [-1.0, 0.0], ['present', 'wave', 'cheer', 'proud'], prop=CON), A('fan', [1.4, 0.0], ['excited', 'cheer', 'dance', 'present'], face=-1, prop='money', enter=[6, 0.0]),
  card={'big': 'NOV 15, 2001', 'sub': 'GATES SELLS #1', 'at': 'November', 'color': 'sky'}, level=3)
T('esc3', TOYS, "More than a million Xboxes are sold in the first month. And Halo is the runaway hit. The very next day, the team knows: the green box has its star.",
  A('fan', [-1.0, 0.0], ['cheer', 'present', 'dance', 'excited'], prop=CON), A('kid', [1.4, 0.0], ['excited', 'cheer', 'clap'], face=-1, prop=PAD),
  card={'big': '1 MILLION IN A MONTH', 'at': 'million', 'color': 'mint'}, level=3, fx='flash')
T('esc3', TOYS, "Three days later, on November eighteenth, Nintendo launches its own new console, the GameCube. Now the two rivals sit on the very same shelf. Nobody is laughing anymore. Everybody is racing.",
  A('nin1', [-1.0, 0.0], ['present', 'proud', 'wave', 'cheer'], prop='console:#6b4de6', enter=[-6, 0.0]), A('fan', [1.4, 0.0], ['think', 'point', 'excited', 'cheer'], face=-1, prop=CON),
  card={'big': 'GAMECUBE VS XBOX', 'sub': 'NOV 18, 2001', 'at': 'GameCube', 'color': 'sky'}, level=3)
T('esc3', KIDROOM2, "Halo goes on to sell more than five million copies. Kids and grown-ups battle in teams, with friends sitting on the same couch. A year later, Xbox Live lets players battle online too.",
  A('kid', [-1.4, -3.6], ['cheer', 'point', 'excited', 'dance'], prop=PAD), A('fan', [0.8, -3.6], ['cheer', 'clap', 'excited'], face=-1, prop=PAD),
  card={'big': '5 MILLION HALOS', 'at': 'million', 'color': 'mint'}, level=3)
T('esc3', MS2, "But here is the catch. Each Xbox costs more to build than the two hundred ninety-nine dollars it sells for. Microsoft loses well over a hundred dollars on every console it hands over.",
  A('ballmer', [-1.2, -0.4], ['count', 'shock', 'sad', 'facepalm'], prop='money'), A('vp', [1.0, -0.4], ['count', 'nervous', 'sad'], face=-1, prop='paper'),
  card={'big': 'LOSS ON EVERY XBOX', 'at': 'catch', 'color': 'berry'}, level=3, fx='shake')
T('esc3', MS2, "About six months after launch, an executive spots the problem on a chart. The more Xboxes Microsoft sells, the more money it loses. In the end, the losses add up to billions of dollars.",
  A('vp', [-1.2, -0.4], ['present', 'point', 'shock', 'cry'], prop='tablet'), A('gates', [1.0, -0.4], ['think', 'surprised', 'sad'], face=-1),
  card={'big': 'BILLIONS LOST', 'at': 'chart', 'color': 'berry'}, level=3)
T('esc3', JAPAN, "And in Japan, where Nintendo and Sony live, almost nobody buys it. Fewer than half a million Xboxes ever sell there. Sometimes the home team just likes smaller boxes.",
  A('tester', [-1.2, -0.4], ['shrug', 'cross', 'idle', 'bored'], prop=CON), A('nin2', [1.2, -0.4], ['smug', 'laugh', 'cross'], face=-1, prop=PAD2),
  card={'big': 'JAPAN: FLOP', 'at': 'Japan', 'color': 'berry'}, level=3)

# ================= YOU SEE
T('yousee', MS2, "You see, Microsoft was never trying to win the first round. It was playing a long game, where losing money today could buy a place in the living room for the next twenty years.",
  A('gates', [-1.2, -0.4], ['talk', 'think', 'present', 'proud']), A('ballmer', [1.0, -0.4], ['think', 'idle', 'point'], face=-1),
  card={'big': 'THE LONG GAME', 'at': 'round', 'color': 'sky'}, level=3)
T('yousee', KIDROOM, "And Microsoft kept improving what players loved most: playing online with friends. By two thousand four, more than a million people use Xbox Live. The green box is no longer a joke.",
  A('kid', [-1.4, -3.6], ['cheer', 'present', 'type', 'cheer'], prop=PAD), A('fan', [0.8, -3.6], ['excited', 'cheer', 'clap'], face=-1, prop=PAD2),
  card={'big': '1 MILLION ONLINE', 'sub': 'XBOX LIVE, 2004', 'at': 'million', 'color': 'mint'}, level=3)

# ================= PAYOFF
T('payoff', NEWS, "So how did the first Xbox do in the end? Microsoft sold about twenty-four million of them. That is more people than live in Australia. Not bad for a box nobody wanted to build with.",
  A('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'cheer'], face=-1, prop='tablet'),
  card={'big': '24 MILLION XBOXES', 'at': 'twenty-four', 'color': 'mint'})
T('payoff', NEWS2, "Now remember Nintendo's console from the same year, the GameCube. It sold about twenty-two million. So the machine Nintendo laughed at actually sold more. Just a little more, but still.",
  A('anchor', [0.7, -0.5], ['talk', 'shock', 'point', 'laugh'], face=-1, prop='paper'),
  card={'big': 'XBOX 24M > GAMECUBE 22M', 'at': 'GameCube', 'color': 'lemon'}, fx='shake')
T('payoff', NEWS3, "To be fair, Sony's PlayStation two sold more than one hundred fifty million, and it stayed the champion. But Microsoft was no longer a beginner. It had become a real player in the game.",
  A('anchor', [0.7, -0.5], ['talk', 'present', 'shrug', 'cheer'], face=-1, prop='tablet'),
  card={'big': 'PS2: 150+ MILLION', 'at': 'champion', 'color': 'sky'})
T('payoff', NEWS4, "And Nintendo? It kept making Mario and is doing great. Years later, Microsoft's own hit, Minecraft, even landed on Nintendo's Switch. The two old rivals now share the same playground.",
  A('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'cheer'], face=-1, prop='paper'),
  card={'big': 'MINECRAFT ON SWITCH', 'at': 'Minecraft', 'color': 'mint'})
T('payoff', NIN, "And the manager who got laughed at for an hour? Kevin Bachus helped launch a console that is still around more than twenty years later. Nintendo laughed for an hour. Xbox is still here.",
  A('bachus', [-1.2, -0.4], ['proud', 'present', 'cheer', 'dance'], prop=CON), A('nin1', [1.2, -0.4], ['surprised', 'think', 'clap', 'laugh'], face=-1, prop=PAD2),
  card={'big': 'XBOX IS STILL HERE', 'at': 'hour', 'color': 'lemon'}, fx='shake')
T('payoff', LOT, "A giant green box, a secret nickname, and a laugh that lasted an hour. Turns out the best joke was the one still being played in living rooms around the world.",
  A('blackley', [-1.0, 0.0], ['proud', 'present', 'cheer', 'dance'], prop=CON), A('bachus', [1.4, 0.0], ['cheer', 'dance', 'excited'], face=-1, prop=PAD),
  card={'big': 'ONE HOUR OF LAUGHING', 'sub': '25 YEARS OF XBOX', 'at': 'laugh', 'color': 'lemon'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('blackley', [-1.6, 0.0], ['wave'], "Follow", prop=CON), c('bachus', [0.0, 0.1], ['wave'], "Follow", prop=PAD), c('nin1', [1.6, 0.2], ['laugh'], "Follow", face=-1)],
  cam={'shot': 'wide', 'on': ['blackley', 'bachus', 'nin1'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'xbox_nintendo_laughed_for_an_hour', 'long': True,
  'highlight': ['Xbox', 'Nintendo', 'Microsoft', 'laughed', 'hour', 'Sony', 'Halo', 'Gates', 'Mario', 'green', 'Windows', 'DirectX', 'million', 'billions', 'Duke', 'Minecraft', 'zero'],
  'caps': [['nineteen ninety-nine', '1999'], ['January two thousand one', 'January 2001'], ['two thousand one', '2001'], ['two thousand four', '2004'], ['two thousand', '2000'],
           ['two hundred ninety-nine dollars', '$299'], ['one hundred fifty million', '150 million'], ['twenty-four million', '24 million'], ['twenty-two million', '22 million'],
           ['five million', '5 million'], ['half a million', '500,000'], ['one hundred dollars', '$100'], ['a hundred dollars', '$100'], ['twenty years', '20 years']],
  'cast': CAST,
  'thumb': {'top': 'THEY LAUGHED FOR', 'big': 'AN HOUR', 'pill': 'WHEN MICROSOFT ASKED NINTENDO', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'nin1', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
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
