# Generator for the 2027-01-24 long video (Atari E.T., the game buried in the desert), 3D "cine" style, landscape. Made 2026-12-23 as stock (Vorrat).
# python3 stories/2027-01-24_atari_et_long_build.py <out.json>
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

# ---------------- colors
GOLD, GREY, RED = '#e8a33a', '#9a9aa6', '#c8352b'
# ---------------- locations
DESERT_N = {'type': 'desert', 'night': True, 'props': [{'type': 'cactus', 'at': [-4.4, -3.2]}, {'type': 'barrier', 'at': [3.8, -2.4]}, {'type': 'trashBag', 'at': [-3.2, -1.4]}, {'type': 'trashBag', 'at': [-3.6, -1.9]}]}
DESERT_T = {'type': 'desert', 'night': True, 'props': [{'type': 'truck', 'at': [-4.6, -3.4], 'ry': .5}, {'type': 'cardboardBox', 'at': [3.0, -1.6]}, {'type': 'cardboardBox', 'at': [3.4, -2.0], 's': 1.2}, {'type': 'barrier', 'at': [-3.2, -1.4]}]}
DIG = {'type': 'desert', 'props': [{'type': 'constructionCrane', 'at': [-5.0, -5.0]}, {'type': 'barrier', 'at': [3.8, -2.4]}, {'type': 'barrier', 'at': [-3.6, -1.6]}, {'type': 'cardboardBox', 'at': [3.0, -1.4]}, {'type': 'pallet', 'at': [-2.8, -2.4]}]}
DIG2 = {'type': 'desert', 'golden': True, 'props': [{'type': 'forklift', 'at': [4.4, -3.0], 'ry': -.6}, {'type': 'barrier', 'at': [-3.6, -1.6]}, {'type': 'toolbox', 'at': [-2.6, -1.0]}, {'type': 'cardboardBox', 'at': [3.0, -1.4]}]}
TAVERN = {'type': 'diner', 'props': [{'type': 'arcade', 'at': [-4.4, -4.4], 'col': '#2a5bd8'}, {'type': 'jukebox', 'at': [4.2, -4.6]}]}
LIVING80 = {'type': 'living', 'tv': False, 'wall': '#8a6a4a', 'props': [{'type': 'armchair', 'at': [-4.6, -5.4]}, {'type': 'lampFloor', 'at': [2.4, -5.0]}, {'type': 'arcade', 'at': [4.4, -5.2], 'col': '#e8a33a'}]}
LIVING_N = {**LIVING80, 'night': True}
WARNER = {'type': 'boardroom', 'sign': 'WARNER', 'screen': 'ATARI\n= $$$'}
ATARI_HQ = {'type': 'boardroom', 'sign': 'ATARI', 'screen': 'E.T.\n???'}
ATARI_BAD = {'type': 'boardroom', 'sign': 'ATARI', 'screen': 'LOSS:\n$500 MILLION'}
CINEMA = {'type': 'town', 'sign': 'E.T.', 'window': 'E.T. NOW SHOWING', 'golden': True}
CINEMA_N = {'type': 'town', 'sign': 'CINEMA', 'window': 'SOLD OUT', 'night': True}
STUDIO = {'type': 'hq', 'sign': 'MOVIE STUDIO'}
OFFICE = {'type': 'startup', 'sign': 'ATARI', 'board': 'E.T.\n5 WEEKS', 'props': [{'type': 'filingCabinet', 'at': [2.6, -2.4]}, {'type': 'pizza', 'at': [-2.0, -1.4]}]}
OFFICE_N = {**OFFICE, 'night': True}
AIRPORT = {'type': 'airport', 'dest': 'BURBANK'}
TOYSTORE = {'type': 'supermarket', 'sign': 'TOY STORE', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'cardboardBox', 'at': [-2.9, -1.8], 's': 1.2}, {'type': 'cardboardBox', 'at': [2.7, -1.6]}, {'type': 'balloons', 'at': [3.0, -2.2]}]}
TOYSTORE_R = {'type': 'supermarket', 'sign': 'RETURNS', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'cardboardBox', 'at': [-2.9, -1.8], 's': 1.3}, {'type': 'cardboardBox', 'at': [2.7, -1.6]}, {'type': 'cardboardBox', 'at': [2.9, -2.1], 's': 1.3}, {'type': 'cardboardBox', 'at': [2.4, -2.5], 's': 1.5}]}
WAREHOUSE = {'type': 'factory', 'col': '#6b6b78', 'text': 'EL PASO', 'props': [{'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'cardboardBox', 'at': [-3.4, -1.2], 's': 1.3}, {'type': 'pallet', 'at': [3.0, -1.0]}, {'type': 'cardboardBox', 'at': [3.0, -1.0], 's': 1.4}, {'type': 'forklift', 'at': [4.4, -3.0], 'ry': -.6}]}
NEWS = {'type': 'newsroom', 'screen': 'DIG AT THE\nLANDFILL', 'sign': 'NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'GAMES FOUND!', 'sign': 'NEWS'}
MUSEUM = {'type': 'museum', 'sign': 'MUSEUM', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
LOT = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [2.8, -1.4]}, {'type': 'cardboardBox', 'at': [-2.8, -1.4]}]}
CITYHALL = {'type': 'hq', 'sign': 'CITY HALL'}
HOME_N = {'type': 'living', 'tv': False, 'night': True, 'wall': '#8a6a4a', 'props': [{'type': 'armchair', 'at': [-4.6, -5.4]}, {'type': 'lampFloor', 'at': [2.4, -5.0]}]}

def man(**kw):
    d = {'earrings': False, 'lashes': False}; d.update(kw); return d
CAST = {
 'wars': man(preset='coder1', skin='#f2c4a0', hair='#3b2416', hairStyle='curly', shirt='#e8a33a', glasses=True, mustache=True),
 'kassar': man(preset='ceo1', skin='#f0c8a8', hair='#2a2a2a', hairStyle='slick', jacket='#3a3a4a', tie='#c8352b'),
 'bush': man(preset='founder1', skin='#f5d0b0', hair='#6b4630', hairStyle='swoop', hoodie='#2a5bd8', beard=True),
 'ross': man(preset='investor1', skin='#f2c4a0', hair='#cfcfd6', hairStyle='slick', vest='#2e7d32', tie='#ffd23f'),
 'spiel': man(preset='inventor1', skin='#f0c8a8', hair='#2a1d12', hairStyle='swoop', beard=True, glasses=True, shirt='#3b6fd8', hat={'type': 'cap', 'color': '#2a5bd8'}),
 'kid': {'preset': 'student1', 'shirt': '#ff4f7b'},
 'kid2': {'preset': 'student2', 'shirt': '#2fd6a3'},
 'gran': {'preset': 'grandma1', 'dress': '#9b59d6'},
 'clerk': man(preset='clerk1', shirt='#c8352b'),
 'trucker': man(preset='builder1', shirt='#e8a33a'),
 'boss2': man(preset='ceo1', skin='#c98f60', hair='#1d1d24', hairStyle='slick', jacket='#2e7d32', tie='#ffd23f'),
 'reporter': {'preset': 'reporter1', 'jacket': '#2a5bd8'},
 'mayor': {'preset': 'teacher2', 'dress': '#d63a3a'},
 'arch': man(preset='explorer1', skin='#e0a878', hair='#3b2416', hat={'type': 'cap', 'color': '#c9a27a'}),
 'digger': man(preset='builder2', skin='#c98f60', shirt='#ff8a3d'),
 'fan': man(preset='gamer1', skin='#f5d0b0', shirt='#6b4de6'),
 'fan2': {'preset': 'gamer2', 'shirt': '#2fd6a3'},
 'bidder': man(preset='banker1', skin='#f0c8a8', vest='#2a5bd8', tie='#ff8a3d', glasses=True),
 'curator': {'preset': 'teacher1', 'shirt': '#3b6fd8'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', DESERT_T, "A company once buried truckloads of video games in the desert. And poured concrete on top, so nobody could take them back.",
  [C('trucker', [-1.4, 0.8], 'present', 'point cheer', prop='cart:E.T.', enter=[-6, 0.8]), C('digger', [1.4, 0.7], 'slam', 'point', prop='shovel', face=-1)],
  card=('BURIED', 'IN THE DESERT', 'lemon', 0), fx='shake')
b('hook', DIG, "Then, thirty-one years later, a crowd came with shovels. And they dug it all back up.",
  [C('digger', [-1.4, 0.8], 'dance', 'cheer', prop='shovel'), C('arch', [1.4, 0.8], 'present', 'excited', prop='cart:E.T.', face=-1, enter=[6, 0.8])],
  card=('31 YEARS LATER', None, 'sky', .1))
b('hook', LIVING80, "Why would anyone bury a game? Because many people say it was the worst game ever made.",
  [C('kid', [-0.8, -3.6], 'shock', 'angry facepalm', prop='gamepad', enter=[-6, -3.6]), C('kid2', [0.8, -3.6], 'laugh', 'point', face=-1, enter=[6, -3.6])],
  card=('WORST GAME EVER?', None, 'berry', .6))
b('hook', LOT, "And the man who made it had only five weeks. This is the true story of E.T., the game that got buried.",
  [C('wars', [-0.8, 0.0], 'proud', 'shrug cheer', prop='cart:E.T.')],
  cm=cam('wide', 'wars', 'crane', 0), card=('5 WEEKS', 'TO MAKE A GAME', 'lemon', .25))

# ================= SETUP 1: Atari
b('setup', TAVERN, "Let's go back to nineteen seventy-two. A young man named Nolan Bushnell starts a company called Atari. And its first big hit is a game called Pong.",
  [C('bush', [-1.2, -1.0], 'wave', 'proud present point', enter=[-6, -1.0], prop='cart:PONG|#2a5bd8')],
  card=('1972', 'ATARI IS BORN', 'lemon', .12))
b('setup', TAVERN, "Pong is super simple. Two paddles, one ball, and a little beep. It's like ping-pong on a screen. But people line up to play it, even in a bar.",
  [C('bush', [-1.2, -1.0], 'excited', 'present dance', prop='gamepad'), C('fan', [1.4, -0.6], 'cheer', 'laugh clap', face=-1, enter=[6, -0.6], prop='coffee')],
  card=('PONG', 'BEEP . BEEP', 'mint', .1))
b('setup', LIVING80, "Soon, Atari sells a game machine for your own TV at home. It's called a console. The games come on little plastic blocks called cartridges. You just push one in, like toast into a toaster.",
  [C('kid', [-0.8, -3.6], 'excited', 'present cheer point', prop='cart:GAME|#2fd6a3', enter=[-6, -3.6])],
  card=('CARTRIDGE', 'PUSH IN. PLAY.', 'sky', .45))
b('setup', WARNER, "Then, in nineteen seventy-six, a giant company called Warner buys Atari for about twenty-eight million dollars. Warner's bosses think: this is going to be huge.",
  [C('ross', [-5.0, -3.4], 'smug', 'count laugh', prop='money'), C('bush', [-3.6, -2.6], 'present', 'proud shrug', face=-1, enter=[0, -0.8])],
  card=('$28 MILLION', 'WARNER BUYS ATARI', 'lemon', .5))
b('setup', LIVING80, "And they're right. Kids everywhere beg for an Atari. By nineteen eighty-two, about ten million of those machines are in homes. Atari is worth about two billion dollars.",
  [C('kid', [-0.8, -3.6], 'cheer', 'dance excited', prop='gamepad'), C('kid2', [0.8, -3.6], 'excited', 'clap cheer', face=-1, prop='cart:GAME|#ff4f7b', enter=[6, -3.6])],
  card=('10 MILLION', 'ATARI CONSOLES', 'mint', .5))
b('setup', LIVING80, "Atari's secret recipe? Famous games. If a game is a hit in the arcade, Atari puts it on your TV. That's how it sold millions of Pac-Man games.",
  [C('fan', [-0.8, -3.6], 'pitch', 'point present excited', prop='cart:PAC-MAN|#ffd23f'), C('kid2', [0.8, -3.6], 'cheer', 'dance', face=-1, prop='gamepad')],
  card=('FAMOUS GAMES', None, 'lemon', .25))
b('setup', ATARI_HQ, "There is just one thing Atari doesn't have yet. A game from the biggest movie in the world.",
  [C('kassar', [-5.0, -3.4], 'think', 'nervous shrug', prop='tablet'), C('ross', [-3.6, -2.6], 'point', 'excited', face=-1, enter=[0, -0.8])])

# ================= SETUP 2: the movie + the deal
b('setup', CINEMA, "In June of nineteen eighty-two, a movie comes out. E.T., the Extra-Terrestrial. It's about a lost little alien who just wants to phone home.",
  [C('kid', [-1.6, 1.0], 'excited', 'point wave', prop='phone', enter=[-6, 1.0]), C('kid2', [1.6, 0.9], 'cheer', 'clap', face=-1, enter=[6, 0.9], prop='popcorn')],
  card=('E.T.', 'JUNE 1982', 'sky', .1))
b('setup', CINEMA_N, "Kids cry. Grown-ups cry. The whole world is in love with E.T. The movie earns nearly eight hundred million dollars. Soon, it's the biggest movie ever made.",
  [C('fan', [-1.6, 1.0], 'cry', 'sad cheer', prop='popcorn'), C('gran', [1.6, 0.9], 'cry', 'clap', face=-1, prop='envelope')],
  card=('$800 MILLION', 'BIGGEST MOVIE EVER', 'lemon', .6))
b('setup', CINEMA_N, "That summer, everybody is talking about one thing. A little alien with a glowing finger. And a bike that flies across the moon.",
  [C('kid', [-1.6, 1.0], 'excited', 'point dance', prop='bicycle' if False else 'phone', enter=[-6, 1.0]), C('kid2', [1.6, 0.9], 'wave', 'cheer', face=-1, enter=[6, 0.9])],
  card=('E.T. FEVER', None, 'sky', .5))
b('setup', WARNER, "Warner's boss, Steve Ross, has an idea. We own Atari. So let's make an E.T. video game! And it has to be ready for Christmas.",
  [C('ross', [-5.0, -3.4], 'pitch', 'point excited cheer', prop='cart:E.T.'), C('kassar', [-3.6, -2.6], 'cross', 'nervous', face=-1, enter=[0, -0.8])],
  card=('FOR CHRISTMAS', None, 'berry', .8))
b('setup', STUDIO, "So Ross calls the movie's director, Steven Spielberg, and they make a deal. Atari pays around twenty-five million dollars for the right to make the game.",
  [C('ross', [-1.8, 1.0], 'phone', 'present count', prop='phone'), C('spiel', [1.6, 0.9], 'present', 'proud smug', prop='money', face=-1, enter=[6, 0.9])],
  card=('$25 MILLION', 'FOR THE RIGHTS', 'lemon', .55))
b('setup', STUDIO, "That's called a license. It means you pay for the right to use somebody's name or story. And for a video game, it was a record. Today, that would be more than sixty million dollars.",
  [C('spiel', [-1.6, 1.0], 'proud', 'point smug', prop='contract'), C('ross', [1.6, 0.9], 'count', 'cheer', face=-1, prop='money')],
  card=('LICENSE', 'PAY TO USE THE NAME', 'sky', .2))
b('mock', ATARI_HQ, "But Atari's boss, Ray Kassar, is not so sure. According to reports, he says: I think it's a dumb idea. We've never really made an action game out of a movie.",
  [C('kassar', [-5.0, -3.4], 'cross', 'laugh smug shrug', prop='money'), C('ross', [-3.6, -2.6], 'angry', 'point', face=-1, enter=[0, -0.8])],
  card=('"A DUMB IDEA"', 'RAY KASSAR', 'berry', .5), fx='shake')
b('setup', ATARI_HQ, "But the deal is already signed. And now there's a very big problem. Christmas is only a few months away.",
  [C('kassar', [-5.0, -3.4], 'facepalm', 'nervous angry'), C('ross', [-3.6, -2.6], 'shrug', 'nervous', face=-1)],
  card=('CHRISTMAS', 'IS COMING', 'lemon', .75))
b('setup', ATARI_HQ, "It's the end of July. The game has to be finished by September first. That's just over five weeks.",
  [C('kassar', [-5.0, -3.4], 'phone', 'point shock', prop='phone'), C('ross', [-3.6, -2.6], 'think', 'shock', face=-1)],
  card=('5 WEEKS', 'DEADLINE: SEPT. 1', 'berry', .55), fx='shake')

# ================= SETUP 3: Warshaw
b('setup', OFFICE, "The job goes to one programmer. Howard Scott Warshaw. He already made Yars' Revenge, one of Atari's best games, and the game of Raiders of the Lost Ark.",
  [C('wars', [-1.4, -0.8], 'type', 'proud present point', prop='laptop', enter=[-6, -0.8])],
  card=('HOWARD WARSHAW', 'GAME MAKER', 'mint', .15))
b('setup', OFFICE, "A programmer is someone who writes the secret code that tells a computer what to do. Normally, an Atari game takes six months to a year to make. Warshaw gets five weeks.",
  [C('wars', [-1.4, -0.8], 'think', 'point count shock', prop='laptop'), C('kassar', [1.6, -0.6], 'cross', 'smug', face=-1, enter=[6, -0.6])],
  card=('6 MONTHS vs 5 WEEKS', None, 'lemon', .6))
b('setup', OFFICE, "Imagine building a whole city out of toy bricks. With no instructions, no breaks, and only five weeks. That's the job. And the clock is ticking.",
  [C('wars', [-1.4, -0.8], 'nervous', 'shock think type', prop='laptop'), C('fan', [1.6, -0.6], 'excited', 'point', face=-1, enter=[6, -0.6], prop='brick')],
  card=('TICK . TOCK', None, 'berry', .7))
b('setup', OFFICE, "Kassar calls him and asks: can you do it? Warshaw says yes. Atari offers him two hundred thousand dollars. And a free trip to Hawaii.",
  [C('wars', [-1.4, -0.8], 'phone', 'excited cheer dance', prop='phone'), C('kassar', [1.6, -0.6], 'present', 'proud', face=-1, prop='cheque:$200,000')],
  card=('$200,000 + HAWAII', None, 'mint', .6))
b('setup', AIRPORT, "Then Warshaw gets flown on a private jet to meet Steven Spielberg himself. Not bad for a guy who's about to have the busiest summer of his life.",
  [C('wars', [-1.4, 0.8], 'excited', 'wave cheer proud', prop='briefcase', enter=[-6, 0.8])],
  card=('PRIVATE JET', None, 'sky', .2))
b('setup', STUDIO, "He shows Spielberg his idea. Spielberg isn't thrilled. He asks: couldn't you do something more like Pac-Man?",
  [C('wars', [-1.6, 1.0], 'pitch', 'present nervous shrug', prop='tablet'), C('spiel', [1.6, 0.9], 'think', 'point confused', face=-1, enter=[6, 0.9])],
  card=('"MORE LIKE PAC-MAN?"', 'STEVEN SPIELBERG', 'berry', .55))
b('setup', STUDIO, "But there is no time to start over. So Warshaw keeps his plan. And hurries back to work.",
  [C('wars', [-1.6, 1.0], 'determined', 'run wave', prop='tablet'), C('spiel', [1.6, 0.9], 'shrug', 'wave', face=-1)])
b('setup', OFFICE_N, "He works day and night. Hardly any sleep. Cold pizza everywhere. Every few minutes, he checks the clock and gulps.",
  [C('wars', [-1.4, -0.8], 'type', 'nervous sleep angry', prop='laptop')],
  card=('DAY + NIGHT', None, 'slate', .1))
b('setup', OFFICE, "In the game, you steer E.T. around a map. You have to find three pieces of a phone, so he can call home. And you have to hide from the grown-ups who chase him.",
  [C('wars', [-1.4, -0.8], 'present', 'point excited run', prop='phone'), C('fan', [1.6, -0.6], 'suspicious', 'scared', face=-1, prop='tablet', enter=[6, -0.6])],
  card=('PHONE HOME', '3 PHONE PIECES', 'lemon', .3))
b('setup', OFFICE, "There are also deep holes in the ground. E.T. falls into them all the time. And climbing back out takes a while.",
  [C('wars', [-1.4, -0.8], 'think', 'laugh fall', prop='laptop'), C('fan', [1.6, -0.6], 'laugh', 'point', face=-1)],
  card=('HOLES!', None, 'slate', .3))
b('setup', OFFICE, "Usually, new games get tested by kids first, to see if they're fun. But there's no time for that. This game is never tested.",
  [C('wars', [-1.4, -0.8], 'nervous', 'shrug shock', prop='cart:E.T.'), C('kid', [1.6, -0.6], 'confused', 'shrug', face=-1, enter=[6, -0.6], prop='gamepad')],
  card=('NEVER TESTED', None, 'berry', .55))
b('setup', ATARI_HQ, "And Atari makes a gigantic bet. They order about four to five million copies. They guess that half of all Atari owners will want one.",
  [C('kassar', [-5.0, -3.4], 'count', 'proud smug present', prop='cart:E.T.'), C('ross', [-3.6, -2.6], 'cheer', 'clap', face=-1, enter=[0, -0.8])],
  card=('5 MILLION COPIES', 'A GIANT BET', 'lemon', .55), fx='shake')

# ================= ESC 1: Christmas 1982 + the returns
b('esc1', TOYSTORE, "December, nineteen eighty-two. The game arrives in toy stores for about forty dollars. Big stacks of E.T. boxes are everywhere.",
  [C('clerk', [-1.6, 0.4], 'present', 'proud wave', prop='cart:E.T.', enter=[-6, 0.4]), C('gran', [1.6, 0.4], 'excited', 'point', face=-1, enter=[6, 0.4], prop='money')],
  card=('$40', 'EACH', 'mint', .5), level=1)
b('esc1', TOYSTORE, "And at first, it sells! Parents buy it for Christmas, because everybody loves the movie. About one and a half million copies fly out of the stores.",
  [C('clerk', [-1.6, 0.4], 'count', 'cheer dance', prop='money'), C('gran', [1.6, 0.4], 'cheer', 'clap', face=-1, prop='cart:E.T.')],
  card=('1.5 MILLION SOLD', None, 'lemon', .55), level=1)
b('esc1', LIVING_N, "Then the kids actually play it. And it's confusing. You fall into a hole. Climb out. Fall in again. And again. And again.",
  [C('kid', [-0.8, -3.6], 'angry', 'sad facepalm angry', prop='gamepad'), C('kid2', [0.8, -3.6], 'laugh', 'point', face=-1, prop='popcorn')],
  card=('FALL. CLIMB. FALL.', None, 'slate', .55), level=1)
b('esc1', TOYSTORE, "Reviews say it's boring and strange. Some store workers say mostly grandmothers bought it. The kids wanted a different game, called Pitfall.",
  [C('clerk', [-1.6, 0.4], 'shrug', 'laugh point', prop='cart:E.T.'), C('gran', [1.6, 0.4], 'proud', 'wave shrug', face=-1)],
  card=('"MOSTLY GRANDMAS"', None, 'berry', .45), level=1)
b('esc2', TOYSTORE_R, "In January, the boxes start coming back. Stores send millions of games back to Atari. The company says about three and a half million are left over.",
  [C('clerk', [-1.6, 0.4], 'present', 'angry slam point', prop='cart:E.T.'), C('trucker', [1.6, 0.4], 'shrug', 'think', face=-1, enter=[6, 0.4], prop='cardboardBox')],
  card=('3.5 MILLION', 'COME BACK', 'berry', .5), level=2, fx='shake')
b('esc2', WAREHOUSE, "And E.T. is not alone. Atari also made twelve million Pac-Man games. But only about seven million sold. Millions more pile up in warehouses.",
  [C('trucker', [-1.6, 0.4], 'surprised', 'shock point', prop='cart:PAC-MAN|#ffd23f', enter=[-6, 0.4]), C('digger', [1.6, 0.4], 'facepalm', 'shrug', face=-1)],
  card=('12M MADE. 7M SOLD.', 'PAC-MAN', 'slate', .5), level=2)
b('esc2', WAREHOUSE, "Imagine baking a hundred cakes and selling only fifty. The other fifty just sit there getting stale. That's what's happening to Atari.",
  [C('trucker', [-1.6, 0.4], 'present', 'think disgust', prop='cookie'), C('digger', [1.6, 0.4], 'laugh', 'point cry', face=-1)],
  card=('100 CAKES . . .', '50 SOLD', 'lemon', .3), level=2)
b('esc2', ATARI_BAD, "And Warner is not happy. In nineteen eighty-three, Atari loses more than half a billion dollars. In a single year.",
  [C('ross', [-5.0, -3.4], 'angry', 'slam shock', prop='paper'), C('kassar', [-3.6, -2.6], 'cry', 'facepalm', face=-1, enter=[0, -0.8])],
  card=('$500 MILLION LOST', 'IN ONE YEAR', 'berry', .5), level=2, fx='shake')
b('esc2', ATARI_BAD, "Thousands of workers lose their jobs. Atari once had about eleven thousand employees. When the old company ended, only about nine hundred were left.",
  [C('kassar', [-5.0, -3.4], 'sad', 'cry think', prop='briefcase'), C('boss2', [-3.6, -2.6], 'shock', 'sad', face=-1, enter=[0, -0.8])],
  card=('11,000 → 900', 'WORKERS', 'slate', .6), level=2)
b('esc2', ATARI_BAD, "Kassar has to resign. And in nineteen eighty-four, Warner sells Atari. The mighty game company has crashed.",
  [C('kassar', [-5.0, -3.4], 'sad', 'cry', prop='briefcase', move=[['resign', [-7.5, -3.4]]]), C('ross', [-3.6, -2.6], 'cross', 'sad', face=-1)],
  card=('CRASH', None, 'berry', .7), level=2)

# ================= ESC 2: the burial
b('esc3', WAREHOUSE, "Now Atari has mountains of unsold games in a warehouse in El Paso, Texas. Broken ones. Returned ones. Extra ones. And they have to get rid of them.",
  [C('trucker', [-1.6, 0.4], 'sad', 'shrug think point', prop='cardboardBox'), C('digger', [1.6, 0.4], 'surprised', 'shock', face=-1, enter=[6, 0.4])],
  card=('EL PASO, TEXAS', None, 'sky', .4), level=3)
b('esc3', DESERT_T, "So in September of nineteen eighty-three, trucks drive north. About fourteen truckloads, say the reports. Ninety miles away is a landfill in Alamogordo, New Mexico.",
  [C('trucker', [-1.6, 0.8], 'drive', 'wave point', enter=[-6, 0.8]), C('digger', [1.6, 0.8], 'point', 'think', face=-1, enter=[6, 0.8])],
  cm=cam('wide', ['trucker', 'digger'], 'truckR', 10),
  card=('14 TRUCKLOADS', 'ALAMOGORDO, NEW MEXICO', 'lemon', .5), level=3,
  vehicles=[{'id': 'tr1', 'type': 'truck', 'from': [-45, 3], 'to': [45, 3], 'dur': 8, 'cruise': True}])
b('esc3', DESERT_N, "A landfill is a giant place where trash gets buried. The trucks dump everything into a big hole. And then workers pour concrete on top, so nobody can take the games back out.",
  [C('trucker', [-1.6, 0.8], 'present', 'slam point', prop='cart:E.T.'), C('digger', [1.6, 0.8], 'determined', 'slam', face=-1, prop='shovel')],
  card=('CONCRETE', 'ON TOP', 'slate', .65), level=3, fx='shake')
b('esc3', DESERT_N, "But word gets out. Local kids sneak in at night and grab games. A newspaper writes about it. And the story starts to grow.",
  [C('kid', [-1.6, 0.8], 'run', 'suspicious wink cheer', prop='cart:E.T.', enter=[-6, 0.8]), C('kid2', [1.6, 0.8], 'suspicious', 'run', face=-1, enter=[6, 0.8])],
  card=('KIDS SNEAK IN', None, 'sky', .15), level=3)
b('esc3', NEWS, "People say: they buried millions of E.T. games! Three and a half million! But Atari officials later say the real number was about seven hundred thousand. And that was all kinds of games.",
  [C('reporter', [0.7, -0.5], 'shock', 'point talk clap', prop='paper')],
  card=('700,000 CARTRIDGES', 'ALL KINDS OF GAMES', 'lemon', .6), level=3)
b('esc3', LIVING_N, "For thirty years, gamers wonder: is it true? Is the worst game ever really buried out there? Or is it just a big, silly legend?",
  [C('fan', [-0.8, -3.6], 'think', 'confused shrug', prop='cart:E.T.'), C('fan2', [0.8, -3.6], 'suspicious', 'think', face=-1, prop='coffee')],
  card=('TRUE OR LEGEND?', None, 'slate', .5), level=3)
b('yousee', OFFICE, "You see, E.T. didn't sink Atari all by itself. By then, video games were already in trouble. There were too many games, and a lot of them were bad. E.T. just became the famous face of the problem.",
  [C('wars', [-1.4, -0.8], 'present', 'point think shrug', prop='cart:E.T.'), C('fan', [1.6, -0.6], 'talk', 'point', face=-1, enter=[6, -0.6])],
  card=('TOO MANY GAMES', None, 'sky', .35))
b('yousee', OFFICE, "One game critic wrote that with only five weeks, you can't blame Warshaw. And Warshaw jokes that he has the greatest range of any game designer ever. One of Atari's best games, and one of its worst.",
  [C('wars', [-1.4, -0.8], 'laugh', 'wink proud shrug', prop='laptop')],
  card=('"GREATEST RANGE"', 'WARSHAW JOKES', 'mint', .5))

# ================= ESC 3: the dig
b('esc3', DIG2, "Think of a treasure hunt. Except the treasure is not gold. It's a pile of old video games, buried deep in the sand.",
  [C('arch', [-1.6, 0.8], 'excited', 'point dance', prop='shovel', enter=[-6, 0.8]), C('digger', [1.6, 0.8], 'laugh', 'cheer', face=-1, prop='treasure' if False else 'cart:E.T.')],
  card=('TREASURE HUNT', None, 'lemon', .3), level=3)
b('esc3', CITYHALL, "Fast forward to two thousand thirteen. The city of Alamogordo gets a strange request. A film company wants to dig up the landfill and look for the games.",
  [C('mayor', [-1.6, 1.0], 'surprised', 'think point', prop='paper', enter=[-6, 1.0]), C('reporter', [1.6, 0.9], 'present', 'talk', face=-1, prop='mic', enter=[6, 0.9])],
  card=('2013', 'A STRANGE REQUEST', 'sky', .1), level=3)
b('esc3', CITYHALL, "The city says yes. A movie crew, the Xbox people, and real archaeologists will help. Archaeologists are scientists who dig up old things to learn about the past.",
  [C('mayor', [-1.6, 1.0], 'write', 'proud thumbs', prop='contract'), C('arch', [1.6, 0.9], 'present', 'point excited', face=-1, prop='shovel', enter=[6, 0.9])],
  card=('ARCHAEOLOGISTS', None, 'mint', .6), level=3)
b('esc3', DIG, "And the old things? Video games from the nineteen eighties. Scientists, digging for video games!",
  [C('arch', [-1.6, 0.8], 'excited', 'laugh dance cheer', prop='shovel'), C('digger', [1.6, 0.8], 'laugh', 'point', face=-1, prop='shovel')],
  card=('DIGGING FOR GAMES', None, 'lemon', .5), level=3)
b('esc3', DIG, "April twenty-sixth, two thousand fourteen. A couple of hundred people gather at the landfill. Some drove for hours to be there.",
  [C('fan', [-1.6, 0.8], 'excited', 'wave cheer', prop='sign:DIG!', enter=[-6, 0.8]), C('fan2', [1.6, 0.8], 'cheer', 'clap wave', face=-1, enter=[6, 0.8])],
  cm=cam('wide', ['fan', 'fan2'], 'crane', 0), card=('APRIL 26, 2014', None, 'sky', .1), level=3)
b('esc3', DIG, "Howard Warshaw himself is there, in the desert sun. Waiting to find out if his game is really down there.",
  [C('wars', [-1.6, 0.8], 'nervous', 'think nervous wave', prop='cart:E.T.', enter=[-6, 0.8]), C('arch', [1.6, 0.8], 'point', 'think', face=-1, prop='shovel')],
  card=('WARSHAW IS THERE', None, 'mint', .1), level=3)
b('esc3', DIG2, "The machines dig down about thirty feet. The hole is huge, about as long as a basketball court.",
  [C('digger', [-1.6, 0.8], 'slam', 'point dance', prop='shovel'), C('arch', [1.6, 0.8], 'point', 'surprised', face=-1)],
  cm=cam('wide', ['digger', 'arch'], 'crane', 0), card=('30 FEET DEEP', None, 'lemon', .45), level=3)
b('esc3', DIG2, "Hours go by. Dust. Dirt. Old trash. Everyone is nervous. What if this whole thing is just a myth?",
  [C('arch', [-1.6, 0.8], 'nervous', 'sad think', prop='shovel'), C('wars', [1.6, 0.8], 'nervous', 'think', face=-1)],
  card=('JUST A MYTH?', None, 'slate', .65), level=3)
b('esc3', DIG2, "Then a worker pulls something out of the dirt. A cartridge! The first games out are E.T., Centipede, and Asteroids. Warshaw says everybody went nuts.",
  [C('digger', [-1.6, 0.8], 'cheer', 'present dance', prop='cart:E.T.'), C('wars', [1.6, 0.8], 'shock', 'cheer dance', face=-1), C('fan', [3.0, 0.9], 'cheer', 'clap', face=-1, enter=[7, 0.9])],
  card=('FOUND IT!', 'E.T. · CENTIPEDE · ASTEROIDS', 'lemon', .25), level=3, fx='shake')
b('payoff', DIG2, "The legend was real! They really had buried games here! But there weren't millions of E.T. games. In the end, the team found about thirteen hundred cartridges, from about fifty different games. And only about one out of ten was E.T.",
  [C('arch', [-1.6, 0.8], 'present', 'point count shrug', prop='cart:E.T.'), C('wars', [1.6, 0.8], 'laugh', 'shrug wink', face=-1)],
  card=('1,300 CARTRIDGES', 'ONLY 1 IN 10 WAS E.T.', 'lemon', .55), level=3)
b('payoff', DIG2, "So the big myth was only half true. Atari really did bury games. Just not nearly as many E.T.s as everyone thought.",
  [C('arch', [-1.6, 0.8], 'laugh', 'point shrug', prop='cart:E.T.'), C('digger', [1.6, 0.8], 'cheer', 'laugh', face=-1, prop='shovel')],
  card=('HALF TRUE', None, 'mint', .3))

# ================= PAYOFF: the auction + museum
b('payoff', NEWS2, "The dig makes headlines all over the world. Gamers who weren't even born in nineteen eighty-three are glued to the news.",
  [C('reporter', [0.7, -0.5], 'shock', 'clap point wave', prop='mic')],
  card=('WORLD NEWS', None, 'sky', .3))
b('payoff', NEWS2, "What happened to the games? The city decided to sell them, in an online auction on eBay.",
  [C('reporter', [0.7, -0.5], 'talk', 'point present', prop='cart:E.T.')],
  card=('ONLINE AUCTION', None, 'sky', .5))
b('payoff', LOT, "About nine hundred cartridges were sold. One E.T. copy went for more than fifteen hundred dollars. All together, they made over one hundred thousand dollars.",
  [C('bidder', [-1.6, 0.4], 'count', 'cheer present', prop='money', enter=[-6, 0.4]), C('fan', [1.6, 0.4], 'excited', 'cheer', face=-1, prop='cart:E.T.')],
  card=('$100,000+', 'FOR BURIED GAMES', 'lemon', .55))
b('payoff', LOT, "The money helped the town of Alamogordo, and a local history museum. Not bad for a pile of trash.",
  [C('mayor', [-1.6, 0.4], 'proud', 'clap thumbs', prop='cheque:$107,000', enter=[-6, 0.4]), C('reporter', [1.6, 0.4], 'clap', 'cheer', face=-1, enter=[6, 0.4])])
b('payoff', MUSEUM, "And some games went to museums. The Smithsonian took one E.T. cartridge. So did the Henry Ford museum in Michigan.",
  [C('curator', [-1.6, 0.6], 'present', 'proud point', prop='cart:E.T.', enter=[-6, 0.6]), C('arch', [1.6, 0.6], 'excited', 'cheer', face=-1, enter=[6, 0.6])],
  card=('IN A MUSEUM', None, 'mint', .45))
b('payoff', MUSEUM, "One archaeologist said that looking at old Atari games is like looking at ancient Greek vases.",
  [C('arch', [-1.6, 0.6], 'talk', 'present think', prop='cart:E.T.'), C('curator', [1.6, 0.6], 'laugh', 'proud', face=-1)],
  card=('LIKE GREEK VASES', None, 'lemon', .65))
b('payoff', OFFICE, "And Warshaw? He later became a therapist, a doctor who helps people with their feelings. Maybe the perfect job for the man behind the most frustrating game on Earth.",
  [C('wars', [-1.4, -0.8], 'laugh', 'wink shrug proud', prop='book'), C('fan', [1.6, -0.6], 'laugh', 'clap', face=-1, enter=[6, -0.6])])
b('payoff', MUSEUM, "So the game that bosses buried under concrete, the game everybody laughed at, is now a museum treasure. Not bad for five weeks of work.",
  [C('wars', [-1.6, 0.6], 'proud', 'cheer dance', prop='cart:E.T.', enter=[-6, 0.6]), C('kassar', [1.6, 0.6], 'facepalm', 'cry', face=-1, enter=[6, 0.6], prop='briefcase')],
  card=('5 WEEKS', 'NOW IN A MUSEUM', 'lemon', .55), fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [C('wars', [-1.6, 0.0], 'wave', '', prop='cart:E.T.'), C('arch', [0.0, 0.1], 'wave', ''), C('kassar', [1.6, 0.2], 'facepalm', '', prop='briefcase', face=-1)],
  cm=cam('wide', ['wars', 'arch', 'kassar'], 'out', 0), cms=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'atari_et_buried_game', 'long': True,
  'highlight': ['Atari', 'E.T.', 'buried', 'concrete', 'five', 'weeks', 'game', 'games', 'million', 'cartridges', 'desert', 'dug', 'museum', 'Pong', 'Warshaw', 'Spielberg', 'landfill'],
  'caps': [['nineteen seventy-two', '1972'], ['nineteen seventy-six', '1976'], ['nineteen eighty-two', '1982'], ['nineteen eighty-three', '1983'], ['nineteen eighty-four', '1984'],
           ['two thousand thirteen', '2013'], ['two thousand fourteen', '2014'], ['twenty-eight million dollars', '$28 million'], ['twenty-five million dollars', '$25 million'],
           ['two hundred thousand dollars', '$200,000'], ['thirteen hundred', '1,300'], ['fifteen hundred dollars', '$1,500'], ['one hundred thousand dollars', '$100,000'],
           ['thirty-one years', '31 years'], ['seven hundred thousand', '700,000'], ['three and a half million', '3.5 million'], ['five weeks', '5 weeks']],
  'cast': CAST,
  'thumb': {'top': 'BURIED UNDER CONCRETE', 'big': '5 WEEKS', 'pill': 'THE WORST GAME EVER?', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'wars', 'pose': 'present', 'prop': 'cart:E.T.', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
