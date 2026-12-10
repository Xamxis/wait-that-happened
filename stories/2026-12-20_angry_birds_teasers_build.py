# Generator for the 3 teaser Shorts of the 2026-12-20 Angry Birds long video (vertical, cine).
# python3 stories/2026-12-20_angry_birds_teasers_build.py <jobs root>   -> <root>/2026-12-20-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_ab_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-20_angry_birds_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on, **kw):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0), **kw)
def make(name, extra):
    s = {'style': 'cine', 'slug': 'angry_birds_' + name, 'length': 'teaser', 'teaser_for': '2026-12-20_1_angry_birds_game_52',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
CAPS = [['two thousand nine', '2009'], ['twenty ten', '2010'], ['twenty twelve', '2012'], ['twenty sixteen', '2016'], ['fifty-one', '51'], ['fifty-two', '52'],
        ['one billion', '1 billion'], ['fifty countries', '50 countries']]
B.clear()
# ---------------- T1: 51 flops, last chance
b('hook', BOARD, "This company made fifty-one games. Then it almost went broke.",
  [c('mikael', [-5.0, -3.4], 'shock', ['cry', 'broke'], prop='cheque:$0'), c('niklas', [-3.9, -2.8], 'scared', ['facepalm', 'broke'], face=-1)],
  cam('mid', ['mikael', 'niklas'], 'in', 20), [['broke', cam('close', 'mikael', 'push', 15)]],
  card={'big': '51 GAMES', 'sub': 'THEN ALMOST BROKE', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', OFFICE, "Rovio, from Finland, spent six years making games for bigger companies. Fifty-one of them. Nobody remembers a single one.",
  [c('jarno', [-0.8, 0.4], 'type', ['count', 'Fifty-one', 'sad', 'Nobody'], prop='laptop'), c('gamer', [1.0, 0.4], 'shrug', ['bored', 'Nobody'], face=-1, prop='phone', enter=[5, 0.4])],
  cam('mid', ['jarno', 'gamer'], 'in', 10), [['Fifty-one', cam('close', 'jarno', 'push', 0)], ['Nobody', cam('close', 'gamer', 'push', -10)]],
  card={'big': 'NAME ONE?', 'at': 'Nobody', 'color': 'lemon'})
b('mock', BOARD, "By two thousand nine, they had money for just one more game. If it flopped, game over.",
  [c('mikael', [-5.0, -3.4], 'determined', ['point', 'one', 'slam', 'over'], prop='sign:1 MORE GAME'), c('niklas', [-3.9, -2.8], 'nervous', ['scared', 'over'], face=-1)],
  cam('mid', ['mikael', 'niklas'], 'in', 20), [['one', cam('close', 'mikael', 'push', 15)], ['over', cam('close', 'niklas', 'push', -10)]],
  card={'big': 'ONE LAST GAME', 'at': 'one', 'color': 'berry'}, level=1)
b('esc1', OFFICE_B, "Then a designer named Jaakko drew some round birds. No legs. No wings. Just very angry eyebrows.",
  [c('jaakko', [-0.6, 0.4], 'present', ['pitch', 'round', 'angry', 'eyebrows'], prop=BIRD, enter=[-5, 0.4]), c('mikael', [1.0, 0.4], 'confused', ['laugh', 'eyebrows'], face=-1)],
  cam('mid', ['jaakko', 'mikael'], 'in', 10), [['round', cam('close', 'jaakko', 'push', 0)], ['eyebrows', cam('close', 'mikael', 'push', -10)]],
  card={'big': 'NO LEGS. NO WINGS.', 'at': 'legs', 'color': 'lemon'}, fx='shake', level=1)
b('esc2', CASTLE, "You fling them with a slingshot at green pigs who stole their eggs. Boom. Crash.",
  [c('jaakko', [-0.8, 0.6], 'point', ['present', 'slingshot', 'cheer', 'Crash'], prop=BIRD), c('kim', [1.0, 0.6], 'smug', ['laugh', 'stole', 'fall', 'Crash'], face=-1, prop=PIG)],
  cam('wide', ['jaakko', 'kim'], 'crane', 0), [['slingshot', cam('mid', 'jaakko', 'in', 10)], ['Crash', cam('close', 'kim', 'push', -10)]],
  card={'big': 'BOOM! CRASH!', 'at': 'Boom', 'color': 'berry'}, fx='shake', level=2)
b('payoff', NEWS3, "Game number fifty-two was Angry Birds. The first mobile game series ever downloaded one billion times.",
  [c('reporter', [-0.8, 0.2], 'talk', ['present', 'Angry', 'shock', 'billion'], prop=BIRD), c('niklas', [1.0, 0.2], 'cheer', ['dance', 'billion'], face=-1, prop='phone', enter=[5, 0.2])],
  cam('mid', ['reporter', 'niklas'], 'in', 10), [['Angry', cam('close', 'reporter', 'push', 0)], ['billion', cam('wide', ['reporter', 'niklas'], 'crane', 0)]],
  card={'big': '1 BILLION', 'sub': 'DOWNLOADS', 'at': 'billion', 'color': 'mint'}, fx='shake', level=3)
outro(NEWS3, [c('reporter', [-0.8, 0.2], 'wave', prop=BIRD), c('niklas', [1.0, 0.2], 'cheer', face=-1, prop='phone')], ['reporter', 'niklas'])
make('2026-12-20-t1', {'highlight': ['fifty-one', 'broke', 'one', 'birds', 'legs', 'wings', 'pigs', 'Angry', 'billion'], 'caps': CAPS})

# ---------------- T2: the sneaky small-country plan
b('hook', SNOW, "Angry Birds became number one with a few hundred downloads.",
  [c('niklas', [0.0, 0.4], 'cheer', ['dance', 'hundred'], prop=BIRD)],
  cam('mid', 'niklas', 'in', 10), [['hundred', cam('wide', 'niklas', 'crane', 0)]],
  card={'big': '#1 WITH A FEW HUNDRED', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', OFFICE, "In December two thousand nine, Angry Birds came out on the iPhone. And in the big countries, hardly anyone noticed.",
  [c('niklas', [-0.8, 0.4], 'cheer', ['present', 'iPhone', 'sad', 'noticed'], prop='phone'), c('gamer', [1.0, 0.4], 'bored', ['shrug', 'noticed'], face=-1, prop='phone', enter=[5, 0.4])],
  cam('mid', ['niklas', 'gamer'], 'in', 10), [['iPhone', cam('close', 'niklas', 'push', 0)], ['noticed', cam('close', 'gamer', 'push', -10)]],
  card={'big': 'NOBODY NOTICES', 'at': 'hardly', 'color': 'berry'})
b('mock', NEWS, "So Rovio tried a sneaky plan. Forget America. Start in tiny countries, where you need far fewer downloads to top the charts.",
  [c('reporter', [-0.8, 0.2], 'talk', ['wink', 'sneaky', 'point', 'tiny'], prop='mic'), c('mikael', [1.0, 0.2], 'smug', ['wink', 'tiny'], face=-1, prop='phone', enter=[5, 0.2])],
  cam('mid', ['reporter', 'mikael'], 'in', 10), [['sneaky', cam('close', 'reporter', 'push', 0)], ['tiny', cam('close', 'mikael', 'push', -10)]],
  card={'big': 'THE SNEAKY PLAN', 'at': 'sneaky', 'color': 'mint'}, level=1)
b('esc1', SNOW, "In Finland, according to Rovio, just a few hundred downloads made it number one. Then Sweden. Denmark. Greece.",
  [c('grandma', [-0.8, 0.4], 'type', ['excited', 'Finland', 'cheer', 'Greece'], prop='phone'), c('niklas', [1.0, 0.4], 'cheer', ['dance', 'number'], face=-1, prop=BIRD, enter=[5, 0.4])],
  cam('wide', ['grandma', 'niklas'], 'crane', 0), [['Finland', cam('mid', 'grandma', 'in', 10)], ['Greece', cam('mid', ['grandma', 'niklas'], 'orbitR', 0)]],
  card={'big': '#1 IN FINLAND', 'at': 'Finland', 'color': 'lemon'}, fx='shake', level=1)
b('esc2', NEWS2, "All those happy players got noticed. In February twenty ten, it hit number one in the UK. Weeks later, America.",
  [c('reporter', [-0.8, 0.2], 'surprised', ['present', 'February', 'cheer', 'America'], prop='paper'), c('mikael', [1.0, 0.2], 'cheer', ['dance', 'America'], face=-1, prop='phone')],
  cam('mid', ['reporter', 'mikael'], 'in', 10), [['February', cam('close', 'reporter', 'push', 0)], ['America', cam('close', 'mikael', 'push', -10)]],
  card={'big': '#1 UK → #1 USA', 'at': 'UK', 'color': 'mint'}, fx='shake', level=2)
b('payoff', OFFICE_W, "The game that nobody noticed ended up with one billion downloads. And it all started with a few hundred fans in Finland.",
  [c('niklas', [-0.8, 0.4], 'cheer', ['count', 'billion', 'wink', 'Finland'], prop=BIRD), c('grandma', [1.0, 0.4], 'proud', ['wave', 'Finland'], face=-1, prop='phone', enter=[5, 0.4], enterAt='started')],
  cam('mid', 'niklas', 'in', 10), [['billion', cam('wide', 'niklas', 'crane', 0)], ['Finland', cam('mid', ['niklas', 'grandma'], 'in', 0)]],
  card={'big': '1 BILLION', 'sub': 'STARTED IN FINLAND', 'at': 'billion', 'color': 'lemon'}, fx='shake', level=3)
outro(OFFICE_W, [c('niklas', [-0.8, 0.4], 'wave', prop=BIRD), c('grandma', [1.0, 0.4], 'wave', face=-1, prop='phone')], ['niklas', 'grandma'])
make('2026-12-20-t2', {'highlight': ['number', 'hundred', 'sneaky', 'Finland', 'tiny', 'UK', 'America', 'billion'], 'caps': CAPS})

# ---------------- T3: from one drawing to the movies
b('hook', CINEMA, "One drawing of an angry bird ended up in movie theaters.",
  [c('jaakko', [0.0, 0.6], 'present', ['wink', 'movie'], prop=BIRD)],
  cam('mid', 'jaakko', 'in', 10), [['movie', cam('wide', 'jaakko', 'crane', 0)]],
  card={'big': 'DRAWING → MOVIE', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', OFFICE_B, "In two thousand nine, the game company Rovio was almost broke. A designer drew round birds with no legs and no wings.",
  [c('jaakko', [-0.6, 0.4], 'write', ['present', 'round', 'laugh', 'wings'], prop=BIRD), c('mikael', [1.0, 0.4], 'nervous', ['confused', 'wings'], face=-1, prop='cheque:$0')],
  cam('mid', ['jaakko', 'mikael'], 'in', 10), [['round', cam('close', 'jaakko', 'push', 0)], ['wings', cam('close', 'mikael', 'push', -10)]],
  card={'big': 'NO LEGS. NO WINGS.', 'at': 'legs', 'color': 'lemon'})
b('mock', CASTLE, "Those birds became Angry Birds. You fling them at pigs. And it became a giant hit on phones.",
  [c('jaakko', [-0.8, 0.6], 'point', ['present', 'fling', 'cheer', 'hit'], prop=BIRD), c('kim', [1.0, 0.6], 'smug', ['fall', 'pigs', 'dizzy', 'hit'], face=-1, prop=PIG)],
  cam('wide', ['jaakko', 'kim'], 'crane', 0), [['pigs', cam('close', 'kim', 'push', -10)], ['hit', cam('mid', 'jaakko', 'in', 10)]],
  card={'big': 'GIANT HIT', 'at': 'hit', 'color': 'mint'}, fx='shake', level=1)
b('esc1', TOYS, "Then the birds jumped off the screen. Plush toys. T-shirts. Everywhere.",
  [c('clerk', [-0.8, 0.4], 'present', ['count', 'Plush', 'excited', 'Everywhere'], prop=BIRD), c('gamer2', [1.0, 0.4], 'excited', ['cheer', 'T-shirts', 'dance', 'Everywhere'], face=-1, prop=PIG, enter=[5, 0.4])],
  cam('mid', ['clerk', 'gamer2'], 'in', 10), [['Plush', cam('close', 'clerk', 'push', 0)], ['Everywhere', cam('wide', ['clerk', 'gamer2'], 'orbitR', 0)]],
  card={'big': 'PLUSH TOYS', 'at': 'Plush', 'color': 'lemon'}, level=2)
b('esc2', CINEMA, "And in twenty sixteen, The Angry Birds Movie came out. According to Rovio, it opened at number one in fifty countries.",
  [c('host', [-0.8, 0.6], 'present', ['wave', 'Movie', 'point', 'fifty'], prop='mic', enter=[-5, 0.6]), c('gamer', [1.0, 0.6], 'cheer', ['dance', 'fifty'], face=-1, prop='popcorn')],
  cam('wide', ['host', 'gamer'], 'crane', 0), [['Movie', cam('mid', 'host', 'in', 10)], ['fifty', cam('mid', 'gamer', 'in', -10)]],
  card={'big': '#1 IN 50 COUNTRIES', 'at': 'fifty', 'color': 'mint'}, fx='shake', level=2)
b('payoff', CINEMA, "A whole movie. About birds with no legs and no wings. From a company that almost went broke.",
  [c('jaakko', [-0.6, 0.6], 'proud', ['present', 'movie', 'laugh', 'wings', 'wink', 'broke'], prop=BIRD), c('mikael', [1.0, 0.6], 'cheer', ['dance', 'broke'], face=-1, prop='popcorn', enter=[5, 0.6])],
  cam('mid', ['jaakko', 'mikael'], 'in', 10), [['wings', cam('close', 'jaakko', 'push', 0)], ['broke', cam('wide', ['jaakko', 'mikael'], 'crane', 0)]],
  card={'big': 'NOT BAD FOR A DOODLE', 'at': 'movie', 'color': 'lemon'}, fx='shake', level=3)
outro(CINEMA, [c('jaakko', [-0.8, 0.6], 'wave', prop=BIRD), c('mikael', [1.0, 0.6], 'cheer', face=-1, prop='popcorn')], ['jaakko', 'mikael'])
make('2026-12-21-t3', {'highlight': ['drawing', 'birds', 'legs', 'wings', 'Angry', 'Movie', 'fifty', 'broke'], 'caps': CAPS})
