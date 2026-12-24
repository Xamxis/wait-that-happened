# Generator for the 2027-02-07 long video (Tamagotchi: salespeople + shops doubted the egg pet), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat).
# New held prop: egg[:color] (Tamagotchi-like egg keychain). python3 stories/2027-02-07_tamagotchi_long_build.py <out.json>
import json, re, sys
B = []
_n = [0]

def toks(say):
    out = []
    for t in re.findall(r"[A-Za-z][A-Za-z']*", say):
        t = t.split("'")[0]
        if len(t) >= 4 and t not in out:
            out.append(t)
    return out

def pick(say, f):
    t = toks(say)
    return t[min(len(t) - 1, int(len(t) * f))] if t else None

def C(id, at, pose='idle', then='', **kw):
    d = {'id': id, 'at': at, 'pose': pose, 'then': then.split() if then else [], **kw}
    return d

def cam(shot, on, move='in', yaw=0, **kw):
    d = {'shot': shot, 'on': on, 'move': move, 'yaw': yaw}; d.update(kw); return d

def b(part, loc, say, chars, card=None, cm=None, cms=None, **kw):
    """chars: list of C(...). then-poses are spread over the sentence automatically."""
    _n[0] += 1; i = _n[0]
    t = toks(say)
    cast = []
    for k, ch in enumerate(chars):
        ch = dict(ch); poses = ch.pop('then'); then = []
        for j, p in enumerate(poses):
            w = t[min(len(t) - 1, int(len(t) * (0.2 + 0.6 * (j + 1) / (len(poses) + 1)) + k))] if t else None
            if w: then += [p, w]
        if then: ch['then'] = then
        cast.append(ch)
    ids = [c['id'] for c in chars]
    yaw = [10, -12, 15, -8, 20, -15][i % 6]
    if cm is None:
        if len(ids) == 1:
            cm = cam(['mid', 'wide', 'mid', 'close'][i % 4], ids[0], ['in', 'truckR', 'orbitL', 'in'][i % 4], yaw)
        else:
            cm = cam(['mid', 'wide', 'mid'][i % 3], ids, ['in', 'orbitR', 'orbitL'][i % 3], yaw, focus=ids[0])
    if cms is None:
        tgt = ids[i % len(ids)]
        cms = [[pick(say, .35), cam('close', tgt, 'push', -yaw)], [pick(say, .72), cam('mid', ids if len(ids) > 1 else tgt, 'out', yaw)]]
        cms = [x for x in cms if x[0]]
    d = {'part': part, 'loc': loc, 'cam': cm, 'cast': cast, 'say': say}
    if cms: d['cams'] = cms
    if card:
        big, sub, color, fr = (list(card) + [None, None, None])[:4]
        d['card'] = {'big': big, 'at': pick(say, fr if fr is not None else .1) if fr != 0 else 0, 'color': color or 'lemon'}
        if sub: d['card']['sub'] = sub
    d.update(kw); B.append(d)


# ---------------- locations
SCHOOL = {'type': 'school', 'board': 'NO TOYS\nIN CLASS!'}
SCHOOL2 = {'type': 'school', 'board': 'BEEP BEEP\nBEEP'}
SHOPW = {'type': 'supermarket', 'sign': 'TOY SHOP', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'balloons', 'at': [3.0, -2.2]}, {'type': 'cardboardBox', 'at': [2.8, -1.6], 's': 1.2}]}
SHOPQ = {'type': 'supermarket', 'sign': 'SOLD OUT', 'props': [{'type': 'barrier', 'at': [-2.4, -1.2]}, {'type': 'barrier', 'at': [2.4, -1.2]}, {'type': 'cardboardBox', 'at': [0.0, -2.2], 's': 1.3}]}
SHOPNY = {'type': 'supermarket', 'sign': 'NEW YORK TOYS', 'props': [{'type': 'giftBox', 'at': [-2.6, -1.4]}, {'type': 'balloons', 'at': [3.0, -2.2]}, {'type': 'cardboardBox', 'at': [2.8, -1.6], 's': 1.2}]}
TOKYO = {'type': 'town', 'sign': 'TOKYO', 'window': 'EGG PET'}
SHIBUYA = {'type': 'town', 'sign': 'SHIBUYA', 'window': 'GIRLS TEST'}
HOME = {'type': 'living', 'tv': False, 'wall': '#e8d9bd', 'props': [{'type': 'lampFloor', 'at': [2.4, -5.0]}, {'type': 'bookStack', 'at': [-4.6, -5.4]}]}
HOME_N = {**HOME, 'night': True}
WIZ = {'type': 'startup', 'sign': 'WIZ', 'board': 'POCKET\nPET?', 'props': [{'type': 'easel', 'at': [-2.8, -1.6]}, {'type': 'coffeeCup', 'at': [2.0, -1.4]}, {'type': 'lampFloor', 'at': [3.8, -2.2]}]}
LAB = {'type': 'lab', 'board': 'EGG +\n3 BUTTONS', 'props': [{'type': 'easel', 'at': [-3.0, -1.6]}, {'type': 'coffeeCup', 'at': [0.2, -1.4]}]}
LAB2 = {'type': 'lab', 'board': 'FEED\nPLAY\nCLEAN', 'props': [{'type': 'easel', 'at': [3.0, -1.8]}, {'type': 'testTubes', 'at': [-3.0, -1.4]}]}
BANDAI = {'type': 'boardroom', 'sign': 'BANDAI', 'screen': 'NEW TOY\nIDEA'}
BANDAI2 = {'type': 'boardroom', 'sign': 'BANDAI', 'screen': 'SALES\nMEETING'}
BANDAI3 = {'type': 'boardroom', 'sign': 'BANDAI', 'screen': '4-5 MILLION\nSOLD!'}
BANDAI4 = {'type': 'boardroom', 'sign': 'BANDAI', 'screen': 'TOO MANY\nMADE'}
HQ = {'type': 'hq', 'sign': 'BANDAI'}
FACTORY = {'type': 'factory', 'col': '#f26b9a', 'text': 'EGGS!', 'props': [{'type': 'conveyor', 'at': [0, -3.2]}, {'type': 'cardboardBox', 'at': [-3.0, -0.8]}]}
OFFICE = {'type': 'startup', 'sign': 'WIRED', 'board': 'JUST A\nPET ROCK?', 'props': [{'type': 'filingCabinet', 'at': [2.6, -2.4]}, {'type': 'coffeeCup', 'at': [-2.0, -1.4]}]}
NEWS = {'type': 'newsroom', 'screen': 'TAMAGOTCHI\nCRAZE', 'sign': 'NEWS 1997'}
NEWS10 = {'type': 'newsroom', 'screen': '10 MILLION\nSOLD', 'sign': 'NEWS 1997'}
NEWS82 = {'type': 'newsroom', 'screen': '82 MILLION\nSOLD', 'sign': 'NEWS 2017'}
STATION = {'type': 'station', 'trainCol': '#f26b9a'}
STAGE = {'type': 'concert', 'screen': 'IG NOBEL\nPRIZE'}
AIRPORT = {'type': 'airport', 'dest': 'NEW YORK'}
OFFICEB = {'type': 'boardroom', 'sign': 'BIG CITY BANK', 'screen': 'MEETING\nCANCELED'}
PARK = {'type': 'park', 'props': [{'type': 'flowerBed', 'at': [3.4, -1.6]}, {'type': 'busStop', 'at': [-3.4, -2.2]}]}
GRAVE = {'type': 'park', 'golden': True, 'props': [{'type': 'flowerBed', 'at': [-3.2, -1.6]}, {'type': 'flowerBed', 'at': [3.2, -1.6]}, {'type': 'statue', 'at': [0.0, -3.4], 's': .8}]}
ARCADE = {'type': 'diner', 'props': [{'type': 'arcade', 'at': [-3.2, -2.2]}, {'type': 'arcade', 'at': [3.2, -2.2]}]}
MUSEUM = {'type': 'museum', 'sign': 'GAME HALL OF FAME', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
LOT = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [2.8, -1.4]}, {'type': 'cardboardBox', 'at': [-2.8, -1.4]}]}
STORE = {'type': 'supermarket', 'sign': 'EGG PET SHOP', 'props': [{'type': 'giftBox', 'at': [-2.6, -1.4]}, {'type': 'balloons', 'at': [3.0, -2.2]}]}

def man(**kw):
    d = {'earrings': False, 'lashes': False}; d.update(kw); return d
CAST = {
 'yokoi': man(preset='inventor2', skin='#f2c4a0', hair='#2a1d12', hairStyle='spiky', glasses=True, shirt='#f26b9a', jacket='#3a3a4a'),
 'maita': {'preset': 'inventor1', 'skin': '#f2c4a0', 'hair': '#2a1d12', 'hairStyle': 'bob', 'lashes': True, 'glasses': False, 'outfit': 'dress', 'dress': '#2fd6a3', 'earrings': '#ffd23f'},
 'boss': man(preset='ceo1', skin='#f2c4a0', hair='#cfcfd6', hairStyle='slick', jacket='#2e3a5a', tie='#c8352b'),
 'sales': man(preset='clerk1', skin='#f0c8a8', hair='#2a1d12', hairStyle='swoop', shirt='#f4efe2', tie='#2a5bd8'),
 'shop': man(preset='grandpa1', skin='#f0c8a8', hair='#d8d8d8', hairStyle='bald', glasses=True),
 'critic': man(preset='reporter1', skin='#f5d0b0', hair='#3b2416', hairStyle='spiky', jacket='#4a4a5a', tie='#ffd23f', glasses=True),
 'girl': {'preset': 'student2', 'shirt': '#ff4f7b', 'lashes': True, 'hairStyle': 'ponytail', 'hair': '#2a1d12'},
 'girl2': {'preset': 'student2', 'shirt': '#2a6fd8', 'lashes': True, 'hairStyle': 'bob', 'hair': '#5a2e1a'},
 'kid': {'preset': 'student1', 'shirt': '#ffd23f', 'hairStyle': 'spiky', 'hair': '#3b2416'},
 'kid2': {'preset': 'student1', 'shirt': '#2fa050', 'hairStyle': 'curly', 'hair': '#1d1d24', 'skin': '#c98f60'},
 'teacher': {'preset': 'teacher1', 'shirt': '#3b6fd8'},
 'princ': man(preset='teacher2', skin='#f2c4a0', hair='#8a8a92', hairStyle='slick', jacket='#4a3a30', tie='#c8352b', glasses=True),
 'biz': man(preset='banker1', skin='#f0c8a8', hair='#1d1d24', hairStyle='slick', jacket='#1d2a4a', tie='#ffd23f'),
 'anchor': {'preset': 'host2', 'jacket': '#e03a3a'},
 'host': man(preset='host1', skin='#f0c8a8', hair='#6b4630', hairStyle='swoop', jacket='#6b4de6', tie='#ffffff'),
 'mom': {'preset': 'grandma1', 'dress': '#3b6fd8', 'necklace': '#ffffff', 'skin': '#f5d0b0'},
 'cem': man(preset='grandpa2', skin='#f2c4a0', hair='#c8c8c8', hairStyle='bald', mustache=True, shirt='#5a6270'),
 'pilot': {'preset': 'pilot1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}
EGG = 'egg:#f26b9a'; EGGB = 'egg:#2a6fd8'; EGGY = 'egg:#ffd23f'; EGGG = 'egg:#2fd6a3'

# ================= HOOK
b('hook', SCHOOL, "A toy the size of an egg got banned from classrooms all over the world.",
  [C('teacher', [1.4, -0.6], 'angry', 'point slam', face=-1, enter=[6, -0.6]), C('kid', [-1.4, -0.6], 'sad', 'scared shrug', prop=EGG)],
  card=('BANNED!', 'FROM CLASSROOMS', 'berry', 0), fx='shake')
b('hook', SHOPW, "And some toy shops didn't even want to order it.",
  [C('shop', [1.5, -0.4], 'cross', 'shrug laugh', face=-1), C('sales', [-1.4, -0.4], 'present', 'pitch nervous', prop=EGG)],
  card=('NO, THANKS', None, 'slate', .3))
b('hook', HOME_N, "It had no levels, no bad guys, and no way to win. All you did was take care of a tiny pet on a tiny screen.",
  [C('girl', [-0.6, -3.0], 'type', 'present cheer', prop=EGG), C('kid2', [0.8, -3.2], 'sit', 'excited point', prop=EGGB, face=-1)],
  card=('NO WAY TO WIN', None, 'mint', .5))
b('hook', STORE, "And it sold tens of millions. This is the true story of the Tamagotchi.",
  [C('girl', [-1.4, 0.0], 'cheer', 'dance clap', prop=EGG), C('girl2', [0.0, 0.1], 'excited', 'cheer', prop=EGGY), C('kid', [1.4, 0.0], 'proud', 'wave', prop=EGGB, face=-1)],
  card=('THE TRUE STORY', 'OF THE TAMAGOTCHI', 'lemon', .6), fx='flash')

# ================= SETUP
b('setup', TOKYO, "Our story starts in Japan, in the middle of the nineteen-nineties. Video games and toys were everywhere. But there was one thing lots of kids wanted and couldn't easily have: a pet.",
  [C('kid', [-1.4, -1.2], 'idle', 'point sad', prop='sign:PETS?', enter=[-6, -1.2]), C('girl', [1.2, -1.2], 'idle', 'sad shrug', face=-1, enter=[6, -1.2])],
  card=('JAPAN, 1990s', None, 'lemon', 0))
b('setup', HOME, "Imagine a tiny apartment in a huge city. No room for a dog. No yard for a cat. And a pet needs lots of care, every single day.",
  [C('girl', [-0.6, -3.0], 'sad', 'think shrug', prop='sign:NO PETS'), C('mom', [0.8, -3.4], 'cross', 'shrug', face=-1)],
  card=('NO ROOM FOR A PET', None, 'slate', .3))
b('setup', WIZ, "A toy designer named Akihiro Yokoi worked at a small company called WiZ. He had a simple idea: what if a pet could live in your pocket?",
  [C('yokoi', [-1.2, -0.8], 'think', 'excited point cheer', prop='pen', enter=[-6, -0.8])],
  card=('A PET IN YOUR POCKET?', None, 'mint', .6))
b('setup', BANDAI, "He took the idea to Bandai, one of the biggest toy companies in Japan. There, a young Bandai worker named Aki Maita helped turn it into a real toy.",
  [C('yokoi', [-1.6, -0.8], 'pitch', 'present point', prop='paper'), C('maita', [1.2, -0.8], 'excited', 'write cheer', prop='pen', face=-1, enter=[6, -0.8])],
  card=('YOKOI + MAITA', 'THE TEAM', 'lemon', .5))
b('setup', LAB, "Sources don't agree on who had the idea first. But they agree on the team. And one story says Yokoi got the idea from an ad about a boy who couldn't take his pet turtle on vacation. Even Smithsonian magazine says that story might be made up.",
  [C('yokoi', [-1.4, -0.8], 'shrug', 'laugh point', prop='paper'), C('maita', [1.4, -0.8], 'laugh', 'shrug wink', prop='pen', face=-1)],
  card=('MADE-UP TURTLE?', None, 'sky', .6))
b('setup', LAB, "At first, they pictured the pet living on a wristwatch. In the end, it became a little keychain shaped like an egg.",
  [C('yokoi', [-1.4, -0.8], 'present', 'point proud', prop=EGG), C('maita', [1.4, -0.8], 'type', 'cheer clap', prop=EGGB, face=-1)],
  card=('A KEYCHAIN EGG', None, 'lemon', .6))
b('setup', LAB, "They called it Tamagotchi. The name mixes tamago, the Japanese word for egg, with a Japanese version of the word watch. Egg-watch.",
  [C('maita', [-1.2, -0.8], 'write', 'present smug', prop='sign:TAMAGOTCHI'), C('yokoi', [1.4, -0.8], 'laugh', 'point cheer', prop=EGG, face=-1)],
  card=('TAMA + WATCH', 'EGG-WATCH', 'mint', .4))
b('setup', LAB2, "The toy had a tiny black-and-white screen and only three buttons. First, an egg appears on the screen. Then it hatches. And surprise, you have a pet.",
  [C('maita', [-1.2, -0.8], 'present', 'surprised cheer', prop=EGG), C('yokoi', [1.4, -0.8], 'excited', 'clap wave', prop=EGGY, face=-1)],
  card=('EGG → PET', None, 'lemon', .7))
b('setup', LAB, "The whole thing was a bit smaller than a real egg, small enough to fit in a kid's hand. And the screen was only about two centimeters wide. That's less than the width of your thumb, and the entire pet lived inside it.",
  [C('maita', [-1.2, -0.8], 'present', 'proud point', prop=EGG), C('yokoi', [1.4, -0.8], 'wink', 'present laugh', prop=EGGB, face=-1)],
  card=('SCREEN: 2 CM WIDE', None, 'sky', .5))
b('setup', LAB2, "A baby pet needs lots of things. Food. Games. Cleaning up its poop. Medicine when it's sick. And the light turned off when it sleeps.",
  [C('maita', [-1.2, -0.8], 'count', 'type point', prop=EGG), C('yokoi', [1.4, -0.8], 'laugh', 'disgust shrug', prop=EGGB, face=-1)],
  card=('FEED. PLAY. CLEAN.', None, 'mint', .5))
b('setup', HOME_N, "And when the pet needed something, it beeped. Beep, beep, beep. If nobody answered, it got sad. And if you ignored it for too long, it died.",
  [C('girl', [-0.6, -3.0], 'scared', 'shock sad', prop=EGG), C('kid2', [0.8, -3.2], 'sleep', 'surprised', face=-1)],
  card=('BEEP! BEEP! BEEP!', None, 'berry', .2), fx='shake')
b('setup', LAB2, "Even harder, you couldn't pause it. A pet can't wait while you finish your homework. A well-cared-for pet lived about twelve days, on average.",
  [C('yokoi', [-1.4, -0.8], 'point', 'shrug think', prop=EGG), C('maita', [1.4, -0.8], 'cross', 'laugh wink', prop='paper', face=-1)],
  card=('NO PAUSE BUTTON', 'ABOUT 12 DAYS', 'sky', .3))
b('setup', SHIBUYA, "Before the launch, the team tested it with teenage girls in Tokyo. The girls loved it. So Bandai planned to sell it to teenage girls first.",
  [C('girl', [-1.4, -1.2], 'cheer', 'excited dance', prop=EGG, enter=[-6, -1.2]), C('girl2', [0.2, -1.2], 'excited', 'cheer clap', prop=EGGB, enter=[-6, -1.4]), C('maita', [1.8, -1.0], 'proud', 'wave', prop='paper', face=-1)],
  card=('GIRLS LOVED IT', 'TESTED IN TOKYO', 'lemon', .5))

b('setup', LAB2, "How you cared for your pet mattered. A pet that got lots of love and food grew into one kind of character. A pet that was ignored grew into another. The first version had several characters to find, and one called Mametchi was the favorite.",
  [C('maita', [-1.2, -0.8], 'present', 'point proud', prop=EGG), C('yokoi', [1.4, -0.8], 'excited', 'think cheer', prop=EGGY, face=-1)],
  card=('YOUR CARE = YOUR PET', None, 'lemon', .4))
b('setup', HOME_N, "Parents heard beeping coming from the bedroom late at night. Beep, beep. Is that the smoke alarm? No. It's just a very hungry pixel.",
  [C('mom', [-0.8, -3.2], 'suspicious', 'point confused', prop='sign:SMOKE?'), C('girl', [0.8, -3.0], 'embarrassed', 'wink shrug', prop=EGG, face=-1)],
  card=('A HUNGRY PIXEL', None, 'sky', .6))
b('setup', BANDAI, "Here's the clever part. Nobody could win a Tamagotchi, but everybody could be good at it. Every day was a new little job: feed it, play with it, clean up. A job that only you could do.",
  [C('boss', [-1.4, -0.8], 'think', 'point present', prop=EGG), C('maita', [1.4, -0.8], 'proud', 'cheer wave', face=-1, prop='paper')],
  card=('A JOB ONLY YOU CAN DO', None, 'mint', .5))
b('setup', HOME, "Think about how different this was. Most toys wait for you to play with them. A Tamagotchi doesn't wait. It decides when it's hungry, when it wants attention, and when it's time to beep.",
  [C('girl', [-0.6, -3.0], 'think', 'surprised point', prop=EGG), C('kid2', [0.8, -3.2], 'shrug', 'laugh cheer', prop=EGGB, face=-1)],
  card=('IT PLAYS WITH YOU', None, 'sky', .6))
# ================= MOCK
b('mock', BANDAI2, "But not everybody was excited. According to Smithsonian magazine, Bandai's own salespeople weren't impressed.",
  [C('sales', [-1.4, -0.8], 'bored', 'cross shrug', prop=EGG), C('boss', [1.4, -0.8], 'pitch', 'point nervous', prop='paper', face=-1)],
  card=('NOT IMPRESSED', None, 'slate', .6))
b('mock', SHOPW, "Some toy shops didn't order it at all. A toy with no goal, no winner, and no battles? Who would buy that?",
  [C('shop', [1.4, -0.4], 'laugh', 'cross point', face=-1), C('sales', [-1.4, -0.4], 'nervous', 'present sad', prop=EGG)],
  card=('NO GOAL. NO WINNER.', None, 'berry', .5))
b('mock', OFFICE, "And Wired magazine brushed it off as a digital Pet Rock. The Pet Rock was a silly craze in the nineteen-seventies. People paid for a plain rock in a box and called it a pet.",
  [C('critic', [1.4, -0.8], 'smug', 'laugh point', prop='sign:PET ROCK', face=-1), C('yokoi', [-1.4, -0.8], 'nervous', 'sad shrug', prop=EGG)],
  card=('"A DIGITAL PET ROCK"', None, 'berry', .2))
b('mock', SHOPW, "The shop owner looked at the shelves full of dolls, cars and board games. Those toys had goals. Those toys had winners. And he said, where's the fun in feeding a pixel?",
  [C('shop', [1.4, -0.4], 'think', 'confused shrug', face=-1), C('sales', [-1.4, -0.4], 'pitch', 'present point', prop=EGG)],
  card=('FEEDING A PIXEL?', None, 'slate', .6))
b('mock', BANDAI, "Still, Bandai went ahead. On November twenty-third, nineteen ninety-six, the Tamagotchi went on sale in Japan. And then something weird happened.",
  [C('boss', [-1.4, -0.8], 'determined', 'present cheer', prop=EGG), C('maita', [1.4, -0.8], 'excited', 'clap wave', face=-1, prop='sign:NOV 23')],
  card=('NOV 23, 1996', 'ON SALE IN JAPAN', 'lemon', .5), fx='flash')

b('mock', BANDAI2, "The salespeople rolled their eyes. The shop owners shrugged. And the magazine writers made jokes. Everybody was sure of the same thing: a toy that beeps at you all day will be forgotten in a week.",
  [C('sales', [-1.4, -0.8], 'bored', 'laugh cross', prop=EGG), C('critic', [1.4, -0.8], 'smug', 'laugh point', face=-1, prop='sign:A WEEK!')],
  card=('FORGOTTEN IN A WEEK?', None, 'berry', .6))
# ================= ESC 1
b('esc1', SHOPQ, "The shops sold out. Then they sold out again. Families put their names on waiting lists at several shops at once, just to get one.",
  [C('shop', [1.4, -0.4], 'shock', 'shrug write', face=-1, prop='paper'), C('mom', [-1.4, -0.4], 'angry', 'point sad', prop='sign:ME FIRST!', enter=[-6, -0.4])],
  card=('SOLD OUT!', None, 'lemon', .1), level=1, fx='shake')
b('esc1', TOKYO, "In just a few months, about four to five million Tamagotchis were sold in Japan, depending on which report you read.",
  [C('girl', [-1.4, -1.2], 'cheer', 'dance clap', prop=EGG, enter=[-6, -1.2]), C('girl2', [0.4, -1.2], 'excited', 'cheer point', prop=EGGB, enter=[6, -1.2], face=-1)],
  card=('4-5 MILLION', 'IN A FEW MONTHS', 'mint', .5), level=1)
b('esc1', BANDAI3, "Bandai could barely keep up. Reportedly, employees were even told not to carry bags with the Bandai logo, so nobody would think they were full of Tamagotchis and try to steal them.",
  [C('sales', [-1.4, -0.8], 'nervous', 'scared shrug', prop='bag'), C('boss', [1.4, -0.8], 'point', 'angry slam', face=-1, prop='paper')],
  card=('NO LOGO BAGS!', None, 'berry', .6), level=1)
b('esc1', HQ, "In March nineteen ninety-seven, Bandai tried a funny trick. Anyone who owned a thousand Bandai shares, tiny pieces of the company, got a free Tamagotchi. The next day, the share price went up by sixty yen.",
  [C('boss', [-1.4, 0.0], 'present', 'cheer point', prop=EGG), C('biz', [1.4, 0.0], 'excited', 'count laugh', prop='money', face=-1, enter=[6, 0.0])],
  card=('FREE EGG FOR SHAREHOLDERS', None, 'lemon', .4), level=1)

b('esc1', BANDAI3, "Bandai rushed to build more. According to Mental Floss, the company ramped up to about three million Tamagotchis a month. That's a lot of tiny eggs.",
  [C('boss', [-1.4, -0.8], 'pitch', 'cheer count', prop=EGG), C('sales', [1.4, -0.8], 'shock', 'type shrug', face=-1, prop='paper')],
  card=('3 MILLION A MONTH', None, 'mint', .5), level=1)
b('esc1', FACTORY, "Imagine a factory where little pink eggs roll by on a belt, one after another, all of them waiting to say beep.",
  [C('maita', [-1.2, -0.2], 'present', 'point laugh', prop=EGG, enter=[-6, -0.2]), C('yokoi', [1.4, -0.2], 'excited', 'cheer clap', prop=EGGB, face=-1)],
  card=('EGGS ON A BELT', None, 'lemon', .5), level=1)
# ================= ESC 2
b('esc2', SCHOOL2, "Then the Tamagotchis went to school. Kids hid them in bags, in pockets, under desks. Beep, beep, beep, right in the middle of math class.",
  [C('kid', [-1.4, -0.6], 'nervous', 'shock scared', prop=EGG), C('teacher', [1.4, -0.6], 'suspicious', 'angry point', face=-1, enter=[6, -0.6])],
  card=('BEEP IN CLASS', None, 'mint', .5), level=2, fx='shake')
b('esc2', SCHOOL2, "The first versions were stricter than a real teacher. If you didn't care for the pet, it could die in less than half a day. So kids checked on it every few minutes.",
  [C('kid2', [-1.4, -0.6], 'type', 'nervous shock', prop=EGGB), C('girl', [1.4, -0.6], 'scared', 'sad cheer', prop=EGG, face=-1)],
  card=('DEAD IN HALF A DAY', None, 'berry', .5), level=2)
b('esc2', SCHOOL2, "And the poop! Kids spent a big part of the day cleaning up pixel poop. Sometimes the pet pooped again right after you cleaned. And still, kids loved it. Weird, right?",
  [C('girl', [-1.4, -0.6], 'disgust', 'laugh point', prop=EGG), C('girl2', [1.4, -0.6], 'laugh', 'cheer clap', prop=EGGB, face=-1)],
  card=('PIXEL POOP', None, 'lemon', .2), level=2)
b('esc2', STATION, "Teachers weren't the only ones who had to listen. Imagine a train full of beeping eggs. For a while, it sounded like a whole city of tiny, hungry birds.",
  [C('girl', [-1.4, 0.0], 'nervous', 'scared laugh', prop=EGG), C('biz', [1.4, 0.0], 'confused', 'point shrug', prop=EGGB, face=-1)],
  card=('BEEP! BEEP! BEEP!', None, 'mint', .4), level=2)
b('esc2', SCHOOL, "Many schools banned them. One American principal wrote a memo, after some students got so upset about a dead pet that they needed the school nurse.",
  [C('princ', [1.4, -0.6], 'write', 'point angry', prop='paper', face=-1), C('kid', [-1.4, -0.6], 'cry', 'sad shrug', prop=EGG)],
  card=('SCHOOL BAN', None, 'slate', .3), level=2)
b('esc2', SCHOOL2, "Kids found sneaky tricks. Some took out the battery to freeze time, so their pet could wait while they were in class.",
  [C('kid', [-1.4, -0.6], 'wink', 'present wink', prop=EGG), C('kid2', [1.4, -0.6], 'excited', 'thumbs cheer', prop=EGGB, face=-1)],
  card=('BATTERY OUT = PAUSE', None, 'lemon', .4), level=2)
b('esc2', OFFICEB, "Grown-ups got hooked too. News reports at the time said some Japanese businessmen even canceled meetings, just to look after their pets.",
  [C('biz', [-1.4, -0.8], 'type', 'excited shrug', prop=EGG), C('boss', [1.4, -0.8], 'angry', 'point facepalm', face=-1, prop='paper')],
  card=('MEETING CANCELED', None, 'berry', .4), level=2)
b('esc2', HOME, "Grandmas and grandpas got dragged in, too. When a kid went on a trip, somebody had to babysit the egg. It was the strangest job in the family. Don't forget to feed it, please!",
  [C('mom', [-0.8, -3.2], 'confused', 'shrug think', prop=EGGY), C('kid', [0.8, -3.0], 'pitch', 'point cheer', prop='bag', face=-1)],
  card=('EGG-SITTER WANTED', None, 'sky', .5), level=2)
b('esc2', STAGE, "In nineteen ninety-seven, Yokoi and Maita even won an Ig Nobel Prize. That's a funny award for things that make people laugh, and then think. Theirs was in economics, for pulling millions of work hours into taking care of virtual pets.",
  [C('yokoi', [-1.4, 1.0], 'cheer', 'proud clap', prop='trophy'), C('maita', [1.4, 1.0], 'excited', 'cheer wave', prop=EGG, face=-1)],
  card=('IG NOBEL PRIZE', 'ECONOMICS, 1997', 'lemon', .3), level=2, fx='flash')

# ================= ESC 3
b('esc3', AIRPORT, "On May first, nineteen ninety-seven, the Tamagotchi flew to America. It cost around fifteen to eighteen dollars.",
  [C('pilot', [-1.4, 0.0], 'present', 'point wave', prop=EGG), C('girl', [1.4, 0.1], 'excited', 'cheer', prop=EGG, face=-1, enter=[6, 0.1])],
  card=('USA: MAY 1, 1997', '$15-$18', 'sky', .3), level=3)
b('esc3', SHOPNY, "A famous toy store in New York sold more than ten thousand of them in a couple of days. Kids and parents lined up. The shop could not keep them on the shelves.",
  [C('shop', [1.4, -0.4], 'shock', 'cheer count', face=-1, prop='money'), C('mom', [-1.4, -0.4], 'excited', 'dance point', prop=EGGB, enter=[-6, -0.4])],
  card=('10,000+ IN DAYS', None, 'mint', .2), level=3, fx='shake')
b('esc3', NEWS10, "By the middle of nineteen ninety-seven, about ten million Tamagotchis had been sold around the world.",
  [C('anchor', [-1.6, -0.6], 'talk', 'shock cheer', prop='mic'), C('host', [1.6, -0.6], 'excited', 'point clap', face=-1, prop=EGG)],
  card=('10 MILLION', 'MID-1997', 'lemon', .5), level=3)
b('esc3', HOME, "In America, the story had a twist. Some kids pretended the pets were aliens from a distant planet. And when a pet died, it hadn't really died. It had just gone home to its planet.",
  [C('kid', [-0.6, -3.0], 'excited', 'point cheer', prop=EGG), C('kid2', [0.8, -3.2], 'surprised', 'think laugh', prop=EGGB, face=-1)],
  card=('ALIEN PETS', 'GOING HOME', 'mint', .5), level=3)
b('esc3', HOME_N, "What happened when a pet died? In Japan, a little ghost and a gravestone showed up on the screen. In the American version, the pet floated away like an angel.",
  [C('girl', [-0.6, -3.0], 'cry', 'sad facepalm', prop=EGG), C('kid2', [0.8, -3.2], 'surprised', 'point shock', prop=EGGB, face=-1)],
  card=('GHOST... OR ANGEL', None, 'slate', .6), level=3)
b('esc3', GRAVE, "Some kids even held funerals for their dead pets. And a pet cemetery in England, run by a man named Terry Squires, reportedly set aside a corner for Tamagotchis.",
  [C('cem', [-1.4, -0.4], 'sad', 'point wave', prop='sign:R.I.P.'), C('girl2', [1.4, -0.4], 'cry', 'sad nervous', prop=EGGB, face=-1, enter=[6, -0.4])],
  card=('TAMAGOTCHI FUNERAL', None, 'slate', .3), level=3)
b('esc3', HOME, "Some child experts worried that kids were taking it too hard when a pet died. So Bandai fixed it. Later versions got a pause button, and a pet could wait while you were at school.",
  [C('mom', [-0.8, -3.2], 'think', 'point think', prop='book'), C('girl', [0.8, -3.0], 'excited', 'cheer thumbs', prop=EGG, face=-1)],
  card=('NEW: PAUSE BUTTON', None, 'mint', .6), level=3)
b('esc3', ARCADE, "Rivals jumped in right away. Other companies made their own virtual pets, and Bandai made new ones, too. According to Mental Floss, one called Digimon was aimed at boys.",
  [C('kid', [-1.4, -0.8], 'excited', 'point cheer', prop=EGGB), C('girl2', [1.4, -0.8], 'proud', 'present wave', prop=EGG, face=-1)],
  card=('COPYCATS!', None, 'berry', .4), level=3)
b('esc3', PARK, "Kids traded tips on the playground: which button to press, how to keep a pet alive longer. Some tricks spread like secret codes.",
  [C('kid', [-1.4, 0.4], 'wink', 'point present', prop=EGG), C('kid2', [1.4, 0.4], 'excited', 'thumbs cheer', prop=EGGB, face=-1)],
  card=('SECRET CODES', None, 'lemon', .5), level=3)
b('esc3', BANDAI4, "But then the craze cooled down. By nineteen ninety-eight, Bandai had made more Tamagotchis than it could sell.",
  [C('boss', [-1.4, -0.8], 'sad', 'facepalm shrug', prop='paper'), C('sales', [1.4, -0.8], 'nervous', 'shrug sad', face=-1, prop='bag')],
  card=('CRAZE COOLS', '1998', 'slate', .3), level=3)
b('esc3', SHOPW, "And the next holiday season, another fuzzy toy took over: the Furby, with its huge eyes. A lot of people thought the Tamagotchi was done.",
  [C('shop', [1.4, -0.4], 'smug', 'laugh cross', face=-1), C('girl2', [-1.4, -0.4], 'sad', 'shrug think', prop=EGGB)],
  card=('FURBY TAKES OVER', None, 'berry', .4), level=3)
b('esc3', OFFICE, "The doubters felt proud. Just a Pet Rock, right? Wrong.",
  [C('critic', [1.4, -0.8], 'smug', 'laugh proud', prop='sign:TOLD YOU!', face=-1), C('sales', [-1.4, -0.8], 'cheer', 'thumbs smug')],
  card=('BUT WAIT...', None, 'lemon', .6), level=3)
b('esc3', STORE, "Because the Tamagotchi never really went away. New versions kept coming, with colors, with infrared to link pets together, and later even a camera and Wi-Fi.",
  [C('girl', [-1.4, 0.0], 'cheer', 'present excited', prop=EGG), C('girl2', [1.4, 0.0], 'excited', 'point dance', prop=EGGY, face=-1)],
  card=('NEW VERSIONS', 'COLOR, LINKS, WI-FI', 'mint', .4), level=3)
b('esc3', NEWS82, "For its twentieth birthday in twenty seventeen, Bandai released a mini copy of the original. By then, Bandai said more than eighty-two million Tamagotchis had been sold.",
  [C('anchor', [-1.6, -0.6], 'talk', 'cheer shock', prop='mic'), C('boss', [1.6, -0.6], 'proud', 'present cheer', prop=EGG, face=-1)],
  card=('82 MILLION', 'SOLD, SAYS BANDAI', 'lemon', .6), level=3, fx='flash')

# ================= YOU SEE
b('esc3', STORE, "Today, old Tamagotchis are collector items. Some rare ones sell for hundreds of dollars. Not bad for a toy that cost about fifteen dollars.",
  [C('girl', [-1.4, 0.0], 'present', 'proud count', prop=EGG), C('shop', [1.4, 0.0], 'surprised', 'shock point', face=-1, prop='money')],
  card=('RARE ONES = HUNDREDS', 'OF DOLLARS', 'lemon', .4), level=3)
b('esc3', NEWS82, "So was it just a fad? In the nineties, the craze was huge, and then it cooled. But a fad usually disappears. This one kept coming back every few years, with a new shell, a new screen, and kids who had never seen the old ones.",
  [C('anchor', [-1.6, -0.6], 'think', 'point shrug', prop='mic'), C('host', [1.6, -0.6], 'smug', 'proud cheer', face=-1, prop=EGG)],
  card=('JUST A FAD?', None, 'sky', .3), level=3)
b('yousee', PARK, "You see, the doubters looked at the toy and saw a gadget with no goal. But kids looked at it and saw something alive that needed them.",
  [C('girl', [-1.4, 0.4], 'present', 'think proud', prop=EGG, enter=[-6, 0.4]), C('critic', [1.6, 0.4], 'confused', 'shrug think', face=-1, prop='sign:NO GOAL?', enter=[6, 0.4])],
  card=('IT NEEDED THEM', None, 'sky', .6))
b('yousee', PARK, "The Tamagotchi didn't ask you to win. It asked you to care. And that turned out to be a kind of fun almost nobody had planned for.",
  [C('maita', [-1.4, 0.4], 'proud', 'point cheer', prop=EGG), C('yokoi', [1.6, 0.4], 'laugh', 'thumbs proud', face=-1, prop=EGGB, enter=[6, 0.4])],
  card=('NOT WIN. CARE.', None, 'mint', .3))

# ================= PAYOFF
b('yousee', HOME_N, "And here's what the doubters missed. A game ends when you win. A pet never ends. There's always a next meal, a next game, a next beep. That's why people kept coming back.",
  [C('girl', [-0.6, -3.0], 'excited', 'point cheer', prop=EGG), C('kid2', [0.8, -3.2], 'sit', 'laugh think', prop=EGGB, face=-1)],
  card=('A PET NEVER ENDS', None, 'mint', .5))
b('payoff', BANDAI2, "So the salespeople who yawned? The shops that said no? The magazine that called it a Pet Rock?",
  [C('sales', [-1.4, -0.8], 'bored', 'shock facepalm'), C('critic', [1.4, -0.8], 'smug', 'confused sad', face=-1, prop='sign:PET ROCK')],
  card=('SO THE DOUBTERS?', None, 'berry', .5))
b('payoff', ARCADE, "A Pet Rock never needed feeding. The Tamagotchi needed feeding, cleaning, and games all day long. And it still sold more than eighty million.",
  [C('kid', [-1.4, -0.8], 'cheer', 'dance thumbs', prop=EGG), C('girl2', [1.4, -0.8], 'excited', 'cheer point', prop=EGGB, face=-1)],
  card=('80+ MILLION SOLD', None, 'lemon', .6), fx='flash')
b('payoff', STAGE, "And what about the two creators? Yokoi and Maita were called the father and mother of the Tamagotchi. And they got a very funny prize for it: that Ig Nobel.",
  [C('yokoi', [-1.4, 1.0], 'proud', 'cheer wave', prop=EGG), C('maita', [1.4, 1.0], 'laugh', 'clap wink', prop='trophy', face=-1)],
  card=('"FATHER + MOTHER"', 'OF THE TAMAGOTCHI', 'lemon', .5))
b('payoff', MUSEUM, "And in twenty twenty-five, the Tamagotchi was inducted into the World Video Game Hall of Fame, in the United States.",
  [C('maita', [-1.4, 0.6], 'proud', 'cheer wave', prop='trophy', enter=[-6, 0.6]), C('yokoi', [1.6, 0.6], 'cheer', 'clap dance', prop=EGG, face=-1, enter=[6, 0.6])],
  card=('HALL OF FAME', 'INDUCTED 2025', 'mint', .5))
b('payoff', LOT, "Not bad for a pet that lives in an egg, eats pixels, and never once needed a walk.",
  [C('yokoi', [-1.6, 0.0], 'proud', 'cheer dance', prop=EGG), C('maita', [0.0, 0.1], 'laugh', 'wink cheer', prop=EGGB), C('critic', [1.6, 0.2], 'facepalm', 'cry', face=-1, prop='sign:PET ROCK')],
  card=('NEVER NEEDED A WALK', None, 'lemon', .5), fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [C('yokoi', [-1.6, 0.0], 'wave', '', prop=EGG), C('maita', [0.0, 0.1], 'wave', '', prop=EGGB), C('critic', [1.6, 0.2], 'facepalm', '', prop='sign:PET ROCK', face=-1)],
  cm=cam('wide', ['yokoi', 'maita', 'critic'], 'out', 0), cms=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'tamagotchi_doubted_egg_pet', 'long': True,
  'highlight': ['Tamagotchi', 'Bandai', 'Yokoi', 'Maita', 'egg', 'pet', 'pets', 'Pet', 'Rock', 'banned', 'million', 'beep', 'Beep', 'Furby', 'pause', 'WiZ', 'Wired', 'Nobel', 'Fame', 'sold'],
  'caps': [['nineteen-nineties', '1990s'], ['nineteen-seventies', '1970s'], ['nineteen ninety-six', '1996'], ['nineteen ninety-seven', '1997'], ['nineteen ninety-eight', '1998'],
           ['twenty seventeen', '2017'], ['twenty twenty-five', '2025'], ['November twenty-third', 'Nov 23'], ['May first', 'May 1'], ['about four to five million', 'about 4-5 million'],
           ['four to five million', '4-5 million'], ['ten thousand', '10,000'], ['about ten million', 'about 10 million'], ['eighty-two million', '82 million'], ['eighty million', '80 million'],
           ['fifteen to eighteen dollars', '$15-$18'], ['sixty yen', '60 yen'], ['twelve days', '12 days'], ['a thousand', '1,000'], ['twentieth', '20th']],
  'cast': CAST,
  'thumb': {'top': 'THEY SAID IT WOULD FLOP', 'big': 'TAMAGOTCHI', 'pill': 'THEN 82 MILLION SOLD', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'critic', 'pose': 'laugh', 'prop': 'egg:#f26b9a', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
