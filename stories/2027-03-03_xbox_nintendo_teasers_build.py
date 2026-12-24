# Generator for the 3 teaser Shorts of the 2027-03-03 Xbox long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread D).
# python3 stories/2027-03-03_xbox_nintendo_teasers_build.py <jobs root>   -> <root>/2027-03-03-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_xbox_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-03_xbox_nintendo_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
SLUG_LONG = '2027-03-03_1_xbox_nintendo_laughed_for_an_hour'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[], endcard='FULL STORY: LINK BELOW')
def make(name, slug, extra, date='2027-03-03'):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': SLUG_LONG, 'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s.update(extra)
    bad = 0
    for i, x in enumerate(s['beats']):
        say = x['say'].lower(); cd = x.get('card')
        if cd and isinstance(cd.get('at'), str) and cd['at'].lower() not in say: print('beat', i, 'card at not in say:', cd['at']); bad += 1
    d = os.path.join(_root, '2027-03-03-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1, ensure_ascii=False)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
    B.clear()

CAPS = [['two thousand', '2000'], ['twenty-four million', '24 million'], ['two hundred ninety-nine dollars', '$299'], ['five million', '5 million'], ['twenty-five years', '25 years']]

# ---------------- T1: the laugh
B.clear()
T('hook', NIN, "Nintendo laughed at Microsoft for a whole hour.",
  A('nin1', [-1.0, -0.4], ['laugh', 'slam', 'laugh', 'dance']), A('bachus', [1.0, -0.4], ['sad', 'facepalm', 'sad'], face=-1),
  card={'big': 'AN HOUR OF LAUGHING', 'at': 0, 'color': 'berry'}, fx='shake')
T('setup', MS2, "In two thousand, Microsoft was secretly building a game console. The Xbox. But a console needs games. And nobody wanted to hand over any.",
  A('blackley', [-1.0, -0.4], ['present', 'sad', 'shrug', 'think'], prop=CON), A('bachus', [1.0, -0.4], ['nervous', 'think', 'sad'], face=-1, prop='paper'),
  card={'big': 'THE SECRET XBOX', 'at': 'secretly', 'color': 'mint'})
T('mock', NIN, "So Microsoft asked Nintendo, the Mario company. We build the machines, you make the games. And would you maybe like to be bought?",
  A('bachus', [-1.0, -0.4], ['pitch', 'present', 'point', 'cheer'], prop='cheque:BUY NINTENDO'), A('nin1', [1.0, -0.4], ['surprised', 'shock', 'confused'], face=-1),
  card={'big': 'CAN WE BUY YOU?', 'at': 'bought', 'color': 'lemon'})
T('esc1', NIN, "Nintendo's answer? One Microsoft manager remembers an hour of somebody just laughing at you.",
  A('nin1', [-1.0, -0.4], ['laugh', 'slam', 'laugh'], face=1), A('bachus', [1.0, -0.4], ['sad', 'facepalm', 'cry'], face=-1),
  card={'big': '"JUST LAUGHING"', 'at': 'laughing', 'color': 'berry'}, fx='shake')
T('esc2', MS2, "EA said no too. Square said the price was too low. Zero big partners. But Microsoft built the green box anyway.",
  A('blackley', [-1.0, -0.4], ['sad', 'nervous', 'determined', 'cheer'], prop=CON), A('berkes', [1.0, -0.4], ['think', 'excited', 'clap'], face=-1),
  card={'big': '0 PARTNERS', 'at': 'Zero', 'color': 'berry'})
T('payoff', NEWS2, "And years later, the Xbox sold more than the console Nintendo was so proud of. The GameCube.",
  A('anchor', [0.7, -0.5], ['talk', 'point', 'shock', 'laugh'], face=-1, prop='paper'),
  card={'big': 'XBOX 24M > GAMECUBE 22M', 'at': 'GameCube', 'color': 'lemon'}, fx='shake')
outro(NIN, [c('bachus', [-1.0, -0.4], ['proud'], '', prop=CON), c('nin1', [1.0, -0.4], ['facepalm'], '', face=-1)], ['bachus', 'nin1'])
make('t1', 'xbox_nintendo_laughed_hour', {'caps': CAPS, 'highlight': ['Nintendo', 'Microsoft', 'hour', 'Xbox', 'laughing', 'Zero', 'GameCube']})

# ---------------- T2: losing money on every console
B.clear()
T('hook', MS2, "Microsoft lost money on every Xbox it sold.",
  A('ballmer', [-1.0, -0.4], ['count', 'shock', 'sad', 'facepalm'], prop='money'), A('vp', [1.0, -0.4], ['sad', 'nervous', 'cry'], face=-1, prop='paper'),
  card={'big': 'LOSS ON EVERY XBOX', 'at': 0, 'color': 'berry'}, fx='shake')
T('setup', TIMES, "November fifteenth, two thousand one. Bill Gates himself sold the very first Xbox in Times Square. The price was two hundred ninety-nine dollars.",
  A('gates', [-1.0, 0.0], ['present', 'wave', 'cheer', 'proud'], prop=CON), A('fan', [1.0, 0.0], ['excited', 'cheer', 'dance', 'present'], face=-1, prop='money', enter=[5, 0.0]),
  card={'big': '$299', 'sub': 'NOV 15, 2001', 'at': 'Gates', 'color': 'lemon'})
T('mock', MS2, "But building one cost more than that. About six months later, an executive saw it on a chart. The more they sold, the more they lost.",
  A('vp', [-1.0, -0.4], ['present', 'point', 'shock', 'cry'], prop='tablet'), A('gates', [1.0, -0.4], ['think', 'surprised', 'sad'], face=-1),
  card={'big': 'MORE SALES = MORE LOSS', 'at': 'chart', 'color': 'berry'}, fx='shake')
T('esc1', KIDROOM, "In the end, the losses added up to billions of dollars. In Japan, almost nobody bought it at all.",
  A('kid', [-1.0, -3.6], ['sad', 'shrug', 'cry'], prop=CON), A('fan', [0.6, -3.6], ['cross', 'bored', 'idle'], face=-1, prop=PAD2),
  card={'big': 'BILLIONS LOST', 'at': 'billions', 'color': 'berry'})
T('esc2', KIDROOM2, "But kids loved Halo, a game that sold over five million copies. And millions of families got hooked.",
  A('kid', [-1.0, -3.6], ['cheer', 'point', 'excited', 'dance'], prop=PAD), A('fan', [0.6, -3.6], ['cheer', 'clap', 'excited'], face=-1, prop=PAD),
  card={'big': '5 MILLION HALOS', 'at': 'five', 'color': 'mint'})
T('payoff', MS2, "Microsoft lost billions on the first Xbox. And it was the best money it ever lost. The Xbox is still here.",
  A('gates', [-1.0, -0.4], ['proud', 'present', 'cheer', 'dance'], prop=CON), A('ballmer', [1.0, -0.4], ['cheer', 'clap', 'laugh'], face=-1, prop=PAD),
  card={'big': 'STILL HERE', 'sub': '25 YEARS LATER', 'at': 'still', 'color': 'lemon'}, fx='shake')
outro(MS2, [c('gates', [-1.0, -0.4], ['wave'], '', prop=CON), c('ballmer', [1.0, -0.4], ['cheer'], '', face=-1)], ['gates', 'ballmer'])
make('t2', 'xbox_lost_money_every_console', {'caps': CAPS, 'highlight': ['Xbox', 'lost', 'billions', 'Halo', 'Gates', 'chart']})

# ---------------- T3: the worst name wins (online the next day)
B.clear()
T('hook', LAB, "Xbox was only on the list as a bad example.",
  A('vp', [-1.0, -0.4], ['talk', 'point', 'cross', 'facepalm'], prop='tablet'), A('tester', [1.0, -0.4], ['think', 'idle', 'point'], face=-1),
  card={'big': 'THE BAD EXAMPLE', 'at': 0, 'color': 'lemon'}, fx='shake')
T('setup', LAB, "The secret project was called the DirectX Box. Say it fast, and it becomes Xbox. The team loved the nickname.",
  A('blackley', [-1.0, -0.4], ['talk', 'laugh', 'cheer', 'dance'], prop=CON), A('berkes', [1.0, -0.4], ['clap', 'excited', 'wink'], face=-1),
  card={'big': 'DIRECTX BOX → XBOX', 'at': 'Xbox', 'color': 'mint'})
T('mock', LAB, "The marketing people hated it. Too nerdy, too strange. They made a long list of better names and tested them with players.",
  A('vp', [-1.0, -0.4], ['cross', 'angry', 'facepalm', 'point'], prop='paper'), A('tester', [1.0, -0.4], ['think', 'shrug', 'idle'], face=-1),
  card={'big': '"TOO NERDY"', 'at': 'hated', 'color': 'berry'})
T('esc1', LAB, "And then the players chose it. The bad example beat every name on the list. So the name stayed.",
  A('tester', [-1.0, -0.4], ['cheer', 'present', 'clap', 'dance'], prop='sign:XBOX'), A('vp', [1.0, -0.4], ['surprised', 'shock', 'facepalm', 'laugh'], face=-1),
  card={'big': 'XBOX WINS!', 'at': 'chose', 'color': 'mint'}, fx='flash')
T('esc2', FACTORY, "Next came the controller. In America it was huge, and fans called it the Duke. In Japan, testers said it was simply too big.",
  A('tester', [-1.0, 0.0], ['present', 'shrug', 'sad', 'cry'], prop=PAD), A('berkes', [1.0, 0.0], ['point', 'laugh', 'confused'], face=-1, prop=PAD),
  card={'big': 'THE DUKE', 'sub': 'TOO BIG?', 'at': 'huge', 'color': 'lemon'})
T('payoff', FACTORY, "Even one designer joked the console looked like the Incredible Hulk. A big green box with the worst name on the list.",
  A('berkes', [-1.0, 0.0], ['present', 'laugh', 'point', 'proud'], prop=CON), A('blackley', [1.0, 0.0], ['cheer', 'laugh', 'clap'], face=-1),
  card={'big': 'THE HULK BOX', 'at': 'Hulk', 'color': 'mint'}, fx='shake')
outro(FACTORY, [c('berkes', [-1.0, 0.0], ['proud'], '', prop=CON), c('blackley', [1.0, 0.0], ['cheer'], '', face=-1)], ['berkes', 'blackley'])
make('t3', 'xbox_worst_name_won', {'caps': CAPS, 'highlight': ['Xbox', 'bad', 'example', 'DirectX', 'Duke', 'Hulk', 'name']})
