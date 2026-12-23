# Generator for the 3 teaser Shorts of the 2027-01-13 Mars vs Hershey long video (vertical, cine).
# python3 stories/2027-01-13_mars_hershey_teasers_build.py <jobs root>   -> <root>/2027-01-13-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_mh_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-13_mars_hershey_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on, **kw):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0), **kw)
def make(name, extra):
    s = {'style': 'cine', 'slug': 'mars_hershey_' + name, 'length': 'teaser', 'teaser_for': '2027-01-13_1_mars_hershey_et_no_yes',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
CAPS = [['nineteen eighty-two', '1982'], ['nineteen forty', '1940'], ['nineteen thirty', '1930'], ['nineteen twenty-three', '1923'], ['twenty percent', '20%'], ['two weeks', '2 weeks']]
B.clear()

# ---------------- T1: Mars said no to E.T.
b('hook', MARSB, "A candy company said no to E.T. Big mistake.",
  [c('marsboss', [-5.0, -3.4], 'smug', ['cross', 'no', 'facepalm', 'mistake'], prop=MM), c('dowd', [-3.9, -2.8], 'cheer', ['wink', 'mistake'], face=-1, prop=RP)],
  cam('mid', ['marsboss', 'dowd'], 'in', 20), [['mistake', cam('close', 'marsboss', 'push', 15)]],
  card={'big': 'NO TO E.T.', 'sub': 'BIG MISTAKE', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', FILM2, "In nineteen eighty-two, a movie crew needs candy for a boy to lure a shy alien. The script says M&M's.",
  [c('producer', [-0.8, 0.2], 'present', ['pitch', 'boy', 'point', 'M'], prop=MM), c('director', [1.0, 0.2], 'cross', ['think', 'M'], face=-1, prop='clapper')],
  cam('mid', ['producer', 'director'], 'in', 10), [['boy', cam('close', 'producer', 'push', 0)], ['M', cam('close', 'director', 'push', -10)]],
  card={'big': 'THE SCRIPT SAYS M&M\'S', 'at': 'script', 'color': 'lemon'})
b('mock', MARSB, "So they ask Mars. Mars wants to read the script first, but the filmmakers keep it secret. In the end, Mars doesn't say yes.",
  [c('marsboss', [-5.0, -3.4], 'cross', ['shrug', 'script', 'laugh', 'yes'], prop=MM), c('producer', [-3.9, -2.8], 'sad', ['facepalm', 'secret', 'shock', 'yes'], face=-1, prop='paper')],
  cam('mid', ['marsboss', 'producer'], 'in', 20), [['script', cam('close', 'marsboss', 'push', 15)], ['yes', cam('close', 'producer', 'push', -10)]],
  card={'big': 'MARS SAYS NO', 'at': 'yes', 'color': 'berry'}, fx='shake', level=1)
b('esc1', HERSHEYB, "Plan B is Reese's Pieces from Hershey. Hershey isn't sure, until it sees pictures from the film. Then it says yes.",
  [c('dowd', [-5.0, -3.4], 'confused', ['think', 'Reese', 'cheer', 'yes'], prop=RP), c('producer', [-3.9, -2.8], 'clap', ['cheer', 'yes'], face=-1, prop='paper')],
  cam('mid', ['dowd', 'producer'], 'in', 20), [['Reese', cam('close', 'dowd', 'push', 15)], ['yes', cam('wide', ['dowd', 'producer'], 'crane', 15)]],
  card={'big': 'HERSHEY SAYS YES', 'at': 'Plan', 'color': 'mint'}, level=1)
b('esc2', CHARTS, "E.T. is a hit. Within two weeks, Reese's Pieces sales jump. One magazine says they tripled.",
  [c('reporter', [-0.8, 0.2], 'talk', ['present', 'hit', 'excited', 'tripled'], prop=RP), c('dowd', [1.0, 0.2], 'cheer', ['dance', 'tripled'], face=-1, prop=RP, enter=[5, 0.2])],
  cam('mid', ['reporter', 'dowd'], 'in', 10), [['hit', cam('close', 'reporter', 'push', 0)], ['tripled', cam('wide', ['reporter', 'dowd'], 'crane', 0)]],
  card={'big': 'SALES TRIPLED', 'sub': 'IN ABOUT 2 WEEKS', 'at': 'tripled', 'color': 'mint'}, fx='shake', level=2)
b('payoff', MARSB, "Mars watched its rival's candy fly off the shelves. All because it turned down an alien.",
  [c('marsboss', [-5.0, -3.4], 'cry', ['facepalm', 'rival', 'sad', 'alien'], prop=MM), c('dowd', [-3.9, -2.8], 'laugh', ['cheer', 'shelves', 'wink', 'alien'], face=-1, prop=RP)],
  cam('mid', ['marsboss', 'dowd'], 'in', 20), [['rival', cam('close', 'dowd', 'push', -10)], ['alien', cam('close', 'marsboss', 'push', 15)]],
  card={'big': 'OOPS.', 'at': 'turned', 'color': 'berry'}, fx='shake', level=3)
outro(MARSB, [c('marsboss', [-5.0, -3.4], 'cry', prop=MM), c('dowd', [-3.9, -2.8], 'cheer', face=-1, prop=RP)], ['marsboss', 'dowd'])
make('2027-01-13-t1', {'highlight': ['no', 'yes', 'Mars', 'Hershey', 'E.T.', 'tripled', 'alien'], 'caps': CAPS})

# ---------------- T2: first M&M's were made with Hershey chocolate
b('hook', BOARDH, "The first M&M's were made with Hershey chocolate.",
  [c('bruce', [-5.0, -3.4], 'present', ['proud', 'Hershey'], prop=BAR), c('forrest', [-3.9, -2.8], 'smug', ['laugh', 'Hershey'], face=-1, prop=MM)],
  cam('mid', ['bruce', 'forrest'], 'in', 20), [['Hershey', cam('close', 'bruce', 'push', 15)]],
  card={'big': 'HERSHEY INSIDE', 'sub': 'THE FIRST M&M\'S', 'at': 0, 'color': 'mint'}, fx='shake')
b('setup', OFFICE2, "Forrest Mars wants a candy that doesn't melt. But around nineteen forty, sugar and chocolate are hard to buy.",
  [c('forrest', [-0.8, 0.4], 'think', ['present', 'melt', 'scared', 'buy'], prop=MM), c('clerk', [1.0, 0.4], 'shrug', ['sad', 'buy'], face=-1, prop='sign:NO SUGAR')],
  cam('mid', ['forrest', 'clerk'], 'in', 10), [['melt', cam('close', 'forrest', 'push', 0)], ['buy', cam('close', 'clerk', 'push', -10)]],
  card={'big': 'NOT ENOUGH CHOCOLATE', 'at': 'sugar', 'color': 'berry'})
b('mock', BOARDH, "So he teams up with Bruce Murrie, whose father runs Hershey. Hershey gives the chocolate and sugar. Bruce gets twenty percent.",
  [c('forrest', [-3.9, -2.8], 'pitch', ['present', 'Bruce', 'point', 'chocolate', 'cheer', 'twenty'], face=-1, prop=MM), c('bruce', [-5.0, -3.4], 'write', ['proud', 'Hershey', 'present', 'percent'], prop='contract')],
  cam('mid', ['bruce', 'forrest'], 'in', 20), [['Bruce', cam('close', 'bruce', 'push', 15)], ['twenty', cam('close', 'forrest', 'push', -10)]],
  card={'big': '80 / 20', 'sub': 'MARS 80 · MURRIE 20', 'at': 'twenty', 'color': 'lemon'}, level=1)
b('esc1', BOARDH, "The name? Mars and Murrie. M and M. Soon the candy is in soldiers' packs, because it doesn't melt.",
  [c('bruce', [-5.0, -3.4], 'cheer', ['present', 'Murrie', 'clap', 'packs'], prop=MM), c('forrest', [-3.9, -2.8], 'cheer', ['dance', 'M', 'thumbs', 'packs'], face=-1, prop=MM)],
  cam('mid', ['bruce', 'forrest'], 'orbitR', 20), [['Murrie', cam('close', 'bruce', 'push', 15)], ['packs', cam('wide', ['bruce', 'forrest'], 'crane', 15)]],
  card={'big': 'M + M', 'sub': 'MARS + MURRIE', 'at': 'name', 'color': 'berry'}, fx='shake', level=2)
b('esc2', OFFICE, "A few years later, Forrest buys Bruce's share. Now M&M's belongs to Mars alone.",
  [c('forrest', [-0.8, 0.4], 'smug', ['count', 'buys', 'cheer', 'alone'], prop='money'), c('bruce', [1.0, 0.4], 'sad', ['shrug', 'share', 'wave', 'alone'], face=-1, prop='cheque:20%')],
  cam('mid', ['forrest', 'bruce'], 'in', 10), [['buys', cam('close', 'forrest', 'push', 0)], ['alone', cam('close', 'bruce', 'push', -10)]],
  card={'big': 'MARS BUYS IT ALL', 'at': 'buys', 'color': 'mint'}, level=2)
b('payoff', SHOP, "Hershey helped M&M's get started. Forty years later, Mars helped Hershey's candy get famous.",
  [c('clerk', [-0.8, 0.4], 'present', ['think', 'helped', 'point', 'Mars', 'cheer', 'famous'], prop=BAR), c('kid', [1.0, 0.4], 'laugh', ['cheer', 'famous'], face=-1, prop=RP, enter=[5, 0.4])],
  cam('mid', ['clerk', 'kid'], 'in', 10), [['helped', cam('close', 'clerk', 'push', 0)], ['famous', cam('wide', ['clerk', 'kid'], 'crane', 0)]],
  card={'big': 'WHAT GOES AROUND...', 'at': 'Forty', 'color': 'lemon'}, level=3)
outro(SHOP, [c('clerk', [-0.8, 0.4], 'wave', prop=BAR), c('kid', [1.0, 0.4], 'cheer', face=-1, prop=RP)], ['clerk', 'kid'])
make('2027-01-13-t2', {'highlight': ['Hershey', 'M&M', 'Mars', 'Murrie', 'chocolate', 'famous'], 'caps': CAPS})

# ---------------- T3: Snickers is named after a horse
b('hook', FARM, "Snickers is named after a horse.",
  [c('frank', [-1.0, 0.6], 'present', ['proud', 'horse'], prop='sign:SNICKERS'), c('kid', [1.0, 0.6], 'laugh', ['cheer', 'horse'], face=-1, prop=BAR)],
  cam('mid', ['frank', 'kid'], 'in', 10), [['horse', cam('close', 'kid', 'push', -10)]],
  card={'big': 'NAMED AFTER A HORSE', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', OFFICE, "Frank Mars loves making candy bars. In nineteen twenty-three comes Milky Way. Chocolate outside, soft fluffy stuff inside.",
  [c('frank', [-0.8, 0.4], 'present', ['proud', 'Milky', 'point', 'inside'], prop=BAR), c('clerk', [1.0, 0.4], 'cheer', ['dance', 'inside'], face=-1, prop=BAR)],
  cam('mid', ['frank', 'clerk'], 'in', 10), [['Milky', cam('close', 'frank', 'push', 0)], ['inside', cam('mid', ['frank', 'clerk'], 'orbitL', 0)]],
  card={'big': 'MILKY WAY, 1923', 'at': 'Milky', 'color': 'mint'})
b('mock', FARM, "Then, in nineteen thirty, he makes another bar. And he names it after the family's favorite horse. Snickers.",
  [c('frank', [-1.0, 0.6], 'point', ['present', 'another', 'cheer', 'Snickers'], prop=BAR), c('kid', [1.0, 0.6], 'laugh', ['cheer', 'horse', 'dance', 'Snickers'], face=-1, prop='sign:SNICKERS')],
  cam('wide', ['frank', 'kid'], 'crane', 0), [['another', cam('mid', 'frank', 'in', 10)], ['Snickers', cam('mid', 'kid', 'in', -10)]],
  card={'big': 'SNICKERS, 1930', 'at': 'thirty', 'color': 'berry'}, fx='shake', level=1)
b('esc1', OFFICE2, "His son Forrest has other plans. After a big quarrel, he leaves for Europe. In England he makes a bar called Mars.",
  [c('forrest', [-0.8, 0.4], 'angry', ['point', 'quarrel', 'wave', 'Mars'], prop=BAR, move=[['Europe', [-4.0, 0.4]]]), c('frank', [1.0, 0.4], 'cross', ['facepalm', 'Mars'], face=-1)],
  cam('mid', ['forrest', 'frank'], 'in', 10), [['quarrel', cam('close', 'forrest', 'push', 0)], ['Mars', cam('close', 'frank', 'push', -10)]],
  card={'big': 'FATHER vs SON', 'at': 'quarrel', 'color': 'berry'}, level=2)
b('esc2', UKFAC, "Soon he adds little chocolate balls called Maltesers. Two candy makers, one family, two different countries.",
  [c('forrest', [-0.8, 0.4], 'present', ['proud', 'Maltesers', 'cheer', 'countries'], prop=MM), c('clerk', [1.0, 0.4], 'cheer', ['dance', 'countries'], face=-1, prop=MM)],
  cam('mid', ['forrest', 'clerk'], 'in', 10), [['Maltesers', cam('close', 'forrest', 'push', 0)], ['countries', cam('mid', ['forrest', 'clerk'], 'orbitR', 0)]],
  card={'big': 'MALTESERS', 'sub': 'ENGLAND, 1930s', 'at': 'Maltesers', 'color': 'mint'}, level=2)
b('payoff', FARM, "So next time you unwrap a Snickers, say thanks to the horse. It never got a cent.",
  [c('kid', [1.0, 0.6], 'present', ['laugh', 'unwrap', 'cheer', 'horse', 'wink', 'cent'], face=-1, prop=BAR), c('frank', [-1.0, 0.6], 'laugh', ['cheer', 'thanks', 'shrug', 'cent'], prop='sign:THANKS, HORSE')],
  cam('mid', ['frank', 'kid'], 'in', 10), [['unwrap', cam('close', 'kid', 'push', -10)], ['cent', cam('wide', ['frank', 'kid'], 'crane', 0)]],
  card={'big': 'THANK THE HORSE', 'at': 'thanks', 'color': 'lemon'}, fx='shake', level=3)
outro(FARM, [c('frank', [-1.0, 0.6], 'wave', prop='sign:SNICKERS'), c('kid', [1.0, 0.6], 'cheer', face=-1, prop=BAR)], ['frank', 'kid'])
make('2027-01-13-t3', {'highlight': ['Snickers', 'horse', 'Milky', 'Mars', 'Maltesers'], 'caps': CAPS})
