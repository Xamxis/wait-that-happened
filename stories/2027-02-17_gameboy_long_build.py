# Generator for the 2027-02-17 long video (Game Boy: green-screen brick beats the color rivals), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread 7.
# python3 stories/2027-02-17_gameboy_long_build.py <out.json>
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

GB = 'handheld'                      # grey brick, green screen
def GBc(col): return 'handheld:' + col
LYNX = 'handheld:#2b2b34:color'
GG = 'handheld:#1d1d24:color'
# ---------------- locations
LAB = {'type': 'lab', 'board': 'NEW TOYS', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'cardboardBox', 'at': [3.0, -1.2]}]}
LAB2 = {'type': 'lab', 'board': 'GREEN SCREEN', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'toolbox', 'at': [3.0, -1.0]}]}
LAB3 = {'type': 'lab', 'board': 'COLOR = BATTERIES', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'cardboardBox', 'at': [3.2, -1.2]}]}
SHOP = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [-2.6, -1.6]}, {'type': 'cardboardBox', 'at': [2.4, -1.2]}, {'type': 'toolbox', 'at': [-3.0, -0.8]}]}
TRAIN = {'type': 'station', 'trainCol': '#2f6fd8'}
TOYS = {'type': 'supermarket', 'sign': 'TOY SHOP', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [3.2, -1.0]}]}
TOYS2 = {'type': 'supermarket', 'sign': 'SOLD OUT', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [2.8, -1.4], 's': 1.2}]}
KIDROOM = {'type': 'living', 'tv': False, 'wall': '#d9e4f5', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}
ATARI = {'type': 'boardroom', 'sign': 'ATARI', 'screen': 'LYNX\nCOLOR!'}
ATARI2 = {'type': 'boardroom', 'sign': 'ATARI', 'screen': '$179.95'}
SEGA = {'type': 'boardroom', 'sign': 'SEGA', 'screen': 'GAME GEAR\nCOLOR!'}
SEGA2 = {'type': 'boardroom', 'sign': 'SEGA', 'screen': 'BEAT THE\nGAME BOY'}
NINT = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': 'GAME BOY\nNO COLOR?'}
NEWS = {'type': 'newsroom', 'screen': '120 MILLION\nGAME BOYS', 'sign': 'GAME NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'SALES\nSCOREBOARD', 'sign': 'GAME NEWS'}
LOT = {'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [2.8, -1.4]}]}
PARK = {'type': 'park'}
AIRPORT = {'type': 'airport', 'dest': 'TOKYO'}
MUSEUM = {'type': 'museum', 'sign': 'HALL OF FAME', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
STARTUP = {'type': 'startup', 'sign': 'GAME STUDIO', 'board': 'TETRIS?'}
EXPO = {'type': 'concert', 'screen': 'VIRTUAL BOY\nRED + BLACK'}

CAST = {
 'yokoi': {'preset': 'inventor1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'slick', 'glasses': True, 'shirt': '#4a6a8a', 'beard': False, 'mustache': False, 'outfit': None, 'earrings': False, 'lashes': False},
 'okada': {'preset': 'coder1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'swoop', 'shirt': '#2fd6a3', 'glasses': False, 'beard': False, 'earrings': False, 'lashes': False},
 'staff': {'preset': 'coder2', 'skin': '#e8b894', 'hair': '#2a1d12', 'hairStyle': 'spiky', 'shirt': '#ff8a3d', 'earrings': False, 'lashes': False},
 'comm': {'preset': 'clerk1', 'skin': '#e8b894', 'shirt': '#e9e9ef', 'tie': '#6b4de6'},
 'rogers': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#c8a060', 'hairStyle': 'swoop', 'jacket': '#2b5fb8', 'tie': '#ffd23f', 'glasses': True, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'nboss': {'preset': 'ceo1', 'skin': '#e8b894', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#3a3a48', 'tie': '#e8453c', 'mustache': False, 'beard': False},
 'billw': {'preset': 'lawyer1', 'skin': '#f2c4a0', 'jacket': '#4a4a58', 'tie': '#2fd6a3'},
 'atari': {'preset': 'ceo1', 'skin': '#d9a37e', 'hair': '#2a1d12', 'hairStyle': 'slick', 'jacket': '#c8352b', 'tie': '#ffd23f', 'mustache': False, 'beard': False, 'build': 'round'},
 'mical': {'preset': 'inventor2', 'skin': '#f5d0b0', 'hair': '#8a6a3a', 'hairStyle': 'curly', 'beard': True, 'shirt': '#c8352b', 'earrings': False, 'lashes': False, 'dress': None},
 'needle': {'preset': 'builder1', 'skin': '#f5d0b0', 'hair': '#4a3320', 'shirt': '#e8453c', 'beard': False, 'earrings': False, 'lashes': False},
 'sega': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#6b4630', 'hairStyle': 'swoop', 'jacket': '#2b5fb8', 'tie': '#ffffff', 'mustache': False, 'beard': False},
 'sega2': {'preset': 'lawyer1', 'skin': '#d9a37e', 'jacket': '#1d3f8f', 'tie': '#ffd23f'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#3b8de6'},
 'mom': {'preset': 'teacher2', 'dress': '#ff7eb6'},
 'dad': {'preset': 'builder2', 'shirt': '#2b9d5a'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'buyer': {'preset': 'clerk2', 'skin': '#d9a37e', 'shirt': '#3b8de6'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', LOT, "This gray brick with a green screen crushed every rival that had color.",
  [c('kid', [-1.0, 0.0], ['cheer', 'present', 'cheer', 'dance'], "This gray brick with a green screen crushed every rival that had color.", prop=GB), c('kid2', [1.4, 0.0], ['excited', 'clap', 'cheer'], "This gray brick with a green screen crushed every rival that had color.", face=-1, prop=GB)],
  card={'big': 'GREEN SCREEN', 'sub': 'BEAT THE COLOR ONES', 'at': 0, 'color': 'mint'}, fx='shake')
b('hook', ATARI, "The rivals had bright color screens. Backlights. Fancy everything. And much bigger price tags.",
  [c('atari', [-5.0, -3.4], ['present', 'pitch', 'point', 'cheer'], "The rivals had bright color screens. Backlights. Fancy everything. And much bigger price tags.", prop=LYNX), c('sega', [-3.6, -2.6], ['smug', 'cross', 'laugh'], "The rivals had bright color screens. Backlights. Fancy everything. And much bigger price tags.", face=-1, prop=GG, enter=[0, -0.8])],
  card={'big': 'COLOR!', 'sub': 'BACKLIGHT. BIG PRICE.', 'at': 'bright', 'color': 'berry'})
b('hook', KIDROOM, "But kids kept choosing the brick. Nearly one hundred twenty million of them.",
  [c('kid', [-1.4, -3.6], ['cheer', 'present', 'cheer', 'dance'], "But kids kept choosing the brick. Nearly one hundred twenty million of them.", prop=GB), c('mom', [0.8, -3.6], ['clap', 'laugh', 'shock'], "But kids kept choosing the brick. Nearly one hundred twenty million of them.", face=-1, prop='coffee')],
  card={'big': '120 MILLION', 'sub': 'SOLD', 'at': 'hundred', 'color': 'lemon'})
b('hook', LOT, "This is the true story of the Game Boy. And the engineer who bet on boring.",
  [c('yokoi', [-0.6, 0.0], ['proud', 'wink', 'present', 'cheer'], "This is the true story of the Game Boy. And the engineer who bet on boring.", prop=GB), c('kid', [1.4, 0.0], ['excited', 'cheer', 'dance'], "This is the true story of the Game Boy. And the engineer who bet on boring.", face=-1, prop=GB)],
  card={'big': 'THE GAME BOY', 'sub': 'TRUE STORY', 'at': 'Game', 'color': 'sky'})

# ================= SETUP 1: Yokoi
b('setup', LAB, "Our story starts in Kyoto, Japan, at Nintendo. Back then it's a toy and card company. And one of its engineers is Gunpei Yokoi. His job is to invent toys.",
  [c('yokoi', [-1.4, -0.4], ['wave', 'proud', 'point', 'present'], "Our story starts in Kyoto, Japan, at Nintendo. Back then it's a toy and card company. And one of its engineers is Gunpei Yokoi. His job is to invent toys.", prop='tablet', enter=[-6, -0.4])],
  card={'big': 'KYOTO, JAPAN', 'sub': 'NINTENDO TOY ENGINEER', 'at': 'Kyoto', 'color': 'sky'})
b('setup', LAB, "Yokoi can never leave a gadget alone. He once built a toy hand on a long stretchy arm, called the Ultra Hand. Kids could grab things from across the room.",
  [c('yokoi', [-1.4, -0.4], ['think', 'present', 'laugh', 'point'], "Yokoi can never leave a gadget alone. He once built a toy hand on a long stretchy arm, called the Ultra Hand. Kids could grab things from across the room.", prop='grabber'), c('okada', [1.2, -0.4], ['idle', 'surprised', 'clap'], "Yokoi can never leave a gadget alone. He once built a toy hand on a long stretchy arm, called the Ultra Hand. Kids could grab things from across the room.", face=-1, enter=[6, -0.4])],
  card={'big': 'ULTRA HAND', 'sub': 'A STRETCHY TOY ARM', 'at': 'Ultra', 'color': 'lemon'})
b('setup', TRAIN, "Then, one morning in the late nineteen-seventies, Yokoi rides the train to work. Next to him sits a tired man in a suit. And the man looks very, very bored.",
  [c('yokoi', [-1.2, 0.4], ['idle', 'think', 'point'], "Then, one morning in the late nineteen-seventies, Yokoi rides the train to work. Next to him sits a tired man in a suit. And the man looks very, very bored.", enter=[-6, 0.4]), c('comm', [1.4, 0.4], ['bored', 'sleep', 'sad'], "Then, one morning in the late nineteen-seventies, Yokoi rides the train to work. Next to him sits a tired man in a suit. And the man looks very, very bored.", face=-1, prop='calc')],
  card={'big': 'LATE 1970s', 'sub': 'A TRAIN RIDE', 'at': 'nineteen', 'color': 'lemon'})
b('setup', TRAIN, "The man is pressing buttons on a little calculator. Just to pass the time. Press, press, press. Yokoi watches him, and suddenly he gets an idea.",
  [c('comm', [-1.2, 0.4], ['type', 'bored', 'type', 'bored'], "The man is pressing buttons on a little calculator. Just to pass the time. Press, press, press. Yokoi watches him, and suddenly he gets an idea.", prop='calc'), c('yokoi', [1.4, 0.4], ['suspicious', 'think', 'surprised', 'excited'], "The man is pressing buttons on a little calculator. Just to pass the time. Press, press, press. Yokoi watches him, and suddenly he gets an idea.", face=-1)],
  card={'big': 'IDEA!', 'at': 'idea', 'color': 'lemon'}, fx='flash')
b('setup', TRAIN, "What if that little gadget could play games? A tiny machine that fits in a pocket. For anyone. Even for grown-ups, on their way to work.",
  [c('yokoi', [-1.2, 0.4], ['excited', 'pitch', 'present', 'cheer'], "What if that little gadget could play games? A tiny machine that fits in a pocket. For anyone. Even for grown-ups, on their way to work.", prop='calc'), c('comm', [1.4, 0.4], ['confused', 'think', 'smile', 'laugh'], "What if that little gadget could play games? A tiny machine that fits in a pocket. For anyone. Even for grown-ups, on their way to work.", face=-1, prop=GB)],
  card={'big': 'A GAME IN YOUR POCKET', 'at': 'pocket', 'color': 'mint'})
b('setup', LAB, "Yokoi can't stop thinking about it all day. The calculator, the train, the bored faces. By the time he reaches the office, he has already drawn the first sketch.",
  [c('yokoi', [-1.4, -0.4], ['excited', 'write', 'present', 'cheer'], "Yokoi can't stop thinking about it all day. The calculator, the train, the bored faces. By the time he reaches the office, he has already drawn the first sketch.", prop='paper', enter=[-6, -0.4]), c('staff', [1.2, -0.4], ['idle', 'surprised', 'think'], "Yokoi can't stop thinking about it all day. The calculator, the train, the bored faces. By the time he reaches the office, he has already drawn the first sketch.", face=-1, prop='coffee')],
  card={'big': 'THE FIRST SKETCH', 'at': 'sketch', 'color': 'lemon'})
b('setup', LAB, "So he builds it. It's called the Game and Watch. A small screen, a few buttons, one simple game. And it's a giant hit.",
  [c('yokoi', [-1.4, -0.4], ['proud', 'present', 'cheer', 'dance'], "So he builds it. It's called the Game and Watch. A small screen, a few buttons, one simple game. And it's a giant hit.", prop=GB), c('staff', [1.2, -0.4], ['idle', 'type', 'clap', 'cheer'], "So he builds it. It's called the Game and Watch. A small screen, a few buttons, one simple game. And it's a giant hit.", face=-1, enter=[6, -0.4])],
  card={'big': 'GAME & WATCH', 'sub': 'A GIANT HIT', 'at': 'Watch', 'color': 'sky'})
b('setup', LAB, "Fun fact: Yokoi also invented the plus-shaped button under your thumb on almost every game controller. It's called the directional pad. He first used it on a Game and Watch.",
  [c('yokoi', [-1.4, -0.4], ['proud', 'present', 'point', 'cheer'], "Fun fact: Yokoi also invented the plus-shaped button under your thumb on almost every game controller. It's called the directional pad. He first used it on a Game and Watch.", prop='gamepad'), c('staff', [1.2, -0.4], ['think', 'clap', 'cheer'], "Fun fact: Yokoi also invented the plus-shaped button under your thumb on almost every game controller. It's called the directional pad. He first used it on a Game and Watch.", face=-1, prop='gamepad')], card={'big': 'THE PLUS BUTTON', 'sub': 'HIS INVENTION', 'at': 'plus-shaped', 'color': 'lemon'})
b('setup', LAB2, "Yokoi has a famous way of thinking. He called it lateral thinking with withered technology. Withered just means old, plain and cheap.",
  [c('yokoi', [-1.4, -0.4], ['think', 'pitch', 'point', 'present'], "Yokoi has a famous way of thinking. He called it lateral thinking with withered technology. Withered just means old, plain and cheap.", prop='paper'), c('okada', [1.2, -0.4], ['confused', 'think', 'nod'], "Yokoi has a famous way of thinking. He called it lateral thinking with withered technology. Withered just means old, plain and cheap.", face=-1)],
  card={'big': 'WITHERED TECH', 'sub': 'OLD, PLAIN, CHEAP', 'at': 'withered', 'color': 'sky'})
b('setup', LAB2, "Here's how it works. Don't wait for the newest, shiniest part. Take the cheap, old part that already works perfectly, and use it in a clever new way.",
  [c('yokoi', [-1.4, -0.4], ['pitch', 'point', 'present', 'wink'], "Here's how it works. Don't wait for the newest, shiniest part. Take the cheap, old part that already works perfectly, and use it in a clever new way.", prop='calc'), c('okada', [1.2, -0.4], ['think', 'nod', 'cheer'], "Here's how it works. Don't wait for the newest, shiniest part. Take the cheap, old part that already works perfectly, and use it in a clever new way.", face=-1, prop='paper')],
  card={'big': 'CHEAP + CLEVER', 'at': 'cheap', 'color': 'mint'})
b('setup', SHOP, "Now it's the late nineteen-eighties. Nintendo's home game console is a hit around the world. So Yokoi's team gets a new job: build a real handheld, with games you can swap.",
  [c('yokoi', [-1.4, -0.6], ['wave', 'present', 'point', 'proud'], "Now it's the late nineteen-eighties. Nintendo's home game console is a hit around the world. So Yokoi's team gets a new job: build a real handheld, with games you can swap.", prop='gamepad', enter=[-6, -0.6]), c('okada', [1.0, -0.6], ['type', 'present', 'cheer'], "Now it's the late nineteen-eighties. Nintendo's home game console is a hit around the world. So Yokoi's team gets a new job: build a real handheld, with games you can swap.", face=-1, prop='gamebox:#c8352b')],
  card={'big': 'A REAL HANDHELD', 'sub': 'WITH SWAPPABLE GAMES', 'at': 'handheld', 'color': 'sky'})
b('setup', SHOP, "But there's a fight inside the team. Yokoi wants it cheap and quick, a simple toy. His colleague, Satoru Okada, wants a machine built to last, strong enough for great games.",
  [c('yokoi', [-1.6, -0.6], ['cross', 'angry', 'shrug', 'think'], "But there's a fight inside the team. Yokoi wants it cheap and quick, a simple toy. His colleague, Satoru Okada, wants a machine built to last, strong enough for great games.", prop='calc'), c('okada', [0.6, -0.6], ['pitch', 'point', 'present', 'proud'], "But there's a fight inside the team. Yokoi wants it cheap and quick, a simple toy. His colleague, Satoru Okada, wants a machine built to last, strong enough for great games.", face=-1, prop=GB)],
  card={'big': 'CHEAP TOY?', 'sub': 'OR BUILT TO LAST?', 'at': 'fight', 'color': 'berry'}, fx='shake')
b('setup', SHOP, "According to Okada, Yokoi gave in, a little angrily. Okay, he said. Do what you want!",
  [c('yokoi', [-1.6, -0.6], ['angry', 'slam', 'cross', 'shrug'], "According to Okada, Yokoi gave in, a little angrily. Okay, he said. Do what you want!"), c('okada', [0.6, -0.6], ['proud', 'cheer', 'thumbs'], "According to Okada, Yokoi gave in, a little angrily. Okay, he said. Do what you want!", face=-1, prop=GB)],
  card={'big': 'DO WHAT YOU WANT!', 'at': 'want', 'color': 'lemon'})
b('setup', SHOP, 'Okada also makes it tough. Kids will drop it, sit on it, and cram it into backpacks. The shell has to survive all of that, again and again.',
  [c('okada', [-1.6, -0.6], ['proud', 'present', 'slam', 'cheer'], 'Okada also makes it tough. Kids will drop it, sit on it, and cram it into backpacks. The shell has to survive all of that, again and again.', prop=GB), c('kid', [0.6, -0.6], ['idle', 'scared', 'laugh'], 'Okada also makes it tough. Kids will drop it, sit on it, and cram it into backpacks. The shell has to survive all of that, again and again.', face=-1, prop='bag')], card={'big': 'BUILT TOUGH', 'at': 'tough', 'color': 'sky'})
b('setup', LAB3, "Then comes the big question: what kind of screen? Color screens already exist. The technology is there. Everybody would love colors.",
  [c('okada', [-1.4, -0.4], ['think', 'present', 'point', 'excited'], "Then comes the big question: what kind of screen? Color screens already exist. The technology is there. Everybody would love colors.", prop=LYNX), c('yokoi', [1.2, -0.4], ['think', 'cross', 'suspicious'], "Then comes the big question: what kind of screen? Color screens already exist. The technology is there. Everybody would love colors.", face=-1)],
  card={'big': 'COLOR SCREEN?', 'at': 'screen', 'color': 'sky'})
b('setup', LAB3, "But there's a catch. A color screen eats batteries for breakfast. A color machine would run out of power long before the trip was over.",
  [c('okada', [-1.4, -0.4], ['sad', 'shrug', 'facepalm', 'scared'], "But there's a catch. A color screen eats batteries for breakfast. A color machine would run out of power long before the trip was over.", prop=LYNX), c('yokoi', [1.2, -0.4], ['smug', 'point', 'laugh'], "But there's a catch. A color screen eats batteries for breakfast. A color machine would run out of power long before the trip was over.", face=-1)],
  card={'big': 'COLOR = POWER HUNGRY', 'at': 'batteries', 'color': 'berry'})
b('setup', LAB2, "So Yokoi makes a bold choice. No color. Just four shades of gray-green. Players' imaginations, he says, will fill in the colors.",
  [c('yokoi', [-1.4, -0.4], ['determined', 'present', 'point', 'wink'], "So Yokoi makes a bold choice. No color. Just four shades of gray-green. Players' imaginations, he says, will fill in the colors.", prop=GB), c('okada', [1.2, -0.4], ['surprised', 'think', 'nod'], "So Yokoi makes a bold choice. No color. Just four shades of gray-green. Players' imaginations, he says, will fill in the colors.", face=-1)],
  card={'big': '4 SHADES OF GREEN', 'at': 'shades', 'color': 'mint'}, fx='flash')
b('setup', PARK, "With that cheap screen, just four ordinary batteries can run it for more than ten hours. Not one hour. Not two. A whole long trip, and then some.",
  [c('kid', [-1.2, 0.2], ['present', 'cheer', 'dance', 'laugh'], "With that cheap screen, just four ordinary batteries can run it for more than ten hours. Not one hour. Not two. A whole long trip, and then some.", prop=GB), c('dad', [1.6, 0.2], ['idle', 'clap', 'cheer'], "With that cheap screen, just four ordinary batteries can run it for more than ten hours. Not one hour. Not two. A whole long trip, and then some.", face=-1, prop='coffee')],
  card={'big': '10+ HOURS', 'sub': 'ON 4 BATTERIES', 'at': 'ten', 'color': 'lemon'})

# ================= MOCK
b('setup', LAB2, "Ten hours is a long time. Longer than a school day, plus homework, plus dinner. Yokoi's little brick can keep going through all of it.",
  [c('kid', [-1.2, -0.4], ['think', 'shock', 'laugh', 'cheer'], "Ten hours is a long time. Longer than a school day, plus homework, plus dinner. Yokoi's little brick can keep going through all of it.", prop=GB), c('dad', [1.2, -0.4], ['idle', 'facepalm', 'laugh'], "Ten hours is a long time. Longer than a school day, plus homework, plus dinner. Yokoi's little brick can keep going through all of it.", face=-1, prop='coffee')], card={'big': 'A WHOLE DAY', 'sub': 'OF PLAYING', 'at': 'school', 'color': 'mint'})
b('setup', KIDROOM, "There's one trade-off. The screen has no backlight, no little lamp behind it. So kids tilt the brick toward the window to catch some light. Nobody minds.",
  [c('kid', [-1.4, -3.6], ['present', 'think', 'point', 'laugh'], "There's one trade-off. The screen has no backlight, no little lamp behind it. So kids tilt the brick toward the window to catch some light. Nobody minds.", prop=GB), c('mom', [0.8, -3.6], ['idle', 'laugh', 'clap'], "There's one trade-off. The screen has no backlight, no little lamp behind it. So kids tilt the brick toward the window to catch some light. Nobody minds.", face=-1, prop='coffee')], card={'big': 'NO BACKLIGHT', 'sub': 'TILT TO THE WINDOW', 'at': 'backlight', 'color': 'lemon'})
b('mock', LAB3, "Not everybody is happy about it. Some people at Nintendo think a screen with no color is a terrible idea. Yokoi himself said he used his status in the company to push it through.",
  [c('staff', [-1.6, -0.4], ['cross', 'angry', 'shrug', 'sad'], "Not everybody is happy about it. Some people at Nintendo think a screen with no color is a terrible idea. Yokoi himself said he used his status in the company to push it through.", prop=LYNX), c('yokoi', [0.2, -0.4], ['determined', 'cross', 'point', 'smug'], "Not everybody is happy about it. Some people at Nintendo think a screen with no color is a terrible idea. Yokoi himself said he used his status in the company to push it through.", face=-1, prop=GB), c('okada', [2.0, -0.4], ['idle', 'think', 'shrug'], "Not everybody is happy about it. Some people at Nintendo think a screen with no color is a terrible idea. Yokoi himself said he used his status in the company to push it through.", face=-1)],
  card={'big': 'NO COLOR?!', 'sub': 'A TERRIBLE IDEA, SOME SAID', 'at': 'terrible', 'color': 'berry'}, fx='shake')
b('mock', LAB3, "One early test screen is so hard to read that, reportedly, the team jokes about it. They call the project Dame Game. In Japanese, dame means hopeless.",
  [c('staff', [-1.6, -0.4], ['laugh', 'point', 'laugh', 'cross'], "One early test screen is so hard to read that, reportedly, the team jokes about it. They call the project Dame Game. In Japanese, dame means hopeless.", prop='handheld:#c9c9c2:#6a7a60'), c('okada', [0.2, -0.4], ['smile', 'laugh', 'facepalm'], "One early test screen is so hard to read that, reportedly, the team jokes about it. They call the project Dame Game. In Japanese, dame means hopeless.", face=-1)],
  card={'big': 'DAME GAME', 'sub': 'MEANS "HOPELESS"', 'at': 'Dame', 'color': 'berry'})
b('mock', TOYS, "And the rest of the world is racing toward color. Computers have color. Arcade machines have color. A gray-green handheld looks like a step backwards.",
  [c('buyer', [-1.2, -0.4], ['cross', 'shrug', 'laugh', 'point'], "And the rest of the world is racing toward color. Computers have color. Arcade machines have color. A gray-green handheld looks like a step backwards.", prop=LYNX), c('yokoi', [0.8, -0.4], ['nervous', 'sad', 'think'], "And the rest of the world is racing toward color. Computers have color. Arcade machines have color. A gray-green handheld looks like a step backwards.", face=-1, prop=GB, enter=[5, -0.4])],
  card={'big': 'A STEP BACKWARDS?', 'at': 'backwards', 'color': 'slate'})
b('mock', LAB2, "Still, the team keeps going. They find a green-tinted screen that looks clearer from the side. It costs more than they hoped. But it works.",
  [c('okada', [-1.4, -0.4], ['type', 'present', 'cheer', 'proud'], "Still, the team keeps going. They find a green-tinted screen that looks clearer from the side. It costs more than they hoped. But it works.", prop=GB), c('yokoi', [1.2, -0.4], ['think', 'point', 'clap', 'thumbs'], "Still, the team keeps going. They find a green-tinted screen that looks clearer from the side. It costs more than they hoped. But it works.", face=-1)],
  card={'big': 'IT WORKS!', 'at': 'works', 'color': 'mint'})
b('mock', TOYS2, "On April twenty-first, nineteen eighty-nine, the Game Boy goes on sale in Japan. Hundreds of thousands sell out in just two weeks. The brick is a hit.",
  [c('buyer', [-1.2, -0.4], ['wave', 'present', 'cheer', 'dance'], "On April twenty-first, nineteen eighty-nine, the Game Boy goes on sale in Japan. Hundreds of thousands sell out in just two weeks. The brick is a hit.", prop=GB), c('kid', [0.8, -0.4], ['excited', 'cheer', 'dance', 'cheer'], "On April twenty-first, nineteen eighty-nine, the Game Boy goes on sale in Japan. Hundreds of thousands sell out in just two weeks. The brick is a hit.", face=-1, prop=GB, enter=[5, -0.4])],
  card={'big': 'APRIL 21, 1989', 'sub': 'SOLD OUT IN 2 WEEKS', 'at': 'April', 'color': 'lemon'}, fx='flash')

# ================= ESC 1: Tetris + America
b('esc1', STARTUP, "Next stop: America. Nintendo needs a game to put in the box. One that anybody, young or old, can learn in a minute.",
  [c('nboss', [-1.6, -3.4], ['think', 'point', 'present', 'cross'], "Next stop: America. Nintendo needs a game to put in the box. One that anybody, young or old, can learn in a minute.", prop='gamebox:#2fa050'), c('billw', [0.4, -3.4], ['idle', 'nod', 'think'], "Next stop: America. Nintendo needs a game to put in the box. One that anybody, young or old, can learn in a minute.", face=-1, prop='paper')], level=1,
  card={'big': 'ONE GAME IN THE BOX', 'at': 'America', 'color': 'sky'})
b('esc1', STARTUP, "Game maker Henk Rogers has the perfect idea. A puzzle that came from the Soviet Union, where falling blocks must be turned to fit together. It's called Tetris.",
  [c('rogers', [-1.6, -3.4], ['wave', 'pitch', 'present', 'cheer'], "Game maker Henk Rogers has the perfect idea. A puzzle that came from the Soviet Union, where falling blocks must be turned to fit together. It's called Tetris.", prop='tetro', enter=[-6, -3.4]), c('billw', [0.4, -3.4], ['confused', 'think', 'surprised'], "Game maker Henk Rogers has the perfect idea. A puzzle that came from the Soviet Union, where falling blocks must be turned to fit together. It's called Tetris.", face=-1)], level=1,
  card={'big': 'TETRIS', 'sub': 'FALLING BLOCKS', 'at': 'Tetris', 'color': 'lemon'})
b('esc1', STARTUP, "Getting Tetris wasn't easy. Several companies claimed to own the rights. In the end, Nintendo got the North American rights for the Game Boy.",
  [c('billw', [-1.6, -3.4], ['think', 'shrug', 'present', 'cheer'], "Getting Tetris wasn't easy. Several companies claimed to own the rights. In the end, Nintendo got the North American rights for the Game Boy.", prop='contract'), c('rogers', [0.4, -3.4], ['nervous', 'point', 'thumbs'], "Getting Tetris wasn't easy. Several companies claimed to own the rights. In the end, Nintendo got the North American rights for the Game Boy.", face=-1, prop='paper')], card={'big': 'WHO OWNS TETRIS?', 'sub': 'A MESSY FIGHT', 'at': 'rights', 'color': 'berry'})
b('esc1', STARTUP, "Rogers argues that Tetris will win over everybody. Not just kids. Moms, dads, even grandmas. Nintendo of America listens. And Tetris goes in the box.",
  [c('rogers', [-1.6, -3.4], ['pitch', 'point', 'present', 'cheer'], "Rogers argues that Tetris will win over everybody. Not just kids. Moms, dads, even grandmas. Nintendo of America listens. And Tetris goes in the box.", prop='tetro:I'), c('billw', [0.4, -3.4], ['think', 'nod', 'thumbs', 'clap'], "Rogers argues that Tetris will win over everybody. Not just kids. Moms, dads, even grandmas. Nintendo of America listens. And Tetris goes in the box.", face=-1, prop='gamebox:#2fa050')], level=1,
  card={'big': 'TETRIS IN THE BOX', 'at': 'box', 'color': 'mint'})
b('esc1', PARK, "On July thirty-first, nineteen eighty-nine, the Game Boy arrives in America. About ninety dollars, with four batteries and Tetris included.",
  [c('kid', [-1.2, 0.2], ['excited', 'present', 'cheer', 'dance'], "On July thirty-first, nineteen eighty-nine, the Game Boy arrives in America. About ninety dollars, with four batteries and Tetris included.", prop=GB), c('mom', [1.4, 0.2], ['idle', 'count', 'clap'], "On July thirty-first, nineteen eighty-nine, the Game Boy arrives in America. About ninety dollars, with four batteries and Tetris included.", face=-1, prop='money')], level=1,
  card={'big': 'JULY 31, 1989', 'sub': 'ABOUT $90 + TETRIS', 'at': 'July', 'color': 'lemon'})
b('esc1', TOYS2, 'On launch day, reportedly about forty thousand Game Boys are sold in America. Parents hold them up like trophies in the checkout line.',
  [c('buyer', [-1.2, -0.4], ['count', 'present', 'cheer', 'dance'], 'On launch day, reportedly about forty thousand Game Boys are sold in America. Parents hold them up like trophies in the checkout line.', prop=GB), c('mom', [0.8, -0.4], ['idle', 'excited', 'cheer'], 'On launch day, reportedly about forty thousand Game Boys are sold in America. Parents hold them up like trophies in the checkout line.', face=-1, prop='money', enter=[5, -0.4])], card={'big': '~40,000', 'sub': 'ON LAUNCH DAY', 'at': 'forty', 'color': 'lemon'})
b('esc1', KIDROOM, "Kids love Tetris. Parents love Tetris. Even bored grown-ups on the train love Tetris. About thirty-five million copies sell with Game Boys.",
  [c('dad', [-1.4, -3.6], ['think', 'type', 'cheer', 'laugh'], "Kids love Tetris. Parents love Tetris. Even bored grown-ups on the train love Tetris. About thirty-five million copies sell with Game Boys.", prop=GB), c('kid', [0.8, -3.6], ['excited', 'dance', 'cheer'], "Kids love Tetris. Parents love Tetris. Even bored grown-ups on the train love Tetris. About thirty-five million copies sell with Game Boys.", face=-1, prop='tetro')], level=1,
  card={'big': '35 MILLION', 'sub': 'TETRIS COPIES WITH GAME BOYS', 'at': 'thirty', 'color': 'mint'})
b('esc1', TOYS2, "Within weeks, a million Game Boys are gone in America. Nintendo could have sold even more. The shelves are empty. Kids wait in line for the next shipment.",
  [c('buyer', [-1.2, -0.4], ['shrug', 'present', 'sad', 'wave'], "Within weeks, a million Game Boys are gone in America. Nintendo could have sold even more. The shelves are empty. Kids wait in line for the next shipment.", prop='sign:SOLD OUT'), c('kid2', [0.8, -0.4], ['sad', 'angry', 'cry'], "Within weeks, a million Game Boys are gone in America. Nintendo could have sold even more. The shelves are empty. Kids wait in line for the next shipment.", face=-1, enter=[5, -0.4])], level=1,
  card={'big': '1 MILLION IN WEEKS', 'at': 'million', 'color': 'lemon'}, fx='shake')

# ================= ESC 2: Atari Lynx
b('esc2', ATARI, "But the rivals are waking up. One month later, in September nineteen eighty-nine, Atari launches its own handheld. It's called the Lynx.",
  [c('atari', [-5.0, -3.4], ['present', 'pitch', 'point', 'cheer'], "But the rivals are waking up. One month later, in September nineteen eighty-nine, Atari launches its own handheld. It's called the Lynx.", prop=LYNX), c('needle', [-3.6, -2.6], ['smug', 'cross', 'proud'], "But the rivals are waking up. One month later, in September nineteen eighty-nine, Atari launches its own handheld. It's called the Lynx.", face=-1, enter=[0, -0.8])], level=2,
  card={'big': 'ATARI LYNX', 'sub': 'SEPTEMBER 1989', 'at': 'Atari', 'color': 'berry'})
b('esc2', ATARI, "The Lynx has a bright, backlit color screen, with thousands of colors. It's the first handheld with a color screen. People gasp.",
  [c('atari', [-5.0, -3.4], ['present', 'cheer', 'dance', 'wink'], "The Lynx has a bright, backlit color screen, with thousands of colors. It's the first handheld with a color screen. People gasp.", prop=LYNX), c('mical', [-3.6, -2.6], ['proud', 'clap', 'shock'], "The Lynx has a bright, backlit color screen, with thousands of colors. It's the first handheld with a color screen. People gasp.", face=-1, enter=[0, -0.8])], level=2,
  card={'big': 'FIRST COLOR HANDHELD', 'at': 'first', 'color': 'berry'}, fx='flash')
b('esc2', SHOP, "It was designed by two engineers, RJ Mical and Dave Needle, at a company called Epyx. They named it the Handy. When Epyx ran out of money, Atari took it over.",
  [c('mical', [-1.6, -0.6], ['pitch', 'present', 'point', 'sad'], "It was designed by two engineers, RJ Mical and Dave Needle, at a company called Epyx. They named it the Handy. When Epyx ran out of money, Atari took it over.", prop=LYNX), c('needle', [0.6, -0.6], ['type', 'wave', 'shrug', 'sad'], "It was designed by two engineers, RJ Mical and Dave Needle, at a company called Epyx. They named it the Handy. When Epyx ran out of money, Atari took it over.", face=-1)], level=2,
  card={'big': 'ORIGINAL NAME: "HANDY"', 'at': 'Handy', 'color': 'sky'})
b('esc2', ATARI2, "Color! Color! Every ad shouts it. Next to the Lynx, the Game Boy looks like a gray calculator with a green window.",
  [c('atari', [-5.0, -3.4], ['cheer', 'laugh', 'point', 'smug'], "Color! Color! Every ad shouts it. Next to the Lynx, the Game Boy looks like a gray calculator with a green window.", prop=LYNX), c('needle', [-3.6, -2.6], ['laugh', 'point', 'laugh'], "Color! Color! Every ad shouts it. Next to the Lynx, the Game Boy looks like a gray calculator with a green window.", face=-1, prop=GB, enter=[0, -0.8])], level=2,
  card={'big': 'A GRAY CALCULATOR?', 'at': 'calculator', 'color': 'berry'})
b('esc2', ATARI2, "But look at the price tag. The Lynx costs about one hundred eighty dollars. That is twice as much as the Game Boy.",
  [c('atari', [-5.0, -3.4], ['present', 'shrug', 'nervous', 'sad'], "But look at the price tag. The Lynx costs about one hundred eighty dollars. That is twice as much as the Game Boy.", prop='sign:$180'), c('needle', [-3.6, -2.6], ['count', 'shock', 'facepalm'], "But look at the price tag. The Lynx costs about one hundred eighty dollars. That is twice as much as the Game Boy.", face=-1, prop='money', enter=[0, -0.8])], level=2,
  card={'big': '$180 vs $90', 'sub': 'TWICE THE PRICE', 'at': 'price', 'color': 'berry'}, fx='shake')
b('esc2', PARK, "And the batteries? The Lynx needs six of them. And they last only about four or five hours. A kid on a long car ride runs out before the first rest stop.",
  [c('kid', [-1.2, 0.2], ['present', 'sad', 'shock', 'cry'], "And the batteries? The Lynx needs six of them. And they last only about four or five hours. A kid on a long car ride runs out before the first rest stop.", prop=LYNX), c('dad', [1.4, 0.2], ['idle', 'shrug', 'laugh'], "And the batteries? The Lynx needs six of them. And they last only about four or five hours. A kid on a long car ride runs out before the first rest stop.", face=-1, prop='coffee')], level=2,
  card={'big': '6 BATTERIES', 'sub': 'ONLY 4-5 HOURS', 'at': 'batteries', 'color': 'berry'})
b('esc2', TOYS, 'Imagine the toy store. Parents compare the price tags. Kids compare the screens. Parents squint at one hundred eighty dollars, and slowly reach for the gray brick.',
  [c('mom', [-1.2, -0.4], ['count', 'shock', 'think', 'point'], 'Imagine the toy store. Parents compare the price tags. Kids compare the screens. Parents squint at one hundred eighty dollars, and slowly reach for the gray brick.', prop='sign:$180'), c('kid2', [0.8, -0.4], ['excited', 'point', 'sad', 'cheer'], 'Imagine the toy store. Parents compare the price tags. Kids compare the screens. Parents squint at one hundred eighty dollars, and slowly reach for the gray brick.', face=-1, prop=LYNX, enter=[5, -0.4])], card={'big': '$180 OR $90?', 'at': 'price', 'color': 'lemon'})
b('esc2', PARK, 'And think about the parents. Six batteries cost more than four. And they die sooner. Every long car ride turns into a battery shopping trip.',
  [c('dad', [-1.2, 0.2], ['think', 'count', 'sad', 'facepalm'], 'And think about the parents. Six batteries cost more than four. And they die sooner. Every long car ride turns into a battery shopping trip.', prop='money'), c('kid2', [1.4, 0.2], ['bored', 'sad', 'cry'], 'And think about the parents. Six batteries cost more than four. And they die sooner. Every long car ride turns into a battery shopping trip.', face=-1, prop=LYNX)], level=2,
  card={'big': '6 BATTERIES COST MORE', 'at': 'Six', 'color': 'berry'})
b('esc2', NINT, "A Nintendo manager, Bill White, said that using the Lynx was like using a Ferrari to drive to the corner grocery store.",
  [c('billw', [-5.0, -3.4], ['smug', 'present', 'laugh', 'cheer'], "A Nintendo manager, Bill White, said that using the Lynx was like using a Ferrari to drive to the corner grocery store.", prop=LYNX), c('nboss', [-3.6, -2.6], ['laugh', 'clap', 'laugh'], "A Nintendo manager, Bill White, said that using the Lynx was like using a Ferrari to drive to the corner grocery store.", face=-1, enter=[0, -0.8])], level=2,
  card={'big': 'A FERRARI TO THE GROCERY STORE', 'at': 'Ferrari', 'color': 'lemon'})
b('esc2', KIDROOM, "And the games? The Lynx had fewer. And none of them was Tetris. The one game everybody was talking about was in the gray box.",
  [c('kid2', [-1.4, -3.6], ['sad', 'present', 'angry', 'shrug'], "And the games? The Lynx had fewer. And none of them was Tetris. The one game everybody was talking about was in the gray box.", prop=LYNX), c('kid', [0.8, -3.6], ['smug', 'present', 'laugh', 'dance'], "And the games? The Lynx had fewer. And none of them was Tetris. The one game everybody was talking about was in the gray box.", face=-1, prop=GB)], level=2,
  card={'big': 'NO TETRIS', 'sub': 'ON THE LYNX', 'at': 'Tetris', 'color': 'berry'})

# ================= ESC 3: Sega Game Gear
b('esc2', ATARI2, 'In the end, Atari moves on. By nineteen ninety-three it puts its energy into a new home console, the Jaguar. The little Lynx slowly fades away.',
  [c('atari', [-5.0, -3.4], ['sad', 'shrug', 'point', 'facepalm'], 'In the end, Atari moves on. By nineteen ninety-three it puts its energy into a new home console, the Jaguar. The little Lynx slowly fades away.', prop=LYNX), c('needle', [-3.6, -2.6], ['sad', 'nervous', 'facepalm'], 'In the end, Atari moves on. By nineteen ninety-three it puts its energy into a new home console, the Jaguar. The little Lynx slowly fades away.', face=-1, enter=[0, -0.8])], card={'big': 'ATARI MOVES ON', 'sub': 'THE LYNX FADES AWAY', 'at': 'Jaguar', 'color': 'slate'})
b('esc3', SEGA, "Next comes Sega, the maker of Sonic. Its handheld, the Game Gear, goes on sale in Japan in nineteen ninety, and in America in nineteen ninety-one.",
  [c('sega', [-5.0, -3.4], ['present', 'pitch', 'point', 'cheer'], "Next comes Sega, the maker of Sonic. Its handheld, the Game Gear, goes on sale in Japan in nineteen ninety, and in America in nineteen ninety-one.", prop=GG), c('sega2', [-3.6, -2.6], ['smug', 'cross', 'proud'], "Next comes Sega, the maker of Sonic. Its handheld, the Game Gear, goes on sale in Japan in nineteen ninety, and in America in nineteen ninety-one.", face=-1, enter=[0, -0.8])], level=3,
  card={'big': 'SEGA GAME GEAR', 'sub': '1990 JAPAN / 1991 USA', 'at': 'Game', 'color': 'sky'})
b('esc3', SEGA, "It has a color screen and a backlight. And the price is about one hundred fifty dollars. Still much more than a Game Boy.",
  [c('sega', [-5.0, -3.4], ['present', 'cheer', 'point', 'shrug'], "It has a color screen and a backlight. And the price is about one hundred fifty dollars. Still much more than a Game Boy.", prop=GG), c('sega2', [-3.6, -2.6], ['clap', 'think', 'nervous'], "It has a color screen and a backlight. And the price is about one hundred fifty dollars. Still much more than a Game Boy.", face=-1, prop='sign:$150', enter=[0, -0.8])], level=3,
  card={'big': '$150', 'sub': 'COLOR + BACKLIGHT', 'at': 'hundred', 'color': 'sky'})
b('esc3', SEGA, 'Another company, NEC, joins in with a color handheld called the TurboExpress. Same story. Pretty colors, and a handheld that drinks batteries.',
  [c('sega2', [-5.0, -3.4], ['present', 'pitch', 'cheer', 'sad'], 'Another company, NEC, joins in with a color handheld called the TurboExpress. Same story. Pretty colors, and a handheld that drinks batteries.', prop=GG), c('sega', [-3.6, -2.6], ['think', 'point', 'shrug'], 'Another company, NEC, joins in with a color handheld called the TurboExpress. Same story. Pretty colors, and a handheld that drinks batteries.', face=-1, enter=[0, -0.8])], card={'big': 'NEC TURBOEXPRESS', 'sub': 'COLOR, BUT THIRSTY', 'at': 'TurboExpress', 'color': 'sky'})
b('esc3', SEGA2, "Then Sega starts a new kind of fight. Its TV ads make fun of Game Boy players. The message is: you're so last year.",
  [c('sega', [-5.0, -3.4], ['smug', 'laugh', 'point', 'cheer'], "Then Sega starts a new kind of fight. Its TV ads make fun of Game Boy players. The message is: you're so last year.", prop=GG), c('sega2', [-3.6, -2.6], ['laugh', 'point', 'smug'], "Then Sega starts a new kind of fight. Its TV ads make fun of Game Boy players. The message is: you're so last year.", face=-1, prop=GB, enter=[0, -0.8])], level=3,
  card={'big': 'TEASING THE KIDS', 'sub': 'SEGA\'S TV ADS', 'at': 'ads', 'color': 'berry'}, fx='shake')
b('esc3', AIRPORT, "But the Game Gear needs six batteries, too. And they last only about three to five hours. Reviewers complained about it again and again.",
  [c('kid2', [-1.2, 0.2], ['present', 'sad', 'cry', 'facepalm'], "But the Game Gear needs six batteries, too. And they last only about three to five hours. Reviewers complained about it again and again.", prop=GG), c('mom', [1.4, 0.2], ['idle', 'shrug', 'sad'], "But the Game Gear needs six batteries, too. And they last only about three to five hours. Reviewers complained about it again and again.", face=-1)], level=3,
  card={'big': '3-5 HOURS', 'sub': 'ON 6 BATTERIES', 'at': 'hours', 'color': 'berry'})
b('esc3', AIRPORT, "Meanwhile the Game Boy kid is still playing. Same four batteries. Same flight. Hour after hour, with the screen glowing softly green.",
  [c('kid', [-1.2, 0.2], ['present', 'cheer', 'dance', 'wink'], "Meanwhile the Game Boy kid is still playing. Same four batteries. Same flight. Hour after hour, with the screen glowing softly green.", prop=GB), c('mom', [1.4, 0.2], ['sleep', 'clap', 'laugh'], "Meanwhile the Game Boy kid is still playing. Same four batteries. Same flight. Hour after hour, with the screen glowing softly green.", face=-1)], level=3,
  card={'big': 'STILL PLAYING', 'at': 'still', 'color': 'mint'})

# ================= YOU SEE
b('esc3', SEGA2, 'In the end, Sega pushes the Game Gear less and less. It wants to focus on its home consoles. The Game Gear fades away too.',
  [c('sega', [-5.0, -3.4], ['sad', 'shrug', 'point', 'facepalm'], 'In the end, Sega pushes the Game Gear less and less. It wants to focus on its home consoles. The Game Gear fades away too.', prop=GG), c('sega2', [-3.6, -2.6], ['sad', 'nervous', 'facepalm'], 'In the end, Sega pushes the Game Gear less and less. It wants to focus on its home consoles. The Game Gear fades away too.', face=-1, enter=[0, -0.8])], card={'big':'SEGA MOVES ON','at':'focus','color':'sky'})
b('yousee', LAB3, "You see, the color makers forgot something. Nobody plays a handheld next to a power plug. They play it on the bus, in the car, on a plane, under the blanket at night.",
  [c('yokoi', [-1.4, -0.4], ['pitch', 'point', 'present', 'wink'], "You see, the color makers forgot something. Nobody plays a handheld next to a power plug. They play it on the bus, in the car, on a plane, under the blanket at night.", prop=GB), c('okada', [1.2, -0.4], ['nod', 'think', 'clap', 'cheer'], "You see, the color makers forgot something. Nobody plays a handheld next to a power plug. They play it on the bus, in the car, on a plane, under the blanket at night.", face=-1, prop='coffee')],
  card={'big': 'NO PLUG ON THE BUS', 'at': 'plug', 'color': 'lemon'})
b('yousee', LAB3, "A handheld has to last. The Game Boy had a long battery, a low price, and Tetris in the box. And over one thousand games followed.",
  [c('yokoi', [-1.4, -0.4], ['proud', 'present', 'cheer', 'dance'], "A handheld has to last. The Game Boy had a long battery, a low price, and Tetris in the box. And over one thousand games followed.", prop=GB), c('okada', [1.2, -0.4], ['proud', 'thumbs', 'cheer', 'clap'], "A handheld has to last. The Game Boy had a long battery, a low price, and Tetris in the box. And over one thousand games followed.", face=-1, prop='gamebox:#2fa050')],
  card={'big': '1,000+ GAMES', 'sub': 'LONG BATTERY, LOW PRICE', 'at': 'thousand', 'color': 'mint'})
b('yousee', NEWS2, "By nineteen ninety-five, the Game Boy had sold about sixteen million. The Lynx and the Game Gear together? Fewer than seven million.",
  [c('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'shock'], "By nineteen ninety-five, the Game Boy had sold about sixteen million. The Lynx and the Game Gear together? Fewer than seven million.", prop='mic', face=-1)],
  card={'big': '16M vs <7M', 'sub': 'GAME BOY VS LYNX + GAME GEAR', 'at': 'sixteen', 'color': 'lemon'}, fx='shake')

# ================= twist: Virtual Boy + color
b('yousee', EXPO, "And Yokoi's next big idea? A machine you stick your face into, for three-D games. It's called the Virtual Boy, from nineteen ninety-five.",
  [c('yokoi', [-1.2, 0.0], ['present', 'pitch', 'excited', 'cheer'], "And Yokoi's next big idea? A machine you stick your face into, for three-D games. It's called the Virtual Boy, from nineteen ninety-five.", prop='sign:VIRTUAL BOY'), c('kid', [1.4, 0.0], ['confused', 'surprised', 'excited'], "And Yokoi's next big idea? A machine you stick your face into, for three-D games. It's called the Virtual Boy, from nineteen ninety-five.", face=-1)],
  card={'big': 'VIRTUAL BOY', 'sub': '1995', 'at': 'Virtual', 'color': 'berry'})
b('yousee', EXPO, "Everything on its screen is red and black. Players complain about headaches and sore eyes. Within about a year, it's pulled from the shelves.",
  [c('kid', [-1.2, 0.0], ['present', 'dizzy', 'sad', 'facepalm'], "Everything on its screen is red and black. Players complain about headaches and sore eyes. Within about a year, it's pulled from the shelves."), c('yokoi', [1.4, 0.0], ['sad', 'shrug', 'nervous'], "Everything on its screen is red and black. Players complain about headaches and sore eyes. Within about a year, it's pulled from the shelves.", face=-1)],
  card={'big': 'RED + BLACK = OUCH', 'at': 'headaches', 'color': 'berry'}, fx='shake')
b('yousee', KIDROOM, "So a green screen beat the rainbow. And a red screen lost to everybody. Meanwhile, the old gray brick just kept selling.",
  [c('kid', [-1.4, -3.6], ['present', 'laugh', 'cheer', 'dance'], "So a green screen beat the rainbow. And a red screen lost to everybody. Meanwhile, the old gray brick just kept selling.", prop=GB), c('kid2', [0.8, -3.6], ['laugh', 'clap', 'cheer'], "So a green screen beat the rainbow. And a red screen lost to everybody. Meanwhile, the old gray brick just kept selling.", face=-1, prop=GB)],
  card={'big': 'GREEN BEAT RAINBOW', 'at': 'green', 'color': 'mint'})
b('yousee', KIDROOM, 'In nineteen ninety-six, Nintendo shrinks the brick into the Game Boy Pocket. It runs on just two small batteries, and fits in a jacket pocket.',
  [c('kid', [-1.4, -3.6], ['present', 'excited', 'point', 'cheer'], 'In nineteen ninety-six, Nintendo shrinks the brick into the Game Boy Pocket. It runs on just two small batteries, and fits in a jacket pocket.', prop='handheld:#d9d9de'), c('kid2', [0.8, -3.6], ['idle', 'surprised', 'clap'], 'In nineteen ninety-six, Nintendo shrinks the brick into the Game Boy Pocket. It runs on just two small batteries, and fits in a jacket pocket.', face=-1, prop=GB)], card={'big': 'GAME BOY POCKET', 'sub': '1996', 'at': 'Pocket', 'color': 'sky'})
b('yousee', KIDROOM, "That same year, a game called Pokémon arrives on the brick, and kids are glued to the green screen again. Only in nineteen ninety-eight does Nintendo finally add color.",
  [c('kid', [-1.4, -3.6], ['excited', 'present', 'dance', 'cheer'], "That same year, a game called Pokémon arrives on the brick, and kids are glued to the green screen again. Only in nineteen ninety-eight does Nintendo finally add color.", prop=GB), c('kid2', [0.8, -3.6], ['excited', 'cheer', 'wink', 'proud'], "That same year, a game called Pokémon arrives on the brick, and kids are glued to the green screen again. Only in nineteen ninety-eight does Nintendo finally add color.", face=-1, prop=GBc('#e8453c'))],
  card={'big': '1998: COLOR AT LAST', 'sub': '9 YEARS LATER', 'at': 'ninety-eight', 'color': 'lemon'})

# ================= PAYOFF
b('payoff', MUSEUM, 'A museum expert at the Smithsonian put it this way: the Game Boy was not the first handheld game system, but it was certainly the most popular.',
  [c('okada', [-1.0, -0.4], ['proud', 'present', 'point', 'cheer'], 'A museum expert at the Smithsonian put it this way: the Game Boy was not the first handheld game system, but it was certainly the most popular.', prop=GB), c('yokoi', [1.4, -0.4], ['clap', 'cheer', 'proud'], 'A museum expert at the Smithsonian put it this way: the Game Boy was not the first handheld game system, but it was certainly the most popular.', face=-1, prop='trophy', enter=[6, -0.4])], card={'big': 'MOST POPULAR', 'sub': 'SMITHSONIAN EXPERT', 'at': 'popular', 'color': 'mint'})
b('payoff', NEWS2, "Let's count them up. Atari's Lynx, with the famous color screen? About two million.",
  [c('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'shrug'], "Let's count them up. Atari's Lynx, with the famous color screen? About two million.", prop=LYNX, face=-1)],
  card={'big': 'LYNX: ~2 MILLION', 'at': 'Lynx', 'color': 'berry'})
b('payoff', NEWS2, "Sega's Game Gear, with its glowing backlight? About fourteen million.",
  [c('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'shrug'], "Sega's Game Gear, with its glowing backlight? About fourteen million.", prop=GG, face=-1)],
  card={'big': 'GAME GEAR: ~14 MILLION', 'at': 'Game', 'color': 'sky'})
b('payoff', NEWS, "And the gray brick with the green screen? Nearly one hundred twenty million, counting all its versions. Plus more than two billion dollars in sales within three years.",
  [c('anchor', [0.7, -0.5], ['talk', 'cheer', 'present', 'shock'], "And the gray brick with the green screen? Nearly one hundred twenty million, counting all its versions. Plus more than two billion dollars in sales within three years.", prop=GB, face=-1)],
  card={'big': '~120 MILLION', 'sub': 'GAME BOYS SOLD', 'at': 'gray', 'color': 'mint'}, fx='shake')
b('payoff', MUSEUM, "Gunpei Yokoi never needed the newest, shiniest screen. He needed old, cheap parts, used in a clever way. And a battery that lasted the whole trip.",
  [c('yokoi', [-1.0, -0.4], ['proud', 'present', 'point', 'cheer'], "Gunpei Yokoi never needed the newest, shiniest screen. He needed old, cheap parts, used in a clever way. And a battery that lasted the whole trip.", prop=GB), c('okada', [1.4, -0.4], ['clap', 'cheer', 'dance'], "Gunpei Yokoi never needed the newest, shiniest screen. He needed old, cheap parts, used in a clever way. And a battery that lasted the whole trip.", face=-1, prop='trophy', enter=[6, -0.4])],
  card={'big': 'OLD PARTS, CLEVER IDEA', 'at': 'cheap', 'color': 'lemon'})
b('payoff', LOT, "Turns out the world didn't need more colors. It needed a brick that lasted.",
  [c('kid', [-1.0, 0.0], ['cheer', 'present', 'dance'], "Turns out the world didn't need more colors. It needed a brick that lasted.", prop=GB), c('kid2', [1.4, 0.0], ['cheer', 'clap', 'dance'], "Turns out the world didn't need more colors. It needed a brick that lasted.", face=-1, prop=GB)],
  card={'big': 'GREEN BRICK WINS', 'at': 'colors', 'color': 'mint'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('yokoi', [-1.6, 0.0], ['wave'], "Follow", prop=GB), c('kid', [0.0, 0.1], ['wave'], "Follow", prop=GB), c('atari', [1.6, 0.2], ['facepalm'], "Follow", prop=LYNX, face=-1)],
  cam={'shot': 'wide', 'on': ['yokoi', 'kid', 'atari'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'game_boy_green_screen', 'long': True,
  'highlight': ['Game', 'Boy', 'green', 'screen', 'color', 'Yokoi', 'Lynx', 'Atari', 'Sega', 'Tetris', 'batteries', 'million', 'brick', 'hundred', 'Nintendo'],
  'caps': [['nineteen eighty-nine', '1989'], ['nineteen ninety-one', '1991'], ['nineteen ninety-five', '1995'], ['nineteen ninety-six', '1996'], ['nineteen ninety-eight', '1998'], ['nineteen ninety', '1990'],
           ['one hundred twenty million', '120 million'], ['thirty-five million', '35 million'], ['fourteen million', '14 million'], ['sixteen million', '16 million'], ['two million', '2 million'], ['seven million', '7 million'],
           ['one hundred eighty dollars', '$180'], ['one hundred fifty dollars', '$150'], ['ninety dollars', '$90'], ['two billion dollars', '$2 billion'], ['one thousand', '1,000'], ['four shades', '4 shades'], ['ten hours', '10 hours']],
  'cast': CAST,
  'thumb': {'top': 'GRAY BRICK, GREEN SCREEN', 'big': '120 MILLION', 'pill': 'BEAT EVERY COLOR RIVAL', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'kid', 'pose': 'cheer', 'prop': 'handheld', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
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
