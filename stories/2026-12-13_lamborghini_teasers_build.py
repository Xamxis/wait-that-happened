# Generator for the 3 teaser Shorts of the 2026-12-13 Lamborghini long video (vertical, cine).
# python3 stories/2026-12-13_lamborghini_teasers_build.py <jobs root>   -> <root>/2026-12-13-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_lambo_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-13_lamborghini_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on, **kw):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0), **kw)
def make(name, extra):
    s = {'style': 'cine', 'slug': 'lamborghini_' + name, 'length': 'teaser', 'teaser_for': '2026-12-13_1_lamborghini_tractor_insult',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
CAPS = [['nineteen sixty-three', '1963'], ['nineteen sixty-six', '1966'], ['nineteen seventy-one', '1971'], ['nineteen forty-eight', '1948'], ['twenty twenty-five', '2025'], ['ten thousand', '10,000'], ['twelve cylinder', '12-cylinder']]
B.clear()
# ---------------- T1: the insult
b('hook', ENZO_OFFICE, "Ferrari told a tractor maker to stick to tractors.",
  [c('enzo', [-5.0, -3.4], 'laugh', ['point', 'tractors']), c('ferruS', [-3.9, -2.8], 'shock', ['angry', 'tractors'], prop='clutch', face=-1)],
  cam('mid', ['enzo', 'ferruS'], 'in', 20, focus='enzo'), [['tractor', cam('close', 'ferruS', 'push', -10)]],
  card={'big': 'STICK TO TRACTORS!', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', TOWN_G, "Ferruccio Lamborghini got rich building tractors. So he bought a Ferrari. And it kept breaking down.",
  [c('ferruS', [-0.6, 1.0], 'proud', ['count', 'rich', 'shock', 'Ferrari', 'angry', 'breaking'], prop='money', enter=[-5, 1.0])],
  cam('mid', 'ferruS', 'in', 10), [['Ferrari', cam('wide', 'ferruS', 'orbitR', 0)], ['breaking', cam('close', 'ferruS', 'push', 0)]],
  card={'big': 'BROKEN. AGAIN.', 'at': 'breaking', 'color': 'berry'},
  vehicles=[car('ferr2', [2.4, 3.0], [2.4, 3.0], 1, RED, ry=0.4)])
b('setup', WORKSHOP, "He opened it up. The broken part looked just like a part from his own tractors. Only way more expensive.",
  [c('ferruS', [-0.4, 0.4], 'type', ['suspicious', 'looked', 'shock', 'expensive'], prop='clutch')],
  cam('mid', 'ferruS', 'orbitL', 15), [['looked', cam('close', 'ferruS', 'push', 0)]],
  card={'big': 'SAME PART?!', 'at': 'looked', 'color': 'lemon'}, fx='shake')
b('mock', ENZO_OFFICE, "So in nineteen sixty-three, he went to complain to Enzo Ferrari himself. According to Lamborghini, Enzo said: you may drive a tractor, but you'll never handle a Ferrari.",
  [c('ferruS', [-3.9, -2.8], 'present', ['pitch', 'complain', 'shock', 'tractor'], prop='clutch', face=-1, enter=[0, -2.0]), c('enzo', [-5.0, -3.4], 'cross', ['smug', 'Enzo', 'laugh', 'tractor', 'point', 'never'])],
  cam('mid', ['ferruS', 'enzo'], 'in', 20, focus='enzo'), [['Enzo', cam('close', 'enzo', 'push', 15)], ['never', cam('close', 'ferruS', 'push', -10)]],
  card={'big': '"DRIVE A TRACTOR"', 'sub': 'ACCORDING TO LAMBORGHINI', 'at': 'tractor', 'color': 'berry'}, level=1)
b('esc1', ROAD, "Ferruccio drove home furious. And decided to build a better car himself.",
  [c('ferruS', [-0.4, 0.6], 'angry', ['slam', 'furious', 'determined', 'better'], prop='sign:CHALLENGE!')],
  cam('mid', 'ferruS', 'in', 10), [['better', cam('close', 'ferruS', 'push', 0)]],
  card={'big': 'CHALLENGE ACCEPTED', 'at': 'better', 'color': 'mint'}, level=2,
  vehicles=[car('ferr5', [-30, 3.4], [30, 3.4], 5, RED, cruise=True)])
b('payoff', SHOW66, "Three years later, his Miura shocked the world. Enzo told him to stick to tractors. Instead, he built one of the most famous supercars ever.",
  [c('ferruS', [-1.2, 0.6], 'present', ['cheer', 'shocked', 'wink', 'tractors', 'proud', 'supercars'], prop='clutch:#d9b25a', enter=[-5, 0.6]), c('enzo', [1.2, 0.6], 'shock', ['facepalm', 'tractors', 'fall', 'supercars'], face=-1)],
  cam('wide', ['ferruS', 'enzo'], 'crane', 0), [['shocked', cam('mid', 'ferruS', 'in', 10)], ['supercars', cam('close', 'enzo', 'push', -10)]],
  card={'big': 'MIURA', 'sub': 'GENEVA 1966', 'at': 'Miura', 'color': 'lemon'}, fx='shake', level=3,
  vehicles=[car('miura', [0.0, -1.4], [0.0, -1.4], 1, ORG, ry=0.4)])
outro(SHOW66, [c('ferruS', [-1.0, 0.6], 'wave', prop='clutch:#d9b25a'), c('enzo', [1.0, 0.6], 'facepalm', face=-1)], ['ferruS', 'enzo'],
  vehicles=[car('miura', [0.0, -1.4], [0.0, -1.4], 1, ORG, ry=0.4)])
make('2026-12-13-t1', {'highlight': ['Ferrari', 'tractor', 'tractors', 'Lamborghini', 'Enzo', 'Miura', 'furious', 'expensive'], 'caps': CAPS})

# ---------------- T2: the twist – the car that made Ferrari follow
b('hook', SHOW66, "A tractor company built the car that changed supercars.",
  [c('ferruS', [-1.0, 0.6], 'present', ['proud', 'changed'], prop='sign:MIURA'), c('fan', [1.1, 0.6], 'shock', ['excited', 'changed'], face=-1)],
  cam('mid', ['ferruS', 'fan'], 'in', 10), [['changed', cam('wide', ['ferruS', 'fan'], 'crane', 0)]],
  card={'big': 'TRACTOR → SUPERCAR', 'at': 0, 'color': 'lemon'}, fx='shake',
  vehicles=[car('miura', [0.0, -1.4], [0.0, -1.4], 1, ORG, ry=0.4)])
b('setup', SCHOOL, "Back in the sixties, fancy road cars had the engine in the front. Only race cars had it right behind the driver.",
  [c('teacher', [0.25, -4.5], 'point', ['present', 'front', 'excited', 'behind'], prop='book')],
  cam('wide', 'board', 'in', 0, h=2.2), [['behind', cam('mid', 'teacher', 'in', 10)]],
  card={'big': 'ENGINE IN FRONT', 'at': 'front', 'color': 'mint'})
b('mock', LAB, "Lamborghini's young team said: let's put a twelve cylinder engine behind the seats of a road car. Crazy idea.",
  [c('designer', [-0.8, 0.2], 'pitch', ['present', 'twelve', 'laugh', 'Crazy'], prop='paper', enter=[-5, 0.2]), c('bizz', [1.0, 0.2], 'confused', ['excited', 'Crazy'], face=-1, prop='tablet')],
  cam('mid', ['designer', 'bizz'], 'in', 10), [['twelve', cam('close', 'designer', 'push', 0)], ['Crazy', cam('close', 'bizz', 'push', -10)]],
  card={'big': 'ENGINE BEHIND YOU', 'at': 'behind', 'color': 'lemon'}, level=1)
b('esc1', SHOW66, "In nineteen sixty-six, the Miura rolled out at the Geneva Motor Show. Low. Wild. Named after Spanish fighting bulls.",
  [c('host', [-1.1, 0.6], 'present', ['wave', 'Miura', 'point', 'bulls'], prop='mic'), c('fan', [1.1, 0.6], 'shock', ['excited', 'Wild', 'cheer', 'bulls'], face=-1)],
  cam('wide', ['host', 'fan'], 'crane', 0), [['Miura', cam('full', ['host', 'fan'], 'in', 10)], ['bulls', cam('mid', 'fan', 'in', -10)]],
  card={'big': 'MIURA', 'sub': 'GENEVA 1966', 'at': 'Miura', 'color': 'lemon'}, fx='shake', level=1,
  vehicles=[car('miura', [-8, -1.4], [0.0, -1.4], 3, ORG, stop=True, start='rolled')])
b('esc2', NEWS, "Lots of car fans now call it the very first supercar.",
  [c('reporter', [-0.4, 0.2], 'talk', ['present', 'first'], prop='trophy', enter=[-5, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['first', cam('close', 'reporter', 'push', 0)]],
  card={'big': 'THE FIRST SUPERCAR', 'at': 'first', 'color': 'mint'}, level=2)
b('payoff', ENZO_OFFICE, "And in the years after, Ferrari started putting engines behind the driver too. The tractor guy went first.",
  [c('enzo', [-5.0, -3.4], 'nervous', ['embarrassed', 'behind', 'facepalm', 'first'], prop='paper'), c('ferruS', [-3.9, -2.8], 'smug', ['wink', 'tractor'], prop='clutch:#d9b25a', face=-1, enter=[0, -2.0], enterAt='tractor')],
  cam('mid', 'enzo', 'in', 15), [['behind', cam('close', 'enzo', 'push', 15)], ['tractor', cam('mid', ['enzo', 'ferruS'], 'orbitR', 15)]],
  card={'big': 'FERRARI FOLLOWS', 'at': 'Ferrari', 'color': 'berry'}, fx='shake', level=3)
outro(LOT, [c('ferruS', [-1.0, 0.4], 'wave', prop='clutch:#d9b25a'), c('fan', [1.0, 0.5], 'cheer', face=-1)], ['ferruS', 'fan'],
  vehicles=[car('lambo4', [2.6, 2.6], [2.6, 2.6], 1, YEL, ry=0.4)])
make('2026-12-13-t2', {'highlight': ['tractor', 'supercar', 'Miura', 'Ferrari', 'engine', 'behind', 'bulls', 'twelve'], 'caps': CAPS})

# ---------------- T3: side detail – back to the farm
b('hook', VINE, "The man behind Lamborghini ended up back on a farm.",
  [c('ferru', [-0.4, 0.2], 'wave', ['proud', 'farm'], prop='coffee', enter=[-5, 0.2])],
  cam('mid', 'ferru', 'in', 10), [['farm', cam('wide', 'ferru', 'crane', 0)]],
  card={'big': 'BACK TO THE FARM', 'at': 0, 'color': 'mint'})
b('setup', FARM, "Ferruccio Lamborghini grew up on a farm. He got rich building tractors. Then he built supercars, to beat Ferrari.",
  [c('ferru', [-0.6, 0.0], 'present', ['point', 'tractors', 'determined', 'Ferrari'], prop='clutch')],
  cam('mid', 'ferru', 'in', 10), [['tractors', cam('wide', 'ferru', 'orbitR', 0)], ['Ferrari', cam('close', 'ferru', 'push', 0)]],
  card={'big': 'FARM → TRACTORS → SUPERCARS', 'at': 'tractors', 'color': 'lemon'},
  vehicles=[car('trac1', [-14, -1.8], [8, -1.8], 7, GRN, 'tractor', cruise=True)])
b('mock', NEWS2, "But in the early seventies, fuel got very expensive. And thirsty sports cars got hard to sell.",
  [c('reporter', [-0.8, 0.2], 'shock', ['point', 'expensive'], prop='mic'), c('ferruS', [1.0, 0.2], 'nervous', ['facepalm', 'thirsty', 'sad', 'sell'], face=-1, prop='money', enter=[5, 0.2])],
  cam('mid', ['reporter', 'ferruS'], 'in', 10), [['thirsty', cam('close', 'ferruS', 'push', -10)]],
  card={'big': 'FUEL PRICES UP', 'at': 'expensive', 'color': 'berry'}, fx='shake', level=1)
b('esc1', NEWFACT, "So in nineteen seventy-two, he sold most of his car company. A few years later, he left it completely.",
  [c('ferruS', [-0.2, 0.4], 'sad', ['write', 'sold', 'wave', 'left'], prop='contract', move=[['left', [-4.0, 0.4]]])],
  cam('mid', 'ferruS', 'in', 10), [['left', cam('wide', 'ferruS', 'truckL', 0)]],
  card={'big': 'SOLD', 'sub': '1972', 'at': 'sold', 'color': 'lemon'}, level=2)
b('esc2', VINE, "He bought a big estate in the countryside and started making wine.",
  [c('ferru', [-0.4, 0.2], 'cheer', ['present', 'wine'], prop='coffee', enter=[5, 0.2])],
  cam('wide', 'ferru', 'truckL', 0), [['wine', cam('mid', 'ferru', 'in', 10)]],
  card={'big': 'NOW: WINE', 'at': 'wine', 'color': 'mint'}, level=2)
b('payoff', VINE, "And he named one of his wines after his most famous car. Its name means: Blood of the Miura. Once a car guy, always a car guy.",
  [c('ferru', [-0.4, 0.2], 'present', ['laugh', 'Blood', 'wink', 'always'], prop='coffee')],
  cam('mid', 'ferru', 'orbitL', 10), [['Blood', cam('close', 'ferru', 'push', 0)], ['always', cam('wide', 'ferru', 'crane', 0)]],
  card={'big': '"BLOOD OF THE MIURA"', 'at': 'Blood', 'color': 'berry'}, fx='shake', level=3)
outro(VINE, [c('ferru', [0.0, 0.2], 'wave', prop='coffee')], ['ferru'])
make('2026-12-14-t3', {'highlight': ['Lamborghini', 'farm', 'tractors', 'Ferrari', 'wine', 'Miura', 'Blood', 'expensive'], 'caps': CAPS})
