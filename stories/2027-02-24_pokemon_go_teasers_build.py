# Generator for the 3 teaser Shorts of the 2027-02-24 Pokemon Go long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread B).
# python3 stories/2027-02-24_pokemon_go_teasers_build.py <jobs root>   -> <root>/2027-02-24-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_pokemon_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-02-24_pokemon_go_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[])
def make(name, date, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-02-24_1_pokemon_go_april_fools_joke',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, date + '-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1, ensure_ascii=False)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['March thirty-first, twenty fourteen', 'March 31, 2014'], ['twenty fourteen', '2014'], ['twenty sixteen', '2016'], ['five hundred million', '500 million'], ['one hundred million dollars', '$100 million'],
        ['Fifty times', '50x'], ['twenty days', '20 days'], ['eighteen percent', '18%'], ['forty billion dollars', '$40 billion'], ['thirty million', '$30 million']]
B.clear()
# ---------------- T1: the joke
E('hook', MAPS2, "Google made a joke video. It turned into five hundred million downloads.",
  [('nomura', -1.1, 'laptop', ['laugh', 'present', 'cheer'])],
  card={'big': '500 MILLION', 'sub': 'FROM A JOKE VIDEO', 'at': 0, 'color': 'lemon'}, fx='shake')
E('setup', MAPS2, "On April Fools' Day, twenty fourteen, engineer Tatsuo Nomura hid Pokémon inside Google Maps. Spot one, tap it, catch it!",
  [('nomura', -1.1, 'laptop', ['present', 'point', 'cheer']), ('googler', 1.2, 'tablet', ['laugh', 'clap', 'cheer'])],
  card={'big': 'POKÉMON IN MAPS', 'sub': 'APRIL FOOLS, 2014', 'at': 'Nomura', 'color': 'sky'})
E('mock', MAPS2, "Catch them all and you got a pretend job: Pokémon Master. Everyone figured it would be forgotten by April second.",
  [('googler', -1.1, 'paper', ['smug', 'laugh', 'shrug']), ('nomura', 1.2, 'laptop', ['idle', 'confused', 'think'])],
  card={'big': 'POKÉMON MASTER', 'sub': 'A PRETEND JOB', 'at': 'pretend', 'color': 'berry'})
E('esc1', NIA2, "But John Hanke, boss of a small map-game team, watched it and thought: wait. What if this was real?",
  [('hanke', -1.1, 'paper', ['surprised', 'think', 'point', 'cheer'], True), ('nomura', 1.2, 'laptop', ['clap', 'cheer', 'excited'])],
  card={'big': 'WHAT IF IT WAS REAL?', 'at': 'wait', 'color': 'lemon'}, fx='flash')
E('esc2', NEWS, "Two years later, Pokémon Go launched. Within two months, it was downloaded five hundred million times.",
  [('anchor', 0.7, PH, ['talk', 'point', 'shock', 'cheer'])],
  card={'big': '500 MILLION', 'sub': 'IN TWO MONTHS', 'at': 'million', 'color': 'mint'}, fx='shake')
E('payoff', PARK, "All because someone did not laugh at a joke. He took it seriously.",
  [('hanke', -1.1, PH, ['proud', 'present', 'cheer']), ('kid', 1.2, PH, ['cheer', 'clap', 'dance'])],
  card={'big': 'NOBODY TOOK IT SERIOUSLY', 'at': 'laugh', 'color': 'lemon'})
outro(PARK, [c('hanke', [-1.1, 1.5], ['wave'], 'x', prop=PH), c('kid', [1.2, 1.6], ['wave'], 'x', prop=PH, face=-1)], ['hanke', 'kid'])
make('t1', '2027-02-24', 'pokemon_go_google_joke', {'caps': CAPS, 'highlight': ['joke', 'Google', 'Pokémon', 'Maps', 'million', 'real', 'Hanke']})

# ---------------- T2: the servers
E('hook', NIA3, "Fifty times more players than planned. The servers melted.",
  [('staff', -1.1, 'laptop', ['scared', 'type', 'facepalm']), ('ops', 1.2, 'laptop', ['shock', 'run', 'scared'])],
  card={'big': '50x TOO MANY', 'sub': 'PLAYERS AT LAUNCH', 'at': 0, 'color': 'berry'}, fx='shake')
E('setup', NIA3, "On July sixth, twenty sixteen, Niantic launched Pokémon Go. Everyone held their breath.",
  [('hanke', -1.1, PH, ['excited', 'present', 'cheer']), ('staff', 1.2, 'laptop', ['nervous', 'type', 'clap'])],
  card={'big': 'JULY 6, 2016', 'sub': 'LAUNCH DAY', 'at': 'July', 'color': 'lemon'})
E('esc1', NIA3, "Then millions of players showed up. Way more than anyone had prepared for. Kids stared at error screens, refreshing again and again.",
  [('kid', -1.1, PH, ['sad', 'cry', 'facepalm']), ('mom', 1.2, PH, ['shock', 'cross', 'laugh'])],
  card={'big': 'SERVER ERROR!', 'at': 'error', 'color': 'berry'}, fx='shake')
E('esc2', NIA3, "Engineers ran around like it was a fire drill. Google even sent its own engineers to help. Hanke later said they just weren't ready.",
  [('ops', -1.1, 'laptop', ['scared', 'run', 'type']), ('hanke', 1.2, 'paper', ['sad', 'shrug', 'nervous'])],
  card={'big': 'NOT READY!', 'at': 'drill', 'color': 'lemon'})
E('esc3', MUSEUM, "But the world kept downloading. It became the fastest mobile game ever to make one hundred million dollars. It took twenty days.",
  [('hanke', -0.9, 'trophy', ['proud', 'present', 'cheer']), ('staff', 1.3, 'money', ['clap', 'cheer', 'dance'], True)],
  card={'big': '$100 MILLION', 'sub': 'IN 20 DAYS', 'at': 'fastest', 'color': 'mint'}, fx='shake')
E('payoff', NIA3, "The servers crashed because too many people loved it. The best problem a game can have.",
  [('staff', -1.1, 'laptop', ['laugh', 'clap', 'cheer']), ('ops', 1.2, 'laptop', ['facepalm', 'laugh', 'dance'])],
  card={'big': 'THE BEST PROBLEM', 'at': 'loved', 'color': 'lemon'})
outro(NIA3, [c('staff', [-1.1, -3.4], ['wave'], 'x', prop='laptop'), c('ops', [1.2, -3.4], ['facepalm'], 'x', prop='laptop', face=-1)], ['staff', 'ops'])
make('t2', '2027-02-24', 'pokemon_go_servers_melted', {'caps': CAPS, 'highlight': ['Fifty', 'servers', 'players', 'error', 'ready', 'hundred', 'twenty', 'days']})

# ---------------- T3: Nintendo stock (online the next day)
E('hook', NEWS3, "A giant hit game made a company's stock crash.",
  [('trader', -1.1, 'phone', ['shock', 'scared', 'facepalm']), ('trader2', 1.2, 'paper', ['fall', 'sad', 'cry'])],
  card={'big': 'HIT GAME. STOCK CRASH.', 'at': 0, 'color': 'berry'}, fx='shake')
E('setup', NEWS2, "After Pokémon Go launched, investors bought Nintendo shares like crazy. The shares more than doubled in two weeks.",
  [('trader', -1.1, 'money', ['cheer', 'count', 'dance']), ('trader2', 1.2, 'paper', ['clap', 'cheer', 'laugh'])],
  card={'big': 'SHARES DOUBLE', 'sub': 'IN TWO WEEKS', 'at': 'bought', 'color': 'mint'})
E('mock', LOT, "But there was a catch. Nintendo didn't make the game. Niantic did. And Nintendo owns only about a third of The Pokémon Company.",
  [('trader', -1.1, 'paper', ['confused', 'think', 'shock']), ('ishi', 1.2, 'paper', ['idle', 'point', 'shrug'])],
  card={'big': 'ONLY ABOUT A THIRD', 'at': 'catch', 'color': 'lemon'})
E('esc1', NEWS3, "When Nintendo said the game would barely change its profits, traders panicked. On Monday, July twenty-fifth, the shares fell eighteen percent in one day.",
  [('anchor', 0.7, 'tablet', ['talk', 'shock', 'point', 'shrug'])],
  card={'big': 'DOWN 18%', 'sub': 'IN ONE DAY', 'at': 'panicked', 'color': 'berry'}, fx='shake')
E('esc2', LIVING, "It's like your friend bakes a giant pizza, and you only own a third of the cheese shop. You get a slice of the cheese money. Not the whole pizza.",
  [('kid', -1.1, 'cereal', ['present', 'think', 'laugh']), ('kid2', 1.2, 'cereal', ['confused', 'laugh', 'cheer'])],
  card={'big': 'A SLICE OF THE CHEESE', 'at': 'pizza', 'color': 'sky'})
E('payoff', NEWS3, "The game was the biggest hit in years. And the stock still crashed.",
  [('trader', -1.1, 'phone', ['cry', 'facepalm', 'sad']), ('trader2', 1.2, 'paper', ['laugh', 'shrug', 'facepalm'])],
  card={'big': 'HIT GAME. SAD STOCK.', 'at': 'biggest', 'color': 'lemon'})
outro(NEWS3, [c('trader', [-1.1, -0.5], ['facepalm'], 'x', prop='phone'), c('trader2', [1.2, -0.5], ['wave'], 'x', face=-1)], ['trader', 'trader2'])
make('t3', '2027-02-25', 'pokemon_go_nintendo_stock_crash', {'caps': CAPS, 'highlight': ['Nintendo', 'stock', 'shares', 'eighteen', 'third', 'Niantic', 'hit', 'pizza']})
