# Generator for the 3 teaser Shorts of the 2026-12-30 LEGO long video (vertical, cine).
# python3 stories/2026-12-30_lego_teasers_build.py <jobs root>
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_lego_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-30_lego_long_build.py')).read())
FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'lego_' + name, 'length': 'teaser', 'teaser_for': '2026-12-30_1_lego_plastic_never',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
CAPS = story['caps']
B.clear()
# ---------------- T1: "plastic will never replace wood"
b('hook', NEWS, "A journalist said plastic toys would never replace wooden ones.",
  [c('critic', [1.6, -0.6], 'smug', ['laugh', 'never'], prop='brick:wood', face=-1)],
  cam('mid', 'critic', 'in', 10), [['never', cam('close', 'critic', 'push', -10)]],
  card={'big': '"NEVER!"', 'at': 0, 'color': 'slate'}, fx='shake')
b('setup', LAB, "In nineteen forty-nine, a Danish wooden toy maker called LEGO made its first plastic bricks.",
  [c('god', [-1.2, -0.8], 'present', ['proud', 'plastic'], prop='brick', enter=[-6, -0.8]), c('ole', [1.2, -0.8], 'clap', ['present', 'bricks'], prop='brick:wood', face=-1)],
  cam('mid', ['god', 'ole'], 'in', 15, focus='god'), [['plastic', cam('close', 'god', 'push', 10)]],
  card={'big': '1949', 'sub': 'FIRST PLASTIC BRICKS', 'at': 'nineteen', 'color': 'lemon'})
b('mock', TOYSHOP_P, "Nobody wanted them. Parents trusted wood. Shops sent boxes of bricks straight back.",
  [c('buyer', [-1.2, -0.2], 'disgust', ['shrug', 'trusted'], prop='brick:wood'), c('clerk', [1.4, -0.2], 'angry', ['slam', 'back'], prop='brick', face=-1)],
  cam('mid', ['buyer', 'clerk'], 'in', 10, focus='buyer'), [['trusted', cam('close', 'buyer', 'push', 10)], ['back', cam('close', 'clerk', 'in', -10)]],
  card={'big': 'RETURNED', 'at': 'back', 'color': 'berry'})
b('esc1', LAB, "So in nineteen fifty-eight, they added little tubes inside each brick. Now the bricks went click, and held tight.",
  [c('worker', [1.2, -0.8], 'present', ['excited', 'click', 'cheer', 'tight'], prop='brick', face=-1, enter=[6, -0.8]), c('god', [-1.2, -0.8], 'type', ['proud', 'tight'], prop='brick:#ffd23f')],
  cam('mid', ['worker', 'god'], 'in', 10, focus='worker'), [['click', cam('close', 'worker', 'push', -10)]], level=1,
  card={'big': 'CLICK!', 'at': 'click', 'color': 'mint'}, fx='flash')
b('esc2', FACTORY_W, "Two years later, a fire burned their wooden toy warehouse. LEGO stopped making wooden toys. Forever.",
  [c('god', [-1.2, -0.2], 'shock', ['determined', 'stopped', 'slam', 'Forever'], prop='brick'), c('fireman', [1.6, 0.2], 'run', ['point', 'fire'], face=-1, enter=[6, 0.2], run=True)],
  cam('wide', ['god', 'fireman'], 'in', 10, focus='god'), [['stopped', cam('close', 'god', 'push', 10)]], level=2,
  card={'big': 'NO MORE WOOD', 'at': 'stopped', 'color': 'berry'}, fx='shake')
b('esc3', NEWS14, "In twenty fourteen, LEGO became the biggest toy company in the world.",
  [c('anchor', [-1.6, -0.6], 'talk', ['cheer', 'biggest'], prop='mic'), c('god', [1.6, -0.6], 'proud', ['present', 'world'], prop='brick', face=-1, enter=[6, -0.6])],
  cam('mid', ['anchor', 'god'], 'in', 10, focus='anchor'), [['biggest', cam('close', 'god', 'push', -10)]], level=3,
  card={'big': 'NUMBER ONE', 'at': 'biggest', 'color': 'lemon'}, fx='flash')
b('payoff', NEWS, "With plastic bricks. Never say never.",
  [c('critic', [1.6, -0.6], 'shock', ['facepalm', 'never'], prop='brick:wood', face=-1), c('god', [-1.6, -0.6], 'wink', ['present', 'never'], prop='brick', enter=[-6, -0.6])],
  cam('mid', ['critic', 'god'], 'in', 10, focus='critic'), [['never', cam('close', 'critic', 'push', -10)]],
  card={'big': 'NEVER SAY NEVER', 'at': 'Never', 'color': 'mint'}, fx='shake')
outro(NEWS, [c('god', [-1.6, -0.6], 'wave', prop='brick'), c('critic', [1.6, -0.6], 'facepalm', prop='brick:wood', face=-1)], ['god', 'critic'])
make('2026-12-30-t1', {'highlight': ['never', 'plastic', 'wooden', 'click', 'Forever', 'biggest', 'Never'], 'caps': CAPS})

# ---------------- T2: from almost bankrupt to number one
b('hook', BOARD, "LEGO was almost bankrupt. Ten years later, it was number one.",
  [c('kjeld', [-5.0, -3.4], 'scared', ['cry', 'bankrupt', 'shock', 'one'], prop='paper')],
  cam('mid', 'kjeld', 'in', 15), [['bankrupt', cam('close', 'kjeld', 'push', 10)]],
  card={'big': 'BROKE → #1', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', BOARD0, "By the late nineteen-nineties, many kids thought bricks were for little kids. So LEGO tried everything. Parks, clothes, video games, TV shows.",
  [c('kjeld', [-5.0, -3.4], 'pitch', ['count', 'Parks', 'dizzy', 'shows'], prop='tablet'), c('rival', [-3.6, -2.6], 'type', ['laugh', 'video'], prop='gamepad', face=-1, enter=[0, -1.0])],
  cam('mid', ['kjeld', 'rival'], 'in', 20, focus='kjeld'), [['Parks', cam('close', 'kjeld', 'push', 10)]],
  card={'big': 'TOO MUCH', 'at': 'everything', 'color': 'slate'})
b('mock', BOARD, "In two thousand four, it lost one hundred seventy-four million pounds in one year.",
  [c('kjeld', [-5.0, -3.4], 'shock', ['cry', 'hundred'], prop='paper'), c('god', [-3.6, -2.6], 'facepalm', ['sad', 'year'], face=-1)],
  cam('mid', ['kjeld', 'god'], 'in', 20, focus='kjeld'), [['hundred', cam('close', 'kjeld', 'push', 10)]],
  card={'big': '-£174 MILLION', 'at': 'hundred', 'color': 'berry'}, fx='shake')
b('esc1', BOARD2, "A new boss, Jorgen Vig Knudstorp, cut what wasn't working. Even the theme parks were sold.",
  [c('jorgen', [-3.6, -2.6], 'slam', ['point', 'cut', 'present', 'sold'], prop='brick', face=-1, enter=[0, -1.0]), c('kjeld', [-5.0, -3.4], 'shock', ['nervous', 'sold'], prop='paper')],
  cam('mid', ['jorgen', 'kjeld'], 'in', 20, focus='jorgen'), [['cut', cam('close', 'jorgen', 'push', -10)]], level=1,
  card={'big': 'NEW BOSS', 'at': 'boss', 'color': 'mint'})
b('esc2', BOARD2, "And LEGO went back to what made it special. The brick.",
  [c('jorgen', [-3.6, -2.6], 'present', ['proud', 'brick'], prop='brick', face=-1)],
  cam('close', 'jorgen', 'in', -10), [['brick', cam('mid', 'jorgen', 'orbitL', 10)]], level=2,
  card={'big': 'BACK TO THE BRICK', 'at': 'brick', 'color': 'lemon'})
b('esc3', CINEMA, "In twenty fourteen came The LEGO Movie. About four hundred sixty-eight million dollars worldwide.",
  [c('fan', [-1.6, 0.6], 'laugh', ['dance', 'Movie', 'cheer', 'hundred'], prop='popcorn'), c('fan2', [1.6, 0.6], 'cheer', ['present', 'hundred'], prop='brick', face=-1, enter=[6, 0.6])],
  cam('wide', ['fan', 'fan2'], 'in', 0), [['hundred', cam('mid', 'fan', 'in', 10)]], level=3,
  card={'big': '$468 MILLION', 'at': 'hundred', 'color': 'lemon'}, fx='flash')
b('payoff', NEWS14, "That same year, LEGO passed the company that makes Barbie. Almost broke, to the biggest toy company on Earth.",
  [c('anchor', [-1.6, -0.6], 'talk', ['shock', 'passed', 'cheer', 'biggest'], prop='mic'), c('rival', [1.6, -0.6], 'shock', ['cry', 'biggest'], face=-1)],
  cam('mid', ['anchor', 'rival'], 'in', 10, focus='anchor'), [['passed', cam('close', 'rival', 'push', -10)], ['biggest', cam('close', 'anchor', 'in', 10)]],
  card={'big': 'NUMBER ONE', 'at': 'biggest', 'color': 'lemon'}, fx='shake')
outro(NEWS14, [c('anchor', [-1.6, -0.6], 'wave', prop='brick'), c('rival', [1.6, -0.6], 'facepalm', face=-1)], ['anchor', 'rival'])
make('2026-12-30-t2', {'highlight': ['bankrupt', 'one', 'million', 'brick', 'Movie', 'Barbie', 'biggest'], 'caps': CAPS})

# ---------------- T3: side detail – the duck that needed three coats of paint
b('hook', SHOP, "LEGO's founder once made his son repaint a batch of toy ducks.",
  [c('ole', [-0.6, -0.6], 'angry', ['point', 'repaint'], prop='brick:wood'), c('god', [1.4, -0.6], 'scared', ['nervous', 'ducks'], face=-1)],
  cam('mid', ['ole', 'god'], 'in', 10, focus='ole'), [['ducks', cam('close', 'god', 'push', -10)]],
  card={'big': 'REPAINT THEM!', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', TOYSHOP_W, "Before plastic bricks, LEGO made wooden toys. The best seller was a duck whose beak opened and closed when you pulled it.",
  [c('buyer', [-1.2, -0.2], 'laugh', ['dance', 'pulled'], prop='brick:wood', enter=[-6, -0.2]), c('clerk', [1.6, -0.2], 'present', ['wave', 'duck'], face=-1)],
  cam('wide', ['buyer', 'clerk'], 'in', 10, focus='buyer'), [['duck', cam('mid', 'clerk', 'in', -10)], ['pulled', cam('close', 'buyer', 'push', 10)]],
  card={'big': 'THE DUCK', 'sub': 'THE BEST SELLER', 'at': 'duck', 'color': 'mint'})
b('mock', SHOP, "According to LEGO's own history, Ole's son Godtfred tried to save money. Two coats of paint instead of three.",
  [c('god', [1.4, -0.6], 'wink', ['present', 'Two'], prop='brick:wood', face=-1, enter=[6, -0.6]), c('ole', [-0.6, -0.6], 'suspicious', ['think', 'three'])],
  cam('mid', ['god', 'ole'], 'in', 10, focus='god'), [['Two', cam('close', 'god', 'push', -10)]],
  card={'big': '2 COATS, NOT 3', 'at': 'Two', 'color': 'lemon'})
b('esc1', SHOP_N, "Ole found out. He sent Godtfred back that night to fetch the ducks and paint them properly.",
  [c('ole', [-0.6, -0.6], 'angry', ['point', 'back'], prop='brick:wood'), c('god', [1.4, -0.6], 'sad', ['run', 'fetch', 'write', 'paint'], prop='pen', face=-1, move=[['fetch', [3.0, -0.6]]])],
  cam('mid', ['ole', 'god'], 'orbitR', 10, focus='ole'), [['back', cam('close', 'ole', 'push', 10)], ['paint', cam('mid', 'god', 'in', -10)]], level=1,
  card={'big': 'THAT NIGHT', 'at': 'night', 'color': 'slate'})
b('esc2', SHOP, "His motto: only the best is good enough.",
  [c('ole', [-0.6, -0.6], 'proud', ['point', 'best'], prop='brick:wood'), c('god', [1.4, -0.6], 'embarrassed', ['thumbs', 'best'], prop='brick:wood', face=-1)],
  cam('close', 'ole', 'in', 10), [['best', cam('mid', ['ole', 'god'], 'out', 0)]], level=2,
  card={'big': 'ONLY THE BEST', 'at': 'best', 'color': 'mint'})
b('esc3', LAB, "Years later, that same son made the plastic bricks click together perfectly.",
  [c('god', [-1.2, -0.8], 'type', ['present', 'click', 'cheer', 'perfectly'], prop='brick')],
  cam('mid', 'god', 'in', 15), [['click', cam('close', 'god', 'push', 10)]], level=3,
  card={'big': 'CLICK!', 'at': 'click', 'color': 'lemon'}, fx='flash')
b('payoff', HQ, "And LEGO became the biggest toy company in the world. Thanks to a dad who wouldn't let a duck skip one coat of paint.",
  [c('god', [-1.0, 0.0], 'proud', ['present', 'biggest', 'laugh', 'paint'], prop='brick'), c('ole', [1.4, 0.0], 'wink', ['clap', 'paint'], prop='brick:wood', face=-1, enter=[6, 0.0])],
  cam('wide', ['god', 'ole'], 'crane', 0), [['biggest', cam('mid', 'god', 'in', 10)], ['paint', cam('close', 'ole', 'push', -10)]],
  card={'big': 'ONE COAT OF PAINT', 'at': 'coat', 'color': 'lemon'})
outro(HQ, [c('god', [-1.0, 0.0], 'wave', prop='brick'), c('ole', [1.0, 0.0], 'wave', prop='brick:wood', face=-1)], ['god', 'ole'])
make('2026-12-31-t3', {'highlight': ['ducks', 'duck', 'paint', 'Two', 'three', 'best', 'click', 'biggest'], 'caps': CAPS})
