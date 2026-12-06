# Generator for the 3 teaser Shorts of the 2026-12-06 Monopoly long video (vertical, cine).
# python3 stories/2026-12-06_monopoly_teasers_build.py <jobs root>   -> <root>/2026-12-06-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_monopoly_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-06_monopoly_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    for x in B:
        if x['loc']['type'] == 'living':
            fixcam(x['cam'])
            for _, cm in x.get('cams', []): fixcam(cm)
    s = {'style': 'cine', 'slug': 'monopoly_' + name, 'length': 'teaser', 'teaser_for': '2026-12-06_1_monopoly_52_errors',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['fifty-two', '52'], ['nineteen thirty-four', '1934'], ['nineteen-oh-four', '1904'], ['five hundred dollars', '$500'],
        ['five thousand', '5,000'], ['nineteen seventy-three', '1973'], ['ten years', '10 YEARS']]
B.clear()
# ---------------- T1: hook + the rejection
b('hook', PARKER, "A toy company said Monopoly had fifty-two big mistakes.",
  [c('parker', [-5.0, -3.4], 'laugh', ['smug', 'mistakes'], prop='sign:52 ERRORS')],
  cam('close', 'parker', 'in', 20), [['big', cam('mid', 'parker', 'orbitR', -10)]],
  card={'big': '52 MISTAKES', 'sub': 'SAID THE EXPERTS', 'at': 0, 'color': 'berry'})
b('setup', DARROW_HOME_N, "Charles Darrow had lost his job. So he made the game by hand, at home.",
  [c('darrow', [-0.6, -2.8], 'write', ['present', 'hand'], prop='gamebox')],
  cam('mid', 'darrow', 'in', -25), [['hand', cam('close', 'darrow', 'push', -30)]],
  card={'big': 'HANDMADE', 'sub': 'AT HIS KITCHEN TABLE', 'at': 'hand', 'color': 'mint'})
b('mock', PARKER, "In nineteen thirty-four, Parker Brothers tried it and said no. Too long. Too complicated.",
  [c('parker', [-5.0, -3.4], 'bored', ['cross', 'no', 'laugh', 'complicated']), c('tester', [-3.6, -2.6], 'sleep', ['laugh', 'complicated'], face=-1)],
  cam('mid', ['parker', 'tester'], 'in', 25, focus='parker'), [['no', cam('close', 'parker', 'push', 10)], ['complicated', cam('close', 'tester', 'in', -10)]],
  card={'big': 'NO!', 'sub': '"TOO LONG TO PLAY"', 'at': 'no', 'color': 'berry'}, fx='shake')
b('mock', PARKER, "The famous story says they counted fifty-two fundamental errors.",
  [c('parker', [-5.0, -3.4], 'point', ['laugh', 'errors'], prop='sign:52 ERRORS')],
  cam('close', 'parker', 'in', 15),
  card={'big': '52 ERRORS', 'sub': 'FUNDAMENTAL ONES!', 'at': 'fifty', 'color': 'berry'})
b('esc1', FACTORY, "So Charles printed five thousand copies himself. And Philadelphia stores kept ordering more.",
  [c('darrow', [-1.4, 0.0], 'determined', ['cheer', 'five', 'count', 'stores'], prop='gamebox'), c('worker', [1.2, 0.2], 'present', face=-1, prop='gamebox')],
  cam('wide', ['darrow', 'worker'], 'crane', 10), [['five', cam('close', 'darrow', 'push', 10)]],
  card={'big': '5,000 COPIES', 'sub': 'NO COMPANY NEEDED', 'at': 'five', 'color': 'lemon'}, level=1)
b('esc2', PARKER, "But here's the crazy part. A few months later, Parker Brothers called back. And bought it.",
  [c('parker', [-5.0, -3.4], 'phone', ['nervous', 'called', 'embarrassed', 'bought'], prop='phone')],
  cam('mid', 'parker', 'orbitL', 15), [['bought', cam('close', 'parker', 'push', 0)]],
  card={'big': 'SOLD!', 'sub': 'TO THE SAME COMPANY', 'at': 'bought', 'color': 'mint'}, level=2, fx='shake')
b('payoff', LOT, "Hundreds of millions of copies later, all fifty-two big mistakes are still in the box.",
  [c('parker', [-1.0, 0.0], 'count', ['facepalm', 'mistakes'], prop='money'), c('kid', [1.0, 0.0], 'excited', ['dance', 'box'], prop='gamebox', face=-1)],
  cam('wide', ['parker', 'kid'], 'in', 0), [['mistakes', cam('close', 'parker', 'push', 10)]],
  card={'big': 'STILL 52', 'sub': 'AND STILL A HIT', 'at': 'fifty', 'color': 'lemon'}, level=3)
outro(LOT, [c('parker', [-1.0, 0.0], 'facepalm'), c('kid', [1.0, 0.0], 'wave', prop='gamebox', face=-1)], ['parker', 'kid'])
make('2026-12-06-t1', {'highlight': ['fifty-two', 'mistakes', 'no', 'errors', 'five', 'thousand', 'bought', 'still'], 'caps': CAPS})

# ---------------- T2: the craziest twist ($500)
b('hook', LIZ_HOME, "The real inventor of Monopoly got just five hundred dollars.",
  [c('lizzie', [-0.6, -2.8], 'present', ['shock', 'five'], prop='cheque:$500')],
  cam('close', 'lizzie', 'in', -25), [['five', cam('mid', 'lizzie', 'orbitL', -30)]],
  card={'big': '$500', 'sub': 'FOR INVENTING MONOPOLY', 'at': 0, 'color': 'lemon'})
b('setup', PATENT, "Her name was Lizzie Magie. In nineteen-oh-four, she patented The Landlord's Game. Buy land. Collect rent.",
  [c('lizzie', [-1.6, 1.4], 'proud', ['present', 'patented', 'count', 'rent'], prop='paper')],
  cam('mid', 'lizzie', 'in', 10), [['patented', cam('close', 'lizzie', 'push', 15)]],
  card={'big': 'PATENT 1904', 'sub': "THE LANDLORD'S GAME", 'at': 'nineteen', 'color': 'mint'})
b('setup', CLASS, "She made it to show how unfair greedy landlords were.",
  [c('lizzie', [-1.2, -1.0], 'angry', ['point', 'greedy']), c('landlord', [1.2, -1.0], 'smug', ['laugh', 'greedy'], prop='money', face=-1)],
  cam('mid', ['lizzie', 'landlord'], 'in', 0, focus='lizzie'), [['greedy', cam('close', 'landlord', 'push', -10)]])
b('mock', DARROW_HOME, "Thirty years later, Charles Darrow learned a homemade copy from friends, called it Monopoly, and sold it as his own idea.",
  [c('darrow', [-0.6, -2.8], 'smug', ['present', 'Monopoly', 'wink', 'own'], prop='gamebox')],
  cam('mid', 'darrow', 'in', -25), [['Monopoly', cam('close', 'darrow', 'push', -30)]],
  card={'big': 'MONOPOLY', 'sub': '"MY IDEA!"', 'at': 'Monopoly', 'color': 'berry'})
b('esc1', FARM, "Parker Brothers bought it, and Charles became a millionaire.",
  [c('darrow', [-1.2, 0.6], 'cheer', ['count', 'millionaire'], prop='money')],
  cam('mid', 'darrow', 'crane', -10), [['millionaire', cam('close', 'darrow', 'push', 0)]],
  card={'big': 'MILLIONAIRE', 'sub': 'FROM ONE GAME', 'at': 'millionaire', 'color': 'mint'}, level=1)
b('esc2', LIZ_HOME, "Then they bought Lizzie's patent too. Her price? Five hundred dollars.",
  [c('lizzie', [-0.6, -2.8], 'confused', ['sad', 'price', 'facepalm', 'dollars'], prop='cheque:$500'), c('lawyer', [0.7, -3.7], 'smug', ['present', 'bought'], prop='contract', face=-1)],
  cam('mid', ['lizzie', 'lawyer'], 'in', -25, focus='lizzie'), [['price', cam('close', 'lizzie', 'push', -30)]],
  card={'big': '$500', 'sub': 'FOR THE ORIGINAL', 'at': 'Five', 'color': 'berry'}, level=2, fx='shake')
b('payoff', MUSEUM, "So her game about why greed is bad became the world's favorite game about being greedy. For five hundred dollars.",
  [c('lizzie', [-1.2, 0.6], 'facepalm', ['shrug', 'greedy', 'laugh', 'dollars']), c('tourist', [1.2, 0.6], 'laugh', ['clap', 'dollars'], face=-1)],
  cam('wide', ['lizzie', 'tourist'], 'in', 0), [['greedy', cam('close', 'lizzie', 'push', 10)]],
  card={'big': 'GREED WINS', 'sub': 'OOPS', 'at': 'favorite', 'color': 'lemon'}, level=3)
outro(MUSEUM, [c('lizzie', [-1.2, 0.6], 'wave'), c('tourist', [1.2, 0.6], 'wave', face=-1)], ['lizzie', 'tourist'])
make('2026-12-06-t2', {'highlight': ['five', 'hundred', 'Lizzie', 'patented', 'greedy', 'Monopoly', 'millionaire'], 'caps': CAPS})

# ---------------- T3: side story – the professor who found Lizzie
b('hook', COURT, "A professor battled Monopoly in court for about ten years.",
  [c('anspach', [-1.6, 1.4], 'determined', ['slam', 'court'], face=1), c('lawyer', [1.6, 1.4], 'angry', face=-1, prop='briefcase')],
  cam('close', 'anspach', 'in', 10), [['court', cam('mid', ['anspach', 'lawyer'], 'orbitR', 10, focus='anspach')]],
  card={'big': '~10 YEARS', 'sub': 'IN COURT. OVER A BOARD GAME.', 'at': 0, 'color': 'berry'})
b('setup', CAMPUS, "In nineteen seventy-three, Ralph Anspach made a game called Anti-Monopoly. You win by breaking monopolies up.",
  [c('anspach', [-1.2, -1.0], 'present', ['proud', 'Anti', 'cheer', 'breaking'], prop='gamebox:#ffd23f')],
  cam('mid', 'anspach', 'in', 15), [['Anti', cam('close', 'anspach', 'push', 0)]],
  card={'big': 'ANTI-MONOPOLY', 'sub': '1973', 'at': 'Anti', 'color': 'mint'})
b('mock', COURT, "The company that owned Monopoly sued him. Monopoly is our name, and our game!",
  [c('lawyer', [1.6, 1.4], 'angry', ['slam', 'our'], prop='briefcase', face=-1), c('anspach', [-1.6, 1.4], 'shock', face=1)],
  cam('mid', ['lawyer', 'anspach'], 'in', -10, focus='lawyer'), [['our', cam('close', 'lawyer', 'push', -10)]],
  card={'big': 'SUED!', 'sub': '"OUR GAME!"', 'at': 'sued', 'color': 'berry'}, fx='shake')
b('esc1', CAMPUS, "So Ralph dug through old letters and old boards. And he found a patent from nineteen-oh-four.",
  [c('anspach', [-1.2, -1.0], 'think', ['suspicious', 'letters', 'shock', 'found'], prop='paper')],
  cam('close', 'anspach', 'in', -10), [['found', cam('mid', 'anspach', 'orbitR', 15)]],
  card={'big': 'FOUND IT!', 'sub': 'A 1904 PATENT', 'at': 'found', 'color': 'lemon'}, level=1)
b('esc2', LIZ_HOME, "By a woman named Lizzie Magie. Her Landlord's Game had the same idea, thirty years earlier.",
  [c('lizzie', [-0.6, -2.8], 'proud', ['present', 'Landlord'], prop='gamebox:#2fd6a3')],
  cam('mid', 'lizzie', 'in', -25), [['Landlord', cam('close', 'lizzie', 'push', -30)]],
  card={'big': 'LIZZIE MAGIE', 'sub': '30 YEARS EARLIER', 'at': 'Lizzie', 'color': 'mint'}, level=2)
b('payoff', COURT, "Ralph won. The court said Monopoly was not one man's invention. And ten years in court? Still shorter than one game of Monopoly.",
  [c('anspach', [-1.6, 1.4], 'cheer', ['dance', 'won', 'wink', 'shorter']), c('lawyer', [1.6, 1.4], 'shock', ['facepalm', 'won', 'sleep', 'shorter'], face=-1)],
  cam('mid', ['anspach', 'lawyer'], 'orbitR', 10, focus='anspach'), [['won', cam('close', 'anspach', 'push', 10)], ['shorter', cam('close', 'lawyer', 'in', -10)]],
  card={'big': 'RALPH WINS', 'sub': 'NOT ONE MAN\'S INVENTION', 'at': 'won', 'color': 'lemon'}, level=3)
outro(COURT, [c('anspach', [-1.6, 1.4], 'wave'), c('lawyer', [1.6, 1.4], 'facepalm', face=-1)], ['anspach', 'lawyer'])
make('2026-12-06-t3', {'highlight': ['court', 'ten', 'Anti-Monopoly', 'sued', 'patent', 'Lizzie', 'won', 'shorter'], 'caps': CAPS})
