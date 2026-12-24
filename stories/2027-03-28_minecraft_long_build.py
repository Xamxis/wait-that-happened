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
# Generator for the 2027-03-28 long video (Minecraft: Microsoft "thought it was rubbish", then paid $2.5B), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread K.
# (the header above is copied from the Deep Blue builder; real logos are never shown, "Microsoft"/"Mojang" only as plain text)
PROP1 = 'laptop'
ROOM = {'type': 'living', 'tv': False, 'wall': '#d9d2e4', 'props': [{'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'lampFloor', 'at': [-3.4, -5.0]}]}
OFFICE = {'type': 'startup', 'sign': 'MOJANG', 'board': 'MINECRAFT'}
OFFICE2 = {'type': 'startup', 'sign': 'MOJANG', 'board': '1 MILLION'}
MS = {'type': 'boardroom', 'sign': 'MICROSOFT', 'screen': 'RUBBISH?'}
MS2 = {'type': 'boardroom', 'sign': 'MICROSOFT', 'screen': '$2.5 BILLION'}
LABS = {'type': 'lab', 'board': 'GAME STUDIO'}
EXPO = {'type': 'concert', 'screen': 'MINECON\n2011'}
NEWS = {'type': 'newsroom', 'screen': 'MINECRAFT SOLD', 'sign': 'WORLD NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': '$2.5 BILLION', 'sign': 'WORLD NEWS'}
SCHOOL = {'type': 'school', 'board': 'BLOCKS!'}
PARKL = {'type': 'park'}
TOWN = {'type': 'town', 'sign': 'SWEDEN'}
LOT = {'type': 'lot'}
SHOP = {'type': 'supermarket'}
COURT = {'type': 'courtroom'}

CAST = {
 'notch': {'preset': 'coder1', 'skin': '#f2c4a0', 'hair': '#6b4a2a', 'hairStyle': 'swoop', 'shirt': '#3a3a48', 'glasses': False, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'peter': {'preset': 'inventor2', 'skin': '#f5d0b0', 'hair': '#8a6a3a', 'hairStyle': 'swoop', 'jacket': '#5a4a7a', 'tie': '#ffffff', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'exec': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#2f2f38', 'tie': '#2fa050', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'carl': {'preset': 'ceo1', 'skin': '#e8b894', 'hair': '#4a3322', 'hairStyle': 'swoop', 'jacket': '#2a5f8f', 'tie': '#ffd23f', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'rival': {'preset': 'ceo1', 'skin': '#d9a37e', 'hair': '#1d1d24', 'hairStyle': 'slick', 'jacket': '#a83232', 'tie': '#ffffff', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'kid': {'preset': 'student1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'spiky', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student1', 'skin': '#b9805a', 'hair': '#1d1d24', 'hairStyle': 'curly', 'shirt': '#2fa050'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
T('hook', MS, "A big company looked at a game and called it rubbish.",
  A('exec', [-1.2, -0.4], ['smug', 'laugh', 'cross', 'laugh'], prop='tablet'), A('peter', [1.2, -0.4], ['think', 'shrug', 'idle'], face=-1),
  card={'big': '"RUBBISH"', 'sub': 'SAID THE BIG COMPANY', 'at': 0, 'color': 'berry'}, fx='shake')
T('hook', MS2, "Then it bought that game for two and a half billion dollars.",
  A('exec', [-1.2, -0.4], ['shock', 'present', 'cheer', 'clap'], prop='cheque:$2.5 BILLION'), A('notch', [1.2, -0.4], ['wave', 'cheer', 'dance'], face=-1),
  card={'big': '$2.5 BILLION', 'at': 'billion', 'color': 'lemon'}, fx='flash')
T('hook', ROOM, "This is the true story of Minecraft, and of the one programmer who built it, mostly alone.",
  A('notch', [-1.4, -0.4], ['type', 'present', 'point', 'cheer'], prop='laptop'), A('kid', [1.0, -0.4], ['excited', 'clap', 'wave'], face=-1, prop='grassblock'),
  card={'big': 'THE MINECRAFT STORY', 'sub': 'TRUE STORY', 'at': 'Minecraft', 'color': 'lemon'})
T('hook', ROOM, "It is a game about blocks. And almost nobody saw it coming.",
  A('kid', [-1.2, -0.4], ['excited', 'point', 'surprised', 'cheer'], prop='grassblock'), A('kid2', [1.2, -0.4], ['clap', 'shock', 'wave'], face=-1, prop='grassblock'),
  card={'big': 'A GAME ABOUT BLOCKS', 'at': 'blocks', 'color': 'mint'})

# ================= SETUP
T('setup', TOWN, "Our story starts in Sweden with a programmer named Markus Persson. Everybody online called him Notch. He worked on websites first, and then he joined a company called King, which makes mobile games.",
  A('notch', [-1.4, -0.4], ['wave', 'present', 'type', 'cheer'], prop='laptop', enter=[-6, -0.4]), A('carl', [1.2, -0.4], ['talk', 'present', 'clap'], face=-1),
  card={'big': 'MARKUS "NOTCH" PERSSON', 'sub': 'PROGRAMMER FROM SWEDEN', 'at': 'Markus', 'color': 'lemon'})
T('setup', LABS, "At King, Notch helped build twenty-five to thirty small games. That is a lot of practice. He learned how to make a game quickly, and how to make it fun.",
  A('notch', [-1.4, -0.4], ['type', 'excited', 'present', 'point'], prop='laptop'), A('carl', [1.0, -0.4], ['think', 'point', 'clap'], face=-1, prop='tablet'),
  card={'big': '25–30 GAMES', 'sub': 'BUILT AT KING', 'at': 'thirty', 'color': 'sky'})
T('setup', ROOM, "But at home, after work, Notch had a dream. He wanted to build his own game. He had already made a prototype called RubyDung, and he loved a game named Dwarf Fortress.",
  A('notch', [-1.4, -0.4], ['think', 'type', 'excited', 'present'], prop='laptop'), A('kid', [1.0, -0.4], ['idle', 'wave', 'clap'], face=-1),
  card={'big': 'RUBYDUNG', 'sub': 'THE FIRST PROTOTYPE', 'at': 'RubyDung', 'color': 'mint'})
T('setup', ROOM, "He also thought about a first-person view, like in a game called Dungeon Keeper. But he decided that looked too pixelated for the time. He needed a different way to build a world.",
  A('notch', [-1.4, -0.4], ['think', 'confused', 'point', 'shrug'], prop='laptop'), A('kid2', [1.0, -0.4], ['think', 'point', 'idle'], face=-1),
  card={'big': 'TOO PIXELATED?', 'at': 'pixelated', 'color': 'berry'})
T('setup', ROOM, "Then, in April two thousand nine, he found a small game called Infiniminer. In Infiniminer, you dig and build with blocks. That gave him the idea for the blocky look, and for the first-person view.",
  A('notch', [-1.4, -0.4], ['surprised', 'excited', 'point', 'cheer'], prop='grassblock'), A('kid', [1.0, -0.4], ['clap', 'dance', 'cheer'], face=-1, prop='grassblock'),
  card={'big': 'INFINIMINER', 'sub': 'APRIL 2009', 'at': 'Infiniminer', 'color': 'sky'}, fx='flash')
T('setup', ROOM, "In May two thousand nine, Notch started a new game. At first, it was called Cave Game. He wrote it in a language called Java. And he put it on a forum for game makers, called TIGSource.",
  A('notch', [-1.4, -0.4], ['type', 'present', 'point', 'excited'], prop='laptop'), A('kid2', [1.0, -0.4], ['surprised', 'point', 'clap'], face=-1),
  card={'big': 'CAVE GAME', 'sub': 'MAY 2009', 'at': 'Cave', 'color': 'lemon'})
T('setup', ROOM, "The forum people loved it, and they gave it a new name: Minecraft. On the seventeenth of May, two thousand nine, the first public test version, called an alpha, went online.",
  A('kid', [-1.2, -0.4], ['cheer', 'clap', 'dance', 'excited'], prop='grassblock'), A('notch', [1.2, -0.4], ['surprised', 'cheer', 'wave'], face=-1, prop='laptop'),
  card={'big': 'MINECRAFT', 'sub': 'FIRST ALPHA: 17 MAY 2009', 'at': 'Minecraft', 'color': 'mint'})
T('setup', SCHOOL, "What is it? Minecraft is a world made of blocks. You dig blocks out of the ground, and you stack blocks into anything you can imagine. A house. A castle. A giant pixel pig.",
  A('kid', [-1.4, -0.4], ['present', 'point', 'excited', 'cheer'], prop='grassblock'), A('kid2', [1.0, -0.4], ['point', 'cheer', 'clap'], face=-1, prop='grassblock'),
  card={'big': 'DIG. BUILD. REPEAT.', 'at': 'blocks', 'color': 'mint'})
T('setup', ROOM, "Four weeks later, on the thirteenth of June, there was the first version people could buy. And five days after that, on the eighteenth of June, Notch registered his own tiny company, called Mojang Specifications.",
  A('notch', [-1.4, -0.4], ['present', 'cheer', 'point', 'clap'], prop='laptop'), A('carl', [1.0, -0.4], ['surprised', 'clap', 'cheer'], face=-1, prop='contract'),
  card={'big': 'MOJANG', 'sub': 'FOUNDED 18 JUNE 2009', 'at': 'Mojang', 'color': 'lemon'})

T('setup', ROOM, "Here is a word you will hear a lot: alpha. An alpha is a very early test version of a game. It is not finished, and it still has bugs. Most companies keep alphas secret. Notch did the opposite. He let players try the game early, and he listened.",
  A('notch', [-1.4, -0.4], ['present', 'point', 'think', 'cheer'], prop='laptop'), A('kid', [1.0, -0.4], ['think', 'point', 'excited'], face=-1),
  card={'big': 'ALPHA = EARLY TEST VERSION', 'at': 'alpha', 'color': 'sky'})
T('setup', ROOM, "His tiny company was a sole proprietorship, which is a fancy way to say: it was just him. One person, one laptop, one big idea. There was no boss to ask, and no meeting to sit through.",
  A('notch', [-1.4, -0.4], ['type', 'laugh', 'present', 'wave'], prop='laptop'), A('kid2', [1.0, -0.4], ['laugh', 'clap', 'cheer'], face=-1),
  card={'big': 'ONE PERSON. ONE LAPTOP.', 'at': 'laptop', 'color': 'lemon'})
T('setup', ROOM, "And the game changed almost every week. Notch added new things, the players tested them, and Notch fixed whatever broke. The players were not only customers. They were helping to build the game.",
  A('kid', [-1.2, -0.4], ['excited', 'point', 'cheer', 'clap'], prop='grassblock'), A('notch', [1.2, -0.4], ['type', 'present', 'wave'], face=-1, prop='laptop'),
  card={'big': 'PLAYERS HELP BUILD', 'at': 'customers', 'color': 'mint'})

# ================= MOCK
T('mock', ROOM, "But not everyone was impressed. When people first saw the game, many said the same thing: the graphics looked old. IGN, a big game website, said the look was dated at first glance.",
  A('notch', [-1.4, -0.4], ['nervous', 'sad', 'shrug', 'think'], prop='laptop'), A('exec', [1.0, -0.4], ['laugh', 'cross', 'smug'], face=-1, prop='tablet'),
  card={'big': '"DATED GRAPHICS"', 'at': 'graphics', 'color': 'berry'})
T('mock', MS, "And it was not only websites. The famous game designer Peter Molyneux used to work at Microsoft. In September two thousand fourteen, he told an interviewer what his colleagues thought of Minecraft.",
  A('peter', [-1.4, -0.4], ['talk', 'present', 'point', 'think'], prop='tablet'), A('exec', [1.0, -0.4], ['smug', 'laugh', 'cross'], face=-1),
  card={'big': 'PETER MOLYNEUX', 'sub': 'GAMESCOM INTERVIEW, SEPT 2014', 'at': 'Molyneux', 'color': 'sky'})
T('mock', MS, "They thought it was rubbish, he said. No main character. No story. No tutorial. Graphics like it was the nineteen eighties. And they missed what made it work.",
  A('exec', [-1.2, -0.4], ['laugh', 'cross', 'shrug', 'laugh'], prop='tablet'), A('peter', [1.2, -0.4], ['sad', 'shrug', 'facepalm'], face=-1),
  card={'big': '"THEY THOUGHT IT WAS RUBBISH"', 'at': 'rubbish', 'color': 'berry'}, fx='shake')
T('mock', MS, "Think about that list. Every rule of a big game said: no. No hero, no plot, no instructions. A company with a huge budget would never make a game like that.",
  A('exec', [-1.2, -0.4], ['talk', 'point', 'cross', 'shrug'], prop='tablet'), A('peter', [1.2, -0.4], ['think', 'point', 'laugh'], face=-1),
  card={'big': 'NO HERO. NO STORY. NO TUTORIAL.', 'at': 'list', 'color': 'lemon'})

T('mock', ROOM, "One reviewer, from a Polish website called GRY-Online, felt that the angular look would not appeal to everybody. And a big publisher reads that and says: let's not take the risk.",
  A('exec', [-1.2, -0.4], ['talk', 'cross', 'shrug', 'laugh'], prop='tablet'), A('notch', [1.2, -0.4], ['nervous', 'think', 'shrug'], face=-1, prop='laptop'),
  card={'big': '"NOT FOR EVERYBODY"', 'at': 'angular', 'color': 'berry'})
T('mock', ROOM, "But IGN and another site, GameTrailers, also noticed something else. Once players got used to the blocks, the game was charming. The look that seemed old at first sight became part of the fun.",
  A('notch', [-1.2, -0.4], ['hips', 'proud', 'smug', 'cheer'], prop='grassblock'), A('kid', [1.2, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='grassblock'),
  card={'big': 'CHARMING!', 'sub': 'ONCE YOU GET USED TO IT', 'at': 'charming', 'color': 'mint'})

# ================= ESC 1
T('esc1', OFFICE, "But the players did not care about any of that. They downloaded the game, built castles, and told their friends. And the friends told their friends. Nobody paid for an ad.",
  A('kid', [-1.4, -0.4], ['cheer', 'excited', 'clap', 'dance'], prop='grassblock'), A('notch', [1.0, -0.4], ['surprised', 'cheer', 'wave'], face=-1, prop='laptop'),
  card={'big': 'NO ADS NEEDED', 'sub': 'FRIENDS TOLD FRIENDS', 'at': 'friends', 'color': 'mint'}, level=1)
T('esc1', OFFICE2, "In January two thousand eleven, Minecraft reached one million registered accounts. About six months later, it had twenty million.",
  A('notch', [-1.2, -0.4], ['shock', 'cheer', 'dance', 'clap'], prop='laptop'), A('carl', [1.2, -0.4], ['surprised', 'clap', 'cheer'], face=-1),
  card={'big': '1 MILLION → 20 MILLION', 'sub': 'ACCOUNTS IN 6 MONTHS', 'at': 'million', 'color': 'lemon'}, fx='flash', level=1)
T('esc1', OFFICE2, "Remember, Notch had been working alone from his home. Now he needed a real team. On the seventeenth of September, two thousand ten, he started a real company called Mojang, together with a partner named Jakob Porsér.",
  A('notch', [-1.4, -0.4], ['present', 'point', 'cheer', 'clap'], prop='contract'), A('carl', [1.0, -0.4], ['clap', 'cheer', 'wave'], face=-1),
  card={'big': 'MOJANG AB', 'sub': 'SEPT 2010', 'at': 'Mojang', 'color': 'sky'}, level=1)
T('esc1', OFFICE2, "By April two thousand eleven, the game had earned about twenty-three million euros. That is around thirty-three million dollars, for a game that a big company had called rubbish.",
  A('carl', [-1.2, -0.4], ['count', 'cheer', 'present', 'clap'], prop='cheque:$33 MILLION'), A('notch', [1.2, -0.4], ['shock', 'laugh', 'dance'], face=-1),
  card={'big': '≈ $33 MILLION', 'sub': 'BY APRIL 2011', 'at': 'dollars', 'color': 'lemon'}, level=1)
T('esc1', ROOM, "And the game was not even finished. It was still in beta, which means a test version. People paid to play something unfinished, and they were happy about it.",
  A('kid2', [-1.2, -0.4], ['cheer', 'excited', 'clap'], prop='grassblock'), A('kid', [1.2, -0.4], ['laugh', 'dance', 'wave'], face=-1, prop='grassblock'),
  card={'big': 'STILL A TEST VERSION', 'sub': 'BETA', 'at': 'beta', 'color': 'mint'}, level=1)

T('esc1', OFFICE2, "Here is a fun detail. A registered account is not the same as a sold copy. Many people tried the early version first, and then they decided to buy. Before the full release, there were more than sixteen million registered users, and four million purchases.",
  A('carl', [-1.2, -0.4], ['present', 'count', 'point', 'cheer'], prop='tablet'), A('notch', [1.2, -0.4], ['think', 'surprised', 'clap'], face=-1, prop='laptop'),
  card={'big': '16M USERS · 4M BUYERS', 'sub': 'BEFORE THE FULL RELEASE', 'at': 'purchases', 'color': 'sky'}, level=1)

T('esc1', OFFICE, "Think about what Notch did differently. He did not hide his game until it was perfect. He showed it early, he listened, and he fixed things fast. That is why players felt that the game was a little bit theirs.",
  A('notch', [-1.4, -0.4], ['present', 'point', 'think', 'cheer'], prop='laptop'), A('kid', [1.0, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='grassblock'),
  card={'big': 'IT FELT LIKE THEIRS', 'at': 'perfect', 'color': 'mint'}, level=1)
# ================= ESC 2
T('esc2', EXPO, "On the eighteenth of November, two thousand eleven, Minecraft got its full release. The company threw a big party for fans, called MineCon. Thousands of players wanted to be there.",
  A('notch', [-1.4, -0.4], ['cheer', 'present', 'wave', 'dance'], prop='grassblock'), A('kid', [1.0, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='grassblock'),
  card={'big': 'FULL RELEASE', 'sub': '18 NOVEMBER 2011', 'at': 'full', 'color': 'lemon'}, fx='flash', level=2)
T('esc2', OFFICE, "By March two thousand twelve, five million copies were sold on computers. That made about eighty million dollars. Not bad for the rubbish game.",
  A('carl', [-1.2, -0.4], ['count', 'present', 'cheer', 'laugh'], prop='cheque:$80 MILLION'), A('notch', [1.2, -0.4], ['laugh', 'clap', 'cheer'], face=-1, prop='laptop'),
  card={'big': '5 MILLION COPIES', 'sub': '≈ $80 MILLION', 'at': 'copies', 'color': 'sky'}, level=2)
T('esc2', MS, "And remember the big company that thought it was rubbish? In May two thousand twelve, Minecraft came to its game console, the Xbox three sixty.",
  A('exec', [-1.2, -0.4], ['shock', 'point', 'think', 'confused'], prop='console:#2fa050'), A('peter', [1.2, -0.4], ['laugh', 'point', 'shrug'], face=-1),
  card={'big': 'XBOX 360 EDITION', 'sub': 'MAY 2012', 'at': 'console', 'color': 'berry'}, level=2)
T('esc2', LOT, "The console version sold one million copies in just one week. It made a profit on the very first day.",
  A('kid', [-1.2, -0.4], ['cheer', 'excited', 'dance'], prop='gamepad'), A('kid2', [1.2, -0.4], ['cheer', 'clap', 'wave'], face=-1, prop='gamepad'),
  card={'big': '1 MILLION IN 1 WEEK', 'sub': 'PROFIT ON DAY ONE', 'at': 'million', 'color': 'lemon'}, fx='flash', level=2)
T('esc2', LOT, "By December two thousand twelve, it had sold more than four million. And by April two thousand fourteen, twelve million. A game with no hero and no story. On a console.",
  A('kid2', [-1.2, -0.4], ['cheer', 'dance', 'clap', 'excited'], prop='gamepad'), A('kid', [1.2, -0.4], ['clap', 'cheer', 'laugh'], face=-1, prop='gamepad'),
  card={'big': '12 MILLION', 'sub': 'XBOX 360, APRIL 2014', 'at': 'twelve', 'color': 'sky'}, level=2)
T('esc2', OFFICE2, "On computers, the number kept climbing too. More than seventeen million copies by October two thousand fourteen. And a pocket version for phones had reached ten million by May two thousand thirteen.",
  A('carl', [-1.2, -0.4], ['count', 'present', 'point', 'cheer'], prop='tablet'), A('notch', [1.2, -0.4], ['surprised', 'cheer', 'clap'], face=-1, prop='laptop'),
  card={'big': '17 MILLION ON PC', 'sub': '10 MILLION ON PHONES', 'at': 'seventeen', 'color': 'mint'}, level=2)
T('esc2', OFFICE2, "Even a small side project showed how much people loved it. In two thousand twelve, Mojang ran a bundle sale called the Mojam. It sold eighty-one thousand times and raised more than four hundred fifty thousand dollars.",
  A('notch', [-1.4, -0.4], ['present', 'point', 'cheer', 'clap'], prop='laptop'), A('carl', [1.0, -0.4], ['count', 'cheer', 'clap'], face=-1, prop='tablet'),
  card={'big': '$458,248.99', 'sub': 'THE MOJAM BUNDLE, 2012', 'at': 'Mojam', 'color': 'lemon'}, level=2)

T('esc2', LOT, "On the console, whole families played together. Kids built castles while parents tried not to fall into lava. And according to some dads, dinner got a little late.",
  A('kid', [-1.2, -0.4], ['cheer', 'laugh', 'dance'], prop='gamepad'), A('kid2', [1.2, -0.4], ['laugh', 'clap', 'cheer'], face=-1, prop='gamepad'),
  card={'big': 'WHOLE FAMILIES', 'sub': 'DINNER GOT LATE', 'at': 'dinner', 'color': 'mint'}, level=2)

# ================= ESC 3
T('esc3', ROOM, "But success was not easy for Notch. He owned most of the company, and with it came huge pressure. Millions of players had opinions about everything he did. He was getting tired.",
  A('notch', [-1.2, -0.4], ['sad', 'facepalm', 'think', 'bored'], prop='laptop'), A('carl', [1.2, -0.4], ['think', 'shrug', 'idle'], face=-1),
  card={'big': 'HUGE PRESSURE', 'at': 'pressure', 'color': 'berry'}, level=3)
T('esc3', ROOM, "In June two thousand fourteen, Notch posted a short message on Twitter. He asked if anyone wanted to buy his share of Mojang, so he could, in his words, move on with his life.",
  A('notch', [-1.2, -0.4], ['type', 'present', 'shrug', 'wave'], prop='phone'), A('kid', [1.2, -0.4], ['shock', 'surprised', 'facepalm'], face=-1),
  card={'big': '"MOVE ON WITH MY LIFE"', 'sub': 'JUNE 2014, TWITTER', 'at': 'Twitter', 'color': 'sky'}, level=3)
T('esc3', OFFICE2, "Within minutes, the phone rang. A Microsoft executive called Mojang's boss, Carl Manneh, and asked: is he serious?",
  A('carl', [-1.2, -0.4], ['phone', 'surprised', 'shock', 'nervous'], prop='phone'), A('exec', [1.2, -0.4], ['talk', 'point', 'excited'], face=-1, prop='phone'),
  card={'big': '"IS HE SERIOUS?"', 'sub': 'MICROSOFT CALLS MOJANG', 'at': 'serious', 'color': 'lemon'}, fx='shake', level=3)
T('esc3', OFFICE2, "Microsoft was not alone. Activision Blizzard and Electronic Arts were interested too. Talks with Electronic Arts stalled, though, because Notch did not like the company's policies.",
  A('rival', [-1.4, -0.4], ['present', 'point', 'cheer', 'talk'], prop='contract'), A('notch', [1.0, -0.4], ['cross', 'shake', 'think'], face=-1),
  card={'big': '3 BIG BIDDERS', 'sub': 'ACTIVISION · EA · MICROSOFT', 'at': 'interested', 'color': 'berry'}, level=3)
T('esc3', MS2, "So it was Microsoft, the very company that had called Minecraft rubbish. On the fifteenth of September, two thousand fourteen, it announced the deal. The price: two and a half billion dollars.",
  A('exec', [-1.2, -0.4], ['proud', 'present', 'cheer', 'clap'], prop='cheque:$2.5 BILLION'), A('notch', [1.2, -0.4], ['nervous', 'present', 'shrug'], face=-1, prop='contract'),
  card={'big': '$2.5 BILLION', 'sub': '15 SEPTEMBER 2014', 'at': 'billion', 'color': 'lemon'}, fx='shake', level=3)
T('esc3', MS2, "How big is two and a half billion? If you spent one thousand dollars every single day, it would take you about six thousand eight hundred years. The pyramids in Egypt are younger than that.",
  A('peter', [-1.2, -0.4], ['talk', 'present', 'point', 'laugh'], prop='cheque:$2.5 BILLION'), A('notch', [1.2, -0.4], ['think', 'surprised', 'shock'], face=-1),
  card={'big': '6,800 YEARS', 'sub': 'TO SPEND IT AT $1,000 A DAY', 'at': 'pyramids', 'color': 'lemon'}, level=3)

T('esc3', NEWS2, "Newspapers and TV stations all over the world reported it. A game with no hero, no story, and no tutorial had just been sold for billions.",
  A('anchor', [0.7, -0.5], ['talk', 'shock', 'point', 'laugh'], face=-1, prop='paper'),
  card={'big': 'NO HERO. NO STORY. $2.5 BILLION.', 'at': 'story', 'color': 'berry'}, level=3)
T('esc3', MS2, "Notch owned about seventy-one percent of Mojang, so he received roughly one point eight billion dollars. And the deal closed on the sixth of November, two thousand fourteen.",
  A('notch', [-1.2, -0.4], ['shock', 'surprised', 'cheer', 'dance'], prop='cheque:$1.8 BILLION'), A('exec', [1.2, -0.4], ['clap', 'cheer', 'wave'], face=-1),
  card={'big': '≈ $1.8 BILLION', 'sub': 'NOTCH OWNED 71%', 'at': 'percent', 'color': 'lemon'}, fx='flash', level=3)
T('esc3', ROOM, "Then Notch, Jakob Porsér and Carl Manneh all left the company. Later, Notch said that his fortune was one and a half billion dollars. And that the interest alone grew faster than he could ever spend it.",
  A('notch', [-1.2, -0.4], ['shrug', 'laugh', 'think', 'wave'], prop='laptop'), A('carl', [1.2, -0.4], ['wave', 'idle', 'shrug'], face=-1),
  card={'big': 'THEY ALL LEFT', 'at': 'left', 'color': 'sky'}, level=3)

# ================= YOU SEE
T('yousee', MS, "You see, the people at the big company were not stupid. They looked at the game, and they used the usual checklist. A hero? No. A story? No. A tutorial? No. Fancy graphics? No.",
  A('exec', [-1.2, -0.4], ['talk', 'point', 'cross', 'shrug'], prop='tablet'), A('peter', [1.2, -0.4], ['laugh', 'clap', 'idle'], face=-1),
  card={'big': 'THE CHECKLIST', 'sub': 'NO · NO · NO · NO', 'at': 'checklist', 'color': 'berry'})
T('yousee', MS, "Molyneux said it clearly. The consumers did not care about the hero or the old-looking graphics. What they cared about was that the game let them create something of their own.",
  A('peter', [-1.2, -0.4], ['talk', 'point', 'present', 'shrug'], prop='tablet'), A('exec', [1.2, -0.4], ['think', 'nervous', 'idle'], face=-1),
  card={'big': '"CONSUMERS DIDN\'T CARE"', 'sub': 'ABOUT THE CHECKLIST', 'at': 'consumers', 'color': 'sky'})

T('yousee', SCHOOL, "But the checklist forgot the most important question. Is it fun? A kid with some blocks has no use for a tutorial. They just start building, and they are happy for hours.",
  A('kid', [-1.4, -0.4], ['present', 'point', 'excited', 'cheer'], prop='grassblock'), A('kid2', [1.0, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='grassblock'),
  card={'big': 'IS IT FUN?', 'at': 'fun', 'color': 'lemon'})
T('yousee', PARKL, "And the missing story was a gift. In Minecraft, you write the story yourself. Every player gets a different adventure, with no script at all.",
  A('kid2', [-1.2, -0.4], ['talk', 'point', 'cheer', 'excited'], prop='grassblock'), A('kid', [1.2, -0.4], ['excited', 'clap', 'wave'], face=-1, prop='grassblock'),
  card={'big': 'YOU WRITE THE STORY', 'at': 'story', 'color': 'mint'})

# ================= PAYOFF
T('payoff', MS2, "Think about the irony. The company that said rubbish ended up paying two and a half billion dollars for it. And today, it sells it on the same Xbox that first said hello to Minecraft in two thousand twelve.",
  A('exec', [-1.2, -0.4], ['proud', 'laugh', 'cheer', 'wave'], prop='console:#2fa050'), A('peter', [1.2, -0.4], ['laugh', 'clap', 'shrug'], face=-1),
  card={'big': 'RUBBISH → $2.5 BILLION', 'at': 'rubbish', 'color': 'lemon'}, fx='shake')
T('payoff', LOT, "How big did it get? According to its Wikipedia page, Minecraft has now sold more than four hundred million copies. That makes it the best-selling video game of all time.",
  A('kid', [-1.4, -0.4], ['cheer', 'dance', 'present', 'clap'], prop='grassblock'), A('kid2', [1.0, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='grassblock'),
  card={'big': '400+ MILLION COPIES', 'sub': 'BEST-SELLING GAME EVER', 'at': 'four', 'color': 'mint'})
T('payoff', OFFICE, "Let's count it up. Two thousand nine: a test version nobody had asked for. Two thousand eleven: twenty million accounts. Two thousand twelve: a console hit. Two thousand fourteen: two and a half billion dollars. Just five years.",
  A('carl', [-1.2, -0.4], ['count', 'present', 'point', 'cheer'], prop='tablet'), A('notch', [1.2, -0.4], ['proud', 'clap', 'cheer'], face=-1, prop='laptop'),
  card={'big': '5 YEARS', 'sub': 'FROM PROTOTYPE TO $2.5 BILLION', 'at': 'years', 'color': 'lemon'})

T('payoff', ROOM, "And it all started with one programmer who liked a blocky prototype, a forum, and a few friends who said: hey, this is fun. No hero. No story. No tutorial. Just blocks, and a world you can build.",
  A('notch', [-1.4, -0.4], ['proud', 'present', 'laugh', 'wave'], prop='grassblock'), A('kid', [1.0, -0.4], ['cheer', 'clap', 'dance'], face=-1, prop='grassblock'),
  card={'big': 'JUST BLOCKS.', 'sub': 'AND A WORLD TO BUILD', 'at': 'blocks', 'color': 'lemon'}, fx='shake')
T('payoff', PARKL, "So next time somebody says your idea is rubbish, remember Notch. Maybe they are just using the wrong checklist. And maybe your pile of blocks is the start of something huge.",
  A('kid2', [-1.2, -0.4], ['talk', 'point', 'cheer', 'proud'], prop='grassblock'), A('kid', [1.2, -0.4], ['clap', 'laugh', 'dance'], face=-1, prop='grassblock'),
  card={'big': 'WRONG CHECKLIST?', 'at': 'checklist', 'color': 'lemon'})
b('outro', PARKL, "Follow for more true stories like this.",
  [c('notch', [-1.6, -0.4], ['wave'], "Follow", prop='grassblock'), c('kid', [0.0, -0.3], ['wave'], "Follow", prop='grassblock'), c('kid2', [1.6, -0.2], ['cheer'], "Follow", face=-1, prop='grassblock')],
  cam={'shot': 'wide', 'on': ['notch', 'kid', 'kid2'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'minecraft_rubbish_2_5_billion', 'long': True,
  'highlight': ['Minecraft', 'rubbish', 'Microsoft', 'billion', 'million', 'blocks', 'Notch', 'Mojang', 'Xbox', 'alpha', 'tutorial', 'story', 'hero', 'Twitter'],
  'caps': [['two thousand fourteen', '2014'], ['two thousand twelve', '2012'], ['two thousand eleven', '2011'], ['two thousand ten', '2010'], ['two thousand nine', '2009'], ['two thousand thirteen', '2013'],
           ['two and a half billion', '$2.5 billion'], ['one point eight billion', '$1.8 billion'], ['one and a half billion', '$1.5 billion'],
           ['twenty-five to thirty', '25 to 30'], ['one million', '1 million'], ['twenty million', '20 million'], ['five million', '5 million'], ['four hundred million', '400 million'], ['seventeen million', '17 million'],
           ['ten million', '10 million'], ['twelve million', '12 million'], ['twenty-three million', '23 million'], ['thirty-three million', '33 million'], ['eighty million', '80 million'], ['eighty-one thousand', '81,000'],
           ['seventy-one percent', '71 percent'], ['four hundred fifty thousand', '$450,000'], ['Xbox three sixty', 'Xbox 360']],
  'cast': CAST,
  'thumb': {'top': 'CALLED IT RUBBISH', 'big': '$2.5 BILLION', 'pill': 'THE MINECRAFT STORY', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'notch', 'pose': 'shock', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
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
