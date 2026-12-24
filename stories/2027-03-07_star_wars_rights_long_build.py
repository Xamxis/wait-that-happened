# Generator for the 2027-03-07 long video (Star Wars: Lucas keeps toy rights). python3 stories/2027-03-07_star_wars_rights_long_build.py <out.json>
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
FIG = 'soldier'
def beat(part, loc, say, specs, card=None, **kw):
    cast = []
    for k, s in enumerate(specs):
        id, x, z, poses = s[0], s[1], s[2], s[3]
        o = dict(s[4]) if len(s) > 4 else {}
        if k == 1 and 'face' not in o: o['face'] = -1
        cast.append(c(id, [x, z], poses, say, **o))
    b(part, loc, say, cast, card=card, **kw)
# ---------------- locations
OFFICE = {'type': 'lab', 'board': 'SPACE MOVIE', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'cardboardBox', 'at': [3.0, -1.2]}]}
OFFICE2 = {'type': 'lab', 'board': 'SEQUELS + TOYS', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'toolbox', 'at': [3.0, -1.0]}]}
UA = {'type': 'boardroom', 'sign': 'UNITED ARTISTS', 'screen': 'NO THANKS'}
UNI = {'type': 'boardroom', 'sign': 'UNIVERSAL', 'screen': 'NO THANKS'}
DIS = {'type': 'boardroom', 'sign': 'DISNEY', 'screen': 'NO THANKS'}
FOX = {'type': 'boardroom', 'sign': 'FOX', 'screen': 'SPACE MOVIE?'}
FOX2 = {'type': 'boardroom', 'sign': 'FOX', 'screen': 'THE DEAL'}
FOX3 = {'type': 'boardroom', 'sign': 'FOX', 'screen': 'BUDGET: $11M'}
FOX4 = {'type': 'boardroom', 'sign': 'FOX', 'screen': 'STOCK: DOUBLE'}
DESERT = {'type': 'desert'}
SET = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [-2.6, -1.6]}, {'type': 'cardboardBox', 'at': [2.4, -1.2]}, {'type': 'toolbox', 'at': [-3.0, -0.8]}]}
AIRPORT = {'type': 'airport', 'dest': 'LONDON'}
MEGO = {'type': 'boardroom', 'sign': 'TOY COMPANY', 'screen': 'SPACE TOYS?'}
KENNER = {'type': 'factory', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [2.8, -1.4], 's': 1.2}]}
CINEMA = {'type': 'concert', 'screen': 'STAR WARS'}
LINE = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [2.8, -1.4]}]}
TOYS = {'type': 'supermarket', 'sign': 'TOY SHOP', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [3.2, -1.0]}]}
TOYS2 = {'type': 'supermarket', 'sign': 'SOLD OUT', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [2.8, -1.4], 's': 1.2}]}
KIDROOM = {'type': 'living', 'tv': False, 'wall': '#d9e4f5', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}
NEWS = {'type': 'newsroom', 'screen': '$20 BILLION', 'sign': 'MONEY NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'SOLD: $4 BILLION', 'sign': 'MONEY NEWS'}
STUDIO = {'type': 'startup', 'sign': 'EFFECTS STUDIO', 'board': 'MAGIC'}
MUSEUM = {'type': 'museum', 'sign': 'HALL OF FAME', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
PARK = {'type': 'park'}
CAST = {
 'lucas': {'preset': 'inventor1', 'skin': '#f2c4a0', 'hair': '#5a3b22', 'hairStyle': 'swoop', 'beard': True, 'glasses': False, 'shirt': '#a8452e', 'earrings': False, 'lashes': False, 'mustache': False},
 'ladd': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#3a2a1a', 'hairStyle': 'slick', 'jacket': '#2f4f7a', 'tie': '#ffd23f', 'mustache': False, 'beard': False},
 'fox': {'preset': 'lawyer1', 'skin': '#e8b894', 'jacket': '#5a5a68', 'tie': '#e8453c'},
 'fox2': {'preset': 'clerk1', 'skin': '#d9a37e', 'shirt': '#e9e9ef', 'tie': '#2b9d5a'},
 'mkt': {'preset': 'clerk2', 'skin': '#f5d0b0', 'shirt': '#3b8de6', 'tie': '#ffd23f'},
 'ua': {'preset': 'ceo1', 'skin': '#d9a37e', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#3a3a48', 'tie': '#6b4de6', 'mustache': False, 'beard': False},
 'uni': {'preset': 'lawyer1', 'skin': '#f5d0b0', 'jacket': '#4a4a58', 'tie': '#2fd6a3'},
 'dis': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#c8a060', 'hairStyle': 'swoop', 'jacket': '#2b5fb8', 'tie': '#ffffff', 'glasses': True, 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'mego': {'preset': 'ceo1', 'skin': '#e8b894', 'hair': '#2a1d12', 'hairStyle': 'slick', 'jacket': '#c8352b', 'tie': '#ffd23f', 'mustache': True, 'beard': False, 'build': 'round'},
 'loomis': {'preset': 'builder1', 'skin': '#f5d0b0', 'hair': '#4a3320', 'shirt': '#2b9d5a', 'beard': False, 'earrings': False, 'lashes': False},
 'crew': {'preset': 'builder2', 'skin': '#d9a37e', 'shirt': '#ff8a3d'},
 'actor': {'preset': 'student1', 'shirt': '#e9e9ef'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#3b8de6'},
 'mom': {'preset': 'teacher2', 'dress': '#ff7eb6'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'clerk': {'preset': 'clerk2', 'skin': '#d9a37e', 'shirt': '#3b8de6'},
 'disney': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#1d3f8f', 'tie': '#ffffff', 'mustache': False, 'beard': False},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
beat('hook', FOX2, "A movie studio saved five hundred thousand dollars. And it cost them billions.",
  [('fox', -1.4, -3.0, ['cheer', 'present', 'cheer', 'laugh'], {'prop': 'money'}), ('fox2', 0.8, -3.0, ['clap', 'laugh', 'facepalm'], {'prop': 'cheque:$500,000'})],
  card={'big': 'SAVED $500,000', 'sub': 'COST BILLIONS', 'at': 0, 'color': 'lemon'}, fx='shake')
beat('hook', OFFICE2, "A young director named George Lucas made a strange offer. He said, keep the money. I only want the toys.",
  [('lucas', -1.0, -0.4, ['pitch', 'point', 'present', 'wink'], {'prop': FIG}), ('ladd', 1.4, -0.4, ['idle', 'confused', 'shrug'], {'enter': [6, -0.4]})],
  card={'big': 'JUST THE TOYS', 'sub': 'GEORGE LUCAS', 'at': 'toys', 'color': 'sky'})
beat('hook', FOX2, "The bosses were thrilled. They thought they had tricked him. They had no idea.",
  [('fox', -1.4, -3.0, ['laugh', 'smug', 'cheer', 'laugh'], {'prop': 'contract'}), ('fox2', 0.8, -3.0, ['clap', 'cheer', 'laugh'], {})],
  card={'big': 'THEY THOUGHT THEY WON', 'at': 'thrilled', 'color': 'berry'})
beat('hook', LINE, "This is the true story of Star Wars. And the toy deal nobody wanted.",
  [('kid', -1.0, 0.0, ['cheer', 'present', 'dance', 'cheer'], {'prop': FIG}), ('kid2', 1.4, 0.0, ['excited', 'clap', 'cheer'], {'prop': FIG})],
  card={'big': 'STAR WARS', 'sub': 'TRUE STORY', 'at': 'Star', 'color': 'sky'})

beat('setup', OFFICE, "Here is today's big question. What if you owned every toy, every shirt, and every lunch box for a movie that nobody believed in?",
  [('lucas', -1.4, -0.4, ['think', 'point', 'present', 'wink'], {'prop': 'bag'}), ('actor', 1.2, -0.4, ['confused', 'shrug', 'laugh'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'WHO OWNS THE TOYS?', 'at': 'question', 'color': 'sky'})
# ================= SETUP: Lucas, the rejections
beat('setup', OFFICE, "Our story starts in California. George Lucas is a young filmmaker, and he is in a very good mood. His last movie was a smash hit.",
  [('lucas', -1.4, -0.4, ['wave', 'proud', 'cheer', 'present'], {'prop': 'clapper', 'enter': [-6, -0.4]})],
  card={'big': 'CALIFORNIA', 'sub': 'GEORGE LUCAS', 'at': 'California', 'color': 'sky'})
beat('setup', OFFICE, "It was called American Graffiti. It cost less than eight hundred thousand dollars to make. And it earned over one hundred million.",
  [('lucas', -1.4, -0.4, ['present', 'count', 'cheer', 'dance'], {'prop': 'money'}), ('actor', 1.2, -0.4, ['idle', 'surprised', 'clap'], {'enter': [6, -0.4]})],
  card={'big': '$800K -> $100M', 'sub': 'AMERICAN GRAFFITI', 'at': 'earned', 'color': 'lemon'})
beat('setup', OFFICE, "That kind of money has a funny effect on people. Suddenly everyone in Hollywood wanted to take his phone calls. Even the ones who never called back before.",
  [('lucas', -1.4, -0.4, ['laugh', 'phone', 'wink', 'proud'], {'prop': 'phone'}), ('actor', 1.2, -0.4, ['idle', 'wave', 'clap'], {'face': -1, 'prop': 'phone', 'enter': [6, -0.4]})],
  card={'big': 'EVERYONE CALLS BACK', 'at': 'Hollywood', 'color': 'lemon'})
beat('setup', OFFICE, "So now Lucas has a wild new idea. A space adventure, with laser swords, a furry giant, and talking robots.",
  [('lucas', -1.4, -0.4, ['think', 'pitch', 'point', 'excited'], {'prop': 'minirocket'}), ('actor', 1.2, -0.4, ['confused', 'surprised', 'laugh'], {})],
  card={'big': 'SPACE ADVENTURE', 'sub': 'SWORDS. ROBOTS. A FURRY GIANT.', 'at': 'space', 'color': 'mint'})
beat('setup', OFFICE, "Everybody, he figures, will love it. He just needs a studio to pay for it. So he goes knocking on doors.",
  [('lucas', -1.4, -0.4, ['excited', 'pitch', 'wave', 'point'], {'prop': 'briefcase'})],
  card={'big': 'KNOCK KNOCK', 'at': 'knocking', 'color': 'lemon'})
beat('mock', UA, "First door. United Artists. They read his idea, and said, no thanks.",
  [('ua', -4.6, -3.4, ['cross', 'shake', 'wave', 'cross'], {'prop': 'paper'}), ('lucas', -2.8, -2.6, ['pitch', 'sad', 'shrug'], {'face': -1, 'enter': [0, -0.8]})],
  card={'big': 'NO THANKS', 'sub': 'UNITED ARTISTS', 'at': 'First', 'color': 'berry'})
beat('mock', UNI, "Second door. Universal. They had the first look, too. And they passed.",
  [('uni', -4.6, -3.4, ['cross', 'shrug', 'wave', 'cross'], {'prop': 'paper'}), ('lucas', -2.8, -2.6, ['pitch', 'sad', 'facepalm'], {'face': -1, 'enter': [0, -0.8]})],
  card={'big': 'NO THANKS', 'sub': 'UNIVERSAL', 'at': 'Second', 'color': 'berry'})
beat('mock', DIS, "Third door. Disney. Same answer. Three studios, three big no's.",
  [('dis', -4.6, -3.4, ['cross', 'shrug', 'wave', 'cross'], {'prop': 'paper'}), ('lucas', -2.8, -2.6, ['sad', 'think', 'facepalm'], {'face': -1, 'enter': [0, -0.8]})],
  card={'big': '3 STUDIOS, 3 NOS', 'at': 'Third', 'color': 'berry'})
beat('mock', OFFICE, "Most people would give up after three no's in a row. Lucas just shrugged, looked at the map of movie companies, and picked the next door.",
  [('lucas', -1.4, -0.4, ['sad', 'think', 'point', 'excited'], {'prop': 'paper'}), ('actor', 1.2, -0.4, ['idle', 'shrug', 'thumbs'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'NEXT DOOR!', 'at': 'shrugged', 'color': 'sky'})
beat('setup', FOX, "Then came a fourth door. The movie company Twentieth Century Fox. And there sat a man named Alan Ladd Junior.",
  [('lucas', -4.6, -3.4, ['pitch', 'present', 'point', 'nervous'], {'prop': 'paper', 'enter': [-8, -3.4]}), ('ladd', -2.8, -2.6, ['idle', 'think', 'talk'], {'face': -1, 'prop': 'coffee'})],
  card={'big': 'FOX', 'sub': 'ALAN LADD JR.', 'at': 'fourth', 'color': 'sky'})
beat('setup', FOX, "In case you're wondering, a movie studio is a company that pays for movies. Then it makes its money back when people buy tickets. So every movie is a big bet.",
  [('ladd', -4.6, -3.4, ['talk', 'present', 'point', 'think'], {'prop': 'money'}), ('lucas', -2.8, -2.6, ['idle', 'nod', 'think'], {'face': -1})],
  card={'big': 'MOVIE = BIG BET', 'sub': 'WHAT A STUDIO DOES', 'at': 'studio', 'color': 'mint'})
beat('setup', FOX, "Ladd did not really understand all that space stuff. But he believed in Lucas. He bet on the director, not just the idea.",
  [('ladd', -4.6, -3.4, ['think', 'confused', 'thumbs', 'cheer'], {'prop': 'paper'}), ('lucas', -2.8, -2.6, ['nervous', 'surprised', 'cheer'], {'face': -1})],
  card={'big': 'A BET ON A PERSON', 'at': 'believed', 'color': 'mint'})
beat('setup', FOX, "Years later, Lucas said it himself. Ladd had invested in him, not just in the movie. Sometimes a person who believes in you is worth more than any plan.",
  [('lucas', -4.6, -3.4, ['talk', 'proud', 'present', 'wink'], {'prop': 'clapper'}), ('ladd', -2.8, -2.6, ['proud', 'thumbs', 'cheer'], {'face': -1})],
  card={'big': 'HE BET ON LUCAS', 'at': 'invested', 'color': 'sky'})
beat('setup', FOX3, "The plan was a film for about eight million dollars. By the end, it cost eleven million. That's a lot, but huge movies today cost far more.",
  [('fox', -4.6, -3.4, ['talk', 'point', 'shock', 'facepalm'], {'prop': 'paper'}), ('fox2', -2.8, -2.6, ['nervous', 'count', 'sad'], {'face': -1, 'prop': 'money'})],
  card={'big': '$8M -> $11M', 'sub': 'THE BUDGET', 'at': 'eleven', 'color': 'lemon'})
beat('setup', FOX, "The Fox bosses were not sure about it. Back then, a space film had never earned more than about ten million dollars.",
  [('fox', -4.6, -3.4, ['cross', 'talk', 'shake', 'cross'], {'prop': 'paper'}), ('fox2', -2.8, -2.6, ['think', 'shrug', 'sad'], {'face': -1})],
  card={'big': 'SPACE FILMS = FLOPS?', 'sub': 'NEVER OVER ~$10 MILLION', 'at': 'never', 'color': 'berry'})
beat('mock', FOX, "One Fox insider said the marketing people had no idea how they would sell it. How do you sell robots and swords in space?",
  [('mkt', -4.6, -3.4, ['shrug', 'confused', 'facepalm', 'shrug'], {'prop': 'paper'}), ('fox', -2.8, -2.6, ['laugh', 'smug', 'cross'], {'face': -1})],
  card={'big': 'NO IDEA HOW TO SELL IT', 'at': 'idea', 'color': 'berry'})
beat('setup', FOX2, "But here comes the part that really matters. Hold on to your popcorn. It's all in the contract.",
  [('lucas', -4.6, -3.4, ['wink', 'point', 'present', 'excited'], {'prop': 'contract'}), ('fox', -2.8, -2.6, ['idle', 'think', 'confused'], {'face': -1, 'prop': 'coffee'})],
  card={'big': 'THE CONTRACT', 'at': 'popcorn', 'color': 'lemon'})
# ================= THE DEAL
beat('setup', FOX2, "Lucas got one hundred fifty thousand dollars to write and direct the movie. Then he asked for something the lawyers found odd.",
  [('lucas', -4.6, -3.4, ['count', 'present', 'point', 'pitch'], {'prop': 'cheque:$150,000'}), ('fox', -2.8, -2.6, ['idle', 'confused', 'surprised'], {'face': -1, 'prop': 'contract'})],
  card={'big': '$150,000', 'sub': 'TO WRITE + DIRECT', 'at': 'hundred', 'color': 'lemon'})
beat('setup', FOX2, "He could have asked for a bigger paycheck. Half a million dollars more. Instead he asked for two things. The rights to make sequels, and the rights to merchandising.",
  [('lucas', -4.6, -3.4, ['pitch', 'point', 'cross', 'present'], {'prop': 'cheque:$500,000'}), ('fox', -2.8, -2.6, ['think', 'confused', 'laugh'], {'face': -1, 'prop': 'contract'})],
  card={'big': 'SKIP $500,000', 'sub': 'TAKE SEQUELS + TOYS', 'at': 'Instead', 'color': 'sky'})
beat('setup', FOX2, "Merchandising is a big word for something simple. Toys, T-shirts, lunch boxes, posters. Anything with the movie's name on it.",
  [('lucas', -4.6, -3.4, ['talk', 'point', 'present', 'point'], {'prop': FIG}), ('fox', -2.8, -2.6, ['idle', 'nod', 'think'], {'face': -1})],
  card={'big': 'MERCHANDISING = STUFF', 'sub': 'TOYS. SHIRTS. LUNCH BOXES.', 'at': 'Toys', 'color': 'mint'})
beat('setup', FOX2, "A sequel, by the way, is simply a second movie that continues the story. Whoever owns the rights decides who gets to make it.",
  [('lucas', -4.6, -3.4, ['talk', 'point', 'present', 'point'], {'prop': 'clapper'}), ('fox', -2.8, -2.6, ['idle', 'nod', 'think'], {'face': -1, 'prop': 'contract'})],
  card={'big': 'SEQUEL = PART TWO', 'at': 'sequel', 'color': 'sky'})
beat('mock', FOX2, "The Fox bosses looked at each other, and grinned. Toys from a space movie? Who would ever buy those? Sure, take them!",
  [('fox', -4.6, -3.4, ['laugh', 'smug', 'cheer', 'laugh'], {'prop': 'money'}), ('fox2', -2.8, -2.6, ['clap', 'laugh', 'cheer'], {'face': -1})],
  card={'big': 'TAKE THE TOYS!', 'sub': 'FOX SAYS YES', 'at': 'grinned', 'color': 'berry'}, fx='shake')
beat('setup', FOX2, "In the end Fox was happy. It was keeping a half million dollars, and giving away what it thought was junk. Lucas shook hands and smiled.",
  [('fox', -4.6, -3.4, ['cheer', 'proud', 'present', 'laugh'], {'prop': 'cheque:$500,000'}), ('lucas', -2.8, -2.6, ['wink', 'proud', 'smug'], {'face': -1, 'prop': 'contract'})],
  card={'big': 'HANDSHAKE', 'at': 'shook', 'color': 'lemon'})
beat('setup', FOX2, "It's like turning down a whole pizza shop, just to save the price of one pizza. But Fox didn't see it that way, yet.",
  [('fox', -4.6, -3.4, ['cheer', 'proud', 'laugh', 'smug'], {'prop': 'burger'}), ('fox2', -2.8, -2.6, ['clap', 'laugh', 'cheer'], {'face': -1})],
  card={'big': 'A WHOLE PIZZA SHOP', 'sub': 'FOR ONE PIZZA', 'at': 'pizza', 'color': 'lemon'})
# ================= ESC 1: the hard shoot
beat('esc1', DESERT, "Then the filming began. Lucas took his crew to the hot desert in Tunisia, in Africa. It looked just like a faraway planet.",
  [('lucas', -1.4, -0.4, ['point', 'present', 'excited', 'cheer'], {'prop': 'clapper', 'enter': [-6, -0.4]}), ('crew', 1.2, -0.4, ['idle', 'sad', 'wipe', 'idle'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'TUNISIA', 'sub': 'A REAL DESERT', 'at': 'Tunisia', 'color': 'lemon'}, level=1)
beat('esc1', DESERT, "It was boiling hot. The robots kept breaking down. And the crew kept asking each other what this silly kids' movie was even about.",
  [('crew', -1.4, -0.4, ['sad', 'angry', 'shrug', 'facepalm'], {'prop': 'toolbox'}), ('actor', 1.2, -0.4, ['sad', 'fall', 'sad'], {'face': -1, 'prop': 'coffee'})],
  card={'big': 'BROKEN ROBOTS', 'sub': 'GRUMPY CREW', 'at': 'robots', 'color': 'berry'}, level=1)
beat('esc1', SET, "Next, they filmed in England. The costs kept going up. And every time the bill grew, the Fox bosses got more nervous.",
  [('lucas', -1.4, -0.4, ['think', 'nervous', 'facepalm', 'sad'], {'prop': 'clapper'}), ('crew', 1.2, -0.4, ['count', 'shrug', 'sad'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'COSTS KEEP GROWING', 'at': 'England', 'color': 'berry'}, level=1)
beat('esc1', FOX3, "Back at the office, the Fox bosses stared at the numbers, and chewed their pencils. Some wanted this space movie to stop.",
  [('fox', -4.6, -3.4, ['angry', 'slam', 'point', 'facepalm'], {'prop': 'paper'}), ('fox2', -2.8, -2.6, ['nervous', 'shock', 'sad'], {'face': -1, 'prop': 'money'})],
  card={'big': 'PULL THE PLUG?', 'at': 'stop', 'color': 'berry'}, level=1)
beat('esc1', SET, "Lucas was tired and stressed. He felt sure the movie was a mess. He even told friends it would probably flop.",
  [('lucas', -1.4, -0.4, ['sad', 'facepalm', 'cry', 'think'], {'prop': 'clapper'}), ('crew', 1.2, -0.4, ['idle', 'sad', 'shrug'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'IT WILL FLOP', 'sub': 'LUCAS WORRIED', 'at': 'flop', 'color': 'berry'}, level=1)
beat('esc1', SET, "And that was only the beginning of the trouble. Because Fox had another problem. Somebody still had to make the toys.",
  [('lucas', -1.4, -0.4, ['think', 'point', 'present', 'nervous'], {'prop': FIG}), ('crew', 1.2, -0.4, ['confused', 'shrug', 'sad'], {'face': -1, 'prop': 'cardboardBox'})],
  card={'big': 'WHO MAKES THE TOYS?', 'at': 'beginning', 'color': 'berry'}, level=1)
# ================= ESC 2: toys search
beat('esc2', AIRPORT, "While the movie was being made, Lucas and Fox needed a company to make the toys. First stop, a big toy maker named Mego.",
  [('lucas', -1.4, -0.4, ['wave', 'pitch', 'present', 'point'], {'prop': 'briefcase', 'enter': [-6, -0.4]}), ('mego', 1.2, -0.4, ['idle', 'think', 'wave'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'FIRST: MEGO', 'sub': 'A BIG TOY MAKER', 'at': 'Mego', 'color': 'sky'}, level=2)
beat('mock', MEGO, "Mego looked at the plans for robots and space swords, and shrugged. They were unimpressed by the movie. So they said, no thanks.",
  [('mego', -4.6, -3.4, ['cross', 'shrug', 'shake', 'cross'], {'prop': FIG}), ('lucas', -2.8, -2.6, ['pitch', 'sad', 'facepalm'], {'face': -1})],
  card={'big': 'MEGO SAYS NO', 'sub': '"UNIMPRESSED BY THE MOVIE"', 'at': 'shrugged', 'color': 'berry'}, level=2)
beat('esc2', KENNER, "So the toy license went to a smaller company called Kenner, owned by a cereal maker. Kenner's boss, Bernie Loomis, said, why not?",
  [('loomis', -1.4, -0.4, ['wave', 'present', 'thumbs', 'cheer'], {'prop': FIG, 'enter': [-6, -0.4]}), ('lucas', 1.2, -0.4, ['cheer', 'clap', 'proud'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'KENNER SAYS YES', 'sub': 'BERNIE LOOMIS', 'at': 'Kenner', 'color': 'mint'}, level=2)
beat('esc2', KENNER, "Kenner belonged to General Mills, the same company that makes breakfast cereal. So a cereal company was about to make space toys. Strange, but true.",
  [('loomis', -1.4, -0.4, ['laugh', 'present', 'point', 'cheer'], {'prop': 'cereal'}), ('crew', 1.2, -0.4, ['laugh', 'shrug', 'clap'], {'face': -1, 'prop': FIG})],
  card={'big': 'CEREAL MAKER + SPACE TOYS', 'at': 'cereal', 'color': 'mint'}, level=2)
beat('esc2', KENNER, "Even Loomis expected the toys to be a short, fleeting thing. Nobody thought they'd become one of the biggest toy lines ever.",
  [('loomis', -1.4, -0.4, ['think', 'shrug', 'idle', 'laugh'], {'prop': FIG}), ('crew', 1.2, -0.4, ['laugh', 'shrug', 'clap'], {'face': -1, 'prop': 'cardboardBox'})],
  card={'big': 'JUST A "FLEETING" THING', 'at': 'fleeting', 'color': 'lemon'}, level=2)
# ================= ESC 3: opening
beat('esc3', CINEMA, "May twenty-fifth, nineteen seventy-seven. Star Wars opens in only about thirty movie theaters. Hardly anyone knows what to expect.",
  [('kid', -1.4, 0.0, ['idle', 'confused', 'excited', 'cheer'], {'prop': 'popcorn', 'enter': [-6, 0.0]}), ('kid2', 1.4, 0.0, ['idle', 'shrug', 'excited'], {'face': -1, 'prop': 'popcorn', 'enter': [6, 0.0]})],
  card={'big': 'MAY 25, 1977', 'sub': 'ONLY ~30 THEATERS', 'at': 'only', 'color': 'sky'}, level=3)
beat('esc3', LINE, "But then the lines began. People waited around the block. They cheered when the big title crawled across the screen.",
  [('kid', -1.4, 0.0, ['cheer', 'jump', 'dance', 'cheer'], {}), ('kid2', 1.4, 0.0, ['excited', 'clap', 'cheer'], {'face': -1}), ('mom', 3.0, 0.2, ['clap', 'excited', 'cheer'], {'face': -1})],
  card={'big': 'LINES AROUND THE BLOCK', 'at': 'lines', 'color': 'lemon'}, level=3, fx='shake')
beat('esc3', CINEMA, "Lucas had expected a flop. Instead the movie stayed in theaters for months. People watched it again, and again, and again.",
  [('lucas', -1.4, 0.0, ['shock', 'surprised', 'cheer', 'laugh'], {}), ('kid', 1.4, 0.0, ['cheer', 'clap', 'dance'], {'face': -1, 'prop': 'popcorn'})],
  card={'big': 'AGAIN AND AGAIN', 'sub': 'STILL IN THEATERS MONTHS LATER', 'at': 'months', 'color': 'mint'}, level=3)
beat('esc3', CINEMA, "The shoot had worn Lucas out so badly that he promised never to direct again. And he kept that promise for more than twenty years.",
  [('lucas', -1.4, 0.0, ['sad', 'facepalm', 'laugh', 'cross'], {}), ('kid', 1.4, 0.0, ['cheer', 'clap', 'dance'], {'face': -1, 'prop': 'popcorn'})],
  card={'big': 'NEVER AGAIN?', 'sub': 'NO DIRECTING FOR 20+ YEARS', 'at': 'promised', 'color': 'berry'}, level=3)
beat('esc3', FOX4, "Fox's stock price doubled in just three weeks. Its yearly profit hit seventy-nine million dollars. The old record was thirty-seven.",
  [('fox', -4.6, -3.4, ['cheer', 'dance', 'cheer', 'laugh'], {'prop': 'money'}), ('fox2', -2.8, -2.6, ['clap', 'cheer', 'dance'], {'face': -1, 'prop': 'cheque:$79 MILLION'})],
  card={'big': '$79 MILLION PROFIT', 'sub': 'OLD RECORD: $37 MILLION', 'at': 'seventy-nine', 'color': 'lemon'}, level=3, fx='shake')
beat('esc3', FOX4, "That's what a hit does. In a few weeks the bosses who had worried about the bill were dancing in the hallway.",
  [('fox', -4.6, -3.4, ['dance', 'cheer', 'laugh', 'dance'], {}), ('fox2', -2.8, -2.6, ['cheer', 'clap', 'dance'], {'face': -1})],
  card={'big': 'HIT!', 'at': 'hallway', 'color': 'lemon'}, level=3)
beat('esc3', NEWS, "The movie's first run in America alone made over two hundred million dollars. Over the years, it earned way more than seven hundred million worldwide.",
  [('anchor', 0.7, -0.5, ['talk', 'point', 'present', 'shock'], {'face': -1, 'prop': 'paper'})],
  card={'big': '$700 MILLION+', 'sub': 'WORLDWIDE', 'at': 'seven', 'color': 'mint'}, level=3)
# ================= Toys
beat('esc3', KENNER, "Now Kenner had a giant problem. The movie was a hit in May. But toys take months to make. And Christmas was coming.",
  [('loomis', -1.4, -0.4, ['shock', 'facepalm', 'nervous', 'slam'], {'prop': FIG}), ('crew', 1.2, -0.4, ['count', 'shrug', 'sad'], {'face': -1, 'prop': 'cardboardBox'})],
  card={'big': 'CHRISTMAS IS COMING', 'sub': 'NO TOYS YET', 'at': 'Christmas', 'color': 'berry'}, level=3)
beat('esc3', KENNER, "So Kenner had a wild idea. Sell an empty box. Inside, a little cardboard stand, some stickers, and a paper certificate.",
  [('loomis', -1.4, -0.4, ['think', 'excited', 'present', 'point'], {'prop': 'cardboardBox'}), ('crew', 1.2, -0.4, ['confused', 'laugh', 'shrug'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'THE EMPTY BOX', 'at': 'empty', 'color': 'lemon'}, level=3)
beat('esc3', KENNER, "Some people said an empty box was silly. But it worked a little like a promise. It reminded kids that something awesome was coming.",
  [('loomis', -1.4, -0.4, ['shrug', 'think', 'present', 'cheer'], {'prop': 'cardboardBox'}), ('crew', 1.2, -0.4, ['laugh', 'nod', 'clap'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'A PROMISE IN A BOX', 'at': 'promise', 'color': 'sky'}, level=3)
beat('esc3', KIDROOM, "Kids opened the box on Christmas morning, and found no toys at all. Just a certificate to mail in. The real figures would arrive in the new year.",
  [('kid', -1.4, -3.6, ['excited', 'present', 'confused', 'sad'], {'prop': 'cardboardBox'}), ('mom', 0.8, -3.6, ['laugh', 'shrug', 'facepalm'], {'face': -1, 'prop': 'coffee'})],
  card={'big': 'IOU: FIGURES LATER', 'at': 'certificate', 'color': 'sky'}, level=3)
beat('esc3', KIDROOM, "Four figures were promised. Luke Skywalker, Princess Leia, Chewbacca, and the little robot R2-D2. Kids mailed in their papers and waited.",
  [('kid', -1.4, -3.6, ['think', 'point', 'excited', 'cheer'], {'prop': 'paper'}), ('kid2', 0.8, -3.6, ['wave', 'point', 'cheer'], {'face': -1, 'prop': FIG})],
  card={'big': '4 FIGURES PROMISED', 'sub': 'LUKE. LEIA. CHEWIE. R2-D2.', 'at': 'Luke', 'color': 'mint'}, level=3)
beat('esc3', KIDROOM, "Soon eight more figures joined them. That made twelve in all. Now kids could collect the whole crew and fill their shelves.",
  [('kid', -1.4, -3.6, ['count', 'present', 'cheer', 'dance'], {'prop': FIG}), ('kid2', 0.8, -3.6, ['count', 'excited', 'cheer'], {'face': -1, 'prop': FIG})],
  card={'big': '12 FIGURES', 'sub': 'GOTTA COLLECT THEM ALL', 'at': 'twelve', 'color': 'mint'}, level=3)
beat('esc3', TOYS2, "And by the next year, toy shops could not keep the shelves full. Parents lined up. Shelves ran empty. Kids wanted every single figure.",
  [('clerk', -1.4, -0.4, ['shock', 'sad', 'shrug', 'facepalm'], {'prop': 'sign:SOLD OUT'}), ('mom', 1.2, -0.4, ['angry', 'point', 'shrug'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'SOLD OUT', 'at': 'shelves', 'color': 'berry'}, level=3, fx='shake')
beat('esc3', TOYS2, "Picture being a parent in nineteen seventy-eight. Every kid on your street wants the same little robot. And not one shop in town has it.",
  [('mom', -1.4, -0.4, ['sad', 'shrug', 'facepalm', 'cry'], {'prop': 'phone'}), ('clerk', 1.2, -0.4, ['shrug', 'present', 'sad'], {'face': -1, 'prop': 'sign:SOLD OUT'})],
  card={'big': 'NO ROBOT IN TOWN', 'at': 'robot', 'color': 'sky'}, level=3)
beat('esc3', KENNER, "The toy line made more than one hundred million dollars in its very first year. By nineteen eighty-five, about two hundred fifty million figures had shipped.",
  [('loomis', -1.4, -0.4, ['cheer', 'dance', 'present', 'laugh'], {'prop': 'money'}), ('crew', 1.2, -0.4, ['clap', 'cheer', 'dance'], {'face': -1, 'prop': FIG})],
  card={'big': '250 MILLION FIGURES', 'sub': '$100M+ IN YEAR ONE', 'at': 'hundred', 'color': 'lemon'}, level=3, fx='shake')
beat('esc3', KIDROOM, "That's about one figure for every person in America, with some left over. Kids lined them up, built bases, and fought epic battles.",
  [('kid', -1.4, -3.6, ['cheer', 'present', 'dance', 'excited'], {'prop': FIG}), ('kid2', 0.8, -3.6, ['excited', 'present', 'cheer'], {'face': -1, 'prop': FIG})],
  card={'big': 'ONE PER AMERICAN', 'at': 'America', 'color': 'sky'}, level=3)
# ================= Fox sees
beat('esc3', FOX2, "Remember who owned those toy rights? Not Fox. The Fox bosses watched money pour into somebody else's pockets.",
  [('fox', -4.6, -3.4, ['shock', 'facepalm', 'angry', 'slam'], {'prop': 'paper'}), ('fox2', -2.8, -2.6, ['sad', 'cry', 'facepalm'], {'face': -1, 'prop': 'cheque:$500,000'})],
  card={'big': 'NOT FOX', 'sub': 'THEIR MISTAKE', 'at': 'Remember', 'color': 'berry'}, level=3)
beat('esc3', FOX2, "They had saved half a million dollars. And they had given away the biggest toy deal in movie history. Ouch.",
  [('fox', -4.6, -3.4, ['cry', 'facepalm', 'sad', 'fall'], {'prop': 'money'}), ('fox2', -2.8, -2.6, ['sad', 'facepalm', 'cry'], {'face': -1})],
  card={'big': 'OUCH', 'sub': 'SAVED $500,000', 'at': 'saved', 'color': 'berry'}, level=3, fx='shake')
beat('esc3', FOX2, "Half a million dollars sounds like a lot. But next to billions, it's one tiny coin dropped into a swimming pool full of gold.",
  [('fox', -4.6, -3.4, ['sad', 'present', 'shrug', 'facepalm'], {'prop': 'money'}), ('fox2', -2.8, -2.6, ['sad', 'think', 'cry'], {'face': -1})],
  card={'big': 'ONE TINY COIN', 'at': 'coin', 'color': 'lemon'}, level=3)
# ================= You see
beat('yousee', OFFICE2, "You see, Lucas knew something the studio didn't. A movie is a story. But a toy is a story that kids can hold in their hands.",
  [('lucas', -1.4, -0.4, ['think', 'point', 'present', 'cheer'], {'prop': FIG}), ('actor', 1.2, -0.4, ['idle', 'nod', 'clap'], {'face': -1, 'prop': FIG, 'enter': [6, -0.4]})],
  card={'big': 'A STORY YOU CAN HOLD', 'at': 'story', 'color': 'mint'})
beat('yousee', OFFICE2, "Kids watch the movie once. But they play with the toys every day. And every playtime is a new adventure.",
  [('lucas', -1.4, -0.4, ['talk', 'point', 'cheer', 'dance'], {'prop': FIG}), ('actor', 1.2, -0.4, ['excited', 'cheer', 'dance'], {'face': -1, 'prop': FIG})],
  card={'big': 'PLAY EVERY DAY', 'at': 'every', 'color': 'sky'})
beat('yousee', STUDIO, "Then Lucas did something smart with the money. He started his own special effects company. It was called Industrial Light and Magic.",
  [('lucas', -1.4, -0.4, ['present', 'point', 'cheer', 'proud'], {'prop': 'clapper'}), ('crew', 1.2, -0.4, ['type', 'excited', 'cheer'], {'face': -1, 'prop': 'laptop', 'enter': [6, -0.4]})],
  card={'big': 'INDUSTRIAL LIGHT + MAGIC', 'sub': 'HIS OWN EFFECTS STUDIO', 'at': 'special', 'color': 'lemon'})
beat('yousee', STUDIO, "Fox didn't have an effects company, so Lucas built one himself. And it went on to make magic for many other famous movies.",
  [('lucas', -1.4, -0.4, ['proud', 'point', 'present', 'cheer'], {'prop': 'minirocket'}), ('crew', 1.2, -0.4, ['type', 'clap', 'cheer'], {'face': -1, 'prop': 'laptop'})],
  card={'big': 'HIS OWN MAGIC SHOP', 'at': 'effects', 'color': 'mint'})
beat('yousee', NEWS, "Over the years, Star Wars products earned more than twenty billion dollars. That's more than the entire film earned in theaters.",
  [('anchor', 0.7, -0.5, ['talk', 'shock', 'present', 'cheer'], {'face': -1, 'prop': 'money'})],
  card={'big': '$20 BILLION+', 'sub': 'FROM TOYS AND MORE', 'at': 'twenty', 'color': 'lemon'}, fx='shake')
beat('yousee', OFFICE2, "Think of it this way. A movie ticket buys you two hours of fun. But a toy buys you years of fun, on the floor, in the bathtub, and on the bus.",
  [('lucas', -1.4, -0.4, ['talk', 'point', 'present', 'cheer'], {'prop': FIG}), ('actor', 1.2, -0.4, ['idle', 'laugh', 'clap'], {'face': -1, 'prop': FIG})],
  card={'big': 'TICKET: 2 HOURS', 'sub': 'TOY: YEARS', 'at': 'ticket', 'color': 'mint'})
beat('yousee', OFFICE2, "And because Lucas kept the sequel rights, anyone who wanted more Star Wars movies had to come and ask him first.",
  [('lucas', -1.4, -0.4, ['smug', 'cross', 'point', 'wink'], {'prop': 'contract'}), ('fox', 1.2, -0.4, ['sad', 'nervous', 'shrug'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'ASK GEORGE FIRST', 'at': 'sequel', 'color': 'lemon'})
beat('yousee', FOX2, "So that half million dollars Fox kept? It was a tiny crumb, next to a giant space cake.",
  [('fox', -4.6, -3.4, ['sad', 'present', 'shrug', 'facepalm'], {'prop': 'cheque:$500,000'}), ('fox2', -2.8, -2.6, ['sad', 'cry', 'facepalm'], {'face': -1})],
  card={'big': 'A TINY CRUMB', 'at': 'crumb', 'color': 'berry'})
# ================= PAYOFF
beat('payoff', OFFICE2, "Then in twenty twelve, Lucas sold his whole company, Lucasfilm, to Disney. The very studio that had said no.",
  [('lucas', -1.4, -0.4, ['smug', 'wink', 'present', 'cheer'], {'prop': 'contract'}), ('disney', 1.2, -0.4, ['idle', 'cheer', 'clap'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'SOLD TO DISNEY', 'sub': '2012', 'at': 'twenty', 'color': 'sky'})
beat('payoff', NEWS2, "The price? Four point oh five billion dollars. That's four thousand million.",
  [('anchor', 0.7, -0.5, ['talk', 'shock', 'present', 'cheer'], {'face': -1, 'prop': 'cheque:$4.05 BILLION'})],
  card={'big': '$4.05 BILLION', 'at': 'price', 'color': 'lemon'}, fx='shake')
beat('payoff', NEWS2, "And the deal wasn't only the toys. It also covered Indiana Jones, and that special effects studio too. One big bundle, one big check.",
  [('anchor', 0.7, -0.5, ['talk', 'point', 'present', 'cheer'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'STAR WARS + INDIANA JONES + EFFECTS', 'at': 'covered', 'color': 'sky'})
beat('payoff', NEWS2, "Let's tally it up. On one side, five hundred thousand dollars. On the other, toys, movies, and a studio worth billions.",
  [('anchor', 0.7, -0.5, ['talk', 'point', 'present', 'shrug'], {'face': -1, 'prop': 'paper'})],
  card={'big': '$500,000 vs BILLIONS', 'at': 'tally', 'color': 'berry'})
beat('payoff', FOX2, "Somewhere in a Fox office, an accountant is still staring at that old contract. And wondering how a few lines of paper could mean so much.",
  [('fox', -4.6, -3.4, ['sad', 'think', 'facepalm', 'cry'], {'prop': 'contract'}), ('fox2', -2.8, -2.6, ['sad', 'shrug', 'cry'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'STILL STARING', 'at': 'staring', 'color': 'berry'})
beat('payoff', MUSEUM, "Fox saved five hundred thousand dollars. Lucas kept a galaxy.",
  [('lucas', -1.0, -0.4, ['proud', 'present', 'cheer', 'dance'], {'prop': 'trophy'}), ('kid', 1.4, -0.4, ['clap', 'cheer', 'dance'], {'face': -1, 'prop': FIG, 'enter': [6, -0.4]})],
  card={'big': 'FOX SAVED $500,000', 'sub': 'LUCAS KEPT A GALAXY', 'at': 'galaxy', 'color': 'mint'}, fx='shake')
beat('outro', LINE, "Follow for more true stories like this.",
  [('lucas', -1.6, 0.0, ['wave'], {'prop': FIG}), ('kid', 0.0, 0.1, ['wave'], {'prop': FIG}), ('fox', 1.6, 0.2, ['facepalm'], {'face': -1, 'prop': 'cheque:$500,000'})],
  cam={'shot': 'wide', 'on': ['lucas', 'kid', 'fox'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'star_wars_toy_rights', 'long': True,
  'highlight': ['Star', 'Wars', 'Lucas', 'Fox', 'toys', 'million', 'billion', 'Kenner', 'Mego', 'Disney', 'rights', 'empty', 'dollars', 'half'],
  'caps': [['nineteen seventy-seven', '1977'], ['nineteen eighty-five', '1985'], ['twenty twelve', '2012'], ['five hundred thousand dollars', '$500,000'], ['half a million dollars', '$500,000'], ['one hundred fifty thousand dollars', '$150,000'],
           ['eight hundred thousand dollars', '$800,000'], ['one hundred million', '100 million'], ['two hundred fifty million', '250 million'], ['seven hundred million', '700 million'], ['seventy-nine million dollars', '$79 million'],
           ['twenty billion dollars', '$20 billion'], ['Four point oh five billion dollars', '$4.05 billion'], ['eleven million', '11 million'], ['eight million dollars', '8 million dollars'], ['thirty-seven', '37'], ['ten million dollars', '$10 million']],
  'cast': CAST,
  'thumb': {'top': 'FOX SAVED $500,000', 'big': '$20 BILLION', 'pill': 'THE TOY DEAL THEY LAUGHED AT', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'fox', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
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
