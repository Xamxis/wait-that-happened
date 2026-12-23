# Generator for the 3 teaser Shorts of the 2027-01-20 Sega vs Nintendo long video (vertical, cine). Stock made 2026-12-23.
# python3 stories/2027-01-20_sega_nintendo_teasers_build.py <jobs root>   -> <root>/2027-01-20-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_sn_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-20_sega_nintendo_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'sega_' + name, 'length': 'teaser', 'teaser_for': '2027-01-20_1_sega_nintendo_hedgehog_war',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['nineteen ninety-one', '1991'], ['nineteen ninety-five', '1995'], ['two thousand seven', '2007'], ['two thousand one', '2001'],
        ['a hundred and forty-nine dollars', '$149'], ['sixty-five percent', '65%'], ['three hundred ninety-nine dollars', '$399'], ['thirty million', '30 million']]
B.clear()
# ---------------- T1: "Nuts!" the board laughs, kids vote for Sonic
b('hook', SEGA2, "Sega's bosses called their own plan nuts. It beat Nintendo anyway.",
  [c('jexec', [-5.0, -3.4], 'angry', ['slam', 'nuts', 'point'], prop='paper'), c('kal', [-3.6, -2.6], 'determined', ['present', 'anyway'], prop='gamebox:' + BLUE, face=-1, enter=[0, -0.8])],
  cam('mid', ['jexec', 'kal'], 'in', 15, focus='jexec'), [['nuts', cam('close', 'jexec', 'push', 10)], ['anyway', cam('close', 'kal', 'in', -10)]],
  card={'big': '"NUTS!"', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', NINT, "In the early nineteen nineties, Nintendo sold about nine out of ten video games in America.",
  [c('nboss', [-5.0, -3.4], 'smug', ['laugh', 'nine', 'count', 'America'], prop='trophy'), c('nexec', [-3.6, -2.6], 'thumbs', ['clap', 'America'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['nine', cam('close', 'nboss', 'push', 10)]],
  card={'big': '9 OUT OF 10', 'sub': 'GAMES WERE NINTENDO', 'at': 'nine', 'color': 'lemon'})
b('setup', SEGA2, "Sega's American boss had a wild plan. A cheaper console, with a free game inside. A speedy blue hedgehog named Sonic.",
  [c('kal', [-1.0, -0.6], 'pitch', ['count', 'cheaper', 'present', 'free', 'wink', 'Sonic'], prop='gamebox:' + BLUE)],
  cam('mid', 'kal', 'orbitR', 10), [['free', cam('close', 'kal', 'in', 10)], ['Sonic', cam('mid', 'kal', 'push', 0)]],
  card={'big': '$149 + SONIC', 'at': 'cheaper', 'color': 'sky'})
b('mock', SEGA2, "The board in Japan hated it. Less money for every console, and who would pick a hedgehog over Mario?",
  [c('jexec', [-5.0, -3.4], 'laugh', ['cross', 'hated', 'point', 'hedgehog'], prop='money'), c('naka', [-3.6, -2.6], 'think', ['nervous', 'Mario'], face=-1)],
  cam('mid', ['jexec', 'naka'], 'orbitL', 10), [['hated', cam('close', 'jexec', 'in', 10)], ['Mario', cam('close', 'naka', 'push', -10)]],
  card={'big': 'HEDGEHOG vs MARIO?', 'at': 'hedgehog', 'color': 'slate'})
b('esc1', TOYSTORE, "So Sega let kids test both games. Reportedly, about eight out of ten Mario fans picked Sonic.",
  [c('gamer', [-1.2, -0.2], 'excited', ['point', 'kids', 'cheer', 'eight'], prop='gamepad'), c('clerk', [0.6, -0.4], 'present', ['clap', 'Mario', 'thumbs', 'Sonic'], prop='sign:SONIC', face=-1)],
  cam('mid', ['gamer', 'clerk'], 'in', 10), [['eight', cam('close', 'gamer', 'push', 10)], ['Sonic', cam('close', 'clerk', 'in', -10)]],
  card={'big': '8 OF 10', 'sub': 'MARIO FANS CHOSE SONIC', 'at': 'eight', 'color': 'lemon'})
b('esc2', NEWS, "By January nineteen ninety-two, Sega led the market, with about sixty-five percent. Nintendo had never lost the lead before.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'January', 'present', 'sixty', 'shock', 'lead'], prop='mic', face=-1), c('kal', [-1.6, -0.6], 'cheer', ['wave', 'sixty', 'dance', 'lead'], enter=[-6, -0.6])],
  cam('mid', ['anchor', 'kal'], 'in', 10), [['sixty', cam('close', 'kal', 'push', 10)]],
  card={'big': '65%', 'sub': 'SEGA IN THE LEAD', 'at': 'sixty', 'color': 'lemon'}, fx='flash')
b('payoff', NINT, "The bosses who called the plan nuts? They watched it work. And Nintendo's bosses stopped laughing.",
  [c('nboss', [-5.0, -3.4], 'shock', ['scared', 'bosses', 'cry', 'laughing'], prop='trophy'), c('jexec', [-3.6, -2.6], 'embarrassed', ['facepalm', 'work'], face=-1, enter=[0, -0.8])],
  cam('mid', ['nboss', 'jexec'], 'in', 15), [['work', cam('close', 'jexec', 'push', -10)], ['laughing', cam('close', 'nboss', 'in', 10)]],
  card={'big': 'NOT SO NUTS', 'at': 'nuts', 'color': 'mint'}, fx='shake')
outro(LOT, [c('kal', [-1.0, 0.0], 'wave', prop='hedgehog:' + BLUE), c('nboss', [1.2, 0.0], 'facepalm', prop='trophy', face=-1)], ['kal', 'nboss'])
make('2027-01-20-t1', {'highlight': ['Sega', 'nuts', 'Nintendo', 'Sonic', 'hedgehog', 'Mario', 'eight', 'percent', 'laughing'], 'caps': CAPS})

# ---------------- T2: the biggest twist – Senate + secret blood code
b('hook', SENATE, "Two game companies had to explain themselves to the United States Senate.",
  [c('senator', [0.0, -4.8], 'angry', ['slam', 'explain', 'point', 'Senate']), c('kal', [-1.6, 1.4], 'nervous', ['scared', 'companies'], prop='paper', face=1, enter=[-6, 1.4]), c('nboss', [1.6, 1.4], 'nervous', ['think', 'companies'], prop='paper', face=-1, enter=[6, 1.4])],
  cam('mid', 'senator', 'in', 10), [['explain', cam('wide', ['kal', 'nboss'], 'in', 0)]],
  card={'big': 'US SENATE', 'sub': 'VS VIDEO GAMES', 'at': 0, 'color': 'sky'}, fx='shake')
b('setup', ARCADE, "It started with Mortal Kombat, a fighting game for older kids. Everybody wanted it at home.",
  [c('gamer', [-1.2, -0.4], 'excited', ['point', 'Mortal', 'present', 'fighting', 'cheer', 'home'], prop='gamebox:#444444'), c('gamer2', [0.8, -0.6], 'surprised', ['clap', 'home'], face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'in', 10), [['Mortal', cam('close', 'gamer', 'in', 10)], ['home', cam('close', 'gamer2', 'in', -10)]],
  card={'big': 'MORTAL KOMBAT', 'sub': 'FOR OLDER KIDS', 'at': 'Mortal', 'color': 'berry'})
b('mock', NINT2, "Nintendo cleaned up its version. The blood turned into sweat.",
  [c('nboss', [-5.0, -3.4], 'cross', ['think', 'cleaned', 'point', 'sweat'], prop='sign:SWEAT'), c('nexec', [-3.6, -2.6], 'thumbs', ['clap', 'sweat'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['cleaned', cam('close', 'nboss', 'push', 10)], ['sweat', cam('close', 'nexec', 'in', -10)]],
  card={'big': 'BLOOD = SWEAT', 'at': 'sweat', 'color': 'slate'})
b('esc1', SEGAUSA, "Sega did the opposite. Its version had a secret code that brought the original blood back.",
  [c('katz', [-1.6, -0.6], 'wink', ['present', 'opposite', 'point', 'secret', 'cheer', 'back'], prop='gamebox:#444444', enter=[-6, -0.6]), c('gamer', [0.8, -0.6], 'excited', ['clap', 'back'], prop='gamepad', face=-1, enter=[6, -0.6])],
  cam('mid', ['katz', 'gamer'], 'in', 10), [['secret', cam('close', 'katz', 'push', 10)], ['back', cam('close', 'gamer', 'in', -10)]],
  card={'big': 'SECRET CODE', 'at': 'secret', 'color': 'lemon'}, fx='flash')
b('esc2', TOYSTORE2, "Reports say the Sega version sold three to five times as many copies.",
  [c('clerk', [-1.2, -0.2], 'count', ['point', 'Sega', 'present', 'five', 'cheer', 'copies'], prop='gamebox:#444444'), c('gamer2', [0.6, -0.4], 'cheer', ['dance', 'copies'], prop='money', face=-1)],
  cam('mid', ['clerk', 'gamer2'], 'in', 10), [['five', cam('close', 'clerk', 'push', 10)]],
  card={'big': '3 TO 5 TIMES', 'sub': 'MORE COPIES', 'at': 'three', 'color': 'lemon'})
b('esc3', SENATE, "Parents were upset. So in December nineteen ninety-three, the Senate called in both bosses. And each one blamed the other.",
  [c('nboss', [1.6, 1.4], 'angry', ['point', 'blamed', 'slam', 'other'], prop='paper', face=-1), c('kal', [-1.6, 1.4], 'shrug', ['cross', 'Senate', 'point', 'other'], prop='paper')],
  cam('wide', ['kal', 'nboss'], 'in', 0), [['blamed', cam('mid', 'nboss', 'in', -10)], ['other', cam('mid', 'kal', 'in', 10)]],
  card={'big': '"HE STARTED IT!"', 'at': 'blamed', 'color': 'berry'})
b('payoff', SENATE, "The senators' order was simple. Make age ratings, or we will. That's why every game box has a rating letter today.",
  [c('senator', [0.0, -4.8], 'point', ['angry', 'order', 'slam', 'rating'], prop='paper'), c('kal', [-1.6, 1.4], 'present', ['cheer', 'letter'], prop='gamebox:#444444', face=1)],
  cam('mid', 'senator', 'orbitR', 10), [['order', cam('close', 'senator', 'push', 10)], ['letter', cam('close', 'kal', 'in', 10)]],
  card={'big': 'ESRB', 'sub': 'THE RATING ON EVERY GAME', 'at': 'letter', 'color': 'mint'}, fx='flash')
outro(SENATE, [c('kal', [-1.6, 1.4], 'wave', prop='gamebox:#444444'), c('nboss', [1.6, 1.4], 'facepalm', prop='paper', face=-1)], ['kal', 'nboss'])
make('2027-01-20-t2', {'highlight': ['Senate', 'blood', 'sweat', 'secret', 'code', 'three', 'five', 'rating', 'Mortal'], 'caps': CAPS})

# ---------------- T3 (online 21.01.): side story – Mario and Sonic meet at the Olympics
b('hook', SPORT, "Sonic was built to beat Mario. Now they run races together.",
  [c('kal', [-1.0, 0.0], 'run', ['dance', 'built', 'laugh', 'together'], prop='hedgehog:' + BLUE), c('nboss', [1.2, 0.0], 'laugh', ['run', 'Now', 'facepalm', 'races'], prop='redcap:' + RED, face=-1)],
  cam('wide', ['kal', 'nboss'], 'in', 10), [['built', cam('close', 'kal', 'push', 10)], ['together', cam('close', 'nboss', 'in', -10)]],
  card={'big': 'SONIC + MARIO', 'sub': 'SAME TEAM', 'at': 0, 'color': 'sky'}, fx='flash')
b('setup', DEVLAB2, "Sega made Sonic for one reason. To be cooler than Mario. They even made him blue, to match the Sega logo.",
  [c('dev1', [0.7, -0.5], 'smug', ['wink', 'reason', 'point', 'cooler', 'present', 'logo'], prop='hedgehog:' + BLUE, face=-1), c('dev2', [-1.6, -0.6], 'cheer', ['clap', 'logo'], enter=[-6, -0.6])],
  cam('mid', ['dev1', 'dev2'], 'orbitR', 10), [['cooler', cam('close', 'dev1', 'in', -10)], ['logo', cam('mid', ['dev1', 'dev2'], 'push', 10)]],
  card={'big': 'BLUE = SEGA', 'at': 'blue', 'color': 'sky'})
b('setup', DEVLAB2, "And those red sneakers? Inspired by the cover of a Michael Jackson album.",
  [c('dev1', [0.7, -0.5], 'dance', ['point', 'sneakers', 'wink', 'album'], prop='hedgehog:' + BLUE, face=-1), c('dev2', [-1.6, -0.6], 'surprised', ['laugh', 'album'])],
  cam('mid', ['dev1', 'dev2'], 'in', 10), [['sneakers', cam('close', 'dev1', 'push', -10)]],
  card={'big': 'RED SNEAKERS', 'sub': 'FROM AN ALBUM COVER', 'at': 'sneakers', 'color': 'berry'})
b('mock', NINT, "Nintendo's bosses laughed. Mario was a world star. What could a hedgehog do?",
  [c('nboss', [-5.0, -3.4], 'laugh', ['cross', 'laughed', 'point', 'hedgehog'], prop='redcap:' + RED), c('nexec', [-3.6, -2.6], 'smug', ['laugh', 'hedgehog'], face=-1)],
  cam('mid', ['nboss', 'nexec'], 'in', 15), [['laughed', cam('close', 'nboss', 'push', 10)], ['hedgehog', cam('close', 'nexec', 'in', -10)]],
  card={'big': 'MARIO = KING', 'at': 'Mario', 'color': 'berry'})
b('esc1', KIDROOM, "Then came the console war. Kids at school picked sides. Sega or Nintendo?",
  [c('gamer', [-0.6, -2.8], 'cheer', ['point', 'war', 'dance', 'sides', 'wave', 'Nintendo'], prop='gamepad'), c('gamer2', [0.7, -3.7], 'excited', ['clap', 'Nintendo'], prop='gamebox:' + RED, face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'orbitL', -30), [['war', cam('close', 'gamer', 'in', -30)], ['Nintendo', cam('close', 'gamer2', 'in', -30)]],
  card={'big': 'SEGA or NINTENDO?', 'at': 'war', 'color': 'berry'})
b('esc2', SEGA4, "In two thousand one, Sega gave up making consoles. It would only make games now.",
  [c('naka', [-5.0, -3.4], 'wave', ['sad', 'gave', 'shrug', 'games'], prop='console'), c('jexec', [-3.6, -2.6], 'sad', ['facepalm', 'games'], face=-1)],
  cam('mid', ['naka', 'jexec'], 'orbitR', 15), [['gave', cam('close', 'naka', 'push', 10)]],
  card={'big': '2001', 'sub': 'NO MORE CONSOLES', 'at': 'two', 'color': 'slate'}, fx='shake')
b('esc3', KIDROOM, "The same year, Sonic Advance came out. On a Nintendo handheld. The hedgehog was on the plumber's team.",
  [c('gamer', [-0.6, -2.8], 'excited', ['point', 'Advance', 'cheer', 'handheld', 'shock', 'team'], prop='gamepad'), c('gamer2', [0.7, -3.7], 'surprised', ['clap', 'team'], prop='hedgehog:' + BLUE, face=-1)],
  cam('mid', ['gamer', 'gamer2'], 'in', -30), [['Advance', cam('close', 'gamer', 'in', -30)], ['team', cam('close', 'gamer2', 'in', -30)]],
  card={'big': 'SONIC ADVANCE', 'sub': 'ON NINTENDO', 'at': 'Advance', 'color': 'sky'}, fx='flash')
b('payoff', SPORT, "And in two thousand seven, Mario and Sonic ran the Olympics. On a Nintendo Wii. Sega's hedgehog finally got his race with the plumber.",
  [c('kal', [-1.0, 0.0], 'run', ['cheer', 'Olympics', 'dance', 'race'], prop='hedgehog:' + BLUE), c('nboss', [1.2, 0.0], 'cheer', ['run', 'Wii', 'laugh', 'plumber'], prop='redcap:' + RED, face=-1)],
  cam('wide', ['kal', 'nboss'], 'in', 10), [['Olympics', cam('close', 'kal', 'push', 10)], ['plumber', cam('close', 'nboss', 'in', -10)]],
  card={'big': 'THE RACE', 'sub': 'SONIC vs MARIO, 2007', 'at': 'race', 'color': 'lemon'}, fx='flash')
outro(SPORT, [c('kal', [-1.0, 0.0], 'wave', prop='hedgehog:' + BLUE), c('nboss', [1.2, 0.0], 'wave', prop='redcap:' + RED, face=-1)], ['kal', 'nboss'])
make('2027-01-21-t3', {'highlight': ['Sonic', 'Mario', 'blue', 'sneakers', 'Nintendo', 'Sega', 'Olympics', 'Wii', 'hedgehog'], 'caps': CAPS})
