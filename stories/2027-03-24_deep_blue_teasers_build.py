# Generator for the 3 teaser Shorts of the 2027-03-24 Deep Blue long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread J).
# python3 stories/2027-03-24_deep_blue_teasers_build.py <jobs root>   -> <root>/2027-03-24-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_deepblue_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-24_deep_blue_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
SLUG_LONG = '2027-03-24_1_deep_blue_alarm_clock_beat_kasparov'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[], endcard='FULL STORY: LINK BELOW')
def make(name, slug, extra, date='2027-03-24'):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': SLUG_LONG, 'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s.update(extra)
    bad = 0
    for i, x in enumerate(s['beats']):
        say = x['say'].lower(); cd = x.get('card')
        if cd and isinstance(cd.get('at'), str) and cd['at'].lower() not in say: print('beat', i, 'card at not in say:', cd['at']); bad += 1
    d = os.path.join(_root, '2027-03-24-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1, ensure_ascii=False)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
    B.clear()

CAPS = [['nineteen eighty-seven', '1987'], ['nineteen ninety-six', '1996'], ['nineteen ninety-seven', '1997'], ['thirty-two', '32'], ['forty-four', '44'], ['three and a half', '3½'], ['two and a half', '2½'],
        ['two hundred million', '200 million'], ['four hundred eighty', '480'], ['seven hundred thousand', '700,000']]

# ---------------- T1: the alarm clock
B.clear()
T('hook', STAGE, "A chess champion called a computer an alarm clock.",
  A('kas', [-1.0, -0.4], ['smug', 'laugh', 'cross', 'laugh'], prop='chess'), A('hsu', [1.0, -0.4], ['nervous', 'sad', 'facepalm'], face=-1, prop='laptop'),
  card={'big': 'ALARM CLOCK?!', 'at': 0, 'color': 'lemon'}, fx='shake')
T('setup', HALL, "Garry Kasparov was the best chess player on Earth. In nineteen eighty-seven, he played thirty-two chess computers at once. And won every game.",
  A('kas', [-1.0, -0.4], ['cheer', 'present', 'point', 'dance'], prop='chess'), A('hsu', [1.0, -0.4], ['shock', 'sad', 'facepalm'], face=-1, prop='laptop'),
  card={'big': '32 COMPUTERS', 'sub': 'HE WON ALL 32', 'at': 'thirty-two', 'color': 'berry'})
T('mock', LAB, "So IBM built a machine just to beat him. Deep Blue. Kasparov joked it was about as intelligent as your alarm clock.",
  A('hsu', [-1.0, -0.4], ['present', 'type', 'point', 'cheer'], prop='laptop'), A('kas', [1.0, -0.4], ['laugh', 'smug', 'laugh'], face=-1, prop='chess'),
  card={'big': '"AS SMART AS AN ALARM CLOCK"', 'at': 'alarm', 'color': 'berry'})
T('esc1', STAGE, "In nineteen ninety-six, the alarm clock won a game against him. The first computer ever to beat a world champion.",
  A('hsu', [-1.0, -0.4], ['cheer', 'dance', 'clap', 'cheer'], prop='laptop'), A('kas', [1.0, -0.4], ['shock', 'sad', 'dizzy'], face=-1, prop='chess'),
  card={'big': 'COMPUTER WINS A GAME', 'sub': '1996', 'at': 'game', 'color': 'lemon'}, fx='flash')
T('esc2', STAGE2, "He still won that match. But a year later, an upgraded Deep Blue came back. And this time, it won the whole thing.",
  A('campbell', [-1.0, -0.4], ['cheer', 'clap', 'dance'], prop='tablet'), A('kas', [1.0, -0.4], ['angry', 'slam', 'facepalm'], face=-1, prop='chess'),
  card={'big': 'THE REMATCH', 'sub': 'MAY 1997', 'at': 'upgraded', 'color': 'sky'})
T('payoff', NEWS2, "The alarm clock won three and a half to two and a half. And it woke up the whole world.",
  A('anchor', [0.7, -0.5], ['talk', 'shock', 'point', 'laugh'], face=-1, prop='paper'),
  card={'big': '3½ – 2½', 'sub': 'THE ALARM CLOCK WINS', 'at': 'alarm', 'color': 'lemon'}, fx='shake')
outro(STAGE3, [c('hsu', [-1.0, -0.4], ['cheer'], '', prop='laptop'), c('kas', [1.0, -0.4], ['facepalm'], '', face=-1, prop='chess')], ['hsu', 'kas'])
make('t1', 'deep_blue_alarm_clock_champion', {'caps': CAPS, 'highlight': ['alarm', 'clock', 'chess', 'champion', 'computer', 'Deep Blue', 'world']})

# ---------------- T2: the glitch
B.clear()
T('hook', STAGE2, "A computer bug may have beaten the world champion.",
  A('campbell', [-1.0, -0.4], ['laugh', 'point', 'shrug', 'laugh'], prop='tablet'), A('kas', [1.0, -0.4], ['confused', 'shock', 'facepalm'], face=-1, prop='chess'),
  card={'big': 'A BUG!', 'at': 0, 'color': 'berry'}, fx='shake')
T('setup', STAGE2, "May nineteen ninety-seven, New York. Kasparov plays Deep Blue again. In game one, he is winning.",
  A('kas', [-1.0, -0.4], ['cheer', 'clap', 'proud', 'point'], prop='chess'), A('hsu', [1.0, -0.4], ['sad', 'confused', 'nervous'], face=-1, prop='laptop'),
  card={'big': 'GAME 1: KASPAROV WINNING', 'at': 'winning', 'color': 'sky'})
T('mock', STAGE2, "Then, on move forty-four, Deep Blue makes a rook move that seems to make no sense at all.",
  A('kas', [-1.0, -0.4], ['confused', 'think', 'surprised', 'shock'], prop='chess'), A('campbell', [1.0, -0.4], ['nervous', 'confused', 'facepalm'], face=-1, prop='tablet'),
  card={'big': 'MOVE 44', 'sub': 'A SENSELESS MOVE?', 'at': 'forty-four', 'color': 'lemon'})
T('esc1', LAB, "Later, one of the team said a bug probably caused it. The computer got stuck and picked a move at random.",
  A('campbell', [-1.0, -0.4], ['talk', 'point', 'shrug', 'laugh'], prop='tablet'), A('hsu', [1.0, -0.4], ['type', 'facepalm', 'laugh'], face=-1, prop='laptop'),
  card={'big': 'A RANDOM MOVE', 'at': 'stuck', 'color': 'lemon'}, fx='shake')
T('esc2', STAGE2, "But Kasparov thought the machine saw something deeper. He got rattled. In game two, he gave up in a position that might have been a draw.",
  A('kas', [-1.0, -0.4], ['think', 'nervous', 'sad', 'facepalm'], prop='chess'), A('hsu', [1.0, -0.4], ['cheer', 'clap', 'surprised'], face=-1, prop='laptop'),
  card={'big': 'HE GAVE UP TOO SOON', 'at': 'deeper', 'color': 'berry'})
T('payoff', STAGE3, "A glitch in the computer, and doubt in the human. Deep Blue won the match, three and a half to two and a half.",
  A('campbell', [-1.0, -0.4], ['cheer', 'dance', 'clap', 'cheer'], prop='tablet'), A('kas', [1.0, -0.4], ['sad', 'cry', 'facepalm'], face=-1, prop='chess'),
  card={'big': 'A GLITCH + DOUBT', 'sub': '3½ – 2½', 'at': 'glitch', 'color': 'lemon'}, fx='shake')
outro(STAGE3, [c('campbell', [-1.0, -0.4], ['cheer'], '', prop='tablet'), c('kas', [1.0, -0.4], ['facepalm'], '', face=-1, prop='chess')], ['campbell', 'kas'])
make('t2', 'deep_blue_the_glitch', {'caps': CAPS, 'highlight': ['bug', 'move', 'rook', 'Kasparov', 'random', 'glitch', 'doubt']})

# ---------------- T3: only chess (online the next day)
B.clear()
T('hook', LAB2, "Deep Blue checked two hundred million moves every second.",
  A('hsu', [-1.0, -0.4], ['present', 'point', 'type', 'cheer'], prop='laptop'), A('campbell', [1.0, -0.4], ['clap', 'excited', 'cheer'], face=-1, prop='tablet'),
  card={'big': '200 MILLION PER SECOND', 'at': 0, 'color': 'lemon'}, fx='shake')
T('setup', LAB2, "It lived in two tall cabinets, with four hundred eighty special chess chips inside.",
  A('campbell', [-1.0, -0.4], ['present', 'point', 'cheer'], prop='tablet'), A('hsu', [1.0, -0.4], ['type', 'excited', 'clap'], face=-1, prop='laptop'),
  card={'big': '480 CHESS CHIPS', 'at': 'chips', 'color': 'sky'})
T('mock', LAB2, "It knew seven hundred thousand grandmaster games by heart. A person could never read that many.",
  A('gm', [-1.0, -0.4], ['present', 'shock', 'point', 'think'], prop='chess'), A('hsu', [1.0, -0.4], ['type', 'think', 'cheer'], face=-1, prop='laptop'),
  card={'big': '700,000 GAMES', 'sub': 'IN ITS MEMORY', 'at': 'grandmaster', 'color': 'mint'})
T('esc1', LAB, "But Deep Blue could do nothing else. It could not play checkers. It could not tell a joke. It could not even say hello.",
  A('campbell', [-1.0, -0.4], ['talk', 'shrug', 'laugh', 'point'], prop='tablet'), A('hsu', [1.0, -0.4], ['laugh', 'clap', 'wave'], face=-1, prop='laptop'),
  card={'big': 'ONLY CHESS', 'at': 'checkers', 'color': 'berry'})
T('esc2', STAGE2, "And still, it beat the best chess player alive, who had once called it as smart as an alarm clock.",
  A('kas', [-1.0, -0.4], ['smug', 'laugh', 'angry', 'facepalm'], prop='chess'), A('hsu', [1.0, -0.4], ['cheer', 'dance', 'clap'], face=-1, prop='laptop'),
  card={'big': '"ALARM CLOCK"', 'at': 'alarm', 'color': 'lemon'})
T('payoff', MUSEUM, "Today, parts of Deep Blue sit in museums. The alarm clock got a place in history.",
  A('kid', [-1.0, -0.4], ['present', 'point', 'excited', 'cheer'], prop='chess'), A('kid2', [1.0, -0.4], ['surprised', 'point', 'clap'], face=-1),
  card={'big': 'NOW IN MUSEUMS', 'at': 'museums', 'color': 'mint'}, fx='shake')
outro(MUSEUM, [c('kid', [-1.0, -0.4], ['wave'], '', prop='chess'), c('kid2', [1.0, -0.4], ['cheer'], '', face=-1)], ['kid', 'kid2'])
make('t3', 'deep_blue_only_chess', {'caps': CAPS, 'highlight': ['million', 'chips', 'checkers', 'chess', 'alarm', 'museums']})
