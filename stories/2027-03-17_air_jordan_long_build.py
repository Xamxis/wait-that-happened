# Air Jordan long video helpers (copied from the Star Wars generator)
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
# Generator for the 2027-03-17 long video (Air Jordan: the banned shoe), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread H.
# python3 stories/2027-03-17_air_jordan_long_build.py <out.json>
SH = 'shoe:#d8232a'
SHB = 'shoe:#1d1d24'
def beat(part, loc, say, specs, card=None, **kw):
    cast = []
    for k, s in enumerate(specs):
        id, x, z, poses = s[0], s[1], s[2], s[3]
        o = dict(s[4]) if len(s) > 4 else {}
        if k == 1 and 'face' not in o: o['face'] = -1
        cast.append(c(id, [x, z], poses, say, **o))
    b(part, loc, say, cast, card=card, **kw)
# ---------------- locations
COURT = {'type': 'stadium', 'score': 'BULLS 0  VISITORS 0'}
COURT2 = {'type': 'stadium', 'score': 'ROOKIE 28 PTS'}
COLLEGE = {'type': 'stadium', 'score': 'NORTH CAROLINA'}
DRAFT = {'type': 'newsroom', 'screen': '1984 DRAFT', 'sign': 'SPORTS NEWS'}
NEWS = {'type': 'newsroom', 'screen': '$100 MILLION', 'sign': 'SPORTS NEWS'}
SHOP = {'type': 'supermarket', 'sign': 'SHOE SHOP', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [2.8, -1.4], 's': 1.2}]}
SHOP2 = {'type': 'supermarket', 'sign': 'SOLD OUT', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [2.8, -1.4], 's': 1.2}]}
CONV = {'type': 'boardroom', 'sign': 'CONVERSE', 'screen': 'MAGIC + BIRD'}
CONV2 = {'type': 'boardroom', 'sign': 'CONVERSE', 'screen': 'NO THANKS'}
ADI = {'type': 'boardroom', 'sign': 'ADIDAS', 'screen': 'BIG MESS'}
ADI2 = {'type': 'boardroom', 'sign': 'ADIDAS', 'screen': 'NO OWN SHOE'}
NIKE = {'type': 'boardroom', 'sign': 'NIKE', 'screen': 'RUNNING SHOES'}
NIKE2 = {'type': 'boardroom', 'sign': 'NIKE', 'screen': 'HIGHLIGHTS'}
NIKE3 = {'type': 'boardroom', 'sign': 'NIKE', 'screen': 'AIR JORDAN'}
NIKE4 = {'type': 'boardroom', 'sign': 'NIKE', 'screen': 'GOAL: $3 MILLION'}
NIKE5 = {'type': 'boardroom', 'sign': 'NIKE', 'screen': 'SOLD: $100M+'}
LEAGUE = {'type': 'boardroom', 'sign': 'THE LEAGUE', 'screen': 'MOSTLY WHITE'}
LEAGUE2 = {'type': 'boardroom', 'sign': 'THE LEAGUE', 'screen': 'FINE!'}
HOME = {'type': 'living', 'tv': False, 'wall': '#f1e6d2', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}
AIRPORT = {'type': 'airport', 'dest': 'OREGON'}
OFFICE = {'type': 'lab', 'board': 'AGENT', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'cardboardBox', 'at': [3.0, -1.2]}]}
TOWN = {'type': 'town', 'sign': 'SHOE STORE'}
MUSEUM = {'type': 'museum', 'sign': 'HALL OF FAME', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
LINE = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [-2.8, -1.4]}, {'type': 'cardboardBox', 'at': [2.8, -1.4]}]}
CAST = {
 'mj': {'preset': 'basketball1', 'skin': '#7a4e32', 'hair': '#1a1410', 'hairStyle': 'bald', 'shirt': '#d8232a', 'stripe': '#1d1d24', 'pants': '#d8232a', 'number': '23'},
 'mjc': {'preset': 'basketball1', 'skin': '#7a4e32', 'hair': '#1a1410', 'hairStyle': 'bald', 'shirt': '#7bafd4', 'stripe': '#ffffff', 'pants': '#7bafd4', 'number': '23'},
 'mjs': {'preset': 'basketball1', 'skin': '#7a4e32', 'hair': '#1a1410', 'hairStyle': 'bald', 'outfit': None, 'shirt': '#e9e9ef', 'jacket': '#2f4f7a', 'tie': '#ffd23f'},
 'falk': {'preset': 'lawyer1', 'skin': '#f2c4a0', 'hair': '#5a3b22', 'hairStyle': 'slick', 'beard': False, 'jacket': '#2f4f7a', 'tie': '#ffd23f'},
 'mom': {'preset': 'teacher2'},
 'dad': {'preset': 'grandpa1', 'vest': '#4a6a8a'},
 'coach': {'preset': 'coach1', 'skin': '#f2c4a0', 'shirt': '#7bafd4', 'hat': {'type': 'cap', 'color': '#7bafd4'}},
 'conv': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#4a3320', 'jacket': '#1d3f8f', 'tie': '#e9e9ef', 'beard': False, 'mustache': True},
 'conv2': {'preset': 'clerk2', 'skin': '#e8b894', 'shirt': '#e9e9ef', 'tie': '#1d3f8f'},
 'adi': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#1d1d24', 'tie': '#e9e9ef', 'beard': False, 'mustache': False},
 'adi2': {'preset': 'lawyer1', 'skin': '#f2c4a0', 'hair': '#3a2a1a', 'hairStyle': 'slick', 'beard': False, 'jacket': '#4a4a58', 'tie': '#1d1d24'},
 'knight': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#e9e9ef', 'hairStyle': 'slick', 'beard': False, 'jacket': '#2b9d5a', 'tie': '#ffd23f', 'mustache': False},
 'stras': {'preset': 'clerk1', 'skin': '#e8b894', 'hair': '#2a1d12', 'shirt': '#ff8a3d', 'vest': '#1d1d24'},
 'nike2': {'preset': 'founder1', 'skin': '#d9a37e', 'hair': '#4a3320', 'hairStyle': 'swoop', 'beard': False, 'glasses': False, 'mustache': False, 'lashes': False, 'earrings': False},
 'boss': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#6a6a76', 'hairStyle': 'slick', 'jacket': '#3a3a48', 'tie': '#c8352b', 'beard': False, 'mustache': False},
 'boss2': {'preset': 'lawyer1', 'skin': '#e8b894', 'hair': '#5a3b22', 'hairStyle': 'slick', 'beard': False, 'jacket': '#5a5a68', 'tie': '#2b9d5a'},
 'anchor': {'preset': 'reporter1', 'jacket': '#6b4de6'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#3b8de6'},
 'clerk': {'preset': 'clerk2', 'skin': '#d9a37e', 'shirt': '#3b8de6'},
 'fan': {'preset': 'student2', 'shirt': '#2fd6a3'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}
CAST['mjs'].pop('outfit', None)

# ================= HOOK
beat('hook', COURT, "They banned his shoes. So the whole world wanted a pair.",
  [('mj', -1.4, 0.4, ['present', 'cheer', 'point', 'dance'], {'prop': SH}), ('boss', 1.4, 0.6, ['angry', 'cross', 'facepalm'], {'face': -1})],
  card={'big': 'BANNED SHOES', 'at': 0, 'color': 'berry'}, fx='shake')
beat('hook', COURT, "A basketball star walked onto the court in red and black sneakers. And the league said, nope. Those are not allowed.",
  [('mj', -1.4, 0.4, ['dance', 'present', 'shrug', 'point'], {'prop': SH, 'enter': [-6, 0.4]}), ('boss', 1.4, 0.6, ['idle', 'angry', 'slam'], {'face': -1, 'enter': [6, 0.6]})],
  card={'big': 'NOT ALLOWED!', 'at': 'nope', 'color': 'berry'})
beat('hook', NIKE3, "And here's the funny part. The star did not even want to sign with the shoe company in the first place.",
  [('mjs', -4.6, -3.4, ['cross', 'shake', 'shrug', 'think'], {}), ('knight', -2.8, -2.6, ['talk', 'present', 'point', 'laugh'], {'face': -1, 'prop': SH})],
  card={'big': 'HE SAID NO', 'sub': 'AT FIRST', 'at': 'star', 'color': 'sky'})
beat('hook', LINE, "This is the true story of Michael Jordan, and the sneaker called Air Jordan.",
  [('kid', -1.0, 0.0, ['cheer', 'present', 'dance', 'cheer'], {'prop': SH}), ('kid2', 1.4, 0.0, ['excited', 'clap', 'cheer'], {'prop': SH})],
  card={'big': 'AIR JORDAN', 'sub': 'TRUE STORY', 'at': 'Michael', 'color': 'sky'})

# ================= SETUP
beat('setup', SHOP, "Let's start with a question. How do you sell a pair of sneakers? Easy. You get the best basketball player in the world to wear them.",
  [('clerk', -1.4, -0.4, ['present', 'point', 'talk', 'wink'], {'prop': SH}), ('kid', 1.2, -0.4, ['idle', 'think', 'excited', 'cheer'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'HOW TO SELL SNEAKERS', 'at': 'question', 'color': 'mint'})
beat('setup', SHOP, "Here is how it works. Companies pay famous players a lot of money to wear their shoes. It's called an endorsement. It's like paying the coolest kid in school to carry your backpack.",
  [('clerk', -1.4, -0.4, ['talk', 'point', 'count', 'wink'], {'prop': 'money'}), ('kid', 1.2, -0.4, ['idle', 'laugh', 'point', 'cheer'], {'face': -1, 'prop': 'bag'})],
  card={'big': 'ENDORSEMENT', 'sub': 'PAID TO WEAR THE BRAND', 'at': 'endorsement', 'color': 'mint'})
beat('setup', CONV, "Back in nineteen eighty-four, the big name in basketball shoes was Converse. Two of the biggest stars, Magic Johnson and Larry Bird, wore them.",
  [('conv', -4.6, -3.4, ['proud', 'present', 'cheer', 'point'], {'prop': 'shoe:#1d3f8f'}), ('conv2', -2.8, -2.6, ['clap', 'thumbs', 'cheer'], {'face': -1})],
  card={'big': 'CONVERSE', 'sub': 'MAGIC + BIRD WEAR THEM', 'at': 'Converse', 'color': 'sky'})
beat('setup', NIKE, "Then there was Nike. Nike was great at running shoes. But basketball? Not really. In early nineteen eighty-four, Nike even had its first quarter where it lost money. A quarter is just three months.",
  [('knight', -4.6, -3.4, ['sad', 'think', 'facepalm', 'nervous'], {'prop': 'paper'}), ('stras', -2.8, -2.6, ['nervous', 'count', 'sad'], {'face': -1, 'prop': 'money'})],
  card={'big': 'FIRST LOSS', 'sub': 'NIKE, 1984', 'at': 'lost', 'color': 'berry'})
beat('setup', NIKE, "So the Nike bosses had a bold idea. Pick one young star, and build a whole shoe around him. But who?",
  [('knight', -4.6, -3.4, ['think', 'point', 'pitch', 'excited'], {'prop': 'paper'}), ('stras', -2.8, -2.6, ['confused', 'think', 'shrug', 'wink'], {'face': -1})],
  card={'big': 'ONE STAR, ONE SHOE', 'at': 'bold', 'color': 'sky'})
beat('setup', COLLEGE, "Meanwhile, a young man from North Carolina was lighting up the court. His name was Michael Jordan. He played for the University of North Carolina.",
  [('mjc', -1.4, 0.4, ['dance', 'cheer', 'present', 'point'], {'prop': 'ball', 'enter': [-6, 0.4]}), ('fan', 1.4, 0.6, ['clap', 'cheer', 'dance'], {'face': -1, 'enter': [6, 0.6]})],
  card={'big': 'MICHAEL JORDAN', 'sub': 'UNIVERSITY OF NORTH CAROLINA', 'at': 'Michael', 'color': 'lemon'})
beat('setup', COLLEGE, "As a freshman in nineteen eighty-two, he hit a shot in the last seconds that won North Carolina the national championship. And in the summer of nineteen eighty-four, he won Olympic gold in Los Angeles.",
  [('mjc', -1.4, 0.4, ['cheer', 'present', 'dance', 'proud'], {'prop': 'trophy'}), ('fan', 1.4, 0.6, ['clap', 'cheer', 'dance'], {'face': -1})],
  card={'big': 'OLYMPIC GOLD', 'sub': 'LOS ANGELES 1984', 'at': 'Olympic', 'color': 'lemon'})
beat('setup', COLLEGE, "At college he wore Converse shoes. But not because he picked them. His coach was paid about ten thousand dollars a year to make the whole team wear that brand.",
  [('coach', -1.4, 0.4, ['talk', 'present', 'point', 'count'], {'prop': 'money'}), ('mjc', 1.4, 0.6, ['idle', 'shrug', 'think'], {'face': -1, 'prop': 'shoe:#1d3f8f'})],
  card={'big': 'COACH GOT $10,000', 'sub': 'TO PICK THE SHOES', 'at': 'coach', 'color': 'lemon'})
beat('setup', DRAFT, "Then came the draft in nineteen eighty-four. That's the day pro teams pick the best young players. The Chicago Bulls picked Jordan third. Two other players went before him. Oops.",
  [('anchor', 0.7, -0.5, ['talk', 'point', 'present', 'shrug'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'PICKED 3RD', 'sub': 'CHICAGO BULLS', 'at': 'third', 'color': 'sky'})
beat('setup', OFFICE, "Now every shoe company on Earth wanted him. The man in charge of making deals for Jordan was his agent. An agent is a person who negotiates for a player. His name was David Falk.",
  [('falk', -1.4, -0.4, ['talk', 'point', 'present', 'wink'], {'prop': 'briefcase'}), ('mjs', 1.2, -0.4, ['idle', 'think', 'wave'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'AGENT: DAVID FALK', 'sub': 'DEALS FOR JORDAN', 'at': 'agent', 'color': 'mint'})
beat('setup', OFFICE, "Imagine being twenty-one years old, with giant companies begging you to sign. Most people would be thrilled. Jordan was just very, very picky.",
  [('mjs', -1.4, -0.4, ['think', 'cross', 'smug', 'wink'], {}), ('falk', 1.2, -0.4, ['facepalm', 'shrug', 'laugh'], {'face': -1, 'prop': 'phone'})],
  card={'big': 'AGE 21', 'sub': 'VERY PICKY', 'at': 'twenty-one', 'color': 'sky'})
beat('setup', ADI, "But Jordan had a dream. He did not dream of Nike. He dreamed of Adidas, the famous three-stripe shoe company from Germany.",
  [('mjs', -4.6, -3.4, ['excited', 'wave', 'present', 'cheer'], {'prop': 'shoe:#e9e9ef'}), ('adi', -2.8, -2.6, ['idle', 'wave', 'think'], {'face': -1})],
  card={'big': 'HIS DREAM: ADIDAS', 'at': 'dream', 'color': 'sky'})

# ================= MOCK / NO
beat('mock', ADI, "There was just one problem. Adidas was a big mess at that time. The founder had died a few years earlier, and the family and managers kept arguing about who was in charge.",
  [('adi', -4.6, -3.4, ['angry', 'point', 'slam', 'facepalm'], {'prop': 'paper'}), ('adi2', -2.8, -2.6, ['angry', 'cross', 'shout', 'cross'], {'face': -1})],
  card={'big': 'ADIDAS = BIG MESS', 'at': 'mess', 'color': 'berry'})
beat('mock', ADI2, "And Adidas could not give Jordan the one thing he wanted most. A shoe with his own name on it.",
  [('adi', -4.6, -3.4, ['shrug', 'cross', 'wave', 'cross'], {'prop': 'paper'}), ('mjs', -2.8, -2.6, ['pitch', 'sad', 'shrug'], {'face': -1})],
  card={'big': 'NO SHOE OF HIS OWN', 'at': 'name', 'color': 'berry'})
beat('mock', CONV, "Next stop, Converse, the shoes he already wore. Jordan later said they didn't think a rookie could ever become bigger than Magic Johnson and Larry Bird. A rookie is a brand new player.",
  [('conv', -4.6, -3.4, ['laugh', 'smug', 'cross', 'laugh'], {'prop': 'shoe:#1d3f8f'}), ('mjs', -2.8, -2.6, ['pitch', 'sad', 'confused'], {'face': -1})],
  card={'big': '"JUST A ROOKIE"', 'at': 'rookie', 'color': 'berry'})
beat('mock', CONV2, "So Converse said, thanks but no thanks. You'll get a shoe, like everybody else's. Jordan walked out and shrugged.",
  [('conv', -4.6, -3.4, ['cross', 'shake', 'wave', 'smug'], {'prop': 'paper'}), ('mjs', -2.8, -2.6, ['sad', 'shrug', 'think'], {'face': -1})],
  card={'big': 'LIKE EVERYBODY ELSE', 'at': 'thanks', 'color': 'berry'})
beat('mock', OFFICE, "Two dream companies, two shrugs. Which left a third company, a smaller one from Oregon. The agent loved it. The star did not.",
  [('falk', -1.4, -0.4, ['excited', 'pitch', 'point', 'wink'], {'prop': 'shoe:#2b9d5a'}), ('mjs', 1.2, -0.4, ['cross', 'shake', 'shrug', 'bored'], {'face': -1})],
  card={'big': 'THIRD OPTION: NIKE', 'at': 'third', 'color': 'sky'})

# ================= ESC 1 : getting Jordan on the plane
beat('esc1', OFFICE, "Jordan didn't even want to visit Nike. Falk said later he couldn't get him on the plane. So he did what any smart agent would do. He called Jordan's parents.",
  [('falk', -1.4, -0.4, ['facepalm', 'phone', 'point', 'wink'], {'prop': 'phone'}), ('mjs', 1.2, -0.4, ['cross', 'shake', 'bored', 'idle'], {'face': -1})],
  card={'big': 'WON\'T GET ON THE PLANE', 'at': 'plane', 'color': 'lemon'})
beat('esc1', HOME, "His mother told him, you're going to go and listen. You may not like it, but you are going to listen.",
  [('mom', -1.4, -3.6, ['angry', 'point', 'hips', 'point'], {'prop': 'phone'}), ('mjs', 0.8, -3.6, ['sad', 'nod', 'shrug'], {'face': -1})],
  card={'big': '"YOU\'RE GOING TO LISTEN"', 'sub': 'MOM', 'at': 'listen', 'color': 'mint'})
beat('esc1', HOME, "His father agreed. And moms are always right. So Michael packed a bag and flew to Beaverton, Oregon.",
  [('dad', -1.4, -3.6, ['talk', 'thumbs', 'cheer', 'wave'], {'prop': 'coffee'}), ('mjs', 0.8, -3.6, ['think', 'wave', 'present', 'nervous'], {'face': -1, 'prop': 'bag'})],
  card={'big': 'OFF TO OREGON', 'at': 'Beaverton', 'color': 'sky'})
beat('esc1', AIRPORT, "Off he went, grumbling the whole way. Probably.",
  [('mjs', -1.4, -0.4, ['bored', 'nervous', 'wave', 'think'], {'prop': 'bag', 'enter': [-6, -0.4]}), ('falk', 1.2, -0.4, ['talk', 'point', 'wave', 'laugh'], {'face': -1, 'prop': 'briefcase', 'enter': [6, -0.4]})],
  card={'big': 'FLIGHT TO NIKE', 'at': 'grumbling', 'color': 'sky'})
beat('esc1', NIKE, "Nike needed a hit, and fast. Remember the quarter where it lost money? One star could turn it all around. So the pitch had to be perfect.",
  [('knight', -4.6, -3.4, ['think', 'point', 'pitch', 'nervous'], {'prop': 'paper'}), ('stras', -2.8, -2.6, ['nervous', 'count', 'excited', 'cheer'], {'face': -1, 'prop': 'laptop'})],
  card={'big': 'NIKE NEEDS A HIT', 'at': 'hit', 'color': 'berry'})
beat('esc1', NIKE2, "At Nike, they pulled out all the stops. First, a video of Jordan's best plays, set to a pop song called Jump.",
  [('stras', -4.6, -3.4, ['present', 'cheer', 'dance', 'clap'], {'prop': 'clapper'}), ('mjs', -2.8, -2.6, ['idle', 'surprised', 'smile', 'laugh'], {'face': -1})],
  card={'big': 'HIGHLIGHT VIDEO', 'sub': 'SET TO "JUMP"', 'at': 'video', 'color': 'lemon'})
beat('esc1', NIKE2, "Then a Nike boss named Rob Strasser handed him two tiny toy Mercedes cars. Just because.",
  [('stras', -4.6, -3.4, ['present', 'wink', 'pitch', 'cheer'], {'prop': 'minirocket'}), ('mjs', -2.8, -2.6, ['surprised', 'laugh', 'clap'], {'face': -1})],
  card={'big': '2 TOY MERCEDES', 'at': 'Mercedes', 'color': 'lemon'})
beat('esc1', NIKE3, "And then the big boss himself, Phil Knight, walked in. The message was simple. We won't make you just another shoe. We will make your own.",
  [('knight', -4.6, -3.4, ['wave', 'talk', 'present', 'proud'], {'prop': SH, 'enter': [-9, -3.4]}), ('mjs', -2.8, -2.6, ['think', 'surprised', 'thumbs'], {'face': -1})],
  card={'big': 'YOUR OWN SHOE', 'sub': 'PHIL KNIGHT', 'at': 'simple', 'color': 'mint'})
beat('esc1', NIKE3, "Nike made the biggest offer of all. Hundreds of thousands of dollars every year, and a signature shoe. Jordan's father said what everyone was thinking. You'd have to be a fool to say no.",
  [('knight', -4.6, -3.4, ['pitch', 'present', 'point', 'cheer'], {'prop': 'cheque:$$$'}), ('mjs', -2.8, -2.6, ['think', 'nod', 'excited', 'cheer'], {'face': -1})],
  card={'big': 'BIGGEST OFFER', 'sub': 'PLUS HIS OWN SHOE', 'at': 'biggest', 'color': 'lemon'})
beat('esc1', NIKE3, "So Jordan said yes. His agent even came up with the name for the shoe. Air Jordan.",
  [('mjs', -4.6, -3.4, ['wave', 'write', 'cheer', 'proud'], {'prop': 'contract'}), ('falk', -2.8, -2.6, ['wink', 'proud', 'thumbs', 'cheer'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'AIR JORDAN', 'sub': 'THE NAME', 'at': 'name', 'color': 'sky'})
beat('esc1', NIKE3, "And why Air? Nike's shoes had little pockets of air inside the sole, to cushion every jump. Air Jordan was the shoe for flying.",
  [('knight', -4.6, -3.4, ['talk', 'present', 'point', 'wink'], {'prop': SH}), ('mjs', -2.8, -2.6, ['think', 'smile', 'excited', 'cheer'], {'face': -1})],
  card={'big': 'AIR = CUSHION', 'sub': 'AIR BUBBLES IN THE SOLE', 'at': 'cushion', 'color': 'sky'})
beat('esc1', NIKE4, "Nike was still nervous, though. The company hoped to sell about three million dollars of Air Jordans in the first few years. Three million. Remember that number.",
  [('knight', -4.6, -3.4, ['nervous', 'count', 'think', 'shrug'], {'prop': 'money'}), ('stras', -2.8, -2.6, ['nervous', 'sad', 'count'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'GOAL: $3 MILLION', 'sub': 'REMEMBER THIS NUMBER', 'at': 'nervous', 'color': 'berry'}, level=1)
beat('esc1', NIKE4, "Nike even added an escape clause. If Jordan did not turn into a star in his first three years, Nike could end the deal two years early. Spoiler alert, that did not happen.",
  [('knight', -4.6, -3.4, ['present', 'point', 'laugh', 'facepalm'], {'prop': 'contract'}), ('stras', -2.8, -2.6, ['laugh', 'shrug', 'clap'], {'face': -1})],
  card={'big': 'ESCAPE CLAUSE', 'sub': 'NEVER USED', 'at': 'clause', 'color': 'berry'}, level=1)

# ================= ESC 2 : the ban
beat('esc2', COURT2, "Then came his first season. And what a season. Jordan scored more than twenty-eight points a game, and he was named Rookie of the Year.",
  [('mj', -1.4, 0.4, ['dance', 'cheer', 'point', 'present'], {'prop': 'ball'}), ('fan', 1.4, 0.6, ['clap', 'cheer', 'dance'], {'face': -1, 'enter': [6, 0.6]})],
  card={'big': '28.2 PTS A GAME', 'sub': 'ROOKIE OF THE YEAR', 'at': 'twenty', 'color': 'lemon'}, level=2, fx='shake')
beat('esc2', COURT2, "He played all eighty-two games in his first season. And fans came out in crowds, just to watch him fly through the air.",
  [('mj', -1.4, 0.4, ['cheer', 'jump', 'dance', 'present'], {'prop': 'ball'}), ('fan', 1.4, 0.6, ['clap', 'cheer', 'dance'], {'face': -1})],
  card={'big': 'ALL 82 GAMES', 'at': 'eighty-two', 'color': 'lemon'}, level=2)
beat('esc2', COURT, "But there was a problem, and it was on his feet. His shoes were black and red. And the league had a rule about sneakers.",
  [('mj', -1.4, 0.4, ['present', 'point', 'wink', 'dance'], {'prop': SHB}), ('boss', 1.4, 0.6, ['angry', 'point', 'cross'], {'face': -1})],
  card={'big': 'BLACK + RED SHOES', 'at': 'problem', 'color': 'berry'}, level=2)
beat('esc2', LEAGUE, "The rule said shoes had to be mostly white, and match the team. Black and red? Nope.",
  [('boss', -4.6, -3.4, ['talk', 'point', 'slam', 'cross'], {'prop': 'paper'}), ('boss2', -2.8, -2.6, ['nervous', 'shrug', 'nod', 'cross'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'RULE: MOSTLY WHITE', 'at': 'white', 'color': 'berry'}, level=2)
beat('esc2', LEAGUE, "The league wanted every player to look alike, kind of like a school uniform. And Jordan's shoes stood out like a neon sign.",
  [('boss', -4.6, -3.4, ['talk', 'point', 'cross', 'angry'], {'prop': SHB}), ('boss2', -2.8, -2.6, ['nervous', 'nod', 'shrug'], {'face': -1})],
  card={'big': 'LIKE A NEON SIGN', 'at': 'neon', 'color': 'berry'}, level=2)
beat('esc2', LEAGUE, "So the league sent Nike a letter. Those shoes break the rules. And every time Jordan wears them, there will be a fine.",
  [('boss', -4.6, -3.4, ['write', 'present', 'point', 'slam'], {'prop': 'paper'}), ('knight', -2.8, -2.6, ['surprised', 'shrug', 'think'], {'face': -1})],
  card={'big': 'A FINE FOR EVERY GAME', 'at': 'letter', 'color': 'berry'}, level=2)
beat('esc2', LEAGUE2, "The story says it was five thousand dollars every game. Nobody agrees on the exact number. But everybody agrees on what Nike did next.",
  [('boss', -4.6, -3.4, ['point', 'count', 'cross', 'smug'], {'prop': 'money'}), ('knight', -2.8, -2.6, ['think', 'smug', 'laugh'], {'face': -1})],
  card={'big': '$5,000 A GAME?', 'sub': 'THE POPULAR STORY', 'at': 'five', 'color': 'lemon'}, level=2)
beat('esc2', LEAGUE2, "The league boss was in a tough spot, though. Banning a hero's shoes makes you the bad guy in the story. And nobody likes the bad guy.",
  [('boss', -4.6, -3.4, ['sad', 'think', 'facepalm', 'nervous'], {'prop': 'paper'}), ('boss2', -2.8, -2.6, ['shrug', 'sad', 'cross'], {'face': -1})],
  card={'big': 'THE BAD GUY?', 'at': 'villain' if False else 'guy', 'color': 'berry'}, level=2)
beat('esc2', COURT, "And Jordan? He kept wearing them anyway, game after game. Every time he did, the fans pointed at his feet.",
  [('mj', -1.4, 0.4, ['dance', 'present', 'wink', 'cheer'], {'prop': SHB}), ('fan', 1.4, 0.6, ['point', 'laugh', 'cheer'], {'face': -1})],
  card={'big': 'HE KEPT WEARING THEM', 'at': 'anyway', 'color': 'sky'}, level=2)
beat('esc2', NIKE3, "Nike paid. Gladly. A Nike boss basically said, great, send us the bill. They were happy to pay for the world's best advertising.",
  [('stras', -4.6, -3.4, ['laugh', 'count', 'cheer', 'clap'], {'prop': 'money'}), ('knight', -2.8, -2.6, ['laugh', 'cheer', 'thumbs', 'dance'], {'face': -1, 'prop': 'cheque:PAID'})],
  card={'big': 'NIKE PAID THE FINE', 'at': 'Gladly', 'color': 'mint'}, level=2)
beat('esc2', NIKE3, "Then Nike made a TV ad about it. It showed the shoes with a big black bar over them. And a voice said, the league threw them out of the game. Fortunately, the league can't stop you from wearing them.",
  [('knight', -4.6, -3.4, ['present', 'point', 'wink', 'cheer'], {'prop': SHB}), ('stras', -2.8, -2.6, ['clap', 'laugh', 'dance'], {'face': -1, 'prop': 'clapper'})],
  card={'big': '"THEY CAN\'T STOP YOU"', 'sub': 'THE BANNED AD', 'at': 'Fortunately', 'color': 'sky'}, level=2)
beat('esc2', LINE, "Suddenly, every kid in America wanted the forbidden shoes. And a forbidden shoe is the best kind of shoe.",
  [('kid', -1.4, 0.0, ['excited', 'point', 'jump', 'cheer'], {'prop': SHB}), ('kid2', 1.4, 0.0, ['cheer', 'present', 'dance'], {'face': -1, 'prop': SH})],
  card={'big': 'FORBIDDEN = COOL', 'at': 'forbidden', 'color': 'lemon'}, level=2)
beat('esc2', NIKE3, "Years later, Nike's Sonny Vaccaro said it best. I knew we were onto something huge when the league boss wouldn't let him wear the shoes.",
  [('stras', -4.6, -3.4, ['talk', 'point', 'proud', 'cheer'], {'prop': 'mic'}), ('knight', -2.8, -2.6, ['nod', 'thumbs', 'proud'], {'face': -1})],
  card={'big': '"ONTO SOMETHING HUGE"', 'at': 'huge', 'color': 'mint'}, level=2)
beat('esc2', COURT2, "In February nineteen eighty-five, Jordan wore the shoes at the Slam Dunk Contest. He finished second. But everybody still remembers the shoes.",
  [('mj', -1.4, 0.4, ['dance', 'jump', 'cheer', 'present'], {'prop': 'trophy'}), ('fan', 1.4, 0.6, ['clap', 'cheer', 'dance'], {'face': -1})],
  card={'big': 'SLAM DUNK CONTEST', 'sub': 'FEBRUARY 1985', 'at': 'February', 'color': 'lemon'}, level=2)

# ================= ESC 3 : the sales
beat('esc3', SHOP, "In the spring of nineteen eighty-five, the Air Jordan finally came to stores. The price was sixty-five dollars.",
  [('clerk', -1.4, -0.4, ['present', 'point', 'wave', 'cheer'], {'prop': SHB, 'enter': [-6, -0.4]}), ('kid', 1.2, -0.4, ['excited', 'count', 'cheer', 'jump'], {'face': -1, 'prop': 'money', 'enter': [6, -0.4]})],
  card={'big': '$65', 'sub': 'SPRING 1985', 'at': 'price', 'color': 'lemon'}, level=3)
beat('esc3', TOWN, "Kids lined up. Parents lined up. Shelves were empty before lunch. And remember Nike's goal of three million dollars?",
  [('kid', -1.6, -1.2, ['excited', 'dance', 'cheer', 'point'], {'prop': 'money'}), ('fan', 0.4, -1.2, ['cheer', 'jump', 'wave'], {'face': -1, 'prop': 'money', 'enter': [5, -1.2]})],
  card={'big': 'EMPTY SHELVES', 'at': 'lined', 'color': 'lemon'}, level=3)
beat('esc3', SHOP2, "By May, they had already sold seventy million dollars of shoes. Seventy million. In a few months.",
  [('clerk', -1.4, -0.4, ['shock', 'count', 'cheer', 'dance'], {'prop': 'money'}), ('kid', 1.2, -0.4, ['surprised', 'clap', 'cheer'], {'face': -1, 'prop': SHB})],
  card={'big': '$70 MILLION', 'sub': 'BY MAY', 'at': 'seventy', 'color': 'mint'}, level=3, fx='shake')
beat('esc3', NIKE5, "By the end of the year, Nike had sold more than one hundred million dollars of Air Jordans. The plan was three million. They sold more than thirty times that.",
  [('knight', -4.6, -3.4, ['cheer', 'dance', 'count', 'laugh'], {'prop': 'money'}), ('stras', -2.8, -2.6, ['clap', 'cheer', 'dance'], {'face': -1, 'prop': 'cheque:$100M'})],
  card={'big': '$100 MILLION +', 'sub': 'PLAN WAS $3 MILLION', 'at': 'hundred', 'color': 'mint'}, level=3, fx='shake')
beat('esc3', NIKE5, "And because Jordan got a small share of every pair sold, the shoe made him rich, too. A shoe he almost didn't want.",
  [('mjs', -4.6, -3.4, ['count', 'cheer', 'proud', 'laugh'], {'prop': 'money'}), ('knight', -2.8, -2.6, ['laugh', 'thumbs', 'clap'], {'face': -1})],
  card={'big': 'A SHARE OF EVERY PAIR', 'at': 'share', 'color': 'mint'}, level=3)
beat('esc3', NEWS, "News reporters went wild. A pair of sneakers had just become the biggest hit in basketball.",
  [('anchor', 0.7, -0.5, ['talk', 'point', 'present', 'cheer'], {'face': -1, 'prop': SHB})],
  card={'big': 'BIGGEST HIT IN BASKETBALL', 'at': 'reporters', 'color': 'sky'}, level=3)
beat('esc3', CONV2, "And at Converse? Somebody stared out the window, thinking about that rookie who would never be bigger than Magic and Bird.",
  [('conv', -4.6, -3.4, ['sad', 'think', 'facepalm', 'cry'], {'prop': 'shoe:#1d3f8f'}), ('conv2', -2.8, -2.6, ['sad', 'shrug', 'cry'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'OOPS.', 'at': 'window', 'color': 'berry'}, level=3)
beat('esc3', ADI, "And at Adidas, the managers were probably still arguing about who should answer the phone.",
  [('adi', -4.6, -3.4, ['angry', 'point', 'facepalm', 'shrug'], {'prop': 'phone'}), ('adi2', -2.8, -2.6, ['angry', 'cross', 'sad'], {'face': -1, 'prop': 'phone'})],
  card={'big': 'STILL ARGUING', 'at': 'arguing', 'color': 'berry'}, level=3)
beat('esc3', COURT2, "As for Jordan, he took the Chicago Bulls to the playoffs. Later, he won six championships. And the shoes grew right along with him.",
  [('mj', -1.4, 0.4, ['dance', 'cheer', 'present', 'point'], {'prop': 'trophy'}), ('fan', 1.4, 0.6, ['clap', 'cheer', 'dance'], {'face': -1})],
  card={'big': '6 CHAMPIONSHIPS', 'at': 'championships', 'color': 'lemon'}, level=3)

beat('esc3', TOWN, "Even today, new Air Jordans sell out in minutes. Kids who weren't even born when Jordan played still line up for them.",
  [('kid', -1.6, -1.2, ['excited', 'dance', 'cheer', 'point'], {'prop': SH}), ('kid2', 0.4, -1.2, ['cheer', 'jump', 'wave'], {'face': -1, 'prop': SHB, 'enter': [5, -1.2]})],
  card={'big': 'STILL SELLING OUT', 'at': 'minutes', 'color': 'lemon'}, level=3)
# ================= YOU SEE
beat('yousee', NIKE3, "You see, here's the secret. The league tried to stop the shoes. But the ban was the best advertisement money could not buy.",
  [('knight', -4.6, -3.4, ['wink', 'point', 'present', 'proud'], {'prop': SHB}), ('stras', -2.8, -2.6, ['laugh', 'clap', 'thumbs'], {'face': -1})],
  card={'big': 'THE BAN WAS THE AD', 'at': 'secret', 'color': 'sky'})
beat('yousee', NIKE3, "Nike gave the star a shoe of his own. And then it let the whole world see what the league was trying to hide.",
  [('knight', -4.6, -3.4, ['present', 'point', 'wink', 'cheer'], {'prop': SH}), ('mjs', -2.8, -2.6, ['proud', 'thumbs', 'cheer'], {'face': -1, 'prop': SHB})],
  card={'big': 'HIS OWN SHOE', 'at': 'whole', 'color': 'mint'})

beat('yousee', NIKE3, "Normally, companies spend millions on ads. Nike paid a few fines, made one TV spot, and the news did the rest.",
  [('knight', -4.6, -3.4, ['talk', 'count', 'point', 'laugh'], {'prop': 'money'}), ('stras', -2.8, -2.6, ['laugh', 'clap', 'cheer'], {'face': -1})],
  card={'big': 'ADS COST MILLIONS', 'sub': 'THE BAN WAS ALMOST FREE', 'at': 'millions', 'color': 'mint'})
# ================= PAYOFF
beat('payoff', NEWS, "Today the Jordan brand is a giant. In twenty twelve alone, it sold about two and a half billion dollars of shoes in U.S. stores.",
  [('anchor', 0.7, -0.5, ['talk', 'point', 'present', 'shock'], {'face': -1, 'prop': 'paper'})],
  card={'big': '$2.5 BILLION', 'sub': 'IN ONE YEAR', 'at': 'billion', 'color': 'mint'})
beat('payoff', NEWS, "In December twenty nineteen, it made its first billion-dollar quarter. A billion dollars, in just three months.",
  [('anchor', 0.7, -0.5, ['talk', 'point', 'shock', 'cheer'], {'face': -1, 'prop': 'money'})],
  card={'big': '$1 BILLION', 'sub': 'IN 3 MONTHS', 'at': 'billion-dollar', 'color': 'mint'})
beat('payoff', NIKE5, "Three companies. Adidas was too busy arguing. Converse thought a rookie would never be big. And Nike? Nike said, here's a shoe with your name on it.",
  [('knight', -4.6, -3.4, ['proud', 'present', 'cheer', 'dance'], {'prop': SH}), ('stras', -2.8, -2.6, ['clap', 'cheer', 'dance'], {'face': -1, 'prop': 'cheque:$$$'})],
  card={'big': 'SHOE WITH HIS NAME', 'at': 'Nike', 'color': 'sky'})
beat('payoff', SHOP, "To this day, the black and red shoes are known as the Banned ones. And people still stand in line to buy them.",
  [('clerk', -1.4, -0.4, ['present', 'point', 'wink', 'cheer'], {'prop': SHB}), ('kid', 1.2, -0.4, ['excited', 'cheer', 'jump', 'dance'], {'face': -1, 'prop': 'money', 'enter': [6, -0.4]})],
  card={'big': 'STILL CALLED "BANNED"', 'at': 'Banned', 'color': 'berry'})
beat('payoff', MUSEUM, "A rule meant to stop a pair of sneakers turned them into a legend. They banned his shoes. And the whole world wanted a pair.",
  [('mj', -1.0, -0.4, ['proud', 'present', 'cheer', 'dance'], {'prop': SH}), ('kid', 1.4, -0.4, ['clap', 'cheer', 'dance'], {'face': -1, 'prop': SHB, 'enter': [6, -0.4]})],
  card={'big': 'BANNED = LEGEND', 'sub': 'THE WHOLE WORLD WANTED A PAIR', 'at': 'legend', 'color': 'mint'}, fx='shake')
beat('outro', LINE, "Follow for more true stories like this.",
  [('mj', -1.6, 0.0, ['wave'], {'prop': SH}), ('kid', 0.0, 0.1, ['wave'], {'prop': SHB}), ('boss', 1.6, 0.2, ['facepalm'], {'face': -1})],
  cam={'shot': 'wide', 'on': ['mj', 'kid', 'boss'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'air_jordan_banned_shoes', 'long': True,
  'highlight': ['Jordan', 'Nike', 'Adidas', 'Converse', 'banned', 'shoes', 'million', 'billion', 'league', 'Air', 'rookie', 'fine'],
  'caps': [['nineteen eighty-four', '1984'], ['nineteen eighty-five', '1985'], ['twenty twelve', '2012'], ['twenty nineteen', '2019'], ['ten thousand dollars', '$10,000'], ['five thousand dollars', '$5,000'],
           ['sixty-five dollars', '$65'], ['seventy million dollars', '$70 million'], ['three million dollars', '$3 million'], ['three million', '3 million'], ['one hundred million dollars', '$100 million'],
           ['two and a half billion dollars', '$2.5 billion'], ['twenty-eight', '28'], ['thirty times', '30 times'], ['Seventy million', '70 million']],
  'cast': CAST,
  'thumb': {'top': 'THE BANNED SHOE', 'big': '$100 MILLION', 'pill': 'HE DID NOT EVEN WANT NIKE', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'boss', 'pose': 'angry', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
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
