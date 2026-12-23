# Generator for the 3 teaser Shorts of the 2027-01-10 Hot Wheels vs Matchbox long video (vertical, cine). Made 2026-12-23 as stock (Vorrat).
# python3 stories/2027-01-10_hotwheels_matchbox_teasers_build.py <jobs root>   -> <root>/2027-01-10-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_hw_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-10_hotwheels_matchbox_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'hotwheels_' + name, 'length': 'teaser', 'teaser_for': '2027-01-10_1_hot_wheels_vs_matchbox',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['nineteen sixty-eight', '1968'], ['nineteen ninety-seven', '1997'], ['fifty million', '50 million'], ['five million', '5 million'], ['nineteen forty-seven', '1947']]
B.clear()
# ---------------- T1: the marketing team said no, the store test
b('hook', BIGSTORE, "Two toy cars raced. One tumbled. One nearly flew.",
  [c('buyer', [-1.2, -0.2], 'point', ['shock', 'tumbled', 'excited', 'flew'], prop=OLD), c('kid', [0.6, -0.4], 'cheer', ['present', 'tumbled', 'dance', 'flew'], prop=HOT, face=-1)],
  cam('mid', ['buyer', 'kid'], 'in', 10), [['tumbled', cam('close', 'buyer', 'push', 10)], ['flew', cam('close', 'kid', 'in', -10)]],
  card={'big': 'ONE FLEW!', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', MATB, "Before that, Mattel's own marketing team said: forget toy cars. Matchbox already sells millions. You are late by a whole generation.",
  [c('marketer', [-5.0, -3.4], 'smug', ['laugh', 'forget', 'count', 'millions', 'cross', 'late'], prop='sign:TOO LATE'), c('elliot', [-2.0, -1.8], 'sad', ['nervous', 'millions', 'facepalm', 'late'], face=-1, enter=[0, -1.0])],
  cam('mid', ['marketer', 'elliot'], 'in', 15, focus='marketer'), [['forget', cam('close', 'marketer', 'push', 10)], ['late', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'TOO LATE!', 'at': 'late', 'color': 'berry'}, fx='shake')
b('esc1', GAR, "But boss Elliot Handler hired real car designers. They built wild, shiny cars with fat, slippery wheels.",
  [c('bradley', [-1.4, -0.4], 'present', ['type', 'designers', 'point', 'shiny', 'cheer', 'slippery'], prop=HOT, enter=[-6, -0.4]), c('elliot', [0.8, -0.4], 'clap', ['wave', 'wild'], face=-1, enter=[6, -0.4])],
  cam('mid', ['bradley', 'elliot'], 'in', 10), [['shiny', cam('close', 'bradley', 'push', 10)], ['slippery', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'WILD + FAST', 'at': 'wild', 'color': 'lemon'}, level=1)
b('esc2', MATB2, "A buyer from a giant store chain tested a Matchbox car against a Hot Wheels car. Same track. Same push. The Hot Wheels car won by miles.",
  [c('buyer', [-5.0, -3.4], 'shock', ['point', 'Matchbox', 'surprised', 'miles'], prop=OLD), c('elliot', [-3.6, -2.6], 'cheer', ['present', 'Hot', 'dance', 'miles'], prop=HOT, face=-1)],
  cam('mid', ['buyer', 'elliot'], 'in', 10), [['Matchbox', cam('close', 'buyer', 'push', 10)], ['miles', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'HOT WHEELS WINS', 'at': 'miles', 'color': 'mint'}, level=2)
b('esc3', MATB2, "He ordered fifty million cars. The marketing team had guessed five million.",
  [c('buyer', [-5.0, -3.4], 'count', ['cheer', 'fifty', 'present', 'five'], prop='cheque:50 MILLION'), c('marketer', [-3.6, -2.6], 'shock', ['fall', 'five'], face=-1, enter=[0, -1.0])],
  cam('mid', ['buyer', 'marketer'], 'in', 10), [['fifty', cam('close', 'buyer', 'push', 10)], ['five', cam('close', 'marketer', 'in', -10)]],
  card={'big': '50 MILLION', 'sub': 'VS 5 MILLION GUESSED', 'at': 'fifty', 'color': 'lemon'}, level=3, fx='flash')
b('payoff', MATB2, "So the only thing that was too late? Their guess.",
  [c('marketer', [-3.6, -2.6], 'cry', ['facepalm', 'guess'], prop='sign:TOO LATE', face=-1), c('elliot', [-5.0, -3.4], 'smug', ['wink', 'guess', 'present'], prop=HOT)],
  cam('mid', ['marketer', 'elliot'], 'in', 10, focus='marketer'), [['late', cam('close', 'marketer', 'push', 10)], ['guess', cam('close', 'elliot', 'in', 10)]],
  card={'big': 'TOO LATE: THEIR GUESS', 'at': 'guess', 'color': 'mint'}, fx='shake')
outro(MATB2, [c('elliot', [-2.2, -1.8], 'cheer', prop=HOT, face=-1), c('buyer', [-5.0, -3.4], 'wave', prop='money'), c('marketer', [-3.6, -2.6], 'facepalm', face=-1)], ['elliot', 'buyer', 'marketer'])
make('2027-01-10-t1', {'highlight': ['Mattel', 'forget', 'late', 'Hot', 'Wheels', 'fifty', 'million', 'tumbled', 'flew', 'guess'], 'caps': CAPS})

# ---------------- T2: the twist, Matchbox ends up owned by its rival
b('hook', FACT, "The biggest toy car brand in the world got bought by its rival.",
  [c('odell', [-1.2, 0.0], 'present', ['sad', 'bought'], prop=OLD), c('elliot', [1.2, 0.0], 'smug', ['present', 'rival'], prop=HOT, face=-1)],
  cam('mid', ['odell', 'elliot'], 'in', 10), [['bought', cam('close', 'odell', 'push', 0)], ['rival', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'MATCHBOX', 'sub': 'BOUGHT BY ITS RIVAL', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', SHOP, "Matchbox cars were tiny, perfect copies of real cars. Kids in America even said Matchbox for any toy car.",
  [c('kid', [-1.2, -0.2], 'point', ['cheer', 'tiny', 'wave', 'Matchbox'], prop=OLD), c('buyer', [0.6, -0.4], 'laugh', ['thumbs', 'any'], face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['tiny', cam('close', 'kid', 'push', 10)]],
  card={'big': '#1 IN THE WORLD', 'at': 0, 'color': 'sky'})
b('esc1', PLAY, "Then, in nineteen sixty-eight, Hot Wheels showed up with wide, slick wheels. Kids raced the two. Hot Wheels won. Every. Single. Time.",
  [c('kid', [-1.4, -1.0], 'cheer', ['dance', 'Hot', 'jump', 'Time'], prop=HOT), c('lexec', [0.6, -1.0], 'sad', ['facepalm', 'won', 'cry', 'Time'], prop=OLD, face=-1)],
  cam('mid', ['kid', 'lexec'], 'orbitL', 10), [['won', cam('close', 'kid', 'push', 10)], ['Time', cam('close', 'lexec', 'in', -10)]],
  card={'big': 'EVERY TIME', 'at': 'Every', 'color': 'mint'}, level=1)
b('esc2', FACT, "Matchbox rushed out new fast wheels. But its old molds were made for old, thin wheels. So the new ones had to be squeezed on.",
  [c('odell', [-1.4, 0.0], 'facepalm', ['angry', 'rushed', 'present', 'molds', 'shrug', 'squeezed'], prop=OLD), c('engineer', [0.8, 0.0], 'nervous', ['type', 'squeezed'], prop='tablet', face=-1)],
  cam('mid', ['odell', 'engineer'], 'orbitR', 10), [['molds', cam('close', 'odell', 'push', 10)], ['squeezed', cam('close', 'engineer', 'in', -10)]],
  card={'big': 'WHEELS DON\'T FIT', 'at': 'squeezed', 'color': 'berry'}, level=2, fx='shake')
b('esc3', LESB3, "Making toys in England got too expensive. In the early nineteen eighties, Lesney went bankrupt.",
  [c('lboss', [-5.0, -3.4], 'cry', ['facepalm', 'expensive', 'fall', 'bankrupt'], prop='paper'), c('lexec', [-3.6, -2.6], 'sad', ['cry', 'bankrupt'], face=-1)],
  cam('mid', ['lboss', 'lexec'], 'in', 15), [['expensive', cam('close', 'lboss', 'push', 10)], ['bankrupt', cam('wide', ['lboss', 'lexec'], 'out', 0)]],
  card={'big': 'BANKRUPT', 'sub': 'EARLY 1980s', 'at': 'bankrupt', 'color': 'berry'}, level=3, fx='shake')
b('payoff', NEWS, "Then, in nineteen ninety-seven, Mattel, the maker of Hot Wheels, bought Matchbox. The brand that ruled now belongs to the company that knocked it down.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'Mattel', 'shock', 'bought'], prop='mic', face=-1), c('elliot', [-1.6, -0.6], 'smug', ['proud', 'maker', 'dance', 'down'], prop=HOT, enter=[-6, -0.6])],
  cam('mid', ['anchor', 'elliot'], 'in', 10, focus='anchor'), [['bought', cam('close', 'elliot', 'push', 10)], ['down', cam('close', 'elliot', 'in', 10)]],
  card={'big': '1997', 'sub': 'MATTEL BUYS MATCHBOX', 'at': 'ninety-seven', 'color': 'lemon'}, fx='flash')
outro(NEWS, [c('anchor', [0.7, -0.5], 'wave', face=-1), c('elliot', [-1.6, -0.6], 'cheer', prop=HOT)], ['anchor', 'elliot'])
make('2027-01-10-t2', {'highlight': ['Matchbox', 'rival', 'Hot', 'Wheels', 'bankrupt', 'bought', 'knocked', 'squeezed', 'Time'], 'caps': CAPS})

# ---------------- T3: side story, Matchbox is named after spiders (published the next day)
b('hook', WORK, "A famous toy company got its name because of spiders.",
  [c('odell', [-1.0, -0.4], 'scared', ['present', 'spiders'], prop='matchbox:' + BLUE)],
  cam('mid', 'odell', 'in', 10), [['spiders', cam('close', 'odell', 'push', 0)]],
  card={'big': 'SPIDERS?!', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', WORK, "Jack Odell was an engineer who built metal toys in London. He had a little daughter who went to school.",
  [c('odell', [-1.0, -0.4], 'type', ['proud', 'engineer', 'point', 'school'], prop='toycar:#e0b020')],
  cam('mid', 'odell', 'orbitL', 10), [['engineer', cam('close', 'odell', 'push', 0)]],
  card={'big': 'JACK ODELL', 'sub': 'ENGINEER, LONDON', 'at': 'Jack', 'color': 'mint'})
b('mock', SCHOOL, "A popular story says her school only allowed toys small enough to fit inside a matchbox.",
  [c('odell', [0.25, -4.5], 'think', ['point', 'school', 'shrug', 'matchbox'], prop='matchbox', enter=[-6, -4.5])],
  cam('wide', 'board', 'in', 0, h=2.2), [['school', cam('mid', 'odell', 'push', 10)], ['matchbox', cam('close', 'odell', 'in', 0)]],
  card={'big': 'FITS A MATCHBOX', 'at': 'matchbox', 'color': 'sky'})
b('esc1', WORK, "But Odell told it differently. He said his daughter kept spiders in matchboxes to scare her classmates.",
  [c('odell', [-1.0, -0.4], 'laugh', ['present', 'spiders', 'scared', 'scare'], prop='matchbox:' + BLUE)],
  cam('mid', 'odell', 'orbitL', 15), [['spiders', cam('close', 'odell', 'push', 0)]],
  card={'big': 'SPIDERS IN BOXES', 'at': 'spiders', 'color': 'berry'}, level=1, fx='shake')
b('esc2', WORK, "So he built her a toy road roller, so small it fit inside a matchbox. Now she had something better to bring.",
  [c('odell', [-1.0, -0.4], 'present', ['type', 'built', 'wink', 'small', 'cheer', 'bring'], prop='matchbox:' + ORG)],
  cam('mid', 'odell', 'in', 10), [['small', cam('close', 'odell', 'push', 10)], ['bring', cam('wide', 'odell', 'out', 10)]],
  card={'big': 'TINY ROAD ROLLER', 'at': 'small', 'color': 'lemon'}, level=2)
b('esc3', SHOP, "Her classmates wanted one too. Then millions of kids all over the world did. And Matchbox cars were born.",
  [c('kid', [-1.2, -0.2], 'excited', ['cheer', 'classmates', 'dance', 'millions'], prop=OLD), c('buyer', [0.6, -0.4], 'clap', ['wave', 'millions'], prop='matchbox:' + BLUE, face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['classmates', cam('close', 'kid', 'push', 10)], ['millions', cam('wide', ['kid', 'buyer'], 'crane', 0)]],
  card={'big': 'MILLIONS OF KIDS', 'at': 'millions', 'color': 'mint'}, level=3, fx='flash')
b('payoff', WORK, "The spider prank stopped. The toys never did.",
  [c('odell', [-1.0, -0.4], 'proud', ['wink', 'stopped', 'cheer', 'never'], prop='matchbox:' + BLUE)],
  cam('mid', 'odell', 'in', 10), [['toys', cam('close', 'odell', 'push', 0)]],
  card={'big': 'PRANK STOPPED', 'sub': 'TOYS NEVER DID', 'at': 'stopped', 'color': 'lemon'}, fx='flash')
outro(WORK, [c('odell', [-1.0, -0.4], 'wave', prop='matchbox:' + BLUE)], ['odell'])
make('2027-01-11-t3', {'highlight': ['spiders', 'matchbox', 'Matchbox', 'toy', 'school', 'millions', 'stopped'], 'caps': CAPS})
