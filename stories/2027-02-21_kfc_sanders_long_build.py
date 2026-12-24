# Generator for the 2027-02-21 long video (KFC / Colonel Sanders: the old man everybody said no to), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread A.
# python3 stories/2027-02-21_kfc_sanders_long_build.py <out.json>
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


def bb(part, loc, say, specs, card=None, **kw):
    cast = []
    for s in specs:
        id, at, poses = s[0], s[1], s[2]
        k = dict(s[3]) if len(s) > 3 else {}
        cast.append(c(id, at, poses, say, **k))
    b(part, loc, say, cast, card=card, **kw)

CK = 'chicken'
BUCKET = 'chicken:bucket'
COOKER = 'chicken:cooker'
# ---------------- locations
LOT = {'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [2.8, -1.4]}]}
STATION = {'type': 'town', 'sign': 'GAS STATION', 'golden': True}
CAFE = {'type': 'diner', 'props': [{'type': 'lampFloor', 'at': [-5.0, -5.0]}]}
CAFE2 = {'type': 'diner', 'props': [{'type': 'cardboardBox', 'at': [3.4, -1.4]}]}
STREET = {'type': 'town', 'sign': 'CHICKEN?'}
STREET2 = {'type': 'town', 'sign': 'NO THANKS'}
DESERT = {'type': 'desert'}
BOARD = {'type': 'boardroom', 'sign': 'KENTUCKY FRIED', 'screen': '$2 MILLION'}
BOARD2 = {'type': 'boardroom', 'sign': 'KENTUCKY FRIED', 'screen': '600 SHOPS'}
NEWS = {'type': 'newsroom', 'screen': '20,000\nRESTAURANTS', 'sign': 'FOOD NEWS'}
COURT = {'type': 'courtroom'}
RIVER = {'type': 'harbour', 'shipCol': '#2f6fd8'}
STADIUM = {'type': 'stadium', 'score': 'TIGERS 1985'}
MUSEUM = {'type': 'museum', 'sign': 'HISTORY MUSEUM'}
SCHOOL = {'type': 'school', 'board': 'STORY TIME'}
PARK = {'type': 'park'}
RAIL = {'type': 'station', 'trainCol': '#8a4a2f'}
HARBOUR2 = {'type': 'harbour', 'shipCol': '#d8302a'}
SLC = {'type': 'diner', 'props': [{'type': 'cardboardBox', 'at': [-3.0, -1.4]}]}
LIVING = {'type': 'living', 'tv': False, 'wall': '#d9e4f5', 'props': [{'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}

CAST = {
 'sanders': {'preset': 'grandpa1', 'skin': '#f0c8a8', 'hair': '#f2f2f2', 'hairStyle': 'bald', 'beard': True, 'mustache': True, 'glasses': True, 'jacket': '#f6f6f2', 'shirt': '#ffffff', 'tie': '#1d1d24', 'pants': '#f6f6f2', 'hat': None, 'earrings': False, 'lashes': False},
 'harman': {'preset': 'chef1', 'skin': '#f2c4a0', 'hair': '#4a3320', 'hairStyle': 'slick', 'shirt': '#ffffff', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'owner1': {'preset': 'waiter1', 'skin': '#d9a37e', 'hair': '#1d1d24', 'hairStyle': 'swoop', 'shirt': '#e8453c', 'beard': False, 'earrings': False, 'lashes': False},
 'owner2': {'preset': 'chef2', 'skin': '#f5d0b0', 'hair': '#8a6a3a', 'hairStyle': 'curly', 'shirt': '#2b9d5a', 'earrings': False, 'lashes': False},
 'owner3': {'preset': 'clerk1', 'skin': '#e8b894', 'shirt': '#e9e9ef', 'tie': '#6b4de6', 'mustache': True},
 'brown': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#6b4630', 'hairStyle': 'swoop', 'jacket': '#2b5fb8', 'tie': '#ffd23f', 'mustache': False, 'beard': False},
 'massey': {'preset': 'lawyer1', 'skin': '#f2c4a0', 'jacket': '#4a4a58', 'tie': '#e8453c'},
 'gov': {'preset': 'king1', 'skin': '#f2c4a0', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'beard': False, 'mustache': True, 'crown': None},
 'hines': {'preset': 'reporter2', 'skin': '#f2c4a0', 'jacket': '#8a5a32', 'earrings': False, 'lashes': False},
 'driver': {'preset': 'delivery2', 'skin': '#d9a37e', 'shirt': '#3b8de6', 'earrings': False, 'lashes': False},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#3b8de6'},
 'fan': {'preset': 'soccer1', 'skin': '#e8b894', 'shirt': '#ffd23f'},
 'fan2': {'preset': 'soccer2', 'skin': '#e8b894', 'shirt': '#1d1d24'},
 'boss2': {'preset': 'ceo2', 'skin': '#d9a37e', 'jacket': '#2b9d5a', 'tie': '#ffffff', 'lashes': False, 'earrings': False},
 'curator': {'preset': 'teacher1', 'skin': '#f0c8a8'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
bb('hook', STREET, "At age sixty-five, a broke old man in a white suit cooked chicken in the back of restaurants.",
   [('sanders', [-1.2, 0.0], ['present', 'pitch', 'point', 'cheer'], dict(prop=CK))],
   card={'big': 'AGE 65, BROKE', 'sub': 'WHITE SUIT, NO MONEY', 'at': 0, 'color': 'lemon'}, fx='shake')
bb('hook', STREET2, "He owned a secret recipe and a hundred-dollar check. And, the legend says, nearly everyone told him no.",
   [('sanders', [-1.4, 0.0], ['present', 'sad', 'shrug', 'determined'], dict(prop=COOKER)),
    ('owner1', [1.4, 0.0], ['cross', 'laugh', 'point'], dict(face=-1, enter=[6, 0.0]))],
   card={'big': 'NO. NO. NO.', 'sub': 'SAYS THE LEGEND', 'at': 'legend', 'color': 'berry'})
bb('hook', NEWS, "Today, his smiling face hangs over about twenty thousand restaurants around the world.",
   [('anchor', [0.7, -0.5], ['talk', 'present', 'point', 'shock'], dict(prop=BUCKET, face=-1))],
   card={'big': '~20,000 RESTAURANTS', 'at': 'twenty', 'color': 'mint'})
bb('hook', LOT, "This is the true story of Colonel Sanders. And he was not even a real colonel.",
   [('sanders', [-0.8, 0.0], ['proud', 'wink', 'present', 'cheer'], dict(prop=BUCKET)), ('kid', [1.4, 0.0], ['excited', 'cheer', 'dance'], dict(face=-1, prop=CK))],
   card={'big': 'COLONEL SANDERS', 'sub': 'TRUE STORY', 'at': 'Colonel', 'color': 'sky'})

# ================= SETUP
bb('setup', PARK, "Harland Sanders was born in Indiana, in the year eighteen ninety. He never stayed with one job for long. And he tried almost everything.",
   [('sanders', [-1.2, 0.0], ['wave', 'proud', 'point', 'present'], dict(enter=[-6, 0.0]))],
   card={'big': 'BORN 1890, INDIANA', 'at': 'Indiana', 'color': 'sky'})
bb('setup', RAIL, "He worked on a farm. He took tickets on a streetcar. He worked on the railroad. And he even ran a steamboat ferry across a river.",
   [('sanders', [-1.2, 0.4], ['work' if False else 'point', 'present', 'cheer', 'wave'], dict(prop='shovel', enter=[-6, 0.4]))],
   card={'big': 'FARM. TRAIN. FERRY.', 'sub': 'MANY JOBS', 'at': 'railroad', 'color': 'lemon'})
bb('setup', HARBOUR2, "He sold life insurance. He sold tires. At sixteen, he even fibbed about his age to join the army. Nothing quite stuck.",
   [('sanders', [-1.2, 0.4], ['shrug', 'present', 'wink', 'sad'], dict(prop='paper')), ('kid', [1.4, 0.4], ['laugh', 'clap', 'think'], dict(face=-1, enter=[6, 0.4]))],
   card={'big': 'INSURANCE. TIRES.', 'sub': 'NOTHING STUCK', 'at': 'tires', 'color': 'berry'})
bb('setup', STATION, "Then, in nineteen thirty, he gets a small gas station in Corbin, Kentucky. Hungry drivers keep stopping there. And Harland has an idea.",
   [('sanders', [-1.4, 0.0], ['wave', 'point', 'think', 'excited'], dict(enter=[-6, 0.0])), ('driver', [1.4, 0.0], ['idle', 'bored', 'sad'], dict(face=-1, enter=[6, 0.0], prop='coffee'))],
   card={'big': 'CORBIN, KENTUCKY', 'sub': '1930', 'at': 'thirty', 'color': 'sky'},
   vehicles=[{'id': 'car1', 'type': 'car', 'col': '#2f6fd8', 'from': [-45, 4], 'to': [45, 4], 'dur': 9, 'cruise': True}])
bb('setup', CAFE, "Why not cook them a meal? At first he serves food at his own dining table, right in the station. Fried chicken, country ham, hot biscuits.",
   [('sanders', [-1.4, -0.4], ['present', 'pitch', 'point', 'cheer'], dict(prop=CK)), ('driver', [1.2, -0.4], ['think', 'surprised', 'clap'], dict(face=-1, prop='burger'))],
   card={'big': 'HIS OWN TABLE', 'sub': 'IN THE GAS STATION', 'at': 'table', 'color': 'lemon'})
bb('setup', STATION, "Harland isn't a fancy chef. He just cooks what he would want to eat himself. Crispy chicken, creamy gravy, soft biscuits. And a free smile for every driver.",
   [('sanders', [-1.4, 0.0], ['proud', 'present', 'wink', 'cheer'], dict(prop=CK)), ('driver', [1.4, 0.0], ['idle', 'surprised', 'thumbs', 'cheer'], dict(face=-1, prop='burger'))],
   card={'big': 'HOME COOKING', 'sub': 'FOR HUNGRY DRIVERS', 'at': 'chicken', 'color': 'lemon'})
bb('setup', CAFE, "Word spreads fast. Soon the little table becomes a big restaurant, with about one hundred forty seats. A famous food writer even praises it in a guidebook.",
   [('sanders', [-1.4, -0.4], ['proud', 'present', 'cheer', 'dance'], dict(prop=CK)), ('hines', [1.2, -0.4], ['write', 'smile', 'clap'], dict(face=-1, prop='book', enter=[6, -0.4]))],
   card={'big': '140 SEATS', 'sub': 'PRAISED IN A GUIDEBOOK', 'at': 'hundred', 'color': 'mint'})
bb('setup', CAFE, "There is just one problem. Frying chicken in a regular pan takes a long time. And hungry drivers do not like to wait.",
   [('sanders', [-1.4, -0.4], ['nervous', 'think', 'facepalm', 'sad'], dict(prop='coffee')), ('driver', [1.2, -0.4], ['bored', 'angry', 'cross'], dict(face=-1, enter=[6, -0.4]))],
   card={'big': 'TOO SLOW!', 'sub': 'HUNGRY DRIVERS WAIT', 'at': 'wait', 'color': 'berry'})
bb('setup', CAFE, "Then, around nineteen thirty-nine, a new gadget appears. A pressure cooker. It seals the steam inside, and food cooks much faster. Harland turns it into a chicken fryer.",
   [('sanders', [-1.4, -0.4], ['excited', 'present', 'point', 'cheer'], dict(prop=COOKER, enter=[-6, -0.4]))],
   card={'big': 'PRESSURE COOKER', 'sub': 'FAST CHICKEN!', 'at': 'pressure', 'color': 'lemon'}, fx='flash')
bb('setup', CAFE, "He also mixes a secret coating. Eleven herbs and spices, finished around nineteen forty. He tests it again and again, until every bite tastes just right.",
   [('sanders', [-1.4, -0.4], ['think', 'present', 'wink', 'proud'], dict(prop=CK)), ('harman', [1.2, -0.4], ['idle', 'think', 'clap'], dict(face=-1, enter=[6, -0.4]))],
   card={'big': '11 SECRET SPICES', 'at': 'Eleven', 'color': 'mint'})
bb('setup', CAFE, "Harland keeps changing the recipe, just a pinch here and a pinch there. His helpers taste every try and give him a thumbs up. Or a very honest thumbs down.",
   [('sanders', [-1.4, -0.4], ['think', 'present', 'point', 'wink'], dict(prop=COOKER)), ('harman', [1.2, -0.4], ['think', 'thumbs', 'disgust', 'cheer'], dict(face=-1, prop=CK))],
   card={'big': 'A PINCH MORE?', 'at': 'pinch', 'color': 'mint'})
bb('setup', PARK, "Here's a fun twist. The governor of Kentucky gives him the title of Colonel, as a thank-you. It's only an honor. Harland never led any soldiers.",
   [('sanders', [-1.4, 0.0], ['proud', 'cheer', 'present', 'wave'], dict(prop='contract')), ('gov', [1.2, 0.0], ['present', 'clap', 'cheer'], dict(face=-1, enter=[6, 0.0], prop='trophy'))],
   card={'big': 'HONORARY COLONEL', 'sub': 'JUST A THANK-YOU', 'at': 'Colonel', 'color': 'lemon'})
bb('setup', PARK, "He loves the title so much that he starts dressing the part. A crisp white suit. A thin black tie. And a little goatee. The famous look is born.",
   [('sanders', [-1.2, 0.0], ['present', 'proud', 'wink', 'cheer'], dict(prop=BUCKET)), ('kid', [1.4, 0.0], ['surprised', 'clap', 'cheer'], dict(face=-1, enter=[6, 0.0]))],
   card={'big': 'WHITE SUIT. BLACK TIE.', 'at': 'white', 'color': 'sky'})

# ================= MOCK / TROUBLE
bb('mock', STATION, "But then comes the plot twist. In the nineteen fifties, a brand-new highway is built. And it goes right around his town.",
   [('sanders', [-1.4, 0.0], ['idle', 'shock', 'sad', 'facepalm'])],
   card={'big': 'NEW HIGHWAY', 'sub': 'IT SKIPS CORBIN', 'at': 'highway', 'color': 'berry'},
   vehicles=[{'id': 'car2', 'type': 'car', 'col': '#d8302a', 'from': [-45, 7], 'to': [45, 7], 'dur': 8, 'cruise': True}, {'id': 'car3', 'type': 'car', 'col': '#ffd23f', 'from': [45, 9], 'to': [-45, 9], 'dur': 9, 'cruise': True}])
bb('mock', CAFE2, "Cars zoom past, far away. Nobody turns into his driveway anymore. Tables sit empty. Soon the restaurant has no customers at all.",
   [('sanders', [-1.4, -0.4], ['sad', 'think', 'cry', 'bored'], dict(prop='coffee'))],
   card={'big': 'EMPTY TABLES', 'at': 'Nobody', 'color': 'berry'})
bb('mock', CAFE2, "The Smithsonian museum says Harland has to sell it at an auction, for much less than it was worth. About seventy-five thousand dollars.",
   [('sanders', [-1.4, -0.4], ['sad', 'point', 'shrug', 'facepalm'], dict(prop='contract')), ('boss2', [1.2, -0.4], ['smug', 'count', 'cheer'], dict(face=-1, prop='money', enter=[6, -0.4]))],
   card={'big': 'SOLD FOR ~$75,000', 'sub': 'AT AN AUCTION', 'at': 'seventy-five', 'color': 'berry'})
bb('mock', LIVING, "Now Harland is about sixty-five. His restaurant is gone. All he has left is a monthly government check for one hundred and five dollars.",
   [('sanders', [-1.0, -3.0], ['sad', 'present', 'shrug', 'think'], dict(prop='cheque:$105'))],
   card={'big': '$105 A MONTH', 'sub': 'HIS ONLY INCOME', 'at': 'hundred', 'color': 'lemon'})
bb('mock', LIVING, "Most people would give up and sit at home. Harland packs a pressure cooker and a bag of spices into his old Ford instead. And he drives away.",
   [('sanders', [-1.0, -3.0], ['determined', 'present', 'point', 'cheer'], dict(prop=COOKER))],
   card={'big': 'HE HITS THE ROAD', 'at': 'drives', 'color': 'mint'})
bb('mock', DESERT, "His plan is simple. Visit restaurants all across America, cook his chicken, and make a deal. If an owner likes it, the owner can sell it too. And pay him a few cents for every chicken.",
   [('sanders', [-1.4, 0.0], ['pitch', 'present', 'point', 'count'], dict(prop=COOKER, enter=[-6, 0.0]))],
   card={'big': 'A FEW CENTS A CHICKEN', 'at': 'cents', 'color': 'lemon'},
   vehicles=[{'id': 'ford', 'type': 'car', 'col': '#7a8aa0', 'from': [-45, 4], 'to': [-12, 4], 'dur': 6}])
bb('mock', DESERT, "Think of it like this. Harland wants to start what is called a franchise. That means an owner pays for the right to use a famous recipe and name. And in return, the owner gets help to run it.",
   [('sanders', [-1.4, 0.0], ['pitch', 'present', 'point', 'think'], dict(prop='contract')), ('owner1', [1.4, 0.0], ['confused', 'think', 'point'], dict(face=-1, prop='paper', enter=[6, 0.0]))],
   card={'big': 'WHAT IS A FRANCHISE?', 'sub': 'PAY TO USE A FAMOUS RECIPE', 'at': 'franchise', 'color': 'sky'})
bb('mock', STREET, "He knocks on door after door. He walks in wearing his white suit and offers to cook for the staff. And many owners just shake their heads.",
   [('sanders', [-1.4, 0.0], ['pitch', 'present', 'wave', 'sad'], dict(prop=COOKER, enter=[-6, 0.0])), ('owner1', [1.4, 0.0], ['cross', 'shrug', 'laugh'], dict(face=-1, enter=[6, 0.0]))],
   card={'big': 'NO, THANKS', 'at': 'shake', 'color': 'berry'})
bb('mock', STREET2, "One owner says no. Another says no. A third says no. The legend says Harland heard no more than one thousand times. Nobody can prove the exact number. But he surely heard plenty.",
   [('sanders', [-1.6, 0.0], ['sad', 'present', 'determined', 'shrug'], dict(prop=COOKER)), ('owner2', [0.2, 0.0], ['cross', 'laugh', 'point'], dict(face=-1, enter=[6, 0.0])), ('owner3', [1.8, 0.0], ['shrug', 'cross', 'laugh'], dict(face=-1, enter=[6, 0.0]))],
   card={'big': '~1,000 NOs?', 'sub': 'THE LEGEND SAYS. NOBODY KNOWS.', 'at': 'thousand', 'color': 'berry'}, fx='shake')
bb('mock', STREET, "Some owners say they already have a menu. Some say chicken from an old man in a suit sounds strange. Some don't even look up from their desk.",
   [('sanders', [-1.6, 0.0], ['present', 'sad', 'shrug', 'think'], dict(prop=COOKER)), ('owner2', [0.2, 0.0], ['bored', 'cross', 'shrug'], dict(face=-1, prop='paper', enter=[6, 0.0])), ('owner3', [1.8, 0.0], ['laugh', 'point', 'cross'], dict(face=-1, enter=[6, 0.0]))],
   card={'big': 'EXCUSES, EXCUSES', 'at': 'menu', 'color': 'berry'})
bb('mock', DESERT, "Many nights there is no money for a hotel. So he sleeps in the back of his car, and wakes up, and knocks on the next door. Is he giving up? Not a chance.",
   [('sanders', [-1.2, 0.0], ['sleep', 'idle', 'determined', 'cheer'], dict(prop='coffee'))],
   card={'big': 'HOME = THE BACK SEAT', 'at': 'car', 'color': 'lemon'})

# ================= ESC 1: Pete Harman
bb('esc1', SLC, "Then, in nineteen fifty-two, he reaches Salt Lake City, in Utah. A man named Pete Harman runs a restaurant there. And Harman has never sold fried chicken.",
   [('sanders', [-1.4, -0.4], ['wave', 'present', 'point', 'cheer'], dict(prop=COOKER, enter=[-6, -0.4])), ('harman', [1.2, -0.4], ['idle', 'confused', 'think'], dict(face=-1, prop='coffee'))],
   card={'big': 'SALT LAKE CITY', 'sub': '1952, PETE HARMAN', 'at': 'Salt', 'color': 'sky'})
bb('esc1', SLC, "Harland cooks a batch right in Harman's kitchen. Steam hisses. The whole room fills with a golden, crispy smell. Harman takes one bite. And his eyes go wide.",
   [('sanders', [-1.4, -0.4], ['present', 'point', 'cheer', 'wave'], dict(prop=COOKER)), ('harman', [1.2, -0.4], ['think', 'surprised', 'excited', 'cheer'], dict(face=-1, prop=CK))],
   card={'big': 'CRISPY!', 'at': 'bite', 'color': 'lemon'}, fx='flash')
bb('esc1', SLC, "Harman agrees to try it. He pays Harland four cents for every chicken he sells. A sign painter then writes a new name on the window: Kentucky Fried Chicken.",
   [('harman', [-1.2, -0.4], ['present', 'count', 'cheer', 'proud'], dict(prop='sign:KENTUCKY FRIED')), ('sanders', [1.4, -0.4], ['clap', 'cheer', 'dance'], dict(face=-1))],
   card={'big': '4 CENTS A CHICKEN', 'sub': 'FIRST KFC SIGN', 'at': 'four', 'color': 'mint'})
bb('esc1', SLC, "Customers love it. Harman's restaurant fills up. One lucky yes was all Harland needed. Later, Harman opens more than three hundred of them.",
   [('harman', [-1.2, -0.4], ['cheer', 'count', 'dance', 'proud'], dict(prop=BUCKET)), ('kid', [1.0, -0.4], ['excited', 'clap', 'cheer'], dict(face=-1, prop=CK, enter=[6, -0.4])), ('kid2', [2.6, -0.4], ['cheer', 'dance', 'clap'], dict(face=-1, prop=CK, enter=[6, -0.4]))],
   card={'big': '300+ SHOPS', 'sub': 'HARMAN OPENS LATER', 'at': 'three', 'color': 'lemon'})
bb('esc1', SLC, "But it gets better. Harman's customers keep asking for more. Soon he tells his friends, and his friends tell their friends. A secret recipe makes a very loud noise.",
   [('harman', [-1.2, -0.4], ['talk', 'phone', 'point', 'cheer'], dict(prop='phone')), ('sanders', [1.4, -0.4], ['wink', 'proud', 'present'], dict(face=-1, prop=CK))],
   card={'big': 'WORD SPREADS', 'at': 'friends', 'color': 'lemon'})
bb('esc1', STREET, "Now other owners listen. If a man in Utah makes money, why not them? Harland drives from town to town, and the yeses start to arrive.",
   [('sanders', [-1.4, 0.0], ['pitch', 'point', 'present', 'cheer'], dict(prop=BUCKET)), ('owner1', [1.4, 0.0], ['think', 'surprised', 'shake' if False else 'clap'], dict(face=-1, prop='paper'))],
   card={'big': 'THE YESES START', 'at': 'yeses', 'color': 'mint'},
   vehicles=[{'id': 'car4', 'type': 'car', 'col': '#2f6fd8', 'from': [-45, 4], 'to': [45, 4], 'dur': 8, 'cruise': True}])
bb('esc1', SLC, "Harland doesn't just sign deals. He tastes the chicken himself. If it isn't right, he says so, and he isn't shy about it.",
   [('sanders', [-1.4, -0.4], ['suspicious', 'point', 'angry', 'cross'], dict(prop=CK)), ('harman', [1.2, -0.4], ['nervous', 'sad', 'think'], dict(face=-1, prop=BUCKET))],
   card={'big': 'QUALITY CHECK', 'at': 'tastes', 'color': 'lemon'})

# ================= ESC 2: growth
bb('esc2', CAFE, "By nineteen sixty, about two hundred restaurants sell his chicken. Just three years later, there are more than six hundred. Not bad for a man with a hundred-dollar check.",
   [('sanders', [-1.4, -0.4], ['count', 'present', 'cheer', 'dance'], dict(prop='money')), ('harman', [1.2, -0.4], ['clap', 'cheer', 'shock'], dict(face=-1, prop=BUCKET))],
   card={'big': '200 → 600+', 'sub': '1960 TO 1963', 'at': 'two', 'color': 'mint'})
bb('esc2', CAFE, "The idea works like magic. Each new owner gets the recipe, the spice mix, and a pressure cooker. And every time a chicken is sold, a few cents travel back to Harland.",
   [('sanders', [-1.4, -0.4], ['count', 'present', 'cheer', 'proud'], dict(prop='money')), ('owner2', [1.2, -0.4], ['present', 'cheer', 'clap'], dict(face=-1, prop=COOKER, enter=[6, -0.4]))],
   card={'big': 'CENTS ADD UP', 'at': 'cents', 'color': 'mint'})
bb('esc2', STREET, "Little by little, those cents turn into dollars. The old man who slept in his car now has restaurants in towns he has never even visited.",
   [('sanders', [-1.4, 0.0], ['wave', 'present', 'point', 'cheer'], dict(prop=BUCKET)), ('owner1', [1.4, 0.0], ['present', 'cheer', 'clap'], dict(face=-1, prop=BUCKET, enter=[6, 0.0]))],
   card={'big': 'CENTS → DOLLARS', 'at': 'dollars', 'color': 'lemon'},
   vehicles=[{'id': 'car5', 'type': 'car', 'col': '#ffd23f', 'from': [-45, 4], 'to': [45, 4], 'dur': 8, 'cruise': True}])
bb('esc2', NEWS, "Reporters start asking about the man in the white suit. Everyone wants to know how a retired man, living on a small check, turned into a chicken boss.",
   [('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'shock'], dict(prop=BUCKET, face=-1))],
   card={'big': 'FAMOUS AT LAST', 'at': 'Reporters', 'color': 'sky'})
bb('esc2', STREET, "And Harland is still on the road, still smiling, still cooking. People now spot the white suit from far away. Kids even ask him for his autograph.",
   [('sanders', [-1.4, 0.0], ['wave', 'present', 'cheer', 'wink'], dict(prop=BUCKET)), ('kid', [1.4, 0.0], ['excited', 'cheer', 'clap'], dict(face=-1, prop='paper', enter=[6, 0.0]))],
   card={'big': 'AUTOGRAPH, PLEASE!', 'at': 'autograph', 'color': 'lemon'})
bb('esc2', CAFE2, "But running such a huge business is hard, and Harland is getting old. Every restaurant needs rules, trucks, bills, and paperwork. It's a lot of work for one tired man.",
   [('sanders', [-1.4, -0.4], ['tired' if False else 'sad', 'think', 'facepalm', 'shrug'], dict(prop='paper'))],
   card={'big': 'TOO MUCH WORK', 'at': 'huge', 'color': 'berry'})

# ================= ESC 3: the sale
bb('esc3', BOARD, "So in nineteen sixty-four, when he is in his seventies, Harland sells the company. To a group led by a young man named John Brown, and a businessman named Jack Massey.",
   [('sanders', [-1.8, -3.0], ['present', 'point', 'pitch', 'wave'], dict(prop='contract')), ('brown', [0.0, -3.0], ['present', 'cheer', 'clap'], dict(face=-1, prop='cheque:$2 MILLION')), ('massey', [1.8, -3.0], ['point', 'think', 'clap'], dict(face=-1, prop='briefcase'))],
   card={'big': '1964: THE SALE', 'at': 'sixty-four', 'color': 'sky'})
bb('esc3', BOARD, "The price tag? Two million dollars. In the nineteen sixties, that was a giant pile of cash. Harland can finally rest. He also stays on, as the smiling face of the brand.",
   [('sanders', [-1.8, -3.0], ['cheer', 'present', 'dance', 'proud'], dict(prop='cheque:$2 MILLION')), ('brown', [0.0, -3.0], ['smug', 'present', 'clap'], dict(face=-1, prop='contract'))],
   card={'big': '$2 MILLION', 'sub': 'FROM $105 A MONTH', 'at': 'Two', 'color': 'mint'}, fx='shake')
bb('esc3', BOARD2, "At that moment, more than six hundred restaurants serve the Colonel's chicken. All because one old man refused to quit after the world told him no.",
   [('sanders', [-1.8, -3.0], ['proud', 'cheer', 'present', 'wave'], dict(prop=BUCKET)), ('brown', [0.0, -3.0], ['clap', 'cheer', 'dance'], dict(face=-1, prop=BUCKET)), ('massey', [1.8, -3.0], ['cheer', 'clap', 'dance'], dict(face=-1))],
   card={'big': '600+ RESTAURANTS', 'at': 'six', 'color': 'lemon'})
bb('esc3', CAFE, "Harland stays on as the face of the company. His smiling picture goes on the buckets and the signs. Kids point at it and say, there's the Colonel!",
   [('sanders', [-1.4, -0.4], ['wave', 'present', 'proud', 'wink'], dict(prop=BUCKET)), ('kid', [1.2, -0.4], ['excited', 'point', 'cheer'], dict(face=-1, prop=CK, enter=[6, -0.4])), ('kid2', [2.6, -0.4], ['cheer', 'clap', 'dance'], dict(face=-1, enter=[6, -0.4]))],
   card={'big': 'THE FACE OF KFC', 'at': 'smiling', 'color': 'sky'})
bb('esc3', CAFE, "But the Colonel is picky. He wanders into KFC restaurants for surprise visits. He tastes the gravy. And he does not like it one bit.",
   [('sanders', [-1.4, -0.4], ['suspicious', 'point', 'disgust', 'angry'], dict(prop='coffee', enter=[-6, -0.4])), ('owner2', [1.2, -0.4], ['nervous', 'scared', 'sad'], dict(face=-1, prop=BUCKET))],
   card={'big': 'SURPRISE VISIT!', 'at': 'surprise', 'color': 'berry'})
bb('esc3', CAFE, "He complains out loud, even to reporters. He says the gravy tastes like wallpaper paste. The new owners are not amused.",
   [('sanders', [-1.4, -0.4], ['angry', 'slam', 'point', 'cross'], dict(prop='coffee')), ('brown', [1.2, -0.4], ['facepalm', 'shock', 'sad'], dict(face=-1, prop='paper', enter=[6, -0.4]))],
   card={'big': '"WALLPAPER PASTE"', 'sub': 'HIS WORDS ABOUT THE GRAVY', 'at': 'wallpaper', 'color': 'berry'})
bb('esc3', COURT, "The company that now owns the chain sues him. He sues them back, for one hundred twenty-two million dollars. In the end, they settle for one million.",
   [('sanders', [-1.8, -3.0], ['angry', 'slam', 'point', 'shrug'], dict(prop='contract')), ('massey', [0.0, -3.0], ['cross', 'think', 'facepalm'], dict(face=-1, prop='paper')), ('curator', [1.8, -3.0], ['idle', 'point', 'think'], dict(face=-1, prop='book'))],
   card={'big': 'HE SUES BACK: $122M', 'sub': 'SETTLED FOR $1 MILLION', 'at': 'sues', 'color': 'lemon'}, fx='shake')

# ================= statue curse
bb('esc3', RIVER, "Now for the strangest part. Years later in Japan, in nineteen eighty-five, the Hanshin Tigers baseball team wins a huge game. Fans pour onto a bridge in Osaka to celebrate.",
   [('fan', [-1.4, 0.0], ['cheer', 'dance', 'clap', 'cheer'], dict(enter=[-6, 0.0])), ('fan2', [1.4, 0.0], ['cheer', 'clap', 'dance'], dict(face=-1, enter=[6, 0.0]))],
   card={'big': 'OSAKA, 1985', 'sub': 'THE TIGERS WIN', 'at': 'Tigers', 'color': 'sky'})
bb('esc3', RIVER, "Fans like to pick a player and copy him. But the star player is a tall foreigner with a beard. So they grab a plastic Colonel statue from a KFC, because the Colonel has a beard too.",
   [('fan', [-1.4, 0.0], ['point', 'laugh', 'present', 'cheer'], dict(prop='doll')), ('fan2', [1.4, 0.0], ['laugh', 'clap', 'point'], dict(face=-1))],
   card={'big': 'A STATUE WITH A BEARD', 'at': 'statue', 'color': 'lemon'})
bb('esc3', RIVER, "Hold on. How can a plastic statue cause a curse? Well, nobody claims that it really does. It's just a funny legend. But the fans believed it, and the Tigers kept losing.",
   [('fan', [-1.4, 0.0], ['think', 'shrug', 'point', 'sad'], dict()), ('fan2', [1.4, 0.0], ['confused', 'scared', 'sad'], dict(face=-1))],
   card={'big': 'REAL CURSE?', 'sub': 'JUST A FUNNY LEGEND', 'at': 'legend', 'color': 'lemon'})
bb('esc3', RIVER, "And they toss it into the river. Splash! The Tigers don't win the championship again. For decades. Some fans start whispering that the Colonel's ghost put a curse on the team.",
   [('fan', [-1.4, 0.0], ['cheer', 'slam', 'shock', 'scared'], dict()), ('fan2', [1.4, 0.0], ['laugh', 'fall', 'scared'], dict(face=-1))],
   card={'big': 'THE COLONEL CURSE', 'sub': 'A FAMOUS URBAN LEGEND', 'at': 'curse', 'color': 'berry'}, fx='shake')
bb('esc3', RIVER, "In two thousand nine, divers find the statue in the mud. First they think it's a barrel. Then they think it's a person. In the end, it's the Colonel, still smiling.",
   [('fan', [-1.4, 0.0], ['point', 'surprised', 'shock', 'clap'], dict(prop='shovel')), ('fan2', [1.4, 0.0], ['scared', 'surprised', 'laugh'], dict(face=-1))],
   card={'big': 'FOUND IN 2009', 'at': 'divers', 'color': 'sky'})
bb('esc3', STADIUM, "That is thirty-eight long years without a title. The longest wait in the team's history. Some fans say the Colonel had the last laugh.",
   [('fan', [-1.4, 0.0], ['sad', 'shrug', 'think', 'laugh'], dict()), ('fan2', [1.4, 0.0], ['sad', 'cry', 'laugh'], dict(face=-1))],
   card={'big': '38 YEARS', 'sub': 'WITHOUT A TITLE', 'at': 'thirty-eight', 'color': 'berry'})
bb('esc3', STADIUM, "And in two thousand twenty-three, the Tigers finally win the big championship again. The curse is broken. Fans celebrated by throwing another Colonel into the river.",
   [('fan', [-1.4, 0.0], ['cheer', 'dance', 'cheer', 'clap'], dict()), ('fan2', [1.4, 0.0], ['dance', 'cheer', 'clap'], dict(face=-1))],
   card={'big': 'CURSE BROKEN 2023', 'at': 'curse', 'color': 'mint'}, fx='shake')

# ================= YOU SEE
bb('yousee', SCHOOL, "You see, Harland's secret was never just the spices. Plenty of people can mix herbs. His real secret was that he kept knocking on doors.",
   [('sanders', [-1.4, -0.4], ['think', 'point', 'present', 'cheer'], dict(prop=CK)), ('kid', [1.2, -0.4], ['think', 'clap', 'cheer'], dict(face=-1, prop='paper'))],
   card={'big': 'THE REAL SECRET', 'sub': 'KEEP KNOCKING', 'at': 'secret', 'color': 'lemon'})
bb('yousee', SCHOOL, "Every no was only one step closer to the next yes. And it took just one yes, from Pete Harman, to start the whole thing.",
   [('sanders', [-1.4, -0.4], ['pitch', 'present', 'point', 'cheer'], dict(prop=COOKER)), ('kid2', [1.2, -0.4], ['think', 'clap', 'cheer'], dict(face=-1))],
   card={'big': 'ONE YES IS ENOUGH', 'at': 'yes', 'color': 'mint'})
bb('yousee', MUSEUM, "A museum in Washington, the Smithsonian, tells his story today. A man who lost his restaurant. Lived on a small check. And then built one of the biggest chicken chains on Earth.",
   [('curator', [-1.4, -0.4], ['present', 'point', 'talk', 'cheer'], dict(prop='book')), ('sanders', [1.4, -0.4], ['proud', 'clap', 'cheer'], dict(face=-1, prop=BUCKET, enter=[6, -0.4]))],
   card={'big': 'IN THE MUSEUM', 'sub': 'SMITHSONIAN', 'at': 'Smithsonian', 'color': 'sky'})

# ================= PAYOFF
bb('payoff', NEWS, "Let's count it up. The old man with the one-man chicken business and a pressure cooker in his Ford?",
   [('anchor', [0.7, -0.5], ['talk', 'point', 'present', 'shrug'], dict(prop=COOKER, face=-1))],
   card={'big': 'ONE MAN, ONE CAR', 'at': 'chicken', 'color': 'lemon'})
bb('payoff', MUSEUM, "Remember, Harland never planned to be famous. He only wanted to feed hungry people with chicken that tasted great. And he refused to quit when the world said no.",
   [('curator', [-1.4, -0.4], ['present', 'point', 'talk', 'cheer'], dict(prop=BUCKET)), ('sanders', [1.4, -0.4], ['proud', 'wave', 'cheer'], dict(face=-1, enter=[6, -0.4]))],
   card={'big': 'FEED HUNGRY PEOPLE', 'at': 'hungry', 'color': 'mint'})
bb('payoff', NEWS, "Today, there are close to twenty thousand restaurants with his face on the sign, in well over one hundred countries.",
   [('anchor', [0.7, -0.5], ['talk', 'cheer', 'present', 'shock'], dict(prop=BUCKET, face=-1))],
   card={'big': '~20,000 RESTAURANTS', 'sub': '100+ COUNTRIES', 'at': 'twenty', 'color': 'mint'}, fx='shake')
bb('payoff', STREET, "And the owners who said no? Well, they probably walk past one of his restaurants on the way home.",
   [('owner1', [-1.4, 0.0], ['sad', 'facepalm', 'cry', 'cross'], dict(prop=BUCKET)), ('owner3', [1.4, 0.0], ['shock', 'sad', 'cry'], dict(face=-1, prop=BUCKET))],
   card={'big': 'OOPS.', 'sub': 'THEY SAID NO', 'at': 'owners', 'color': 'berry'})
bb('payoff', STREET, "Every KFC today started with a sixty-five-year-old, a pressure cooker, and a pair of ears that heard no, over and over again.",
   [('sanders', [-1.2, 0.0], ['present', 'point', 'cheer', 'dance'], dict(prop=COOKER)), ('kid', [1.4, 0.0], ['clap', 'cheer', 'dance'], dict(face=-1, prop=CK, enter=[6, 0.0]))],
   card={'big': 'AGE 65 → 20,000', 'at': 'pressure', 'color': 'lemon'})
bb('payoff', LOT, "Turns out the colonel who was never a real colonel, was one of the toughest of all.",
   [('sanders', [-1.0, 0.0], ['proud', 'present', 'cheer', 'dance'], dict(prop=BUCKET)), ('kid', [1.4, 0.0], ['cheer', 'clap', 'dance'], dict(face=-1, prop=CK))],
   card={'big': 'NEVER GAVE UP', 'at': 'colonel', 'color': 'mint'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('sanders', [-1.6, 0.0], ['wave'], "Follow", prop=BUCKET), c('kid', [0.0, 0.1], ['wave'], "Follow", prop=CK), c('owner1', [1.6, 0.2], ['facepalm'], "Follow", prop=BUCKET, face=-1)],
  cam={'shot': 'wide', 'on': ['sanders', 'kid', 'owner1'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'kfc_colonel_sanders_no', 'long': True,
  'highlight': ['Colonel', 'Sanders', 'chicken', 'Kentucky', 'recipe', 'million', 'thousand', 'Harman', 'pressure', 'cooker', 'secret', 'spices', 'twenty'],
  'caps': [['nineteen thirty-nine', '1939'], ['nineteen forty', '1940'], ['nineteen fifty-two', '1952'], ['nineteen sixty-four', '1964'], ['nineteen sixty', '1960'], ['nineteen eighty-five', '1985'], ['two thousand twenty-three', '2023'], ['two thousand nine', '2009'], ['eighteen ninety', '1890'], ['nineteen thirty', '1930'],
           ['one hundred twenty-two million dollars', '$122 million'], ['one hundred and five dollars', '$105'], ['seventy-five thousand dollars', '$75,000'], ['two million dollars', '$2 million'], ['one million', '$1 million'], ['one thousand', '1,000'], ['one hundred forty', '140'], ['three hundred', '300'], ['six hundred', '600'], ['two hundred', '200'], ['twenty thousand', '20,000'], ['four cents', '4 cents'], ['eleven herbs', '11 herbs']],
  'cast': CAST,
  'thumb': {'top': 'HE HEARD NO AND NO', 'big': '1,000 NOs?', 'pill': 'THEN 20,000 RESTAURANTS', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'sanders', 'pose': 'present', 'prop': 'chicken', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle', 'no': 'cross', 'yes': 'thumbs', 'tired': 'sad', 'work': 'point'}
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
