# Generator for the 3 teaser Shorts of the 2027-03-28 Minecraft long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread K).
# python3 stories/2027-03-28_minecraft_teasers_build.py <jobs root>   -> <root>/2027-03-28-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_minecraft_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-28_minecraft_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
SLUG_LONG = '2027-03-28_1_minecraft_rubbish_2_5_billion'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[], endcard='FULL STORY: LINK BELOW')
def make(name, slug, extra, date='2027-03-28'):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': SLUG_LONG, 'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s.update(extra)
    bad = 0
    for i, x in enumerate(s['beats']):
        say = x['say'].lower(); cd = x.get('card')
        if cd and isinstance(cd.get('at'), str) and cd['at'].lower() not in say: print('beat', i, 'card at not in say:', cd['at']); bad += 1
    d = os.path.join(_root, date + '-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1, ensure_ascii=False)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
    B.clear()

CAPS = [['two thousand fourteen', '2014'], ['two thousand twelve', '2012'], ['two thousand eleven', '2011'], ['two and a half billion', '$2.5 billion'], ['one million', '1 million'], ['twenty million', '20 million'],
        ['seventeen million', '17 million'], ['twelve million', '12 million'], ['six thousand eight hundred', '6,800'], ['one thousand dollars', '$1,000'], ['nineteen eighties', '1980s']]

# ---------------- T1: rubbish
B.clear()
T('hook', MS, "A big company called a game rubbish.",
  A('exec', [-1.0, -0.4], ['smug', 'laugh', 'cross', 'laugh'], prop='tablet'), A('peter', [1.0, -0.4], ['think', 'shrug', 'idle'], face=-1),
  card={'big': '"RUBBISH"', 'at': 0, 'color': 'berry'}, fx='shake')
T('setup', MS, "No hero. No story. No tutorial. Graphics from the nineteen eighties. That is what Microsoft thought of Minecraft, said game designer Peter Molyneux.",
  A('peter', [-1.0, -0.4], ['talk', 'present', 'point', 'think'], prop='tablet'), A('exec', [1.0, -0.4], ['laugh', 'cross', 'smug'], face=-1),
  card={'big': 'NO HERO. NO STORY. NO TUTORIAL.', 'at': 'hero', 'color': 'sky'})
T('mock', ROOM, "But one programmer in Sweden just kept building. Notch put his blocky game online in two thousand nine.",
  A('notch', [-1.0, -0.4], ['type', 'present', 'cheer', 'wave'], prop='laptop'), A('kid', [1.0, -0.4], ['excited', 'clap', 'cheer'], face=-1, prop='grassblock'),
  card={'big': 'ONE PROGRAMMER', 'sub': 'ONE BLOCKY GAME', 'at': 'Sweden', 'color': 'mint'})
T('esc1', OFFICE2, "Kids loved it. One million accounts in January two thousand eleven. Twenty million, six months later.",
  A('notch', [-1.0, -0.4], ['shock', 'cheer', 'dance', 'clap'], prop='laptop'), A('carl', [1.0, -0.4], ['surprised', 'clap', 'cheer'], face=-1),
  card={'big': '1 MILLION → 20 MILLION', 'at': 'Kids', 'color': 'lemon'}, fx='flash')
T('esc2', LOT, "On the Xbox alone, twelve million copies by two thousand fourteen.",
  A('kid', [-1.0, -0.4], ['cheer', 'excited', 'dance'], prop='gamepad'), A('kid2', [1.0, -0.4], ['cheer', 'clap', 'wave'], face=-1, prop='gamepad'),
  card={'big': '12 MILLION ON XBOX', 'at': 'twelve', 'color': 'sky'})
T('payoff', MS2, "And who bought Minecraft? Microsoft. For two and a half billion dollars. Rubbish is expensive.",
  A('exec', [-1.0, -0.4], ['proud', 'present', 'cheer', 'laugh'], prop='cheque:$2.5 BILLION'), A('notch', [1.0, -0.4], ['laugh', 'dance', 'clap'], face=-1),
  card={'big': 'RUBBISH → $2.5 BILLION', 'at': 'billion', 'color': 'lemon'}, fx='shake')
outro(MS2, [c('exec', [-1.0, -0.4], ['cheer'], '', prop='cheque:$2.5 BILLION'), c('notch', [1.0, -0.4], ['dance'], '', face=-1)], ['exec', 'notch'])
make('t1', 'minecraft_called_rubbish', {'caps': CAPS, 'highlight': ['rubbish', 'Minecraft', 'Microsoft', 'billion', 'hero', 'story', 'tutorial']})

# ---------------- T2: the big number
B.clear()
T('hook', MS2, "Two and a half billion dollars. For a game about blocks.",
  A('exec', [-1.0, -0.4], ['shock', 'present', 'cheer', 'clap'], prop='cheque:$2.5 BILLION'), A('notch', [1.0, -0.4], ['wave', 'cheer', 'dance'], face=-1),
  card={'big': '$2.5 BILLION', 'at': 'billion', 'color': 'lemon'}, fx='flash')
T('setup', ROOM, "Its creator, Notch, was tired. Millions of players had an opinion about everything he did.",
  A('notch', [-1.0, -0.4], ['sad', 'facepalm', 'think', 'bored'], prop='laptop'), A('kid', [1.0, -0.4], ['shock', 'surprised', 'facepalm'], face=-1),
  card={'big': 'HUGE PRESSURE', 'at': 'tired', 'color': 'berry'})
T('mock', ROOM, "So in June two thousand fourteen, he tweeted: does anyone want to buy my share of the company? He wanted to move on with his life.",
  A('notch', [-1.0, -0.4], ['type', 'present', 'shrug', 'wave'], prop='phone'), A('kid2', [1.0, -0.4], ['shock', 'surprised', 'laugh'], face=-1),
  card={'big': '"MOVE ON WITH MY LIFE"', 'at': 'tweeted', 'color': 'sky'})
T('esc1', OFFICE2, "Minutes later, a Microsoft executive called Mojang's boss and asked: is he serious?",
  A('carl', [-1.0, -0.4], ['phone', 'surprised', 'shock', 'nervous'], prop='phone'), A('exec', [1.0, -0.4], ['talk', 'point', 'excited'], face=-1, prop='phone'),
  card={'big': '"IS HE SERIOUS?"', 'at': 'serious', 'color': 'lemon'}, fx='shake')
T('esc2', MS2, "He was. On the fifteenth of September, the deal was announced. Notch owned about seventy-one percent, so he got roughly one point eight billion dollars.",
  A('notch', [-1.0, -0.4], ['shock', 'cheer', 'dance', 'clap'], prop='cheque:$1.8 BILLION'), A('exec', [1.0, -0.4], ['clap', 'cheer', 'wave'], face=-1),
  card={'big': '≈ $1.8 BILLION FOR NOTCH', 'at': 'seventy-one', 'color': 'sky'})
T('payoff', MS2, "Spend one thousand dollars every day, and two and a half billion lasts six thousand eight hundred years. The pyramids are younger.",
  A('peter', [-1.0, -0.4], ['talk', 'present', 'point', 'laugh'], prop='cheque:$2.5 BILLION'), A('notch', [1.0, -0.4], ['think', 'surprised', 'shock'], face=-1),
  card={'big': '6,800 YEARS', 'sub': 'TO SPEND IT', 'at': 'pyramids', 'color': 'lemon'}, fx='shake')
outro(MS2, [c('peter', [-1.0, -0.4], ['laugh'], ''), c('notch', [1.0, -0.4], ['shock'], '', face=-1)], ['peter', 'notch'])
make('t2', 'minecraft_2_5_billion_tweet', {'caps': CAPS, 'highlight': ['billion', 'tweeted', 'Microsoft', 'serious', 'pyramids', 'years', 'Notch']})

# ---------------- T3: console + dinner (online the next day)
B.clear()
T('hook', LOT, "Minecraft made a profit on its very first day on the Xbox.",
  A('kid', [-1.0, -0.4], ['cheer', 'excited', 'dance'], prop='gamepad'), A('kid2', [1.0, -0.4], ['cheer', 'clap', 'wave'], face=-1, prop='gamepad'),
  card={'big': 'PROFIT ON DAY ONE', 'at': 'profit', 'color': 'lemon'}, fx='shake')
T('setup', MS, "May two thousand twelve. The console belonged to Microsoft, the company that once called the game rubbish.",
  A('exec', [-1.0, -0.4], ['shock', 'point', 'think', 'confused'], prop='console:#2fa050'), A('peter', [1.0, -0.4], ['laugh', 'point', 'shrug'], face=-1),
  card={'big': 'XBOX 360 EDITION', 'sub': 'MAY 2012', 'at': 'console', 'color': 'berry'})
T('mock', MS, "No main character. No story. No tutorial. Nobody at the company expected that to sell.",
  A('exec', [-1.0, -0.4], ['laugh', 'cross', 'shrug', 'laugh'], prop='tablet'), A('peter', [1.0, -0.4], ['sad', 'shrug', 'facepalm'], face=-1),
  card={'big': 'NO HERO. NO STORY.', 'at': 'character', 'color': 'sky'})
T('esc1', LOT, "It sold one million copies in just one week.",
  A('kid2', [-1.0, -0.4], ['cheer', 'dance', 'clap', 'excited'], prop='gamepad'), A('kid', [1.0, -0.4], ['clap', 'cheer', 'laugh'], face=-1, prop='gamepad'),
  card={'big': '1 MILLION IN 1 WEEK', 'at': 'million', 'color': 'lemon'}, fx='flash')
T('esc2', LOT, "Whole families played together. Kids built castles, parents tried not to fall into lava.",
  A('kid', [-1.0, -0.4], ['cheer', 'laugh', 'dance'], prop='gamepad'), A('kid2', [1.0, -0.4], ['laugh', 'clap', 'cheer'], face=-1, prop='gamepad'),
  card={'big': 'WHOLE FAMILIES', 'at': 'families', 'color': 'mint'})
T('payoff', LOT, "And according to some dads, dinner got a little late.",
  A('kid2', [-1.0, -0.4], ['laugh', 'dance', 'clap', 'cheer'], prop='gamepad'), A('kid', [1.0, -0.4], ['laugh', 'cheer', 'dance'], face=-1, prop='gamepad'),
  card={'big': 'DINNER GOT LATE', 'at': 'dinner', 'color': 'lemon'}, fx='shake')
outro(LOT, [c('kid2', [-1.0, -0.4], ['cheer'], '', prop='gamepad'), c('kid', [1.0, -0.4], ['dance'], '', face=-1, prop='gamepad')], ['kid2', 'kid'])
make('t3', 'minecraft_xbox_dinner_late', {'caps': CAPS, 'highlight': ['profit', 'Xbox', 'million', 'families', 'dinner', 'Minecraft']}, date='2027-03-29')
