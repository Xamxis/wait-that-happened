# Generator for the 3 teaser Shorts of the 2027-01-10 Hot Wheels vs Matchbox long video (vertical, cine). Made 2026-12-23.
# python3 stories/2027-01-10_hotwheels_teasers_build.py <jobs root>   -> <root>/2027-01-10-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_hw_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-10_hotwheels_matchbox_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on, **kw):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0), **kw)
def make(name, extra):
    s = {'style': 'cine', 'slug': 'hot_wheels_' + name, 'length': 'teaser', 'teaser_for': '2027-01-10_1_hot_wheels_vs_matchbox',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
CAPS = [['nineteen sixty-eight', '1968'], ['ninety-eight cents', '98 cents'], ['two thousand eight', '2008'], ['four billion', '4 billion'],
        ['fifty million', '50 million'], ['five million', '5 million'], ['nineteen ninety-seven', '1997']]
B.clear()

# ---------------- T1: Mattel's own team said forget it
b('hook', MATB, "Mattel's own team told its boss: forget toy cars. Big mistake.",
  [c('marketer', [-5.0, -3.4], 'cross', ['laugh', 'forget', 'facepalm', 'mistake'], prop=OLD), c('elliot', [-3.6, -2.6], 'sad', ['nervous', 'mistake'], face=-1, prop=HOT)],
  cam('mid', ['marketer', 'elliot'], 'in', 15), [['forget', cam('close', 'marketer', 'push', 10)], ['mistake', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'FORGET IT', 'sub': "SAID MATTEL'S OWN TEAM", 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', PLAY, "Boss Elliot Handler watches kids roll toy cars. Slow and plain. Even his grandson picks a rival's car. Ouch!",
  [c('elliot', [0.6, -1.0], 'embarrassed', ['think', 'plain', 'facepalm', 'Ouch'], face=-1), c('kid', [-1.4, -1.0], 'smug', ['wave', 'grandson', 'laugh', 'Ouch'], prop=OLD)],
  cam('mid', ['kid', 'elliot'], 'orbitL', 10), [['grandson', cam('close', 'kid', 'push', 10)], ['Ouch', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'OUCH!', 'sub': 'HIS GRANDSON CHOSE A RIVAL', 'at': 'Ouch', 'color': 'berry'})
b('mock', MATB, "He asks his marketing team. They say Mattel is too late, by almost a whole generation.",
  [c('marketer', [-5.0, -3.4], 'smug', ['laugh', 'late', 'cross', 'generation'], prop='sign:TOO LATE'), c('elliot', [-3.6, -2.6], 'sad', ['facepalm', 'generation'], face=-1)],
  cam('mid', ['marketer', 'elliot'], 'in', 15), [['late', cam('close', 'marketer', 'push', 10)], ['generation', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'TOO LATE!', 'sub': 'BY A WHOLE GENERATION', 'at': 'late', 'color': 'berry'}, fx='shake', level=1)
b('esc1', LAB, "So Elliot hires car experts. They build wide wheels on thin wire axles, almost like guitar strings.",
  [c('engineer', [-1.4, 0.0], 'present', ['think', 'wide', 'point', 'guitar'], prop=HOT), c('ryan', [0.6, 0.0], 'clap', ['cheer', 'guitar'], face=-1)],
  cam('mid', ['engineer', 'ryan'], 'in', 10), [['wide', cam('close', 'engineer', 'push', 10)], ['guitar', cam('close', 'ryan', 'in', -10)]],
  card={'big': 'GUITAR-STRING AXLES', 'at': 'guitar', 'color': 'lemon'}, level=1)
b('esc2', FAIR, "In nineteen sixty-eight, the first Hot Wheels cars show up for about ninety-eight cents each. Kids go wild.",
  [c('elliot', [-1.0, 0.0], 'cheer', ['present', 'first', 'dance', 'wild'], prop=HOT), c('kid', [1.0, 0.0], 'excited', ['cheer', 'wild'], face=-1, prop=HOT, enter=[5, 0.0])],
  cam('mid', ['elliot', 'kid'], 'in', 10), [['first', cam('close', 'elliot', 'push', 0)], ['wild', cam('wide', ['elliot', 'kid'], 'crane', 0)]],
  card={'big': '98 CENTS', 'sub': '1968', 'at': 'ninety-eight', 'color': 'mint'}, level=2)
b('payoff', MATHQ, "By two thousand eight, Mattel had made four billion Hot Wheels cars. So much for forget it.",
  [c('elliot', [-1.0, 0.0], 'laugh', ['wink', 'billion', 'cheer', 'forget'], prop=HOT), c('ruth', [1.0, 0.0], 'laugh', ['clap', 'forget'], face=-1, prop=HOT)],
  cam('mid', ['elliot', 'ruth'], 'in', 10), [['billion', cam('close', 'elliot', 'push', 0)], ['forget', cam('wide', ['elliot', 'ruth'], 'crane', 0)]],
  card={'big': '4 BILLION', 'sub': 'HOT WHEELS BY 2008', 'at': 'billion', 'color': 'lemon'}, fx='shake', level=3)
outro(MATHQ, [c('elliot', [-1.0, 0.0], 'wave', prop=HOT), c('ruth', [1.0, 0.0], 'cheer', face=-1, prop=HOT)], ['elliot', 'ruth'])
make('2027-01-10-t1', {'highlight': ['forget', 'Mattel', 'Hot', 'Wheels', 'billion', 'late', 'wild'], 'caps': CAPS})

# ---------------- T2: 50 million vs 5 million
b('hook', MATB2, "A buyer ordered fifty million toy cars. The experts guessed five million.",
  [c('buyer', [-5.0, -3.4], 'count', ['cheer', 'fifty'], prop='money'), c('marketer', [-3.6, -2.6], 'shock', ['fall', 'guessed'], face=-1)],
  cam('mid', ['buyer', 'marketer'], 'in', 15), [['fifty', cam('close', 'buyer', 'push', 10)], ['guessed', cam('close', 'marketer', 'in', -10)]],
  card={'big': '50 MILLION', 'sub': 'CARS ORDERED', 'at': 'fifty', 'color': 'lemon'}, fx='flash')
b('setup', LAB, "Mattel's new Hot Wheels cars have wide wheels and thin wire axles, so they roll with almost no friction.",
  [c('engineer', [-1.4, 0.0], 'present', ['think', 'wide', 'point', 'friction'], prop=HOT), c('ryan', [0.6, 0.0], 'clap', ['cheer', 'friction'], face=-1)],
  cam('mid', ['engineer', 'ryan'], 'in', 10), [['wide', cam('close', 'engineer', 'push', 10)], ['friction', cam('close', 'ryan', 'in', -10)]],
  card={'big': 'LESS FRICTION', 'sub': 'MORE SPEED', 'at': 'friction', 'color': 'mint'})
b('mock', MATB2, "Then a buyer from a giant store chain comes to test them. He puts two cars on the same track.",
  [c('buyer', [-5.0, -3.4], 'point', ['think', 'test', 'present', 'two'], prop=HOT), c('marketer', [-3.6, -2.6], 'nervous', ['think', 'two'], face=-1, prop=OLD)],
  cam('mid', ['buyer', 'marketer'], 'in', 15), [['test', cam('close', 'buyer', 'push', 10)], ['two', cam('close', 'marketer', 'in', -10)]],
  card={'big': 'THE BIG TEST', 'at': 'test', 'color': 'sky'}, level=1)
b('esc1', MATB2, "A Matchbox car, and a Hot Wheels car. Same push. The Matchbox car wobbles, slows, and tumbles right off.",
  [c('buyer', [-5.0, -3.4], 'point', ['shock', 'wobbles', 'laugh', 'tumbles'], prop=OLD), c('marketer', [-3.6, -2.6], 'surprised', ['nervous', 'slows', 'shock', 'tumbles'], face=-1, prop=HOT)],
  cam('mid', ['buyer', 'marketer'], 'orbitR', 15), [['wobbles', cam('close', 'buyer', 'push', 10)], ['tumbles', cam('close', 'marketer', 'in', -10)]],
  card={'big': 'MATCHBOX: TUMBLE', 'at': 'tumbles', 'color': 'slate'}, level=1)
b('esc2', BIGSTORE, "The Hot Wheels car shoots down the track so fast it nearly flies.",
  [c('buyer', [-1.2, -0.2], 'point', ['shock', 'fast', 'excited', 'flies'], prop=HOT), c('kid', [0.6, -0.4], 'cheer', ['present', 'fast', 'dance', 'flies'], prop=HOT, face=-1)],
  cam('mid', ['buyer', 'kid'], 'in', 10), [['fast', cam('close', 'buyer', 'push', 10)], ['flies', cam('close', 'kid', 'in', -10)]],
  card={'big': 'IT NEARLY FLEW!', 'at': 'flies', 'color': 'berry'}, fx='shake', level=2)
b('payoff', MATB2, "The buyer says: I'll take fifty million. Mattel's own experts had guessed five million. Oops.",
  [c('buyer', [-5.0, -3.4], 'count', ['cheer', 'fifty', 'smug', 'Oops'], prop='money'), c('marketer', [-3.6, -2.6], 'cry', ['facepalm', 'five', 'fall', 'Oops'], face=-1)],
  cam('mid', ['buyer', 'marketer'], 'in', 15), [['fifty', cam('close', 'buyer', 'push', 10)], ['Oops', cam('close', 'marketer', 'push', -10)]],
  card={'big': '10x MORE', 'sub': 'THAN THE EXPERTS GUESSED', 'at': 'five', 'color': 'lemon'}, fx='shake', level=3)
outro(MATB2, [c('buyer', [-5.0, -3.4], 'cheer', prop='money'), c('marketer', [-3.6, -2.6], 'cry', face=-1)], ['buyer', 'marketer'])
make('2027-01-10-t2', {'highlight': ['fifty', 'million', 'five', 'Hot', 'Wheels', 'Matchbox', 'tumbles', 'flies'], 'caps': CAPS})

# ---------------- T3: Matchbox and the spiders
b('hook', SCHOOL, "Matchbox cars exist because of spiders. Maybe.",
  [c('odell', [0.25, -4.5], 'think', ['shock', 'spiders', 'shrug', 'Maybe'], prop='matchbox')],
  cam('mid', 'odell', 'in', 0), [['spiders', cam('close', 'odell', 'push', 10)], ['Maybe', cam('mid', 'odell', 'out', 0)]],
  card={'big': 'SPIDERS?!', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', WORK, "Engineer Jack Odell builds tiny metal toys. His company, Lesney, is named after Leslie and Rodney Smith. No relation.",
  [c('odell', [-1.0, -0.4], 'present', ['proud', 'toys', 'point', 'Lesney'], prop=OLD), c('smith', [1.0, -0.4], 'shrug', ['wave', 'Rodney', 'laugh', 'relation'], face=-1, enter=[6, -0.4])],
  cam('mid', ['odell', 'smith'], 'in', 10, focus='odell'), [['toys', cam('close', 'odell', 'push', 0)], ['relation', cam('close', 'smith', 'in', -10)]],
  card={'big': 'LES + NEY', 'sub': 'LESLIE + RODNEY', 'at': 'Lesney', 'color': 'sky'})
b('mock', SCHOOL, "One famous story says his daughter's school only allowed toys small enough to fit inside a matchbox.",
  [c('odell', [0.25, -4.5], 'think', ['point', 'daughter', 'shrug', 'matchbox'], prop='matchbox')],
  cam('wide', 'board', 'in', 0, h=2.2), [['school', cam('mid', 'odell', 'push', 10)], ['matchbox', cam('close', 'odell', 'in', 0)]],
  card={'big': 'FITS A MATCHBOX', 'at': 'matchbox', 'color': 'sky'}, level=1)
b('esc1', WORK, "But Odell told it differently. His daughter kept spiders in matchboxes to scare her classmates, so he built her a toy instead.",
  [c('odell', [-1.0, -0.4], 'laugh', ['present', 'spiders', 'scared', 'scare', 'proud', 'toy'], prop='matchbox:' + BLUE)],
  cam('mid', 'odell', 'orbitL', 15), [['spiders', cam('close', 'odell', 'push', 0)], ['toy', cam('mid', 'odell', 'out', 10)]],
  card={'big': 'SPIDERS!', 'at': 'spiders', 'color': 'berry'}, fx='shrug', level=2)
b('esc2', SHOP, "Either way, his tiny road roller fit inside a matchbox, and kids everywhere started collecting them.",
  [c('kid', [-1.2, -0.2], 'excited', ['cheer', 'roller', 'point', 'collecting'], prop=OLD), c('buyer', [0.6, -0.4], 'cheer', ['clap', 'collecting'], prop='money', face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['roller', cam('close', 'kid', 'push', 10)], ['collecting', cam('close', 'buyer', 'in', -10)]],
  card={'big': '75 MODELS', 'sub': 'GOTTA COLLECT THEM ALL', 'at': 'collecting', 'color': 'mint'}, level=2)
b('payoff', NEWS, "Today Matchbox belongs to Mattel, the maker of its old rival, Hot Wheels.",
  [c('anchor', [-1.0, 0.0], 'present', ['think', 'belongs', 'point', 'rival']), c('buyer', [1.0, 0.0], 'laugh', ['shrug', 'rival'], face=-1, prop=HOT)],
  cam('mid', ['anchor', 'buyer'], 'in', 10), [['belongs', cam('close', 'anchor', 'push', 10)], ['rival', cam('close', 'buyer', 'in', -10)]],
  card={'big': 'NOW OWNED BY', 'sub': 'ITS OLD RIVAL', 'at': 'Today', 'color': 'lemon'}, fx='shake', level=3)
outro(NEWS, [c('anchor', [-1.0, 0.0], 'wave'), c('buyer', [1.0, 0.0], 'cheer', face=-1, prop=HOT)], ['anchor', 'buyer'])
make('2027-01-10-t3', {'highlight': ['spiders', 'Matchbox', 'Lesney', 'Mattel', 'Hot', 'Wheels', 'rival'], 'caps': CAPS})
