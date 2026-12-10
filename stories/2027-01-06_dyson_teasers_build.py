# Generator for the 3 teaser Shorts of the 2027-01-06 Dyson long video (vertical, cine). Stock made 2026-12-10.
# python3 stories/2027-01-06_dyson_teasers_build.py <jobs root>   -> <root>/2027-01-06-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_dy_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-06_dyson_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'dyson_' + name, 'length': 'teaser', 'teaser_for': '2027-01-06_1_dyson_5127_prototypes',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['five thousand, one hundred and twenty-seven', '5,127'], ['five thousand, one hundred and twenty-six', '5,126'], ['nineteen seventy-eight', '1978'],
        ['nineteen eighty-six', '1986'], ['nineteen ninety-one', '1991'], ['two thousand dollars', '$2,000'], ['four million pounds', '£4 million'], ['five years', '5 years']]
B.clear()
# ---------------- T1: 5,127 prototypes + everybody said no
b('hook', SHED, "He built five thousand, one hundred and twenty-seven vacuums. Before one worked.",
  [c('dyson', [-1.0, -0.4], 'present', ['count', 'thousand', 'cheer', 'worked'], prop='vacuum:' + YEL)],
  cam('mid', 'dyson', 'in', 10), [['thousand', cam('close', 'dyson', 'push', 0)]],
  card={'big': '5,127', 'sub': 'VACUUMS', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', HOME, "In nineteen seventy-eight, James Dyson's vacuum kept losing suction, because the dust clogged the bag.",
  [c('dyson', [-1.8, -3.6], 'angry', ['disgust', 'suction', 'facepalm', 'bag'], prop='vacuum:' + GREY)],
  cam('mid', 'dyson', 'in', 10), [['bag', cam('close', 'dyson', 'push', 0)]],
  card={'big': '1978', 'sub': 'CLOGGED BAG', 'at': 'nineteen', 'color': 'slate'})
b('setup', SHED_N, "So he built a vacuum with no bag. It took about five years in a shed, and over five thousand failures.",
  [c('dyson', [-1.0, -0.4], 'type', ['determined', 'shed', 'dizzy', 'failures'], prop='vacuum:#c9a27a')],
  cam('mid', 'dyson', 'orbitL', 10), [['failures', cam('close', 'dyson', 'push', 0)]],
  card={'big': '5 YEARS', 'sub': 'IN A SHED', 'at': 'five', 'color': 'slate'})
b('mock', HOOVER, "Then he showed it to the big vacuum companies. And they all said no.",
  [c('hboss', [-5.0, -3.4], 'cross', ['laugh', 'no']), c('dyson', [-3.6, -2.6], 'present', ['shock', 'no'], prop='vacuum:' + YEL, face=-1, enter=[0, -0.8])],
  cam('mid', ['hboss', 'dyson'], 'in', 20, focus='hboss'), [['no', cam('close', 'hboss', 'push', 10)]],
  card={'big': 'NO THANKS', 'at': 'no', 'color': 'berry'}, fx='shake')
b('esc1', STORE, "Why? Because they made tons of money selling vacuum bags. And his vacuum didn't need any.",
  [c('hexec', [0.6, -0.6], 'smug', ['count', 'money', 'shock', 'didn'], prop='bag', face=-1), c('shopper', [-1.2, -0.6], 'sad', ['cry', 'bags'], prop='money')],
  cam('mid', ['hexec', 'shopper'], 'in', 10), [['money', cam('close', 'hexec', 'push', -10)]],
  card={'big': 'BAGS = $$$', 'at': 'bags', 'color': 'lemon'}, level=1)
b('esc2', FACTORY, "So he built it himself. In less than two years, it was the best-selling vacuum in Britain.",
  [c('dyson', [-1.2, 0.0], 'determined', ['present', 'himself', 'cheer', 'best-selling'], prop='vacuum:' + YEL, enter=[-6, 0])],
  cam('wide', 'dyson', 'crane', 0), [['best-selling', cam('close', 'dyson', 'push', 0)]],
  card={'big': 'NUMBER 1', 'sub': 'IN BRITAIN', 'at': 'best-selling', 'color': 'mint'}, level=2, fx='flash')
b('payoff', HOOVER3, "Beating the very companies that told him no.",
  [c('hboss', [-5.0, -3.4], 'shock', ['cry', 'no'], prop='bag'), c('hexec', [-3.6, -2.6], 'facepalm', ['fall', 'no'], face=-1)],
  cam('mid', ['hboss', 'hexec'], 'in', 20), [['no', cam('close', 'hboss', 'push', 10)]],
  card={'big': 'OUCH', 'at': 'no', 'color': 'berry'}, level=3, fx='shake')
outro(LOT, [c('dyson', [-1.0, 0.0], 'wave', prop='vacuum:' + YEL), c('hboss', [1.2, 0.0], 'facepalm', prop='bag', face=-1)], ['dyson', 'hboss'])
make('2027-01-06-t1', {'highlight': ['5,127', 'thousand', 'bag', 'bags', 'no', 'failures', 'himself', 'best-selling'], 'caps': CAPS})

# ---------------- T2: Hoover copied it and had to pay
b('hook', COURT, "Hoover said no to this vacuum. Then copied it. Then paid four million pounds.",
  [c('hboss', [1.6, 1.4], 'smug', ['present', 'copied', 'cry', 'paid'], prop='vacuum:' + GREY, face=-1), c('dyson', [-1.6, 1.4], 'angry', ['point', 'copied', 'cheer', 'paid'], prop='vacuum:' + YEL)],
  cam('wide', ['dyson', 'hboss'], 'in', 0), [['copied', cam('close', 'hboss', 'push', -10)], ['paid', cam('close', 'dyson', 'in', 10)]],
  card={'big': '£4 MILLION', 'sub': 'FOR A COPY', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', HOOVER, "James Dyson invented a vacuum with no bag. Hoover, the biggest vacuum name in Britain, didn't want it.",
  [c('dyson', [-3.6, -2.6], 'present', ['sad', 'want'], prop='vacuum:' + YEL, face=-1, enter=[0, -0.8]), c('hboss', [-5.0, -3.4], 'cross', ['laugh', 'want'])],
  cam('mid', ['hboss', 'dyson'], 'in', 15), [['want', cam('close', 'hboss', 'push', 10)]],
  card={'big': 'NO BAG?', 'sub': 'NO THANKS', 'at': 'Hoover', 'color': 'berry'})
b('mock', NEWS, "So Dyson built it himself. And it became the best-selling vacuum in Britain.",
  [c('dyson', [-1.6, -0.6], 'cheer', ['dance', 'best-selling'], prop='vacuum:' + YEL, enter=[-6, -0.6]), c('anchor', [0.7, -0.5], 'clap', ['point', 'best-selling'], face=-1)],
  cam('mid', ['dyson', 'anchor'], 'in', 10), [['best-selling', cam('close', 'dyson', 'push', 10)]],
  card={'big': 'NUMBER 1', 'at': 'best-selling', 'color': 'mint'}, fx='flash')
b('esc1', HOOVER2, "Then Hoover made its own cyclone vacuum. The Triple Vortex. Dyson's had two cyclones. Hoover's had three. Totally different, right?",
  [c('hboss', [-5.0, -3.4], 'smug', ['count', 'Triple', 'wink', 'different'], prop='vacuum:' + GREY), c('hexec', [-3.6, -2.6], 'laugh', ['thumbs', 'different'], face=-1)],
  cam('mid', ['hboss', 'hexec'], 'in', 15), [['Triple', cam('close', 'hboss', 'push', 10)]],
  card={'big': 'TRIPLE VORTEX', 'at': 'Triple', 'color': 'slate'}, level=1)
b('esc2', COURT, "The court said no. Hoover had copied a key part of Dyson's invention. On purpose.",
  [c('judge', [0.0, -4.8], 'angry', ['slam', 'copied', 'point', 'purpose']), c('hboss', [1.6, 1.4], 'shock', ['scared', 'purpose'], prop='vacuum:' + GREY, face=-1)],
  cam('mid', 'judge', 'in', 10), [['purpose', cam('close', 'hboss', 'push', -10)]],
  card={'big': 'COPIED!', 'sub': 'ON PURPOSE', 'at': 'copied', 'color': 'berry'}, level=2, fx='shake')
b('payoff', COURT, "Hoover paid Dyson four million pounds. For a vacuum it could have had for free.",
  [c('hboss', [1.6, 1.4], 'cry', ['fall', 'free'], prop='cheque:£4,000,000', face=-1), c('dyson', [-1.6, 1.4], 'cheer', ['wink', 'free'], prop='vacuum:' + YEL)],
  cam('wide', ['dyson', 'hboss'], 'in', 0), [['four', cam('close', 'hboss', 'push', -10)], ['free', cam('close', 'dyson', 'in', 10)]],
  card={'big': '£4,000,000', 'sub': 'HOOVER PAYS', 'at': 'four', 'color': 'lemon'}, level=3, fx='flash')
outro(COURT, [c('dyson', [-1.6, 1.4], 'wave', prop='vacuum:' + YEL), c('hboss', [1.6, 1.4], 'facepalm', face=-1)], ['dyson', 'hboss'])
make('2027-01-06-t2', {'highlight': ['Hoover', 'copied', 'four', 'million', 'Triple', 'purpose', 'free', 'no'], 'caps': CAPS})

# ---------------- T3: side story – the pink $2,000 vacuum in Japan
b('hook', TOKYO, "The first bagless vacuum of this kind was bright pink. And cost about two thousand dollars.",
  [c('shopper2', [-1.6, -1.2], 'surprised', ['excited', 'pink', 'shock', 'thousand'], enter=[-6, -1.2]), c('dyson', [0.4, -1.2], 'proud', ['present', 'pink'], prop='vacuum:' + PINK, face=-1)],
  cam('mid', ['shopper2', 'dyson'], 'in', 10), [['pink', cam('close', 'dyson', 'push', -10)], ['thousand', cam('close', 'shopper2', 'in', 10)]],
  card={'big': '~$2,000', 'sub': 'A PINK VACUUM', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', SHED, "James Dyson spent about five years building over five thousand prototypes of a vacuum with no bag.",
  [c('dyson', [-1.0, -0.4], 'type', ['count', 'thousand'], prop='vacuum:#c9a27a')],
  cam('mid', 'dyson', 'in', 10), [['thousand', cam('close', 'dyson', 'push', 0)]],
  card={'big': '5,127', 'sub': 'PROTOTYPES', 'at': 'thousand', 'color': 'lemon'})
b('mock', BIGCO, "But no big company in Britain wanted it. They made too much money selling bags.",
  [c('bigboss', [-5.0, -3.4], 'cross', ['laugh', 'bags'], prop='bag'), c('dyson', [-3.6, -2.6], 'sad', ['cry', 'bags'], prop='vacuum:' + YEL, face=-1)],
  cam('mid', ['bigboss', 'dyson'], 'in', 15), [['bags', cam('close', 'bigboss', 'push', 10)]],
  card={'big': 'NOBODY WANTS IT', 'at': 'wanted', 'color': 'berry'})
b('esc1', AIRPORT, "So he flew his idea all the way to Japan.",
  [c('dyson', [-1.4, 0.6], 'determined', ['wave', 'Japan'], prop='vacuum:' + PINK, enter=[-6, 0.6])],
  cam('wide', 'dyson', 'truckR', 10), [['Japan', cam('close', 'dyson', 'push', 0)]],
  card={'big': 'JAPAN', 'at': 'Japan', 'color': 'berry'}, level=1)
b('esc2', JAPANCO, "In nineteen eighty-six, a Japanese company started selling it. The G-Force. Pink, futuristic, and super expensive.",
  [c('jboss', [-5.0, -3.4], 'present', ['proud', 'G-Force', 'count', 'expensive'], prop='vacuum:' + PINK), c('dyson', [-3.6, -2.6], 'excited', ['cheer', 'Pink'], face=-1)],
  cam('mid', ['jboss', 'dyson'], 'in', 20), [['G-Force', cam('close', 'jboss', 'push', 10)]],
  card={'big': 'G-FORCE', 'sub': 'JAPAN, 1986', 'at': 'G-Force', 'color': 'berry'}, level=2)
b('payoff', MUSEUM, "It even won a big design prize. The vacuum nobody in Britain wanted was a star in Tokyo.",
  [c('dyson', [-1.2, 0.6], 'proud', ['cheer', 'prize', 'dance', 'star'], prop='trophy'), c('jboss', [1.2, 0.6], 'clap', ['wave', 'star'], prop='vacuum:' + PINK, face=-1)],
  cam('wide', ['dyson', 'jboss'], 'in', 0), [['prize', cam('mid', 'dyson', 'in', 10)], ['star', cam('close', 'dyson', 'push', 0)]],
  card={'big': 'DESIGN PRIZE', 'sub': 'A STAR IN TOKYO', 'at': 'prize', 'color': 'mint'}, level=3, fx='flash')
outro(MUSEUM, [c('dyson', [-1.2, 0.6], 'wave', prop='vacuum:' + PINK), c('jboss', [1.2, 0.6], 'cheer', face=-1)], ['dyson', 'jboss'])
make('2027-01-06-t3', {'highlight': ['pink', 'thousand', 'Japan', 'G-Force', 'bags', 'prize', 'star', 'Tokyo'], 'caps': CAPS})
