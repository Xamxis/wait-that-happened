# Generator for the 2027-01-20 long video (Sega vs Nintendo: Sonic vs Mario), 3D "cine" style, landscape. Made 2026-12-23 as stock (Vorrat).
# python3 stories/2027-01-20_sega_nintendo_long_build.py <out.json>
import json, sys
B = []
def b(part, loc, say, cast, cam, cams=None, card=None, **kw):
    d = {'part': part, 'loc': loc, 'cam': cam, 'cast': cast, 'say': say}
    if cams: d['cams'] = cams
    if card: d['card'] = card
    d.update(kw); B.append(d)
def c(id, at, pose='idle', then=None, **kw):
    d = {'id': id, 'at': at, 'pose': pose}
    if then: d['then'] = then
    d.update(kw); return d
def cam(shot, on, move='in', yaw=0, **kw):
    d = {'shot': shot, 'on': on, 'move': move, 'yaw': yaw}; d.update(kw); return d

YEL, BLUE, RED = '#ffd23f', '#2f6fd8', '#e53935'
# ---------------- locations
KIDROOM = {'type': 'living', 'tv': True, 'wall': '#d9e4f5', 'props': [{'type': 'armchair', 'at': [-4.6, -5.4]}, {'type': 'lampFloor', 'at': [2.6, -5.0]}]}
NINT = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': '9 OUT OF 10\nKIDS'}
NINT2 = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': 'NO BLOOD\nHERE'}
NINT3 = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': 'WHERE DID\nTHEY GO?'}
SEGA = {'type': 'boardroom', 'sign': 'SEGA JAPAN', 'screen': 'SEGA\nONLY 6%'}
SEGA2 = {'type': 'boardroom', 'sign': 'SEGA JAPAN', 'screen': 'SONIC\nPACK-IN?!'}
SEGA3 = {'type': 'boardroom', 'sign': 'SEGA JAPAN', 'screen': 'SATURN\n$399'}
SEGA4 = {'type': 'boardroom', 'sign': 'SEGA JAPAN', 'screen': 'DREAMCAST\n2001: STOP'}
SEGAUSA = {'type': 'boardroom', 'sign': 'SEGA AMERICA', 'screen': 'GENESIS\nDOES WHAT\nNINTENDON\'T'}
BEACH = {'type': 'beach', 'props': [{'type': 'beachChair', 'at': [-3.0, -1.4]}, {'type': 'umbrellaBeach', 'at': [3.2, -2.0]}]}
AIRPORT = {'type': 'airport', 'dest': 'TOKYO'}
TOYSTORE = {'type': 'supermarket', 'sign': 'TOY STORE', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'giftBox', 'at': [2.6, -1.4]}, {'type': 'teddyBear', 'at': [-2.9, -1.0]}]}
TOYSTORE2 = {'type': 'supermarket', 'sign': 'TOY STORE', 'props': [{'type': 'gameConsole', 'at': [-2.6, -1.4], 'y': .9}, {'type': 'cardboardBox', 'at': [2.6, -1.4]}]}
DEVLAB = {'type': 'lab', 'board': 'NEW MASCOT?\nRABBIT? ARMADILLO?', 'props': [{'type': 'oldComputer', 'at': [2.4, -1.8]}, {'type': 'gameConsole', 'at': [-2.2, -1.2], 'y': .8}]}
DEVLAB2 = {'type': 'lab', 'board': 'SONIC\nSPEED!', 'props': [{'type': 'oldComputer', 'at': [2.4, -1.8]}, {'type': 'arcade', 'at': [-2.6, -1.8]}]}
EXPO = {'type': 'concert', 'screen': 'SONIC\nTHE HEDGEHOG'}
ARCADE = {'type': 'diner', 'props': [{'type': 'arcade', 'at': [-3.0, -2.0]}, {'type': 'arcade', 'at': [3.0, -2.0], 'col': '#e53935'}, {'type': 'jukebox', 'at': [-1.0, -3.0]}]}
NEWS = {'type': 'newsroom', 'screen': 'SEGA AHEAD\nOF NINTENDO?', 'sign': 'GAME NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'PARENTS:\nTOO VIOLENT?', 'sign': 'EVENING NEWS'}
SENATE = {'type': 'courtroom'}
STADIUM = {'type': 'stadium', 'score': 'SONIC 1  MARIO 1'}
LOT = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [2.8, -1.4]}, {'type': 'trophy3d', 'at': [-2.8, -1.4]}]}
SPORT = {'type': 'stadium', 'score': 'SONIC + MARIO'}

CAST = {
 'kal': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#7d7d86', 'hairStyle': 'slick', 'jacket': '#2f6fd8', 'tie': '#ffd23f', 'glasses': False, 'mustache': False, 'beard': False},
 'naka': {'preset': 'ceo2', 'skin': '#f0c8a8', 'hair': '#1d1433', 'hairStyle': 'slick', 'jacket': '#1d1d24', 'tie': '#e53935', 'glasses': True, 'earrings': False, 'lashes': False},
 'jexec': {'preset': 'lawyer2', 'jacket': '#4a4a5a', 'tie': '#9a9aa6'},
 'katz': {'preset': 'founder1', 'shirt': '#ff8a3d'},
 'nboss': {'preset': 'banker2', 'vest': '#e53935', 'tie': '#ffffff', 'hairStyle': 'bald', 'glasses': False, 'build': 'round', 'lashes': False, 'earrings': False},
 'nexec': {'preset': 'ceo1', 'skin': '#f5d0b0', 'hair': '#3b2416', 'hairStyle': 'swoop', 'jacket': '#b32424', 'tie': '#1d1d24', 'mustache': False},
 'dev1': {'preset': 'coder1', 'hoodie': '#2f6fd8'},
 'dev2': {'preset': 'coder2', 'hoodie': '#2fd6a3'},
 'gamer': {'preset': 'gamer1', 'shirt': '#ff8a3d'},
 'gamer2': {'preset': 'gamer2', 'shirt': '#6b4de6'},
 'senator': {'preset': 'judge1'},
 'senator2': {'preset': 'lawyer1', 'jacket': '#2b3a5a'},
 'anchor': {'preset': 'reporter2', 'jacket': '#ff4f7b'},
 'clerk': {'preset': 'clerk1', 'shirt': '#2fd6a3'},
 'rep': {'preset': 'host1', 'jacket': '#2f6fd8'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', NINT, "Nintendo owned almost every video game in America. Then a blue hedgehog showed up.",
  [c('nboss', [-5.0, -3.4], 'smug', ['laugh', 'owned', 'cross', 'hedgehog'], prop='trophy'), c('nexec', [-3.6, -2.6], 'thumbs', ['laugh', 'hedgehog'], face=-1, enter=[0, -0.8])],
  cam('mid', ['nboss', 'nexec'], 'in', 20, focus='nboss'), [['hedgehog', cam('close', 'nboss', 'push', 10)]],
  card={'big': '9 OUT OF 10', 'sub': 'GAMES WERE NINTENDO', 'at': 0, 'color': 'lemon'}, fx='shake')
b('hook', SEGA, "Sega's own bosses said the plan was nuts. Their American boss did it anyway.",
  [c('jexec', [-5.0, -3.4], 'angry', ['slam', 'nuts', 'point'], prop='paper'), c('kal', [-3.6, -2.6], 'determined', ['present', 'anyway'], prop='gamebox:' + BLUE, face=-1, enter=[0, -0.8])],
  cam('mid', ['jexec', 'kal'], 'in', 15, focus='jexec'), [['nuts', cam('close', 'jexec', 'push', 10)], ['anyway', cam('close', 'kal', 'in', -10)]],
  card={'big': '"NUTS!"', 'at': 'nuts', 'color': 'berry'}, fx='shake')
b('hook', STADIUM, "Within a few years, Sega passed Nintendo. And the war got so loud, the United States Senate got involved.",
  [c('kal', [-1.6, 1.4], 'cheer', ['dance', 'passed', 'point', 'Senate'], prop='trophy', enter=[-6, 1.4]), c('nboss', [1.6, 1.4], 'shock', ['fall', 'loud', 'cry'], prop='trophy', face=-1, enter=[6, 1.4])],
  cam('wide', ['kal', 'nboss'], 'in', 0), [['passed', cam('close', 'kal', 'push', 10)], ['Senate', cam('close', 'nboss', 'in', -10)]],
  card={'big': 'SEGA WINS?!', 'at': 'passed', 'color': 'lemon'}, fx='flash')
b('hook', LOT, "This is the true story of Sega versus Nintendo. The hedgehog, the plumber, and the biggest video game fight ever.",
  [c('kal', [-1.0, 0.0], 'proud', ['wink', 'hedgehog', 'point', 'plumber'], prop='hedgehog:' + BLUE, enter=[-6, 0]), c('nboss', [1.2, 0.0], 'smug', ['point', 'plumber', 'wave', 'fight'], prop='redcap:' + RED, face=-1, enter=[6, 0])],
  cam('wide', ['kal', 'nboss'], 'crane', 0), [['hedgehog', cam('mid', 'kal', 'in', 10)], ['plumber', cam('mid', 'nboss', 'in', -10)]],
  card={'big': 'SEGA vs NINTENDO', 'sub': 'THE GAME CONSOLE WAR', 'at': 'Sega', 'color': 'sky'})

# ================= SETUP
b('setup', KIDROOM, "Let's go back to the late nineteen eighties. Kids all over America are playing the same thing. A Nintendo.",
  [c('gamer', [-0.6, -2.8], 'excited', ['cheer', 'Kids', 'point', 'Nintendo'], prop='gamepad'), c('gamer2', [0.7, -3.7], 'cheer', ['dance', 'Nintendo'], prop='gamepad', face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'in', -30), [['Kids', cam('close', 'gamer', 'push', -30)], ['Nintendo', cam('mid', ['gamer', 'gamer2'], 'orbitR', -30)]],
  card={'big': 'LATE 1980s', 'at': 'nineteen', 'color': 'lemon'})
b('setup', KIDROOM, "More than thirty million American homes had one. Mario jumped on turtles. Link swung a sword. And everyone's favorite console was a gray box.",
  [c('gamer', [-0.6, -2.8], 'cheer', ['dance', 'Mario', 'point', 'sword', 'wave', 'box'], prop='gamepad'), c('gamer2', [0.7, -3.7], 'excited', ['clap', 'sword'], prop='gamebox:' + RED, face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'orbitL', -30), [['Mario', cam('close', 'gamer', 'in', -30)], ['box', cam('close', 'gamer2', 'in', -30)]],
  card={'big': '30 MILLION', 'sub': 'HOMES HAD ONE', 'at': 'thirty', 'color': 'slate'})
b('setup', NINT, "Nintendo's bosses were very happy. About nine out of every ten video games sold in the country were theirs.",
  [c('nboss', [-5.0, -3.4], 'proud', ['count', 'happy', 'present', 'ten'], prop='money'), c('nexec', [-3.6, -2.6], 'clap', ['cheer', 'ten'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['happy', cam('close', 'nboss', 'push', 10)], ['ten', cam('close', 'nexec', 'in', -10)]],
  card={'big': '9 OUT OF 10', 'at': 'nine', 'color': 'lemon'})
b('setup', NINT, "Nintendo also had strict rules. A company that made games for Nintendo was not allowed to make the same games for other consoles. So the best games stayed on Nintendo.",
  [c('nboss', [-5.0, -3.4], 'cross', ['point', 'rules', 'slam', 'allowed', 'smug', 'stayed'], prop='contract'), c('nexec', [-3.6, -2.6], 'present', ['clap', 'games', 'laugh', 'Nintendo'], prop='gamebox:' + RED, face=-1)],
  cam('mid', ['nboss', 'nexec'], 'orbitL', 15), [['rules', cam('close', 'nboss', 'push', 10)], ['stayed', cam('close', 'nexec', 'in', -10)]],
  card={'big': 'STRICT RULES', 'sub': 'ONLY NINTENDO GAMES', 'at': 'rules', 'color': 'slate'})
b('setup', SEGA, "Then there was Sega. A Japanese company with its own console. And almost nobody in America was buying it.",
  [c('jexec', [-5.0, -3.4], 'sad', ['shrug', 'Japanese', 'facepalm', 'nobody'], prop='gamepad'), c('naka', [-3.6, -2.6], 'think', ['nervous', 'nobody'], face=-1, enter=[0, -0.8])],
  cam('mid', ['jexec', 'naka'], 'in', 15), [['nobody', cam('close', 'naka', 'push', -10)]],
  card={'big': 'SEGA: ONLY 6%', 'sub': 'OF THE MARKET (SAY SOME INSIDERS)', 'at': 'Sega', 'color': 'slate'})
b('setup', SEGA, "Sega had a smaller console called the Master System. It sold, but only a little. Nintendo's console sold more than thirty-four million in North America alone.",
  [c('jexec', [-5.0, -3.4], 'sad', ['shrug', 'smaller', 'facepalm', 'thirty'], prop='console'), c('naka', [-3.6, -2.6], 'think', ['nervous', 'alone'], face=-1)],
  cam('mid', ['jexec', 'naka'], 'in', 15), [['sold', cam('close', 'jexec', 'push', 10)], ['thirty', cam('close', 'naka', 'in', -10)]],
  card={'big': '34 MILLION', 'sub': 'NINTENDO CONSOLES IN NORTH AMERICA', 'at': 'thirty', 'color': 'slate'})
b('setup', SEGAUSA, "Sega tried to fight back with an ad that picked a fight. The slogan was: Genesis does what Nintendon't.",
  [c('katz', [-1.6, -0.6], 'pitch', ['point', 'fight', 'present', 'Genesis', 'wink', 'Nintendon'], prop='sign:GENESIS', enter=[-6, -0.6])],
  cam('mid', 'katz', 'in', 10), [['Genesis', cam('close', 'katz', 'push', 0)], ['Nintendon', cam('mid', 'katz', 'out', 10)]],
  card={'big': '"GENESIS DOES WHAT NINTENDON\'T"', 'at': 'Genesis', 'color': 'sky'})
b('setup', SEGAUSA, "Sega's ads showed off sports stars and pop stars. Football with Joe Montana. And a game starring Michael Jackson. That was something kids had never seen on a console.",
  [c('katz', [-1.6, -0.6], 'excited', ['point', 'stars', 'cheer', 'Montana', 'dance', 'Jackson'], prop='football', enter=[-6, -0.6]), c('gamer', [0.8, -0.6], 'dance', ['clap', 'Jackson'], prop='gamepad', face=-1, enter=[6, -0.6])],
  cam('mid', ['katz', 'gamer'], 'orbitR', 10), [['Montana', cam('close', 'katz', 'in', 10)], ['Jackson', cam('close', 'gamer', 'in', -10)]],
  card={'big': 'JOE MONTANA\n+ MICHAEL JACKSON', 'at': 'Montana', 'color': 'lemon'})
b('setup', NINT, "Nintendo had a stronger reply. They just kept selling. In its first year, the Genesis sold only about five hundred thousand. Sega's bosses had hoped for a million.",
  [c('nboss', [-5.0, -3.4], 'smug', ['laugh', 'selling', 'count', 'million'], prop='money'), c('nexec', [-3.6, -2.6], 'laugh', ['clap', 'million'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['first', cam('close', 'nboss', 'push', 10)], ['million', cam('close', 'nexec', 'in', -10)]],
  card={'big': '500,000', 'sub': 'NOT ONE MILLION', 'at': 'five', 'color': 'berry'})
b('setup', SEGA, "Sega's boss in Japan, Hayao Nakayama, was not amused. He needed someone who really knew how to sell to American kids.",
  [c('naka', [-5.0, -3.4], 'angry', ['slam', 'amused', 'think', 'kids'], prop='paper'), c('jexec', [-3.6, -2.6], 'nervous', ['facepalm', 'kids'], face=-1)],
  cam('mid', ['naka', 'jexec'], 'orbitR', 15), [['amused', cam('close', 'naka', 'push', 10)]],
  card={'big': 'NEW BOSS NEEDED', 'at': 'someone', 'color': 'slate'})
b('setup', BEACH, "So he called a man named Tom Kalinske. He was relaxing on vacation in Hawaii. Kalinske used to run Mattel, the company that makes Barbie.",
  [c('kal', [-1.0, -0.6], 'idle', ['shock', 'called', 'phone', 'Hawaii', 'proud', 'Barbie'], prop='phone', enter=[-6, -0.6]), c('clerk', [1.3, -0.4], 'wave', ['point', 'Barbie'], prop='coffee', face=-1)],
  cam('wide', ['kal', 'clerk'], 'truckR', 10), [['called', cam('mid', 'kal', 'in', 10)], ['Barbie', cam('close', 'kal', 'push', 0)]],
  card={'big': 'TOM KALINSKE', 'sub': 'EX-MATTEL BOSS', 'at': 'Tom', 'color': 'mint'})
b('setup', BEACH, "There was one little problem. Kalinske knew almost nothing about video games. But he said yes to a trip to Japan.",
  [c('kal', [-1.0, -0.6], 'shrug', ['confused', 'problem', 'think', 'nothing', 'wink', 'trip'], prop='phone')],
  cam('mid', 'kal', 'orbitL', 10), [['nothing', cam('close', 'kal', 'push', 0)], ['trip', cam('mid', 'kal', 'out', 10)]],
  card={'big': 'KNEW NOTHING', 'sub': 'ABOUT VIDEO GAMES', 'at': 'nothing', 'color': 'lemon'})
b('setup', AIRPORT, "Soon, Kalinske became the boss of Sega of America. And he had a four-part plan.",
  [c('kal', [-1.2, 0.0], 'proud', ['count', 'boss', 'point', 'four'], prop='briefcase', enter=[-6, 0])],
  cam('wide', 'kal', 'in', 10), [['boss', cam('mid', 'kal', 'in', 10)], ['four', cam('close', 'kal', 'push', 0)]],
  card={'big': '4-PART PLAN', 'at': 'four', 'color': 'mint'})
b('setup', SEGA2, "One: make the Genesis cheaper, one hundred and forty-nine dollars. Two: build a game team in America. Three: more ads. Four: give away Sonic the Hedgehog inside every box.",
  [c('kal', [-1.0, -0.6], 'pitch', ['count', 'One', 'point', 'Two', 'count', 'Three', 'present', 'Four'], prop='gamebox:' + BLUE)],
  cam('mid', 'kal', 'orbitR', 10), [['Two', cam('close', 'kal', 'in', 10)], ['Four', cam('mid', 'kal', 'push', 0)]],
  card={'big': '$149', 'sub': 'CHEAPER + SONIC IN THE BOX', 'at': 'one', 'color': 'lemon'})
b('setup', SEGA2, "Cheaper, and a free game with it. For the Japanese board, that was too much. They said Kalinske was nuts.",
  [c('jexec', [-5.0, -3.4], 'angry', ['slam', 'much', 'point', 'nuts'], prop='paper'), c('kal', [-3.6, -2.6], 'nervous', ['think', 'nuts'], prop='gamebox:' + BLUE, face=-1, enter=[0, -0.8])],
  cam('mid', ['jexec', 'kal'], 'in', 15, focus='jexec'), [['much', cam('close', 'jexec', 'push', 10)], ['nuts', cam('close', 'kal', 'in', -10)]],
  card={'big': '"HE\'S NUTS!"', 'at': 'nuts', 'color': 'berry'}, fx='shake')

# ================= MOCK + the mascot
b('mock', SEGA2, "Why? Because Sega would earn less on every console. And the idea of a hedgehog beating Mario sounded silly to them.",
  [c('jexec', [-5.0, -3.4], 'laugh', ['cross', 'less', 'point', 'silly'], prop='money'), c('naka', [-3.6, -2.6], 'think', ['nervous', 'silly'], face=-1)],
  cam('mid', ['jexec', 'naka'], 'orbitL', 10), [['less', cam('close', 'jexec', 'in', 10)], ['silly', cam('close', 'naka', 'push', -10)]],
  card={'big': 'MARIO > HEDGEHOG?', 'at': 'Mario', 'color': 'slate'})
b('mock', SEGA2, "One executive reportedly said nobody in America even knew what a hedgehog was. A hedgehog is a tiny, prickly animal. Not exactly a hero.",
  [c('katz', [-5.0, -3.4], 'laugh', ['shrug', 'hedgehog', 'point', 'prickly'], prop='sign:HEDGEHOG?'), c('kal', [-3.6, -2.6], 'wink', ['present', 'hero'], prop='hedgehog:' + BLUE, face=-1)],
  cam('mid', ['katz', 'kal'], 'in', 15), [['hedgehog', cam('close', 'katz', 'push', 10)], ['hero', cam('close', 'kal', 'in', -10)]],
  card={'big': 'WHAT\'S A HEDGEHOG?', 'at': 'hedgehog', 'color': 'berry'})
b('mock', DEVLAB, "But Sega already had a mascot idea. Inside the company, a small team had tried a rabbit first. Then an armadillo. Both were hard to build.",
  [c('dev1', [0.7, -0.5], 'type', ['think', 'rabbit', 'shrug', 'armadillo'], prop='tablet', face=-1), c('dev2', [-1.6, -0.6], 'present', ['point', 'Both', 'facepalm', 'build'], prop='paper', enter=[-6, -0.6])],
  cam('mid', ['dev1', 'dev2'], 'in', 10), [['rabbit', cam('close', 'dev1', 'in', -10)], ['armadillo', cam('close', 'dev2', 'push', 10)]],
  card={'big': 'RABBIT? ARMADILLO?', 'at': 'rabbit', 'color': 'sky'})
b('mock', DEVLAB2, "So they picked a hedgehog. It can curl into a ball and zoom around. They made him blue, to match the Sega logo. And gave him red sneakers.",
  [c('dev1', [0.7, -0.5], 'excited', ['cheer', 'hedgehog', 'point', 'blue', 'wave', 'sneakers'], prop='hedgehog:' + BLUE, face=-1), c('dev2', [-1.6, -0.6], 'dance', ['clap', 'ball'], enter=[-6, -0.6])],
  cam('mid', ['dev1', 'dev2'], 'orbitR', 10), [['blue', cam('close', 'dev1', 'push', -10)], ['sneakers', cam('mid', ['dev1', 'dev2'], 'in', 10)]],
  card={'big': 'SONIC', 'sub': 'BLUE + FAST', 'at': 'blue', 'color': 'sky'})
b('mock', DEVLAB2, "The team added one more trick. Rings. If an enemy hits Sonic, the rings scatter, and he can grab them again. A tester said that made it impossible to stop playing.",
  [c('dev1', [0.7, -0.5], 'excited', ['point', 'Rings', 'shock', 'scatter', 'cheer', 'playing'], prop='gamepad', face=-1), c('dev2', [-1.6, -0.6], 'surprised', ['clap', 'tester', 'dance', 'stop'], enter=[-6, -0.6])],
  cam('mid', ['dev1', 'dev2'], 'in', 10), [['Rings', cam('close', 'dev1', 'push', -10)], ['stop', cam('close', 'dev2', 'in', 10)]],
  card={'big': 'RINGS!', 'sub': 'HIT = SCATTER', 'at': 'Rings', 'color': 'lemon'})
b('mock', DEVLAB2, "Here's a fun detail. Sonic's red and white sneakers were inspired by the cover of a Michael Jackson album. And the programmer, Yuji Naka, made him run so fast the old Genesis had to work extra hard.",
  [c('dev1', [0.7, -0.5], 'dance', ['point', 'sneakers', 'wink', 'album', 'cheer', 'hard'], prop='hedgehog:' + BLUE, face=-1), c('dev2', [-1.6, -0.6], 'type', ['present', 'programmer', 'run', 'fast', 'nervous', 'hard'], prop='laptop', enter=[-6, -0.6])],
  cam('mid', ['dev1', 'dev2'], 'orbitR', 10), [['sneakers', cam('close', 'dev1', 'in', -10)], ['programmer', cam('close', 'dev2', 'push', 10)]],
  card={'big': 'RED SNEAKERS', 'sub': 'FROM A MICHAEL JACKSON ALBUM', 'at': 'sneakers', 'color': 'berry'})
b('mock', DEVLAB2, "Sonic's attitude was also planned. He should look cool, a bit cheeky, and never wait around. The exact opposite of a sleepy hedgehog.",
  [c('dev1', [0.7, -0.5], 'smug', ['wink', 'cool', 'point', 'wait', 'laugh', 'sleepy'], prop='hedgehog:' + BLUE, face=-1), c('dev2', [-1.6, -0.6], 'cross', ['think', 'sleepy'])],
  cam('mid', ['dev1', 'dev2'], 'orbitL', 10), [['cool', cam('close', 'dev1', 'in', -10)]],
  card={'big': 'NEVER WAITS', 'at': 'wait', 'color': 'mint'})
b('mock', NINT, "Over at Nintendo, bosses weren't worried. Mario was famous all over the world. How could a hedgehog beat the plumber?",
  [c('nboss', [-5.0, -3.4], 'laugh', ['cross', 'worried', 'point', 'plumber'], prop='redcap:' + RED), c('nexec', [-3.6, -2.6], 'smug', ['laugh', 'hedgehog'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['worried', cam('close', 'nboss', 'push', 10)], ['hedgehog', cam('close', 'nexec', 'in', -10)]],
  card={'big': 'MARIO = KING', 'at': 'Mario', 'color': 'berry'})

# ================= ESC1: Sonic launch
b('esc1', TOYSTORE, "Still, Kalinske had a test. Sega let kids play Sonic and the new Mario side by side. Reportedly, about eight out of ten Mario fans picked Sonic.",
  [c('gamer', [-1.2, -0.2], 'excited', ['point', 'Sonic', 'cheer', 'eight'], prop='gamepad'), c('clerk', [0.6, -0.4], 'present', ['clap', 'Mario', 'thumbs', 'ten'], prop='sign:SONIC', face=-1)],
  cam('mid', ['gamer', 'clerk'], 'in', 10), [['Sonic', cam('close', 'gamer', 'push', 10)], ['eight', cam('close', 'clerk', 'in', -10)]], level=1,
  card={'big': '8 OF 10', 'sub': 'MARIO FANS PICKED SONIC', 'at': 'eight', 'color': 'lemon'})
b('esc1', EXPO, "Sega showed Sonic at a huge game show in June nineteen ninety-one. And it was a hit. Crowds lined up just to see him run.",
  [c('rep', [-1.2, 0.0], 'present', ['cheer', 'show', 'point', 'run'], prop='gamebox:' + BLUE, enter=[-6, 0]), c('gamer', [1.2, 0.0], 'excited', ['dance', 'hit', 'cheer', 'run'], prop='gamepad', face=-1, enter=[6, 0])],
  cam('wide', ['rep', 'gamer'], 'crane', 0), [['hit', cam('mid', 'rep', 'in', 10)], ['run', cam('close', 'gamer', 'push', -10)]], level=1,
  card={'big': 'JUNE 1991', 'sub': 'SONIC IS A HIT', 'at': 'June', 'color': 'sky'}, fx='flash')
b('esc1', TOYSTORE2, "Then the Genesis came with Sonic in the box, for a hundred and forty-nine dollars. Nintendo's new console cost fifty dollars more.",
  [c('clerk', [-1.2, -0.2], 'present', ['point', 'box', 'count', 'fifty'], prop='gamebox:' + BLUE), c('gamer2', [0.6, -0.4], 'cheer', ['clap', 'fifty'], prop='money', face=-1, enter=[5, -0.4])],
  cam('mid', ['clerk', 'gamer2'], 'in', 10), [['box', cam('close', 'clerk', 'push', 10)], ['fifty', cam('close', 'gamer2', 'in', -10)]], level=1,
  card={'big': '$149 vs $199', 'at': 'hundred', 'color': 'lemon'})
b('esc1', KIDROOM, "Kids loved it. Sonic ran faster than anything on the screen. Loop-de-loops, speed rings, and a spinning ball attack.",
  [c('gamer', [-0.6, -2.8], 'excited', ['cheer', 'faster', 'dance', 'loops', 'jump', 'ball'], prop='gamepad'), c('gamer2', [0.7, -3.7], 'cheer', ['clap', 'rings'], prop='hedgehog:' + BLUE, face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'orbitL', -30), [['faster', cam('close', 'gamer', 'in', -30)], ['ball', cam('close', 'gamer2', 'in', -30)]], level=1)
b('esc1', KIDROOM, "Kalinske also did something clever. Nintendo aimed at little kids, around six to eleven. Sega aimed at kids from twelve to eighteen. Sega was the cool older cousin.",
  [c('gamer', [-0.6, -2.8], 'smug', ['point', 'little', 'wink', 'twelve', 'cheer', 'cousin'], prop='gamepad'), c('gamer2', [0.7, -3.7], 'laugh', ['clap', 'cousin'], prop='gamebox:' + BLUE, face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'orbitL', -30), [['little', cam('close', 'gamer', 'in', -30)], ['cousin', cam('close', 'gamer2', 'in', -30)]], level=1,
  card={'big': 'THE COOL COUSIN', 'sub': 'SEGA AIMED AT 12 TO 18', 'at': 'twelve', 'color': 'sky'})
b('esc1', NINT, "Nintendo had a comeback plan: a brand new console, the Super Nintendo. It came out in September nineteen ninety-one. But the price was a hundred and ninety-nine dollars. Fifty dollars more than the Genesis.",
  [c('nboss', [-5.0, -3.4], 'present', ['proud', 'Super', 'point', 'September', 'count', 'dollars'], prop='console'), c('nexec', [-3.6, -2.6], 'thumbs', ['clap', 'Genesis'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['Super', cam('close', 'nboss', 'push', 10)], ['dollars', cam('close', 'nexec', 'in', -10)]], level=1,
  card={'big': 'SUPER NINTENDO', 'sub': 'SEPT 1991 - $199', 'at': 'Super', 'color': 'berry'})
b('esc1', TOYSTORE2, "Then the stores began a price war. The Super Nintendo dropped to a hundred and forty-nine dollars. The Genesis dropped to a hundred and twenty-nine. Parents loved it. The companies did not.",
  [c('clerk', [-1.2, -0.2], 'count', ['point', 'price', 'present', 'twenty', 'cheer', 'loved'], prop='sign:$129'), c('gamer2', [0.6, -0.4], 'cheer', ['dance', 'Parents'], prop='money', face=-1)],
  cam('mid', ['clerk', 'gamer2'], 'in', 10), [['price', cam('close', 'clerk', 'push', 10)], ['loved', cam('close', 'gamer2', 'in', -10)]], level=1,
  card={'big': 'PRICE WAR', 'sub': '$149 vs $129', 'at': 'price', 'color': 'lemon'})
b('esc1', NEWS, "And the numbers got big. By January nineteen ninety-two, reports say Sega held about sixty-five percent of the sixteen-bit market.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'numbers', 'present', 'sixty'], prop='mic', face=-1), c('kal', [-1.6, -0.6], 'cheer', ['wave', 'sixty'], enter=[-6, -0.6])],
  cam('mid', ['anchor', 'kal'], 'in', 10), [['numbers', cam('close', 'anchor', 'in', -10)], ['sixty', cam('close', 'kal', 'push', 10)]], level=1,
  card={'big': '65%', 'sub': 'SEGA LEADS (JAN 1992)', 'at': 'sixty', 'color': 'lemon'}, fx='flash')
b('esc1', NINT, "It was the first time since nineteen eighty-five that Nintendo was not number one. The bosses at Nintendo stopped laughing.",
  [c('nboss', [-5.0, -3.4], 'shock', ['scared', 'first', 'cry', 'laughing'], prop='redcap:' + RED), c('nexec', [-3.6, -2.6], 'facepalm', ['sad', 'laughing'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['first', cam('close', 'nboss', 'push', 10)], ['laughing', cam('close', 'nexec', 'in', -10)]], level=1,
  card={'big': 'NOT #1 ANY MORE', 'at': 'first', 'color': 'berry'}, fx='shake')
b('esc1', SEGA2, "And the Japanese board that called him nuts? Kalinske got a free hand. Nakayama, the big boss, backed him up. Reportedly, he even kicked over a chair.",
  [c('naka', [-5.0, -3.4], 'angry', ['slam', 'free', 'point', 'backed', 'fall', 'chair'], prop='paper'), c('jexec', [-3.6, -2.6], 'scared', ['nervous', 'chair'], face=-1)],
  cam('mid', ['naka', 'jexec'], 'in', 15), [['backed', cam('close', 'naka', 'push', 10)], ['chair', cam('close', 'jexec', 'in', -10)]], level=1,
  card={'big': '"DO IT!"', 'at': 'backed', 'color': 'mint'})

# ================= ESC2: the console war
b('esc2', NEWS, "So everyone called it the console war. Kids picked sides at school. Are you a Sega kid, or a Nintendo kid?",
  [c('anchor', [0.7, -0.5], 'talk', ['laugh', 'war', 'point', 'sides', 'present', 'kid'], prop='mic', face=-1), c('rep', [-1.6, -0.6], 'think', ['shrug', 'kid'], enter=[-6, -0.6])],
  cam('mid', ['anchor', 'rep'], 'in', 10), [['war', cam('close', 'anchor', 'in', -10)]], level=2,
  card={'big': 'THE CONSOLE WAR', 'at': 'console', 'color': 'berry'})
b('esc2', ARCADE, "Sega's ads yelled at Nintendo. Sega's games felt cooler and louder. And Nintendo's famous family friendly image started to feel a bit babyish to some kids.",
  [c('gamer', [-1.2, -0.4], 'cheer', ['dance', 'yelled', 'point', 'louder', 'shrug', 'babyish'], prop='gamepad'), c('gamer2', [0.8, -0.6], 'laugh', ['clap', 'babyish'], prop='gamebox:' + RED, face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'orbitR', 10), [['cooler', cam('close', 'gamer', 'push', 10)], ['babyish', cam('close', 'gamer2', 'in', -10)]], level=2)
b('esc2', ARCADE, "Then came Mortal Kombat, a fighting game for older kids. The arcade version had cartoon blood. And everybody wanted it at home.",
  [c('gamer', [-1.2, -0.4], 'excited', ['point', 'fighting', 'present', 'blood', 'cheer', 'home'], prop='gamebox:#444444'), c('gamer2', [0.8, -0.6], 'surprised', ['clap', 'home'], face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'in', 10), [['fighting', cam('close', 'gamer', 'in', 10)], ['home', cam('close', 'gamer2', 'in', -10)]], level=2,
  card={'big': 'MORTAL KOMBAT', 'sub': 'FOR OLDER KIDS', 'at': 'Mortal', 'color': 'berry'})
b('esc2', NINT2, "Nintendo cleaned up its version. The blood turned into sweat. The most dramatic moves were taken out.",
  [c('nboss', [-5.0, -3.4], 'cross', ['think', 'cleaned', 'point', 'sweat'], prop='sign:SWEAT'), c('nexec', [-3.6, -2.6], 'thumbs', ['clap', 'sweat'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['cleaned', cam('close', 'nboss', 'push', 10)], ['sweat', cam('close', 'nexec', 'in', -10)]], level=2,
  card={'big': 'BLOOD = SWEAT', 'at': 'sweat', 'color': 'slate'})
b('esc2', SEGAUSA, "Back then, Sega offered a rating system of its own. Games would get age labels like movies do. But Nintendo said no, because the idea came from its rival.",
  [c('kal', [-1.6, -0.6], 'present', ['point', 'rating', 'cheer', 'labels'], prop='paper', enter=[-6, -0.6]), c('nboss', [0.8, -0.6], 'cross', ['angry', 'no', 'point', 'rival'], face=-1, enter=[6, -0.6])],
  cam('mid', ['kal', 'nboss'], 'in', 10), [['rating', cam('close', 'kal', 'push', 10)], ['rival', cam('close', 'nboss', 'in', -10)]], level=2,
  card={'big': '"NO!"', 'sub': 'IT CAME FROM A RIVAL', 'at': 'no', 'color': 'berry'})
b('esc2', SEGAUSA, "Sega made a different choice. Its version had a secret code that brought the original blood back. Kids found the code in a flash.",
  [c('katz', [-1.6, -0.6], 'wink', ['present', 'secret', 'point', 'code', 'cheer', 'flash'], prop='gamebox:#444444', enter=[-6, -0.6]), c('gamer', [0.8, -0.6], 'excited', ['clap', 'code'], prop='gamepad', face=-1, enter=[6, -0.6])],
  cam('mid', ['katz', 'gamer'], 'in', 10), [['secret', cam('close', 'katz', 'push', 10)], ['flash', cam('close', 'gamer', 'in', -10)]], level=2,
  card={'big': 'SECRET CODE', 'at': 'secret', 'color': 'lemon'}, fx='flash')
b('esc2', TOYSTORE2, "The result? The Genesis version sold three to five times more copies than the Nintendo one. At least, according to reports.",
  [c('clerk', [-1.2, -0.2], 'count', ['point', 'result', 'present', 'five', 'cheer', 'reports'], prop='gamebox:#444444'), c('gamer2', [0.6, -0.4], 'cheer', ['dance', 'five'], prop='money', face=-1)],
  cam('mid', ['clerk', 'gamer2'], 'in', 10), [['five', cam('close', 'clerk', 'push', 10)]], level=2,
  card={'big': '3 TO 5 TIMES', 'sub': 'MORE COPIES ON SEGA', 'at': 'three', 'color': 'lemon'})
b('esc2', NEWS, "Both companies kept bragging about their numbers. Sega said it had fifty-five percent of the sixteen-bit market in nineteen ninety-four. Nintendo said the same thing about itself. Hmm. They can't both be right.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'bragging', 'shrug', 'Hmm', 'laugh', 'right'], prop='mic', face=-1), c('rep', [-1.6, -0.6], 'confused', ['shrug', 'right'], enter=[-6, -0.6])],
  cam('mid', ['anchor', 'rep'], 'orbitL', 10), [['fifty', cam('close', 'anchor', 'in', -10)], ['Hmm', cam('close', 'rep', 'push', 10)]], level=2,
  card={'big': 'BOTH SAY #1', 'sub': 'THEY CAN\'T BOTH BE RIGHT', 'at': 'fifty', 'color': 'slate'})
b('esc2', NEWS2, "Soon, parents asked a big question on TV. Are video games too rough for kids?",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'parents', 'present', 'rough'], prop='mic', face=-1), c('rep', [-1.6, -0.6], 'nervous', ['think', 'rough'], enter=[-6, -0.6])],
  cam('mid', ['anchor', 'rep'], 'in', 10), [['parents', cam('close', 'anchor', 'in', -10)], ['rough', cam('close', 'rep', 'push', 10)]], level=2,
  card={'big': 'TOO ROUGH?', 'at': 'rough', 'color': 'berry'})
b('esc2', SENATE, "In December nineteen ninety-three, the bosses of Sega and Nintendo even had to sit in front of United States senators. In a real government hearing.",
  [c('senator', [0.0, -4.8], 'angry', ['slam', 'senators', 'point', 'hearing']), c('kal', [-1.6, 1.4], 'nervous', ['scared', 'bosses'], prop='paper', face=1, enter=[-6, 1.4]), c('nboss', [1.6, 1.4], 'nervous', ['think', 'bosses'], prop='paper', face=-1, enter=[6, 1.4])],
  cam('mid', 'senator', 'in', 10), [['bosses', cam('wide', ['kal', 'nboss'], 'in', 0)], ['hearing', cam('close', 'senator', 'push', 10)]], level=2,
  card={'big': 'DEC 1993', 'sub': 'US SENATE HEARING', 'at': 'December', 'color': 'sky'}, fx='shake')
b('esc2', SENATE, "Both sides blamed each other. Nintendo said Sega's games were rougher. Sega said Nintendo's games had some fighting in them too.",
  [c('nboss', [1.6, 1.4], 'angry', ['point', 'blamed', 'slam', 'rougher'], prop='paper', face=-1), c('kal', [-1.6, 1.4], 'shrug', ['cross', 'fighting', 'point', 'too'], prop='paper')],
  cam('wide', ['kal', 'nboss'], 'in', 0), [['blamed', cam('mid', 'nboss', 'in', -10)], ['fighting', cam('mid', 'kal', 'in', 10)]], level=2,
  card={'big': '"HE STARTED IT!"', 'at': 'blamed', 'color': 'berry'})
b('esc2', SENATE, "The senators gave them a deadline. Make a rating system, or we will make rules for you. So the whole industry created one. The ESRB. It's the letter on the front of every game box today.",
  [c('senator', [0.0, -4.8], 'point', ['angry', 'deadline', 'slam', 'rules'], prop='paper'), c('kal', [-1.6, 1.4], 'present', ['cheer', 'ESRB'], prop='gamebox:#444444', face=1)],
  cam('mid', 'senator', 'orbitR', 10), [['deadline', cam('close', 'senator', 'push', 10)], ['ESRB', cam('close', 'kal', 'in', 10)]], level=2,
  card={'big': 'ESRB', 'sub': 'THE RATING ON EVERY GAME', 'at': 'ESRB', 'color': 'mint'})

# ================= ESC3: the fall and the comeback
b('esc3', SEGA3, "But Sega had a big problem. It started making a new console, the Saturn, in Japan. And it forgot about the Genesis in America.",
  [c('naka', [-5.0, -3.4], 'present', ['proud', 'Saturn', 'think', 'forgot'], prop='console'), c('kal', [-3.6, -2.6], 'confused', ['shrug', 'forgot'], face=-1)],
  cam('mid', ['naka', 'kal'], 'in', 15), [['Saturn', cam('close', 'naka', 'push', 10)], ['forgot', cam('close', 'kal', 'in', -10)]], level=3,
  card={'big': 'SEGA SATURN', 'at': 'Saturn', 'color': 'slate'})
b('esc3', EXPO, "In May nineteen ninety-five, Kalinske walked on stage and surprised everyone. The Saturn was on sale right now. Four months early! Price: three hundred ninety-nine dollars.",
  [c('kal', [-1.0, 0.0], 'present', ['cheer', 'surprised', 'point', 'now', 'excited', 'dollars'], prop='console', enter=[-6, 0]), c('rep', [1.4, 0.0], 'shock', ['scared', 'early'], face=-1)],
  cam('wide', ['kal', 'rep'], 'crane', 0), [['surprised', cam('mid', 'kal', 'in', 10)], ['dollars', cam('close', 'kal', 'push', 0)]], level=3,
  card={'big': '$399', 'sub': 'SATURN, 4 MONTHS EARLY', 'at': 'three', 'color': 'berry'}, fx='flash')
b('esc3', TOYSTORE2, "Only a few stores got the early consoles. Big stores that were left out were furious. Some refused to sell Saturns at all.",
  [c('clerk', [-1.2, -0.2], 'angry', ['slam', 'few', 'point', 'furious', 'cross', 'refused'], prop='console'), c('gamer2', [0.6, -0.4], 'disgust', ['shrug', 'refused'], face=-1)],
  cam('mid', ['clerk', 'gamer2'], 'in', 10), [['furious', cam('close', 'clerk', 'push', 10)], ['refused', cam('close', 'gamer2', 'in', -10)]], level=3,
  card={'big': 'STORES FURIOUS', 'at': 'furious', 'color': 'berry'})
b('esc3', TOYSTORE2, "And then Sony arrived with the PlayStation. At a cheaper price. Kids and parents chose the PlayStation.",
  [c('clerk', [-1.2, -0.2], 'shrug', ['present', 'Sony', 'point', 'cheaper', 'sad', 'chose'], prop='disc'), c('gamer', [0.6, -0.4], 'cheer', ['dance', 'PlayStation'], prop='gamepad', face=-1)],
  cam('mid', ['clerk', 'gamer'], 'orbitL', 10), [['Sony', cam('close', 'clerk', 'in', 10)], ['chose', cam('close', 'gamer', 'in', -10)]], level=3,
  card={'big': 'PLAYSTATION', 'sub': 'WINS THE KIDS', 'at': 'PlayStation', 'color': 'sky'})
b('esc3', SEGA3, "Kalinske left Sega in nineteen ninety-six. The Saturn ended up selling about nine million. The company lost a lot of money.",
  [c('kal', [-5.0, -3.4], 'sad', ['wave', 'left', 'facepalm', 'money'], prop='briefcase'), c('naka', [-3.6, -2.6], 'think', ['sad', 'money'], face=-1)],
  cam('mid', ['kal', 'naka'], 'in', 15), [['left', cam('close', 'kal', 'push', 10)], ['money', cam('close', 'naka', 'in', -10)]], level=3,
  card={'big': '9 MILLION', 'sub': 'SATURNS SOLD', 'at': 'nine', 'color': 'slate'})
b('esc3', SEGA3, "By the end of March nineteen ninety-eight, Sega had lost about three hundred million dollars in one year. That's a mountain of money to lose with a hedgehog on the box.",
  [c('naka', [-5.0, -3.4], 'facepalm', ['sad', 'lost', 'count', 'mountain'], prop='money'), c('jexec', [-3.6, -2.6], 'cry', ['scared', 'hedgehog'], face=-1)],
  cam('mid', ['naka', 'jexec'], 'in', 15), [['lost', cam('close', 'naka', 'push', 10)], ['mountain', cam('close', 'jexec', 'in', -10)]], level=3,
  card={'big': '-$300 MILLION', 'sub': 'ONE YEAR OF LOSSES', 'at': 'three', 'color': 'berry'}, fx='shake')
b('esc3', SEGA3, "In January nineteen ninety-eight, Hayao Nakayama, the big boss who had backed the hedgehog, stepped down as Sega's president. A new boss took over, and a very long list of problems came with the job.",
  [c('naka', [-5.0, -3.4], 'wave', ['sad', 'stepped', 'shrug', 'problems'], prop='briefcase'), c('jexec', [-3.6, -2.6], 'confused', ['nervous', 'problems'], face=-1)],
  cam('mid', ['naka', 'jexec'], 'orbitR', 15), [['stepped', cam('close', 'naka', 'push', 10)], ['problems', cam('close', 'jexec', 'in', -10)]], level=3,
  card={'big': 'JAN 1998', 'sub': 'THE BIG BOSS STEPS DOWN', 'at': 'January', 'color': 'slate'})
b('esc3', SEGA4, "Sega tried one more time. In nineteen ninety-nine, it launched the Dreamcast. Fans loved it. But it was too late.",
  [c('naka', [-5.0, -3.4], 'present', ['proud', 'Dreamcast', 'cheer', 'loved', 'sad', 'late'], prop='console'), c('jexec', [-3.6, -2.6], 'nervous', ['think', 'late'], face=-1)],
  cam('mid', ['naka', 'jexec'], 'in', 15), [['Dreamcast', cam('close', 'naka', 'push', 10)], ['late', cam('close', 'jexec', 'in', -10)]], level=3,
  card={'big': 'DREAMCAST', 'sub': '1999', 'at': 'Dreamcast', 'color': 'sky'})
b('esc3', SEGA4, "In two thousand one, Sega said goodbye to making game consoles. The company that once beat Nintendo would only make games from now on.",
  [c('naka', [-5.0, -3.4], 'wave', ['sad', 'goodbye', 'shrug', 'games'], prop='console'), c('jexec', [-3.6, -2.6], 'sad', ['facepalm', 'games'], face=-1)],
  cam('mid', ['naka', 'jexec'], 'orbitR', 15), [['goodbye', cam('close', 'naka', 'push', 10)]], level=3,
  card={'big': '2001: NO MORE CONSOLES', 'at': 'goodbye', 'color': 'slate'}, fx='shake')
b('esc3', NINT3, "So did Nintendo win after all? Not quite. Because here comes the twist.",
  [c('nboss', [-5.0, -3.4], 'smug', ['laugh', 'win', 'think', 'twist'], prop='trophy'), c('nexec', [-3.6, -2.6], 'confused', ['shrug', 'twist'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['win', cam('close', 'nboss', 'push', 10)], ['twist', cam('close', 'nexec', 'in', -10)]], level=3,
  card={'big': 'BUT WAIT...', 'at': 'twist', 'color': 'lemon'})
b('esc3', DEVLAB2, "Sega still had Sonic. And Sonic still had fans. So Sega had a clever new idea: put Sonic on someone else's console.",
  [c('dev1', [0.7, -0.5], 'think', ['wink', 'Sonic', 'excited', 'fans', 'present', 'console'], prop='hedgehog:' + BLUE, face=-1), c('dev2', [-1.6, -0.6], 'cheer', ['point', 'idea'], enter=[-6, -0.6])],
  cam('mid', ['dev1', 'dev2'], 'orbitR', 10), [['Sonic', cam('close', 'dev1', 'in', -10)], ['console', cam('mid', ['dev1', 'dev2'], 'push', 10)]], level=3,
  card={'big': 'NEW PLAN', 'sub': 'SONIC GOES TO THE ENEMY', 'at': 'clever', 'color': 'mint'})
b('esc3', KIDROOM, "In two thousand one, Sonic Advance came out for Nintendo's handheld, the Game Boy Advance. The hedgehog was playing on the plumber's team.",
  [c('gamer', [-0.6, -2.8], 'excited', ['point', 'Sonic', 'cheer', 'handheld', 'shock', 'team'], prop='gamepad'), c('gamer2', [0.7, -3.7], 'surprised', ['clap', 'team'], prop='hedgehog:' + BLUE, face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'in', -30), [['Sonic', cam('close', 'gamer', 'in', -30)], ['team', cam('close', 'gamer2', 'in', -30)]], level=3,
  card={'big': 'SONIC ADVANCE', 'sub': 'ON NINTENDO, 2001', 'at': 'Sonic', 'color': 'sky'}, fx='flash')

# ================= YOU SEE
b('yousee', SEGA2, "You see, Sega didn't win because it had the biggest company. Nintendo was much bigger. Sega won its best years by trying something new.",
  [c('kal', [-1.0, -0.6], 'think', ['wink', 'biggest', 'point', 'bigger', 'proud', 'new'], prop='gamebox:' + BLUE)],
  cam('mid', 'kal', 'in', 10), [['biggest', cam('close', 'kal', 'push', 0)], ['new', cam('wide', 'kal', 'out', 10)]],
  card={'big': 'TRY SOMETHING NEW', 'at': 'new', 'color': 'mint'})
b('yousee', SEGA2, "A cheaper console. A fast, cheeky hero. Ads that dared to tease the champion. Everyone else just copied the champion.",
  [c('kal', [-1.0, -0.6], 'count', ['present', 'cheaper', 'point', 'hero', 'wink', 'tease'], prop='gamebox:' + BLUE)],
  cam('mid', 'kal', 'orbitR', 10), [['cheaper', cam('close', 'kal', 'in', 10)], ['tease', cam('mid', 'kal', 'out', 10)]])
b('yousee', SEGA2, "And the Genesis? About thirty million of them were sold around the world. Not bad for a company that started with six percent of the market.",
  [c('kal', [-1.0, -0.6], 'proud', ['cheer', 'Genesis', 'count', 'percent'], prop='gamebox:' + BLUE)],
  cam('mid', 'kal', 'in', 10), [['thirty', cam('close', 'kal', 'push', 0)], ['percent', cam('mid', 'kal', 'out', 10)]],
  card={'big': '30 MILLION', 'sub': 'GENESIS CONSOLES SOLD', 'at': 'thirty', 'color': 'mint'})
b('yousee', NINT3, "Nintendo didn't disappear, of course. It kept making games kids loved, and it came back strong. But it never again owned nine out of ten of the games in America.",
  [c('nboss', [-5.0, -3.4], 'shrug', ['proud', 'disappear', 'cheer', 'strong', 'sad', 'never'], prop='gamebox:' + RED), c('nexec', [-3.6, -2.6], 'think', ['nervous', 'never'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['strong', cam('close', 'nboss', 'push', 10)], ['never', cam('close', 'nexec', 'in', -10)]],
  card={'big': 'NEVER 9 OF 10 AGAIN', 'at': 'never', 'color': 'slate'})
b('yousee', NINT3, "And Nintendo? Its bosses made one mistake. They thought nobody could catch them. And a champion who stops watching can be passed.",
  [c('nboss', [-5.0, -3.4], 'sad', ['think', 'mistake', 'shock', 'catch', 'facepalm', 'passed'], prop='trophy'), c('nexec', [-3.6, -2.6], 'nervous', ['think', 'passed'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['mistake', cam('close', 'nboss', 'push', 10)], ['passed', cam('close', 'nexec', 'in', -10)]],
  card={'big': 'CHAMPIONS CAN\nBE PASSED', 'at': 'passed', 'color': 'slate'})

# ================= PAYOFF
b('payoff', SEGA2, "Remember the Japanese bosses who called the Sonic plan nuts? That Sonic box helped Sega pass Nintendo.",
  [c('jexec', [-5.0, -3.4], 'embarrassed', ['facepalm', 'nuts', 'sad', 'pass'], prop='gamebox:' + BLUE), c('kal', [-3.6, -2.6], 'proud', ['wink', 'pass'], prop='gamebox:' + BLUE, face=-1)],
  cam('mid', ['jexec', 'kal'], 'in', 15, focus='jexec'), [['nuts', cam('close', 'jexec', 'push', 10)], ['pass', cam('close', 'kal', 'in', -10)]],
  card={'big': 'NOT SO NUTS', 'at': 'nuts', 'color': 'mint'})
b('payoff', SPORT, "And in two thousand seven, Mario and Sonic finally met. Not in a fight, but at the Olympic Games. In a video game, on a Nintendo Wii.",
  [c('nboss', [1.2, 0.0], 'present', ['wave', 'Mario', 'cheer', 'Wii'], prop='redcap:' + RED, face=-1, enter=[6, 0]), c('kal', [-1.0, 0.0], 'present', ['wave', 'Sonic', 'cheer', 'Olympic'], prop='hedgehog:' + BLUE, enter=[-6, 0])],
  cam('wide', ['kal', 'nboss'], 'crane', 0), [['Mario', cam('mid', 'nboss', 'in', -10)], ['Olympic', cam('mid', 'kal', 'in', 10)]],
  card={'big': 'MARIO + SONIC', 'sub': 'OLYMPIC GAMES, 2007', 'at': 'seven', 'color': 'lemon'}, fx='flash')
b('payoff', SPORT, "The hedgehog Sega built to beat Mario ended up running next to him. And Nintendo's own console sold the tickets.",
  [c('kal', [-1.0, 0.0], 'run', ['dance', 'beat', 'laugh', 'tickets'], prop='hedgehog:' + BLUE), c('nboss', [1.2, 0.0], 'laugh', ['run', 'next', 'facepalm', 'tickets'], prop='redcap:' + RED, face=-1)],
  cam('wide', ['kal', 'nboss'], 'in', 10), [['beat', cam('close', 'kal', 'push', 10)], ['tickets', cam('close', 'nboss', 'in', -10)]],
  card={'big': 'SAME TEAM', 'at': 'next', 'color': 'sky'})
b('payoff', SPORT, "The Mario and Sonic Olympic games were such a hit that there were new ones again and again. The series ran for more than a decade, until two thousand twenty.",
  [c('kal', [-1.0, 0.0], 'dance', ['cheer', 'hit', 'clap', 'decade'], prop='hedgehog:' + BLUE), c('nboss', [1.2, 0.0], 'cheer', ['dance', 'again', 'clap', 'twenty'], prop='redcap:' + RED, face=-1)],
  cam('wide', ['kal', 'nboss'], 'orbitL', 10), [['hit', cam('mid', 'kal', 'in', 10)], ['twenty', cam('mid', 'nboss', 'in', -10)]],
  card={'big': '2007-2020', 'sub': 'MARIO & SONIC SERIES', 'at': 'decade', 'color': 'lemon'})
b('payoff', LOT, "So the hedgehog that nobody in America could name? Now he runs on every console, even the ones that once ruled him out.",
  [c('kal', [-1.0, 0.0], 'proud', ['wink', 'hedgehog', 'dance', 'ruled'], prop='hedgehog:' + BLUE), c('nboss', [1.2, 0.0], 'smug', ['sad', 'ruled', 'facepalm', 'out'], prop='trophy', face=-1)],
  cam('mid', ['kal', 'nboss'], 'in', 10), [['hedgehog', cam('close', 'kal', 'push', 10)], ['ruled', cam('close', 'nboss', 'in', -10)]],
  card={'big': 'EVERY CONSOLE', 'at': 'every', 'color': 'mint'})
b('outro', LOT, "Follow for more true stories like this.",
  [c('kal', [-1.6, 0.0], 'wave', prop='hedgehog:' + BLUE), c('katz', [0.0, 0.1], 'wave'), c('nboss', [1.6, 0.2], 'facepalm', prop='redcap:' + RED, face=-1)],
  cam('wide', ['kal', 'katz', 'nboss'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'sega_nintendo_hedgehog_war', 'long': True,
  'highlight': ['Sega', 'Nintendo', 'Sonic', 'hedgehog', 'Mario', 'nuts', 'Genesis', 'Saturn', 'Dreamcast', 'Senate', 'PlayStation', 'war', 'percent', 'million'],
  'caps': [['nineteen eighty-five', '1985'], ['nineteen ninety-one', '1991'], ['nineteen ninety-two', '1992'], ['nineteen ninety-three', '1993'], ['nineteen ninety-five', '1995'],
           ['nineteen ninety-six', '1996'], ['nineteen ninety-nine', '1999'], ['two thousand seven', '2007'], ['two thousand one', '2001'],
           ['one hundred and forty-nine dollars', '$149'], ['three hundred ninety-nine dollars', '$399'], ['a hundred and forty-nine dollars', '$149'], ['sixty-five percent', '65%'],
           ['five hundred thousand', '500,000'], ['thirty million', '30 million']],
  'cast': CAST,
  'thumb': {'top': 'THEY CALLED IT NUTS', 'big': 'SONIC', 'pill': 'THEN HE BEAT MARIO', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'kal', 'pose': 'present', 'prop': 'hedgehog:#2f6fd8', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
