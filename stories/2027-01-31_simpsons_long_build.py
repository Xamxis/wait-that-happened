# Generator for the 2027-01-31 long video (The Simpsons, the waiting-room doodle), 3D "cine" style, landscape. Made 2026-12-23 as stock (Vorrat).
# python3 stories/2027-01-31_simpsons_long_build.py <out.json>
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
LOBBY = {'type': 'startup', 'sign': 'WAITING ROOM', 'board': 'PLEASE\nWAIT', 'props': [{'type': 'armchair', 'at': [-3.4, -1.6]}, {'type': 'armchair', 'at': [3.4, -1.8], 'ry': -.4}, {'type': 'lampFloor', 'at': [3.6, -2.0]}]}
OFFICE = {'type': 'startup', 'sign': 'PRODUCER', 'board': 'TV SHOW\n???', 'props': [{'type': 'filingCabinet', 'at': [2.6, -2.4]}, {'type': 'coffeeCup', 'at': [-2.0, -1.4]}]}
ART = {'type': 'startup', 'sign': 'COMIC STRIP', 'board': 'LIFE IN\nHELL', 'props': [{'type': 'easel', 'at': [-2.8, -1.6]}, {'type': 'bookStack', 'at': [2.8, -1.4]}, {'type': 'lampFloor', 'at': [3.8, -2.2]}]}
BOARD = {'type': 'boardroom', 'sign': 'FOX', 'screen': 'NEW TV\nNETWORK'}
BOARD2 = {'type': 'boardroom', 'sign': 'FOX', 'screen': '13 EPISODES\n???'}
BOARD3 = {'type': 'boardroom', 'sign': 'FOX', 'screen': 'IT WORKS!'}
STUDIO = {'type': 'newsroom', 'screen': 'THE TRACEY\nULLMAN SHOW', 'sign': 'TV'}
STUDIO2 = {'type': 'newsroom', 'screen': 'SIMPSONS\nROASTING', 'sign': 'TV'}
NEWS = {'type': 'newsroom', 'screen': 'BARTMANIA!', 'sign': 'NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'DUMBEST\nTHING?', 'sign': 'NEWS'}
SHORTS = {'type': 'lab', 'board': 'DRAW!\nDRAW!', 'props': [{'type': 'easel', 'at': [-3.0, -1.6]}, {'type': 'easel', 'at': [3.0, -1.8]}, {'type': 'coffeeCup', 'at': [0.2, -1.4]}]}
LIVING = {'type': 'living', 'wall': '#d9a066', 'props': [{'type': 'armchair', 'at': [-4.6, -5.4]}, {'type': 'lampFloor', 'at': [2.4, -5.0]}]}
LIVING_N = {**LIVING, 'night': True}
LIVING_X = {'type': 'living', 'wall': '#d9a066', 'props': [{'type': 'armchair', 'at': [-4.6, -5.4]}, {'type': 'snowman', 'at': [3.4, -3.8], 's': .8}, {'type': 'giftBox', 'at': [-3.0, -2.0]}]}
SCHOOL = {'type': 'school', 'board': 'NO T-SHIRTS!'}
SHOP = {'type': 'supermarket', 'sign': 'T-SHIRTS', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'balloons', 'at': [3.0, -2.2]}, {'type': 'cardboardBox', 'at': [2.8, -1.6], 's': 1.2}]}
MALL = {'type': 'supermarket', 'sign': 'MALL SANTA', 'props': [{'type': 'giftBox', 'at': [-2.6, -1.4]}, {'type': 'balloons', 'at': [3.0, -2.2]}]}
TRACK = {'type': 'stadium', 'score': 'GREYHOUND\nRACE'}
PARK = {'type': 'park', 'props': [{'type': 'streetSign', 'at': [-3.8, -2.0]}, {'type': 'flowerBed', 'at': [3.4, -1.6]}]}
WHITE = {'type': 'hq', 'sign': 'WHITE HOUSE'}
WHITE_N = {'type': 'hq', 'sign': 'WHITE HOUSE', 'golden': True}
WRITERS = {'type': 'startup', 'sign': 'WRITERS', 'board': 'SIMPSONS\nREPLY', 'props': [{'type': 'filingCabinet', 'at': [2.6, -2.4]}, {'type': 'pizza', 'at': [-2.0, -1.4]}]}
CONCERT = {'type': 'concert', 'screen': 'SIMPSONS'}
MUSEUM = {'type': 'museum', 'sign': 'AWARDS', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
LOT = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [2.8, -1.4]}, {'type': 'cardboardBox', 'at': [-2.8, -1.4]}]}

def man(**kw):
    d = {'earrings': False, 'lashes': False}; d.update(kw); return d
CAST = {
 'gro': man(preset='artist1', skin='#f2c4a0', hair='#2a1d12', hairStyle='curly', shirt='#f5f5f0', glasses=True),
 'brooks': man(preset='host1', skin='#f0c8a8', hair='#8a8a92', hairStyle='slick', jacket='#2e3a5a', tie='#c8352b'),
 'diller': man(preset='ceo1', skin='#f0c8a8', hair='#cfcfd6', hairStyle='slick', jacket='#3a3a4a', tie='#2a5bd8'),
 'fox2': man(preset='investor1', skin='#c98f60', hair='#1d1d24', hairStyle='slick', vest='#2e7d32', tie='#ffd23f'),
 'anim': man(preset='artist2', skin='#e0a878', hair='#3b2416', hairStyle='ponytail', hoodie='#2fd6a3'),
 'anim2': {'preset': 'coder2', 'shirt': '#ff8a3d'},
 'actor': man(preset='host2', skin='#f2c4a0', hair='#6b4630', hairStyle='swoop', shirt='#ff4f7b'),
 'kid': {'preset': 'student1', 'shirt': '#ff4f7b'},
 'kid2': {'preset': 'student2', 'shirt': '#2fd6a3'},
 'mom': {'preset': 'grandma1', 'dress': '#3b6fd8', 'necklace': '#ffffff', 'skin': '#f5d0b0'},
 'pres': man(preset='ceo2', skin='#f2c4a0', hair='#cfcfd6', hairStyle='slick', jacket='#1d2a4a', tie='#c8352b'),
 'writer': man(preset='coder1', skin='#f5d0b0', hair='#3b2416', hairStyle='spiky', shirt='#6b4de6', glasses=True),
 'writer2': {'preset': 'founder2', 'hoodie': '#d63a3a'},
 'teacher': {'preset': 'teacher1', 'shirt': '#3b6fd8'},
 'clerk': man(preset='clerk1', shirt='#ffd23f'),
 'reporter': {'preset': 'reporter1', 'jacket': '#2a5bd8'},
 'dad': man(preset='builder1', skin='#f2c4a0', shirt='#ffffff', hair='#2a1d12', hairStyle='bald', build='round'),
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', LOBBY, "A man sketched a whole cartoon family in a waiting room. In a hurry. And it became TV's longest-running family.",
  [C('gro', [-1.0, 0.8], 'present', 'excited point cheer', prop='paper', enter=[-6, 0.8])],
  card=('WAITING-ROOM DOODLE', None, 'lemon', 0), fx='shake')
b('hook', BOARD2, "But the TV bosses doubted it could last. They said it can't even fill one full episode.",
  [C('diller', [-5.0, -3.4], 'cross', 'laugh shrug', prop='money'), C('fox2', [-3.6, -2.6], 'smug', 'point', face=-1, enter=[0, -0.8])],
  card=('"NOT A FULL EPISODE"', None, 'berry', .4))
b('hook', LIVING, "They were so wrong. It has now run for more than thirty-five years. This is the true story of The Simpsons.",
  [C('kid', [-0.8, -3.6], 'cheer', 'dance clap', enter=[-6, -3.6], prop='popcorn'), C('kid2', [0.8, -3.6], 'laugh', 'cheer', face=-1, enter=[6, -3.6])],
  card=('35+ YEARS', 'AND STILL GOING', 'mint', .5))
b('hook', LOT, "It started with one cartoonist who was just trying to save his comic strip.",
  [C('gro', [-1.0, 0.0], 'proud', 'think shrug', prop='book')],
  cm=cam('wide', 'gro', 'crane', 0), card=('SAVE HIS COMIC', None, 'sky', .6))

# ================= SETUP 1: Groening
b('setup', ART, "His name is Matt Groening. He draws a comic strip called Life in Hell. It's about everyday troubles, like school, work, and being a bit sad.",
  [C('gro', [-1.4, -0.8], 'write', 'point laugh present', prop='pen', enter=[-6, -0.8])],
  card=('LIFE IN HELL', 'A COMIC STRIP', 'lemon', .1))
b('setup', ART, "The strip started in a Los Angeles newspaper in nineteen eighty. People loved it. It was funny, and a little bit weird.",
  [C('gro', [-1.4, -0.8], 'proud', 'wave cheer', prop='book'), C('kid', [1.6, -0.6], 'laugh', 'point clap', face=-1, enter=[6, -0.6], prop='book')],
  card=('1980', 'LOS ANGELES', 'sky', .45))
b('setup', BOARD, "Meanwhile, in the nineteen eighties, a media boss named Rupert Murdoch is building a brand-new TV channel. It's called Fox. A fourth big network, next to the three that everyone already watches.",
  [C('diller', [-5.0, -3.4], 'pitch', 'point proud present', prop='tablet'), C('fox2', [-3.6, -2.6], 'cheer', 'clap', face=-1, enter=[0, -0.8])],
  card=('FOX', 'A BRAND-NEW CHANNEL', 'berry', .55))
b('setup', STUDIO, "In nineteen eighty-seven, Fox has a new show. It's called The Tracey Ullman Show, with sketches and silly songs. And it needs something extra.",
  [C('actor', [0.7, -0.5], 'present', 'pitch point wave', prop='mic')],
  card=('1987', 'THE TRACEY ULLMAN SHOW', 'sky', .1))
b('setup', OFFICE, "The producer is a man named James L. Brooks. He loved Groening's comic. So he has an idea: let's put tiny cartoons between the sketches.",
  [C('brooks', [-1.4, -0.8], 'pitch', 'point think excited', prop='paper', enter=[-6, -0.8]), C('gro', [1.6, -0.6], 'surprised', 'think nod' if False else 'think', face=-1, prop='book', enter=[6, -0.6])],
  card=('TINY CARTOONS', 'BETWEEN THE SKETCHES', 'mint', .5))
b('setup', LOBBY, "Groening comes to Brooks's office for a meeting. And he waits in the lobby. Then, so the story goes, he realizes a big problem.",
  [C('gro', [-1.0, 0.8], 'nervous', 'think shock', prop='book', enter=[-6, 0.8])],
  card=('WAITING . . .', None, 'slate', .3))
b('setup', LOBBY, "If he uses his Life in Hell characters, he might lose the rights to them. That means he'd no longer own his own drawings!",
  [C('gro', [-1.0, 0.8], 'shock', 'scared facepalm', prop='book')],
  card=('LOSE THE RIGHTS?', None, 'berry', .3), fx='shake')
b('setup', LOBBY, "So he grabs a pen and thinks fast. In the lobby, he sketches a brand-new family. A dad, a mom, a boy, and two girls. Fast and messy.",
  [C('gro', [-1.0, 0.8], 'write', 'excited cheer point', prop='pen')],
  card=('A NEW FAMILY', 'DRAWN IN A HURRY', 'lemon', .55))
b('setup', LOBBY, "Note: some people tell this story a little differently. But this is the version most people repeat. And it's a good one.",
  [C('gro', [-1.0, 0.8], 'wink', 'shrug laugh', prop='paper')],
  card=('MOST-TOLD VERSION', None, 'sky', .55))
b('setup', ART, "He names them after his own family. His dad is Homer. His mom is Marge. His little sisters are Lisa and Maggie.",
  [C('gro', [-1.4, -0.8], 'present', 'point proud', prop='paper'), C('dad', [1.6, -0.6], 'laugh', 'wave', face=-1, enter=[6, -0.6])],
  card=('HOMER · MARGE', 'LISA · MAGGIE', 'mint', .45))
b('setup', ART, "And the boy? Groening says it would be too obvious to use his own name. So he scrambles the letters of the word brat. And out comes Bart.",
  [C('gro', [-1.4, -0.8], 'think', 'wink laugh point', prop='pen'), C('kid', [1.6, -0.6], 'cheer', 'dance', face=-1, enter=[6, -0.6])],
  card=('BRAT → BART', 'SAME LETTERS!', 'lemon', .55))
b('setup', ART, "Even the town gets a name. Springfield. Groening picked it because it's one of the most common town names in America. Almost everybody lives near a Springfield.",
  [C('gro', [-1.4, -0.8], 'present', 'point shrug', prop='sign:SPRINGFIELD'), C('kid2', [1.6, -0.6], 'surprised', 'think', face=-1, enter=[6, -0.6])],
  card=('SPRINGFIELD', 'A VERY COMMON NAME', 'sky', .5))

# ================= SETUP 2: the shorts
b('setup', STUDIO, "On April nineteenth, nineteen eighty-seven, the first little cartoon airs. It's only about a minute long. The family sits and grumbles about bedtime.",
  [C('actor', [0.7, -0.5], 'point', 'present laugh', prop='mic')],
  card=('APRIL 19, 1987', 'THE FIRST SHORT', 'lemon', .1))
b('setup', LIVING_N, "Nobody expects much. The cartoons are tiny. They sit between the sketches. People get up for snacks.",
  [C('kid', [-0.8, -3.6], 'bored', 'think', prop='popcorn', enter=[-6, -3.6]), C('kid2', [0.8, -3.6], 'shrug', 'wave', face=-1, enter=[6, -3.6])],
  card=('JUST A MINUTE', None, 'slate', .4))
b('setup', SHORTS, "And the drawings? Rough. Groening sent simple sketches, expecting the animators to clean them up. Instead, they just traced them. So the first cartoons looked wobbly and crooked.",
  [C('anim', [-1.6, 0.4], 'write', 'laugh shrug point', prop='pen', enter=[-6, 0.4]), C('anim2', [1.6, 0.4], 'type', 'laugh', face=-1, prop='paper', enter=[6, 0.4])],
  card=('TRACED!', 'WOBBLY AND ROUGH', 'berry', .35))
b('setup', SHORTS, "Then there is the color. The family is bright yellow. A colorist named Gyorgyi Peluce picked it, because the kids have no hairline, and normal skin color looked strange.",
  [C('anim', [-1.6, 0.4], 'present', 'proud point', prop='paper'), C('anim2', [1.6, 0.4], 'excited', 'think cheer', face=-1)],
  card=('WHY YELLOW?', None, 'lemon', .5))
b('setup', SHORTS, "Groening loved it. He said: Marge is yellow with blue hair? That's hilarious. Let's do it! And that's how they got their famous look.",
  [C('gro', [-1.6, 0.4], 'laugh', 'cheer point', prop='book', enter=[-6, 0.4]), C('anim', [1.6, 0.4], 'laugh', 'proud', face=-1)],
  card=('"LET\'S DO IT!"', None, 'lemon', .3))
b('setup', STUDIO, "And the voices? Two cast members from the show do them. Dan Castellaneta plays Homer. Julie Kavner plays Marge.",
  [C('actor', [0.7, -0.5], 'present', 'wave point', prop='mic')],
  card=('HOMER + MARGE', 'TWO VOICES', 'mint', .4))
b('setup', STUDIO, "Nancy Cartwright came to try out for Lisa. But she liked the boy's part better. So she asked to read for Bart. And she got it.",
  [C('actor', [0.7, -0.5], 'surprised', 'excited wink cheer', prop='mic')],
  card=('TRIED FOR LISA', 'GOT BART', 'sky', .3))
b('setup', LIVING, "Slowly, people start to notice. The little cartoons are the funniest part! Grown-ups and kids both laugh. And the family keeps coming back.",
  [C('kid', [-0.8, -3.6], 'laugh', 'point cheer', prop='popcorn'), C('dad', [0.8, -3.6], 'laugh', 'clap', face=-1, prop='coffee', enter=[6, -3.6])],
  card=('FUNNIEST PART!', None, 'lemon', .4))
b('setup', STUDIO, "In the end, there are forty-eight little shorts, spread over three seasons. And the viewers keep asking for more.",
  [C('actor', [0.7, -0.5], 'cheer', 'clap', prop='clapper')],
  card=('48 SHORTS', '3 SEASONS', 'mint', .4))

b('setup', LIVING, "Think of it like a snack between meals. A tiny cartoon is short and sweet. But a whole half-hour is a full dinner. Could this family carry a whole dinner?",
  [C('kid', [-0.8, -3.6], 'think', 'confused shrug', prop='popcorn'), C('dad', [0.8, -3.6], 'cheer', 'laugh point', face=-1, prop='burger', enter=[6, -3.6])],
  card=('SNACK vs DINNER', None, 'sky', .45))

# ================= MOCK: Fox doubts
b('setup', BOARD2, "So Fox wants a real show. A half-hour, every week, in prime time. That's the time in the evening when the most people watch TV.",
  [C('diller', [-5.0, -3.4], 'think', 'point nervous', prop='contract'), C('brooks', [-3.6, -2.6], 'pitch', 'present proud', face=-1, enter=[0, -0.8], prop='paper')],
  card=('PRIME TIME', 'THE BEST SLOT', 'sky', .6))
b('mock', BOARD2, "But the boss at Fox, Barry Diller, is nervous. A cartoon for grown-ups, in prime time? Nobody had a big hit like that since The Flintstones, back in the nineteen sixties.",
  [C('diller', [-5.0, -3.4], 'cross', 'shrug laugh', prop='money'), C('fox2', [-3.6, -2.6], 'smug', 'laugh', face=-1, enter=[0, -0.8])],
  card=('SINCE THE FLINTSTONES', '1960s', 'berry', .5))
b('mock', BOARD2, "And thirteen episodes cost millions of dollars. Fox worries that a one-minute cartoon can't fill a whole half-hour. Will people get bored?",
  [C('diller', [-5.0, -3.4], 'think', 'count shock', prop='money'), C('fox2', [-3.6, -2.6], 'cross', 'shrug', face=-1)],
  card=('13 EPISODES', 'COST MILLIONS', 'lemon', .1))
b('mock', BOARD2, "So Fox makes a different offer. How about three short cartoons, seven minutes each, in one episode? Plus four special shows.",
  [C('diller', [-5.0, -3.4], 'pitch', 'present point', prop='paper'), C('fox2', [-3.6, -2.6], 'smug', 'laugh clap', face=-1)],
  card=('3 x 7 MINUTES', 'FOX\'S OFFER', 'sky', .5), fx='shake')
b('mock', BOARD2, "Brooks says no. It's full episodes, or nothing. And Fox does not even get a test show first.",
  [C('brooks', [-5.0, -3.4], 'slam', 'angry cross', prop='contract'), C('diller', [-3.6, -2.6], 'shock', 'think', face=-1, enter=[0, -0.8])],
  card=('"FULL EPISODES"', 'JAMES L. BROOKS', 'berry', .3), fx='shake')
b('mock', BOARD2, "In the end, Diller gives in. Partly because he wants to keep Brooks happy. The order is thirteen half-hour episodes. No pilot. No test run.",
  [C('diller', [-5.0, -3.4], 'write', 'shrug sad', prop='contract'), C('brooks', [-3.6, -2.6], 'cheer', 'proud', face=-1, enter=[0, -0.8])],
  card=('NO PILOT', 'JUST GO!', 'lemon', .6))

# ================= ESC 1: first episode
b('esc1', SHORTS, "Now the animators have a big job. Whole half-hour episodes! And the work is slow. Every drawing has to be sent far away to be finished.",
  [C('anim', [-1.6, 0.4], 'type', 'nervous shock', prop='paper'), C('anim2', [1.6, 0.4], 'write', 'facepalm', face=-1, prop='pen')],
  card=('HALF-HOUR EPISODES', None, 'slate', .3), level=1)
b('esc1', SHORTS, "The plan is to start in the fall of nineteen eighty-nine. But the first episode comes back looking bad. Much of the animation has to be done again.",
  [C('anim', [-1.6, 0.4], 'sad', 'cry facepalm', prop='paper'), C('brooks', [1.6, 0.4], 'angry', 'point slam', face=-1, enter=[6, 0.4])],
  card=('DO IT AGAIN!', None, 'berry', .55), level=1, fx='shake')
b('esc1', BOARD2, "So the big start is pushed back. That was a scary delay for a brand-new channel that needed a hit.",
  [C('diller', [-5.0, -3.4], 'facepalm', 'nervous cry', prop='tablet'), C('fox2', [-3.6, -2.6], 'shock', 'sad', face=-1)],
  card=('DELAYED', None, 'slate', .6), level=1)
b('esc1', LIVING_X, "Instead, they pick a different episode. A Christmas one. It's called Simpsons Roasting on an Open Fire.",
  [C('dad', [-0.8, -3.6], 'present', 'proud wave', prop='sign:XMAS', enter=[-6, -3.6]), C('kid', [0.8, -3.6], 'cheer', 'dance', face=-1, enter=[6, -3.6])],
  card=('DEC. 17, 1989', 'CHRISTMAS SPECIAL', 'mint', .5), level=1)
b('esc1', MALL, "Here's the story. Dad Homer loses his Christmas bonus. So he takes a secret job as a mall Santa, to pay for presents.",
  [C('dad', [-1.6, 0.4], 'present', 'sad cheer', prop='money', enter=[-6, 0.4]), C('kid2', [1.6, 0.4], 'surprised', 'point laugh', face=-1, enter=[6, 0.4])],
  card=('MALL SANTA', None, 'lemon', .5), level=1)
b('esc1', TRACK, "Then he bets all of his money on a racing dog. A long shot, ninety-nine to one. And the dog finishes last.",
  [C('dad', [-1.6, 0.4], 'cheer', 'shock facepalm cry', prop='cheque:$99 TO 1'), C('clerk', [1.6, 0.4], 'laugh', 'shrug', face=-1, enter=[6, 0.4])],
  card=('99 TO 1', 'LAST PLACE', 'berry', .5), level=1)
b('esc1', LIVING_X, "But the dog's owner throws him away. And Bart says: Dad, we have to keep him! So the family adopts the loser. His name is Santa's Little Helper.",
  [C('kid', [-0.8, -3.6], 'cheer', 'point dance', enter=[-6, -3.6], prop='teddy' if False else 'ball'), C('dad', [0.8, -3.6], 'proud', 'laugh', face=-1, enter=[6, -3.6])],
  card=("SANTA'S LITTLE HELPER", None, 'mint', .6), level=1)
b('esc1', STUDIO2, "About thirteen million homes tune in that night. It's Fox's second-biggest hit up to then. The first episode wasn't perfect. But people loved the family.",
  [C('reporter', [0.7, -0.5], 'cheer', 'clap point', prop='paper')],
  card=('13 MILLION HOMES', None, 'lemon', .1), level=1)
b('esc1', LIVING, "Then, in January nineteen ninety, the show starts its weekly run. And within two months, it's one of the top fifteen shows in the whole country.",
  [C('kid', [-0.8, -3.6], 'cheer', 'dance clap', prop='popcorn', enter=[-6, -3.6]), C('dad', [0.8, -3.6], 'excited', 'cheer', face=-1, prop='donut' if False else 'coffee', enter=[6, -3.6])],
  card=('TOP 15', 'IN TWO MONTHS', 'mint', .5), level=1)

# ================= ESC 2: Bartmania
b('esc2', SHOP, "And then comes Bartmania. Kids everywhere want Bart on their T-shirts. On some days, shops sell as many as one million shirts. In a single day!",
  [C('clerk', [-1.6, 0.4], 'present', 'excited cheer', prop='sign:BART', enter=[-6, 0.4]), C('kid', [1.6, 0.4], 'cheer', 'dance point', face=-1, enter=[6, 0.4], prop='bag')],
  card=('1 MILLION', 'SHIRTS IN A DAY', 'lemon', .5), level=2, fx='shake')
b('esc2', SHOP, "Mugs, posters, lunch boxes, and talking Bart dolls. In the first fourteen months, all this stuff brings in about two billion dollars.",
  [C('clerk', [-1.6, 0.4], 'count', 'cheer proud', prop='money'), C('kid2', [1.6, 0.4], 'excited', 'point clap', face=-1, enter=[6, 0.4], prop='bag')],
  card=('$2 BILLION', 'IN 14 MONTHS', 'mint', .45), level=2)
b('esc2', SCHOOL, "But not everybody is happy. Bart's shirts say things like: Underachiever, and proud of it, man! Some schools ban them.",
  [C('teacher', [-0.6, -3.6], 'angry', 'point slam', prop='sign:UNDERACHIEVER', enter=[-6, -3.6]), C('kid', [1.0, -3.6], 'smug', 'laugh', face=-1, enter=[6, -3.6])],
  cm=cam('mid', ['teacher', 'kid'], 'in', 10),
  card=('BANNED!', 'AT SOME SCHOOLS', 'berry', .5), level=2)
b('esc2', SCHOOL, "Some parents say Bart is a bad role model. Underachiever means somebody who doesn't try hard. And that's not what teachers want kids to learn.",
  [C('teacher', [-0.6, -3.6], 'shrug', 'angry think', prop='book'), C('kid2', [1.0, -3.6], 'confused', 'shrug', face=-1)],
  card=('"BAD ROLE MODEL"', None, 'slate', .5), level=2)
b('esc2', NEWS2, "Then, in October nineteen ninety, the First Lady of the United States, Barbara Bush, is asked about the show. In a magazine interview, she says it was the dumbest thing she had ever seen.",
  [C('mom', [0.7, -0.5], 'smug', 'point shrug', prop='paper', enter=[5, -0.5])],
  card=('"DUMBEST THING"', 'THE FIRST LADY, 1990', 'berry', .5), level=2, fx='shake')
b('esc2', NEWS2, "But she added: it's a family thing, and I guess it's clean. Hardly anyone repeated that second part. Headlines only said dumbest.",
  [C('mom', [0.7, -0.5], 'think', 'shrug wave', prop='paper'), C('reporter', [-0.6, -0.4], 'present', 'point', face=-1, prop='mic')],
  card=('"IT\'S CLEAN"', None, 'sky', .3), level=2)
b('esc2', WRITERS, "The Simpsons writers do not stay quiet. They write a letter. And they sign it: Marge Simpson.",
  [C('writer', [-1.4, -0.8], 'write', 'laugh point', prop='pen', enter=[-6, -0.8]), C('writer2', [1.6, -0.6], 'laugh', 'clap', face=-1, prop='paper', enter=[6, -0.6])],
  card=('A LETTER FROM MARGE', None, 'lemon', .5), level=2)
b('esc2', WRITERS, "It says: ma'am, if we're the dumbest thing you ever saw, Washington must be a good deal different. Ouch!",
  [C('writer', [-1.4, -0.8], 'present', 'laugh point', prop='paper'), C('writer2', [1.6, -0.6], 'laugh', 'cheer', face=-1)],
  card=('"WASHINGTON MUST BE DIFFERENT"', None, 'berry', .4), level=2)
b('esc2', WHITE, "And what does the First Lady do? She writes back. She says: I'm glad you spoke your mind. I foolishly didn't know you had one. And she asks them to forgive a loose tongue.",
  [C('mom', [-1.6, 1.0], 'write', 'proud wave', prop='pen', enter=[-6, 1.0]), C('pres', [1.6, 0.9], 'laugh', 'point', face=-1, enter=[6, 0.9])],
  card=('"FORGIVE A LOOSE TONGUE"', None, 'mint', .6), level=2)

# ================= ESC 3: vs the big NBC show + the president
b('esc3', BOARD, "Now Fox makes a bold move. Its channel is still small and new. So it puts The Simpsons on Thursday night, at eight o'clock. Right against the biggest show on TV, on NBC.",
  [C('diller', [-5.0, -3.4], 'pitch', 'point proud', prop='tablet'), C('fox2', [-3.6, -2.6], 'shock', 'nervous', face=-1, enter=[0, -0.8])],
  card=("NBC'S #1 SHOW", 'SAME TIME SLOT', 'berry', .65), level=3)
b('esc3', STUDIO2, "The first episode in that slot is called Bart Gets an F. On October eleventh, nineteen ninety. Bart fails his tests and has to repeat the grade.",
  [C('reporter', [0.7, -0.5], 'present', 'point talk', prop='paper')],
  card=('BART GETS AN "F"', 'OCT. 11, 1990', 'lemon', .1), level=3)
b('esc3', SCHOOL, "He studies like crazy for a big exam. He gets a D-minus. That's not good. But for Bart, it's a victory. And the audience cheers.",
  [C('kid', [-0.6, -3.6], 'cheer', 'dance proud', prop='paper', enter=[-6, -3.6]), C('teacher', [1.0, -3.6], 'shrug', 'think', face=-1, prop='book')],
  cm=cam('mid', ['kid', 'teacher'], 'in', 10), card=('D-MINUS!', 'A VICTORY', 'mint', .4), level=3)
b('esc3', LIVING_N, "The numbers come in. About thirty-three million people watched. It was the most-watched show Fox had ever aired. And it almost tied the giant NBC show.",
  [C('kid', [-0.8, -3.6], 'cheer', 'dance clap', prop='popcorn'), C('dad', [0.8, -3.6], 'cheer', 'laugh', face=-1, prop='coffee')],
  card=('33.6 MILLION', 'FOX\'S BIGGEST EVER', 'lemon', .1), level=3, fx='shake')
b('esc3', BOARD3, "At Fox, bosses are jumping for joy. The tiny channel that nobody believed in was now fighting the biggest network shows. And the reason was a yellow cartoon family.",
  [C('diller', [-5.0, -3.4], 'cheer', 'dance clap', prop='money'), C('fox2', [-3.6, -2.6], 'excited', 'cheer', face=-1, enter=[0, -0.8])],
  card=('FOX IS BACK!', None, 'mint', .5), level=3)
b('esc3', BOARD3, "Not everything went smoothly, though. For the whole next season, the NBC show kept winning the Thursday fight. It finished the year in fifth place. The Simpsons was thirty-eighth.",
  [C('fox2', [-5.0, -3.4], 'sad', 'shrug sad', prop='paper'), C('diller', [-3.6, -2.6], 'think', 'nervous', face=-1, enter=[0, -0.8])],
  card=('5TH vs 38TH', 'SEASON TWO', 'slate', .5), level=3)
b('esc3', STUDIO2, "But the show did not give up. In the third season, an episode called Homer at the Bat finally beat the big NBC show.",
  [C('reporter', [0.7, -0.5], 'cheer', 'clap point', prop='clapper')],
  card=('HOMER AT THE BAT', 'THEY WIN!', 'lemon', .5), level=3)
b('esc3', PARK, "In nineteen ninety-two, The Simpsons got a new, very famous critic. The President of the United States, George Bush.",
  [C('pres', [-1.6, 0.6], 'point', 'think angry', prop='mic', enter=[-6, 0.6]), C('reporter', [1.6, 0.6], 'present', 'point', face=-1, prop='paper', enter=[6, 0.6])],
  card=('THE PRESIDENT', 'JANUARY 1992', 'sky', .6), level=3)
b('esc3', WHITE_N, "In a speech about families, he said that America should be more like the Waltons, and less like the Simpsons. The Waltons was an old, sweet TV family from the nineteen seventies.",
  [C('pres', [-1.6, 1.0], 'pitch', 'point present', prop='mic'), C('mom', [1.6, 0.9], 'clap', 'proud', face=-1, enter=[6, 0.9])],
  card=('"MORE LIKE THE WALTONS"', None, 'berry', .35), level=3)
b('esc3', WRITERS, "Three days later, the writers answered. Bart looked at the camera and said: hey, we're just like the Waltons. We're praying for an end to the Depression, too.",
  [C('writer', [-1.4, -0.8], 'laugh', 'cheer point', prop='pen'), C('writer2', [1.6, -0.6], 'laugh', 'clap', face=-1, prop='paper')],
  card=('THREE DAYS LATER', None, 'lemon', .1), level=3)
b('esc3', LIVING, "That joke was famous right away. The Depression was a time in the nineteen thirties when many families had no money. It was the Waltons' time, too. Get it?",
  [C('kid', [-0.8, -3.6], 'laugh', 'point clap', prop='popcorn'), C('dad', [0.8, -3.6], 'laugh', 'cheer', face=-1, enter=[6, -3.6], prop='coffee')],
  card=('BEST COMEBACK', None, 'mint', .5), level=3)

# ================= YOU SEE
b('yousee', SHORTS, "You see, the people behind The Simpsons never just said sorry. They made a joke. Every time someone said the show was dumb, it only got bigger.",
  [C('gro', [-1.6, 0.4], 'present', 'point laugh proud', prop='book'), C('writer', [1.6, 0.4], 'cheer', 'laugh', face=-1, prop='pen', enter=[6, 0.4])],
  card=('JOKES, NOT SORRY', None, 'sky', .4))
b('yousee', SHORTS, "And remember the nervous bosses? The ones who said a cartoon could not fill a full episode? The show made them look wrong, again and again.",
  [C('diller', [-1.6, 0.4], 'shrug', 'facepalm laugh', prop='money', enter=[-6, 0.4]), C('brooks', [1.6, 0.4], 'smug', 'laugh', face=-1, prop='paper')],
  card=('NERVOUS BOSSES', 'WRONG AGAIN', 'berry', .35))

# ================= PAYOFF
b('payoff', CONCERT, "In nineteen ninety-seven, it passed The Flintstones as the longest-running animated show in American prime time. Then, in two thousand nine, it passed a cowboy show called Gunsmoke, as the longest-running scripted show in prime time.",
  [C('actor', [-1.6, 1.0], 'cheer', 'dance clap', prop='mic', enter=[-6, 1.0]), C('reporter', [1.6, 0.9], 'present', 'point', face=-1, prop='paper', enter=[6, 0.9])],
  card=('LONGEST-RUNNING', None, 'lemon', .1))
b('payoff', MUSEUM, "Today, it has aired more than eight hundred episodes. It has won dozens of Emmy awards. And it holds a world record for the most famous guest stars in one TV show.",
  [C('actor', [-1.6, 0.6], 'present', 'proud point', prop='trophy', enter=[-6, 0.6]), C('gro', [1.6, 0.6], 'excited', 'clap cheer', face=-1, enter=[6, 0.6])],
  card=('800+ EPISODES', 'DOZENS OF EMMYS', 'mint', .2))
b('payoff', LIVING, "Kids who first watched Bart are now parents. And their kids watch Bart, too. Same yellow family. Same couch.",
  [C('kid', [-0.8, -3.6], 'cheer', 'dance clap', prop='popcorn'), C('mom', [0.8, -3.6], 'laugh', 'wave', face=-1, enter=[6, -3.6])],
  card=('SAME COUCH', 'NEW GENERATIONS', 'sky', .5))
b('payoff', ART, "And Groening's old comic? He kept the rights, just like he wanted. Life in Hell ran for more than thirty years, until twenty twelve.",
  [C('gro', [-1.4, -0.8], 'proud', 'cheer thumbs', prop='book'), C('kid', [1.6, -0.6], 'cheer', 'clap', face=-1, enter=[6, -0.6], prop='book')],
  card=('HE KEPT IT', 'LIFE IN HELL, 1980-2012', 'lemon', .3))
b('payoff', PARK, "Think about that. The yellow family on your screen began as a quick sketch by a worried cartoonist. And the bosses who doubted it can still see it everywhere, on shirts, mugs, and toys.",
  [C('kid', [-1.6, 0.6], 'cheer', 'dance point', prop='bag', enter=[-6, 0.6]), C('kid2', [1.6, 0.6], 'excited', 'clap cheer', face=-1, prop='sign:BART', enter=[6, 0.6])],
  card=('EVERYWHERE', None, 'mint', .5))
b('payoff', LOBBY, "So that waiting-room doodle, drawn in a hurry to protect a comic strip, turned into the longest-running family on American TV. All because one cartoonist was worried about his rights.",
  [C('gro', [-1.0, 0.8], 'proud', 'cheer dance', prop='paper'), C('diller', [1.6, 0.9], 'facepalm', 'cry', face=-1, prop='money', enter=[6, 0.9])],
  card=('A WAITING-ROOM DOODLE', 'NOW A TV LEGEND', 'lemon', .5), fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [C('gro', [-1.6, 0.0], 'wave', '', prop='paper'), C('kid', [0.0, 0.1], 'wave', ''), C('diller', [1.6, 0.2], 'facepalm', '', prop='money', face=-1)],
  cm=cam('wide', ['gro', 'kid', 'diller'], 'out', 0), cms=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'simpsons_waiting_room_doodle', 'long': True,
  'highlight': ['Simpsons', 'Groening', 'Bart', 'Homer', 'Marge', 'Lisa', 'Maggie', 'Fox', 'family', 'cartoon', 'episode', 'episodes', 'million', 'billion', 'yellow', 'rights', 'comic', 'Brooks', 'waiting', 'doodle', 'Springfield', 'prime'],
  'caps': [['nineteen eighty-seven', '1987'], ['nineteen eighty-nine', '1989'], ['nineteen ninety-seven', '1997'], ['nineteen ninety-two', '1992'], ['nineteen ninety', '1990'], ['nineteen eighty', '1980'],
           ['two thousand nine', '2009'], ['twenty twelve', '2012'], ['April nineteenth', 'April 19'], ['October eleventh', 'October 11'], ['forty-eight', '48'], ['thirteen million', '13 million'],
           ['thirty-three million', '33 million'], ['two billion dollars', '$2 billion'], ['one million', '1 million'], ['eight hundred', '800'], ['ninety-nine to one', '99 to 1'], ['thirty-five years', '35 years'], ['thirty-eighth', '38th']],
  'cast': CAST,
  'thumb': {'top': 'DRAWN IN A WAITING ROOM', 'big': 'THE SIMPSONS', 'pill': 'THE BOSSES SAID IT WOULD FAIL', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'diller', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
