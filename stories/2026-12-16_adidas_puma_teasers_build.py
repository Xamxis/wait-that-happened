# Generator for the 3 teaser Shorts of the 2026-12-16 Adidas vs Puma long video (vertical, cine).
# python3 stories/2026-12-16_adidas_puma_teasers_build.py <jobs root>   -> <root>/2026-12-16-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_adidas_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-16_adidas_puma_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on, **kw):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0), **kw)
def make(name, extra):
    s = {'style': 'cine', 'slug': 'adidas_puma_' + name, 'length': 'teaser', 'teaser_for': '2026-12-16_1_adidas_puma_brothers',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
CAPS = [['nineteen twenty-four', '1924'], ['nineteen forty-eight', '1948'], ['nineteen forty-nine', '1949'], ['nineteen sixty', '1960'], ['nineteen seventy', '1970'],
        ['one hundred twenty thousand dollars', '$120,000'], ['ten seconds', '10 seconds'], ['one hundred meters', '100 meters']]
B.clear()
# ---------------- T1: the fight that split a town
b('hook', RIVER, "Two brothers split their whole town in half.",
  [c('adiS', [-1.1, 0.2], 'angry', ['point', 'half'], prop=BLUE), c('rudiS', [1.1, 0.2], 'angry', ['cross', 'half'], prop=RED, face=-1)],
  cam('mid', ['adiS', 'rudiS'], 'in', 0), [['half', cam('wide', ['adiS', 'rudiS'], 'crane', 0)]],
  card={'big': 'ONE TOWN. TWO SIDES.', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', HOUSE, "Adi and Rudi Dassler started making shoes in their mom's laundry room. Adi made them. Rudi sold them.",
  [c('adi', [-0.9, -2.6], 'type', ['present', 'made'], prop=WHT), c('rudi', [0.9, -2.6], 'pitch', ['count', 'sold'], face=-1, prop='money', enter=[5, -2.6])],
  cam('mid', ['adi', 'rudi'], 'in', -25), [['made', cam('close', 'adi', 'push', -20)], ['sold', cam('close', 'rudi', 'push', -30)]],
  card={'big': "MOM'S LAUNDRY ROOM", 'at': 'laundry', 'color': 'lemon'})
b('mock', KITCHEN, "But they argued. And argued. In nineteen forty-eight, the brothers split up for good.",
  [c('adi', [-1.0, -2.4], 'angry', ['slam', 'argued', 'cross', 'good']), c('rudi', [1.0, -2.4], 'angry', ['point', 'argued', 'run', 'good'], face=-1, move=[['split', [5.0, -2.4]]])],
  cam('mid', ['adi', 'rudi'], 'in', -25), [['argued', cam('close', 'rudi', 'push', -30)], ['good', cam('wide', ['adi', 'rudi'], 'truckR', -20)]],
  card={'big': '1948: SPLIT!', 'at': 'nineteen', 'color': 'berry'}, fx='shake', level=1)
b('esc1', RIVER, "Rudi built a new factory across the river and called it Puma. Adi called his company Adidas.",
  [c('rudiS', [1.1, 0.2], 'proud', ['point', 'Puma'], prop='sign:PUMA', face=-1, enter=[5, 0.2]), c('adiS', [-1.1, 0.2], 'proud', ['point', 'Adidas'], prop='sign:ADIDAS')],
  cam('wide', ['adiS', 'rudiS'], 'crane', 0), [['Puma', cam('mid', 'rudiS', 'in', -10)], ['Adidas', cam('mid', 'adiS', 'in', 10)]],
  card={'big': 'PUMA vs ADIDAS', 'at': 'Puma', 'color': 'lemon'}, level=1)
b('esc2', TOWN_A, "Then the whole town picked sides. Bakeries. Pubs. Even soccer clubs.",
  [c('baker', [-0.8, 1.0], 'cross', ['point', 'Bakeries', 'smug', 'clubs'], prop='sign:ADIDAS ONLY'), c('local2', [1.0, 0.9], 'shock', ['sad', 'clubs'], face=-1, prop=RED, enter=[5, 0.9])],
  cam('mid', ['baker', 'local2'], 'in', 10), [['Bakeries', cam('close', 'baker', 'push', 0)], ['clubs', cam('close', 'local2', 'push', -10)]],
  card={'big': 'EVERYONE PICKS A SIDE', 'at': 'sides', 'color': 'berry'}, level=2)
b('payoff', TOWN, "People checked each other's shoes before saying hello. They called it the town of bent necks.",
  [c('local', [-0.9, 1.0], 'suspicious', ['think', 'shoes', 'laugh', 'bent'], prop=BLUE), c('local2', [0.9, 0.9], 'suspicious', ['scared', 'shoes', 'dizzy', 'bent'], face=-1, prop=RED)],
  cam('mid', ['local', 'local2'], 'in', 10), [['shoes', cam('low', ['local', 'local2'], 'push', 0)], ['bent', cam('close', 'local', 'push', 10)]],
  card={'big': 'TOWN OF BENT NECKS', 'at': 'bent', 'color': 'lemon'}, fx='shake', level=3)
outro(TOWN, [c('local', [-0.9, 1.0], 'wave', prop=BLUE), c('local2', [0.9, 0.9], 'cross', face=-1, prop=RED)], ['local', 'local2'])
make('2026-12-16-t1', {'highlight': ['brothers', 'Adidas', 'Puma', 'laundry', 'split', 'river', 'bent', 'sides'], 'caps': CAPS})

# ---------------- T2: Pelé's shoelaces
b('hook', STADIUM70, "Pelé got paid to tie his shoelaces.",
  [c('pele', [0.0, 0.4], 'sit', ['wink', 'shoelaces'], prop=YELS)],
  cam('low', 'pele', 'in', 10), [['shoelaces', cam('close', 'pele', 'push', 0)]],
  card={'big': 'PAID TO TIE HIS LACES', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', OFFICE_A, "Adidas and Puma were started by two brothers who hated each other. They fought over every star athlete.",
  [c('boss1', [-5.0, -3.4], 'angry', ['point', 'brothers', 'slam', 'athlete'], prop=BLUE), c('boss2', [-3.9, -2.8], 'angry', ['cross', 'athlete'], face=-1, prop=RED, enter=[0, -2.0])],
  cam('mid', ['boss1', 'boss2'], 'in', 20), [['brothers', cam('close', 'boss1', 'push', 15)], ['athlete', cam('close', 'boss2', 'push', -10)]],
  card={'big': 'ADIDAS vs PUMA', 'at': 'Adidas', 'color': 'berry'})
b('mock', OFFICE_A, "According to the famous story, in nineteen seventy they made a secret deal: nobody signs Pelé. Too expensive.",
  [c('boss1', [-5.0, -3.4], 'nervous', ['write', 'secret', 'cross', 'expensive'], prop='contract'), c('boss2', [-3.9, -2.8], 'nervous', ['thumbs', 'secret', 'count', 'expensive'], face=-1, prop='money')],
  cam('mid', ['boss1', 'boss2'], 'orbitL', 20), [['secret', cam('close', 'boss1', 'push', 15)], ['expensive', cam('close', 'boss2', 'push', -10)]],
  card={'big': 'HANDS OFF PELÉ', 'at': 'secret', 'color': 'lemon'}, level=1)
b('esc1', OFFICE_P, "Then Puma broke the deal. They reportedly offered Pelé one hundred twenty thousand dollars.",
  [c('boss2', [-5.0, -3.4], 'smug', ['wink', 'broke', 'present', 'hundred'], prop='cheque:$120,000'), c('pele', [-3.9, -2.8], 'surprised', ['excited', 'hundred'], face=-1, prop=YELS, enter=[0, -2.0])],
  cam('mid', ['boss2', 'pele'], 'in', 20), [['broke', cam('close', 'boss2', 'push', 15)], ['hundred', cam('close', 'pele', 'push', -10)]],
  card={'big': '$120,000', 'sub': 'REPORTEDLY', 'at': 'hundred', 'color': 'lemon'}, fx='shake', level=1)
b('esc2', STADIUM70, "At the World Cup, seconds before kickoff, Pelé asked the referee to wait. And knelt down. And slowly tied his shoes, right in front of the cameras.",
  [c('pele', [-0.6, 0.4], 'pitch', ['sit', 'knelt', 'wink', 'cameras'], prop=YELS, enter=[-5, 0.4]), c('ref', [1.0, 0.4], 'confused', ['shrug', 'wait'], face=-1, prop='paper')],
  cam('wide', ['pele', 'ref'], 'in', 0), [['knelt', cam('low', 'pele', 'push', 0)], ['cameras', cam('close', 'pele', 'push', 0)]],
  card={'big': 'TIE. VERY. SLOWLY.', 'at': 'slowly', 'color': 'mint'}, level=2)
b('payoff', SHOP, "Millions saw a close-up of Pelé's Puma shoes. Probably the most expensive shoelaces in history.",
  [c('local2', [-0.8, 0.4], 'shock', ['point', 'close-up', 'laugh', 'shoelaces'], prop=YELS), c('adiS', [1.0, 0.4], 'angry', ['facepalm', 'expensive'], face=-1, enter=[5, 0.4])],
  cam('mid', ['local2', 'adiS'], 'in', 10), [['close-up', cam('close', 'local2', 'push', 0)], ['expensive', cam('close', 'adiS', 'push', -10)]],
  card={'big': 'MOST EXPENSIVE LACES', 'at': 'expensive', 'color': 'berry'}, fx='shake', level=3)
outro(STADIUM70, [c('pele', [-0.8, 0.4], 'wave', prop=YELS), c('ref', [1.0, 0.4], 'facepalm', face=-1)], ['pele', 'ref'])
make('2026-12-16-t2', {'highlight': ['Pelé', 'shoelaces', 'Puma', 'Adidas', 'secret', 'broke', 'cameras', 'expensive'], 'caps': CAPS})

# ---------------- T3: Armin Hary – race in Puma, podium in Adidas
b('hook', TRACK, "An Olympic champion wore two different brands in one day.",
  [c('hary', [0.0, 0.4], 'wink', ['present', 'two'], prop='shoe:#d8302a|studs')],
  cam('mid', 'hary', 'in', 10), [['two', cam('close', 'hary', 'push', 0)]],
  card={'big': '2 BRANDS. 1 DAY.', 'at': 0, 'color': 'lemon'})
b('setup', RIVER, "Adidas and Puma were started by two brothers who couldn't stand each other. Both wanted the best athletes.",
  [c('adiS', [-1.1, 0.2], 'angry', ['point', 'brothers', 'present', 'athletes'], prop=BLUES), c('rudiS', [1.1, 0.2], 'angry', ['cross', 'brothers', 'present', 'athletes'], face=-1, prop='shoe:#d8302a|studs', enter=[5, 0.2])],
  cam('wide', ['adiS', 'rudiS'], 'in', 0), [['brothers', cam('mid', ['adiS', 'rudiS'], 'in', 0)], ['athletes', cam('close', 'rudiS', 'push', -10)]],
  card={'big': 'ADIDAS vs PUMA', 'at': 'Adidas', 'color': 'berry'})
b('mock', TRACK, "In nineteen sixty, German sprinter Armin Hary was the fastest man on Earth. The first to run one hundred meters in ten seconds flat.",
  [c('hary', [-1.0, 0.4], 'run', ['determined', 'fastest', 'cheer', 'flat'], prop='shoe:#d8302a|studs', move=[['fastest', [1.6, 0.4]]])],
  cam('wide', 'hary', 'truckR', 0), [['fastest', cam('mid', 'hary', 'in', 10)], ['flat', cam('close', 'hary', 'push', 0)]],
  card={'big': '100 M IN 10.0 S', 'at': 'ten', 'color': 'mint'}, level=1)
b('esc1', TRACK, "Both companies wanted him. So he signed with both. Without telling either one.",
  [c('hary', [0.0, 0.4], 'wink', ['count', 'both', 'smug', 'either'], prop='money'), c('ref', [1.2, 0.4], 'shock', ['facepalm', 'either'], face=-1, enter=[5, 0.4])],
  cam('mid', 'hary', 'in', 10), [['both', cam('close', 'hary', 'push', 0)], ['either', cam('mid', ['hary', 'ref'], 'orbitR', 0)]],
  card={'big': 'SIGNED WITH BOTH', 'at': 'both', 'color': 'berry'}, fx='shake', level=1)
b('esc2', TRACK, "At the Olympics in Rome, he won gold in the hundred meters, wearing Puma spikes.",
  [c('hary', [-0.8, 0.4], 'cheer', ['run', 'gold', 'present', 'Puma'], prop='shoe:#d8302a|studs', move=[['gold', [0.6, 0.4]]])],
  cam('wide', 'hary', 'crane', 0), [['Puma', cam('close', 'hary', 'push', 0)]],
  card={'big': 'GOLD IN PUMA', 'at': 'Puma', 'color': 'lemon'}, level=2)
b('payoff', TRACK, "Then he walked up to get his medal. Wearing Adidas. Race in Puma. Medal in Adidas. Talk about having it both ways.",
  [c('hary', [-1.0, 0.4], 'proud', ['wave', 'medal', 'present', 'Adidas', 'wink', 'both'], prop=BLUE, move=[['walked', [0.2, 0.4]]]), c('ref', [1.2, 0.4], 'shock', ['laugh', 'both'], face=-1, prop='trophy')],
  cam('wide', ['hary', 'ref'], 'truckR', 0), [['Adidas', cam('mid', 'hary', 'in', 10)], ['both', cam('close', 'hary', 'push', 0)]],
  card={'big': 'PODIUM: ADIDAS', 'at': 'Adidas', 'color': 'berry'}, fx='shake', level=3)
outro(TRACK, [c('hary', [-0.6, 0.4], 'wave', prop='trophy'), c('ref', [1.0, 0.4], 'facepalm', face=-1)], ['hary', 'ref'])
make('2026-12-17-t3', {'highlight': ['Olympic', 'Adidas', 'Puma', 'both', 'Hary', 'gold', 'brothers', 'furious'], 'caps': CAPS})
