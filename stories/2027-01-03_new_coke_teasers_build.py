# Generator for the 3 teaser Shorts of the 2027-01-03 New Coke long video (vertical, cine). Stock made 2026-12-10.
# python3 stories/2027-01-03_new_coke_teasers_build.py <jobs root>   -> <root>/2027-01-03-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_nc_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-03_new_coke_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'new_coke_' + name, 'length': 'teaser', 'teaser_for': '2027-01-03_1_new_coke_79_days',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['nineteen eighty-five', '1985'], ['seventy-nine', '79'], ['eight thousand', '8,000'], ['two hundred thousand', '200,000'], ['ninety-nine', '99']]
B.clear()
# ---------------- T1: hook + Pepsi's party
b('hook', PEPSIBOARD, "Pepsi once gave its workers a day off. Because of Coke.",
  [c('enrico', [-5.0, -3.4], 'laugh', ['cheer', 'day'], prop='bluecan:PEPSI'), c('pepsi2', [-3.6, -2.6], 'dance', ['cheer', 'Coke'], prop='sign:DAY OFF!', face=-1)],
  cam('mid', ['enrico', 'pepsi2'], 'in', 20, focus='enrico'), [['Coke', cam('close', 'enrico', 'push', 10)]],
  card={'big': 'DAY OFF!', 'sub': 'THANKS TO COKE', 'at': 0, 'color': 'sky'}, fx='shake')
b('setup', STAGE, "In nineteen eighty-five, Coca-Cola changed its recipe for the first time in ninety-nine years. New Coke. Sweeter.",
  [c('goiz', [0.0, 0.2], 'present', ['proud', 'recipe', 'cheer', 'Sweeter'], prop='can:NEW', enter=[-6, 0.2])],
  cam('mid', 'goiz', 'in', 15), [['New', cam('close', 'goiz', 'push', 0)]],
  card={'big': 'NEW COKE', 'sub': 'FIRST CHANGE IN 99 YEARS', 'at': 'New', 'color': 'berry'})
b('mock', PEPSIBOARD, "Pepsi was thrilled. Their boss gave everyone a holiday, and bragged in the newspaper: the other guy just blinked.",
  [c('enrico', [-5.0, -3.4], 'smug', ['dance', 'holiday', 'present', 'blinked'], prop='paper'), c('pepsi2', [-3.6, -2.6], 'laugh', ['clap', 'blinked'], face=-1)],
  cam('mid', ['enrico', 'pepsi2'], 'orbitR', 10), [['blinked', cam('close', 'enrico', 'push', 10)]],
  card={'big': '"THEY BLINKED"', 'at': 'blinked', 'color': 'sky'})
b('esc1', HOTLINE, "And Coke fans? Furious. Up to eight thousand angry calls a day.",
  [c('operator', [0.6, -0.9], 'phone', ['scared', 'eight', 'dizzy', 'day'], prop='phone', face=-1)],
  cam('mid', 'operator', 'in', 10), [['eight', cam('close', 'operator', 'push', -10)]],
  card={'big': '8,000 CALLS', 'sub': 'EVERY DAY', 'at': 'eight', 'color': 'berry'}, level=1, fx='shake')
b('esc2', NEWS2, "After seventy-nine days, Coke gave up. The old recipe came back as Coca-Cola Classic.",
  [c('anchor', [0.7, -0.5], 'talk', ['present', 'Classic'], prop='can:CLASSIC', face=-1), c('fan', [-1.6, -0.6], 'cheer', ['dance', 'Classic'], prop='can:CLASSIC', enter=[-6, -0.6])],
  cam('mid', ['anchor', 'fan'], 'in', 10), [['Classic', cam('close', 'fan', 'push', 10)]],
  card={'big': 'IT\'S BACK', 'sub': 'AFTER 79 DAYS', 'at': 'Classic', 'color': 'mint'}, level=2)
b('payoff', PEPSIBOARD2, "And by the end of the year, Coke Classic was outselling Pepsi. Some blink.",
  [c('enrico', [-5.0, -3.4], 'shock', ['cry', 'Pepsi', 'facepalm', 'blink'], prop='bluecan:PEPSI'), c('pepsi2', [-3.6, -2.6], 'shock', ['fall', 'blink'], prop='sign:DAY OFF!', face=-1)],
  cam('mid', ['enrico', 'pepsi2'], 'in', 15), [['Pepsi', cam('close', 'enrico', 'push', 10)]],
  card={'big': 'SOME BLINK', 'at': 'blink', 'color': 'berry'}, level=3, fx='shake')
outro(PEPSIBOARD2, [c('enrico', [-5.0, -3.4], 'facepalm', prop='bluecan:PEPSI'), c('goiz', [-3.6, -2.6], 'wave', prop='can:CLASSIC', face=-1)], ['enrico', 'goiz'])
make('2027-01-03-t1', {'highlight': ['Pepsi', 'Coke', 'day', 'blinked', 'New', 'eight', 'Classic', 'blink'], 'caps': CAPS})

# ---------------- T2: the craziest twist – the fan club boss fails the blind test
b('hook', TASTE, "The biggest New Coke hater couldn't even taste the difference.",
  [c('mullins', [-1.4, -2.4], 'confused', ['shock', 'difference'], prop='can:NEW')],
  cam('close', 'mullins', 'in', 10), [['difference', cam('mid', 'mullins', 'orbitL', 10)]],
  card={'big': 'OOPS', 'sub': 'THE BIGGEST HATER', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', TOWN, "When Coca-Cola changed its recipe in nineteen eighty-five, a man in Seattle named Gay Mullins was furious.",
  [c('mullins', [-1.6, -1.2], 'angry', ['slam', 'furious'], prop='can:NEW', enter=[-6, -1.2])],
  cam('mid', 'mullins', 'in', 10), [['furious', cam('close', 'mullins', 'push', 0)]],
  card={'big': 'SEATTLE, 1985', 'at': 'Seattle', 'color': 'lemon'})
b('mock', TOWN, "He started the Old Cola Drinkers of America. He poured New Coke down the drain.",
  [c('mullins', [-1.6, -1.2], 'present', ['proud', 'Old', 'disgust', 'poured'], prop='sign:OLD COLA CLUB')],
  cam('mid', 'mullins', 'orbitR', 10), [['poured', cam('close', 'mullins', 'push', 0)]],
  card={'big': 'OLD COLA DRINKERS', 'sub': 'OF AMERICA', 'at': 'Old', 'color': 'berry'})
b('esc1', COURT, "He even took Coca-Cola to court. The judge threw it out, and said he actually liked Pepsi.",
  [c('mullins', [-1.6, 1.4], 'point', ['shock', 'Pepsi'], prop='paper'), c('judge', [0.0, -4.8], 'cross', ['wink', 'Pepsi'], prop='bluecan:PEPSI')],
  cam('wide', ['mullins', 'judge'], 'in', 0), [['judge', cam('mid', 'judge', 'in', 10)]],
  card={'big': '"I LIKE PEPSI"', 'sub': 'THE JUDGE', 'at': 'Pepsi', 'color': 'sky'}, level=1)
b('esc2', TASTE, "Then a newspaper gave him a blind taste test. No labels. Find your beloved old Coke.",
  [c('mullins', [-1.4, -2.4], 'think', ['suspicious', 'beloved'], prop='coffee'), c('anchor', [0.4, -2.4], 'present', ['point', 'labels'], prop='bluecan:???', face=-1)],
  cam('mid', ['mullins', 'anchor'], 'in', 15, focus='mullins'), [['beloved', cam('close', 'mullins', 'push', 10)]],
  card={'big': 'BLIND TEST', 'at': 'blind', 'color': 'lemon'}, level=2)
b('payoff', TASTE, "He couldn't. In the blind tests, he seemed to prefer New Coke. The drink he poured down the drain.",
  [c('mullins', [-1.4, -2.4], 'excited', ['shock', 'prefer', 'embarrassed', 'drain'], prop='can:NEW'), c('anchor', [0.4, -2.4], 'laugh', ['fall', 'drain'], face=-1)],
  cam('close', 'mullins', 'in', 10), [['drain', cam('mid', ['mullins', 'anchor'], 'out', 10)]],
  card={'big': 'NEW COKE?!', 'sub': 'HIS FAVORITE', 'at': 'prefer', 'color': 'berry'}, level=3, fx='shake')
outro(TASTE, [c('mullins', [-1.4, -2.4], 'facepalm', prop='can:NEW'), c('anchor', [0.4, -2.4], 'wave', face=-1)], ['mullins', 'anchor'])
make('2027-01-03-t2', {'highlight': ['hater', 'difference', 'furious', 'drain', 'Pepsi', 'blind', 'New', 'Coke'], 'caps': CAPS})

# ---------------- T3: side story – a soda stopped a TV show
b('hook', LIVING, "A TV show was once stopped for breaking news about soda.",
  [c('grandma', [-0.6, -2.8], 'sit', ['shock', 'soda'], prop='popcorn'), c('fan', [0.7, -3.7], 'surprised', ['excited', 'soda'], prop='can:NEW', face=-1)],
  cam('mid', ['grandma', 'fan'], 'in', -30), [['soda', cam('close', 'grandma', 'push', -30)]],
  card={'big': 'BREAKING NEWS', 'sub': 'ABOUT SODA', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', STAGE, "In nineteen eighty-five, Coca-Cola replaced its famous recipe with a sweeter one. New Coke.",
  [c('goiz', [0.0, 0.2], 'present', ['proud', 'sweeter'], prop='can:NEW')],
  cam('mid', 'goiz', 'in', 15), [['New', cam('close', 'goiz', 'push', 0)]],
  card={'big': 'NEW COKE', 'at': 'New', 'color': 'berry'})
b('mock', HOTLINE, "People hated it. One angry letter was addressed to: Chief Dodo, The Coca-Cola Company.",
  [c('operator', [0.6, -0.9], 'surprised', ['laugh', 'Chief'], prop='envelope', face=-1)],
  cam('mid', 'operator', 'in', 10), [['Chief', cam('close', 'operator', 'push', -10)]],
  card={'big': '"CHIEF DODO"', 'at': 'Chief', 'color': 'lemon'})
b('esc1', NEWS, "Even Cuba's leader, Fidel Castro, made fun of it.",
  [c('anchor', [0.7, -0.5], 'laugh', ['shrug', 'fun'], prop='paper', face=-1)],
  cam('mid', 'anchor', 'in', -10), [['Castro', cam('close', 'anchor', 'push', 0)]],
  card={'big': 'EVEN CUBA', 'at': 'Castro', 'color': 'slate'}, level=1)
b('esc2', NEWS2, "So after seventy-nine days, Coke gave in. And ABC's Peter Jennings interrupted a TV show to announce it. Old Coke is back.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'interrupted', 'present', 'Old'], prop='can:OLD', face=-1)],
  cam('mid', 'anchor', 'in', -10), [['interrupted', cam('close', 'anchor', 'push', 0)]],
  card={'big': 'OLD COKE IS BACK', 'at': 'Old', 'color': 'mint'}, level=2, fx='flash')
b('payoff', SENATE, "A senator even called it a meaningful moment in U.S. history. A soda. In the Senate.",
  [c('senator', [-1.6, 1.4], 'pitch', ['proud', 'meaningful', 'cheer', 'Senate'], prop='can:CLASSIC', enter=[-6, 1.4]), c('keough', [1.6, 1.4], 'surprised', ['laugh', 'Senate'], prop='can:CLASSIC', face=-1)],
  cam('mid', 'senator', 'in', 10), [['soda', cam('wide', ['senator', 'keough'], 'in', 0)]],
  card={'big': '"MEANINGFUL"', 'sub': 'U.S. SENATE', 'at': 'meaningful', 'color': 'lemon'}, level=3, fx='shake')
outro(LIVING, [c('grandma', [-0.6, -2.8], 'cheer', prop='can:CLASSIC'), c('fan', [0.7, -3.7], 'wave', prop='can:CLASSIC', face=-1)], ['grandma', 'fan'])
make('2027-01-03-t3', {'highlight': ['soda', 'Dodo', 'Castro', 'Old', 'Coke', 'Senate', 'meaningful', 'seventy-nine'], 'caps': CAPS})
