# Generator for the 3 teaser Shorts of the 2026-12-09 PlayStation long video (vertical, cine).
# python3 stories/2026-12-09_playstation_teasers_build.py <jobs root>   -> <root>/2026-12-09-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_ps_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-09_playstation_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'playstation_' + name, 'length': 'teaser', 'teaser_for': '2026-12-09_1_nintendo_dumped_sony',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['nineteen ninety-one', '1991'], ['nineteen ninety-four', '1994'], ['nineteen ninety-five', '1995'], ['one hundred million', '100 million'],
        ['three hundred ninety-nine dollars', '$399'], ['one hundred dollars', '$100'], ['seventy-five dollars', '$75'],
        ['three hundred sixty thousand dollars', '$360,000'], ['twenty fifteen', '2015'], ['twenty twenty', '2020'], ['Two ninety-nine', '299']]
B.clear()
# ---------------- T1: hook + the breakup on stage
b('hook', CES2, "Nintendo once dumped Sony live on stage.",
  [c('lincoln', [-1.0, 0.2], 'point', ['laugh', 'dumped'], prop='sign:PHILIPS!'), c('ken', [1.2, 0.4], 'shock', ['cry', 'stage'], prop='console', face=-1)],
  cam('mid', ['lincoln', 'ken'], 'in', 15, focus='ken'), [['dumped', cam('close', 'ken', 'push', -10)]],
  card={'big': 'DUMPED!', 'sub': 'LIVE ON STAGE', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', SONYLAB, "The two companies had a deal: Sony would build a CD machine for the Super Nintendo. Its name? Play Station.",
  [c('ken', [-1.2, -0.8], 'present', ['proud', 'CD', 'cheer', 'Play'], prop='console')],
  cam('mid', 'ken', 'in', 15), [['Play', cam('close', 'ken', 'push', 0)]],
  card={'big': 'PLAY STATION', 'sub': 'SONY + NINTENDO', 'at': 'Play', 'color': 'mint'})
b('mock', CES, "In June nineteen ninety-one, Sony proudly showed it off at a giant electronics show.",
  [c('ken', [0.0, 0.2], 'present', ['cheer', 'showed'], prop='console', enter=[-6, 0.2])],
  cam('wide', 'ken', 'in', 0), [['showed', cam('mid', 'ken', 'orbitL', 10)]],
  card={'big': 'JUNE 1991', 'at': 'June', 'color': 'lemon'}, fx='flash')
b('mock', CES2, "The very next morning, Nintendo stepped up and said: we're working with Philips. Not Sony.",
  [c('lincoln', [-0.6, 0.2], 'talk', ['point', 'Philips', 'wave', 'Not'], prop='mic', enter=[6, 0.2]), c('ken', [1.4, 0.4], 'idle', ['shock', 'Not'], prop='console', face=-1)],
  cam('mid', ['lincoln', 'ken'], 'in', 10, focus='lincoln'), [['Philips', cam('close', 'lincoln', 'push', 10)], ['Not', cam('close', 'ken', 'in', -10)]],
  card={'big': 'NOT SONY', 'sub': 'THE NEXT MORNING', 'at': 'Not', 'color': 'berry'}, fx='shake')
b('esc1', SONYBOARD2, "Sony's boss was furious. So Sony decided to build its own console. From scratch.",
  [c('ohga', [-5.0, -3.4], 'angry', ['slam', 'furious', 'determined', 'own']), c('ken', [-3.6, -2.6], 'determined', ['point', 'own'], prop='console:#c9c9d2', face=-1)],
  cam('mid', ['ohga', 'ken'], 'in', 15, focus='ohga'), [['own', cam('close', 'ken', 'push', -10)]],
  card={'big': 'OUR OWN CONSOLE', 'at': 'own', 'color': 'mint'}, level=1, fx='shake')
b('esc2', PHILIPS, "And the Nintendo CD machine with Philips? It never came out at all.",
  [c('philips', [-5.0, -3.4], 'shrug', ['facepalm', 'never']), c('lincoln', [-3.6, -2.6], 'embarrassed', face=-1, prop='contract')],
  cam('mid', ['philips', 'lincoln'], 'in', 15), [['never', cam('close', 'philips', 'push', 10)]],
  card={'big': 'NEVER RELEASED', 'at': 'never', 'color': 'slate'}, level=2)
b('payoff', LOT, "Sony's revenge was called the PlayStation. The first console ever to sell over one hundred million.",
  [c('ken', [-1.0, 0.0], 'proud', ['present', 'PlayStation', 'cheer', 'hundred'], prop='console:#c9c9d2'), c('gamer', [1.0, 0.0], 'dance', ['cheer', 'hundred'], prop='gamepad', face=-1)],
  cam('wide', ['ken', 'gamer'], 'crane', 0), [['PlayStation', cam('close', 'ken', 'push', 10)], ['hundred', cam('mid', ['ken', 'gamer'], 'in', 10)]],
  card={'big': '100 MILLION+', 'sub': 'SONY\'S REVENGE', 'at': 'hundred', 'color': 'lemon'}, level=3)
outro(LOT, [c('ken', [-1.0, 0.0], 'wave', prop='console:#c9c9d2'), c('gamer', [1.0, 0.0], 'wave', prop='gamepad', face=-1)], ['ken', 'gamer'])
make('2026-12-09-t1', {'highlight': ['dumped', 'Nintendo', 'Sony', 'Philips', 'Not', 'furious', 'never', 'PlayStation', 'hundred'], 'caps': CAPS})

# ---------------- T2: the craziest number – the 3-word speech
b('hook', E3P, "Sony's most famous speech had just three words.",
  [c('race', [0.0, 0.2], 'talk', ['smug', 'three'], prop='mic')],
  cam('close', 'race', 'in', 10), [['three', cam('mid', 'race', 'orbitL', 10)]],
  card={'big': '3 WORDS', 'sub': 'THE WHOLE SPEECH', 'at': 0, 'color': 'lemon'})
b('setup', E3, "May nineteen ninety-five. The very first E3, a giant video game show in Los Angeles.",
  [c('reporter', [-1.2, 0.4], 'talk', ['point', 'E3'], prop='mic'), c('fan', [1.2, 0.6], 'excited', ['cheer', 'giant'], face=-1)],
  cam('wide', ['reporter', 'fan'], 'in', 0), [['giant', cam('mid', 'fan', 'in', 10)]],
  card={'big': 'E3 1995', 'sub': 'LOS ANGELES', 'at': 'E3', 'color': 'mint'})
b('mock', E3S, "Sega goes first. Their new Sega Saturn costs three hundred ninety-nine dollars, and it's already in some stores.",
  [c('kalinske', [0.0, 0.2], 'smug', ['present', 'Saturn', 'point', 'stores'], prop='sign:$399')],
  cam('mid', 'kalinske', 'in', 10), [['three', cam('close', 'kalinske', 'push', 0)]],
  card={'big': '$399', 'sub': 'SEGA SATURN', 'at': 'three', 'color': 'berry'})
b('esc1', E3P, "Then Sony's Steve Race walks up to the microphone. He says: Two. Ninety. Nine.",
  [c('race', [0.0, 0.2], 'idle', ['talk', 'Two', 'smug', 'Nine'], prop='mic', enter=[-6, 0.2])],
  cam('mid', 'race', 'in', 10), [['Two', cam('close', 'race', 'push', 0)]],
  card={'big': '$299', 'at': 'Two', 'color': 'lemon'}, level=1)
b('esc2', E3P, "And walks off. That's one hundred dollars cheaper. The crowd goes wild.",
  [c('fan', [-0.8, 0.6], 'cheer', ['dance', 'wild']), c('kalinske', [1.2, 0.4], 'shock', ['facepalm', 'cheaper'], prop='sign:$399', face=-1)],
  cam('wide', ['fan', 'kalinske'], 'orbitR', 10), [['cheaper', cam('close', 'kalinske', 'push', -10)], ['wild', cam('mid', 'fan', 'in', 10)]],
  card={'big': '$100 CHEAPER', 'at': 'hundred', 'color': 'mint'}, level=2, fx='flash')
b('esc3', STORE, "The PlayStation became the first console ever to sell over one hundred million.",
  [c('gamer', [-1.0, -0.2], 'dance', ['cheer', 'hundred'], prop='gamepad'), c('race', [1.0, -0.2], 'present', ['proud', 'hundred'], prop='console:#c9c9d2', face=-1)],
  cam('wide', ['gamer', 'race'], 'in', 10), [['hundred', cam('mid', ['gamer', 'race'], 'crane', 0)]],
  card={'big': '100 MILLION+', 'at': 'hundred', 'color': 'lemon'}, level=3)
b('payoff', E3P, "Probably the shortest speech in video game history. Three words. Two. Ninety. Nine.",
  [c('race', [0.0, 0.2], 'wink', ['wave', 'Three', 'smug', 'Nine'], prop='mic')],
  cam('mid', 'race', 'orbitL', 10), [['Three', cam('close', 'race', 'in', 0)]],
  card={'big': '299', 'sub': 'THE END', 'at': 'Two', 'color': 'mint'})
outro(E3P, [c('race', [-0.8, 0.2], 'wave', prop='mic'), c('kalinske', [1.2, 0.4], 'facepalm', face=-1)], ['race', 'kalinske'])
make('2026-12-09-t2', {'highlight': ['three', 'Sega', 'Two', 'Ninety', 'Nine', 'cheaper', 'wild', 'hundred'], 'caps': CAPS})

# ---------------- T3: side story – the $75 box
b('hook', GARAGE, "A box from a seventy-five dollar auction hid a gaming legend.",
  [c('finder', [-0.6, -0.4], 'shock', ['present', 'legend'], prop='console')],
  cam('close', 'finder', 'in', 10), [['legend', cam('mid', 'finder', 'orbitR', 10)]],
  card={'big': '$75', 'sub': 'A BOX OF OLD STUFF', 'at': 0, 'color': 'lemon'})
b('setup', CES, "In nineteen ninety-one, Sony and Nintendo planned a Super Nintendo with a CD drive. Its name: Play Station.",
  [c('ken', [0.0, 0.2], 'present', ['cheer', 'Play'], prop='console')],
  cam('mid', 'ken', 'in', 10), [['Play', cam('close', 'ken', 'push', 0)]],
  card={'big': 'PLAY STATION', 'sub': 'SONY + NINTENDO', 'at': 'Play', 'color': 'mint'})
b('mock', CES2, "Then Nintendo dumped Sony for Philips. The project died, and the few test machines vanished.",
  [c('lincoln', [-0.8, 0.2], 'laugh', ['wave', 'dumped'], prop='sign:PHILIPS!'), c('ken', [1.2, 0.4], 'cry', ['sad', 'vanished'], prop='console', face=-1)],
  cam('mid', ['lincoln', 'ken'], 'in', 10, focus='ken'), [['vanished', cam('close', 'ken', 'push', -10)]],
  card={'big': 'VANISHED', 'at': 'vanished', 'color': 'slate'}, fx='shake')
b('esc1', GARAGE, "Years later, a man in America bought a pile of old stuff from a company that went bust. Seventy-five dollars.",
  [c('finder', [-0.6, -0.4], 'count', ['shrug', 'Seventy'], prop='money', enter=[6, -0.4])],
  cam('wide', 'finder', 'in', 10), [['Seventy', cam('close', 'finder', 'push', 0)]],
  card={'big': '$75', 'at': 'Seventy', 'color': 'lemon'}, level=1)
b('esc2', GARAGE, "In twenty fifteen, his family looked in the attic. And there it was. A lost Nintendo Play Station.",
  [c('finder', [-0.6, -0.4], 'think', ['shock', 'there', 'present', 'Play'], prop='console')],
  cam('mid', 'finder', 'in', -10), [['there', cam('close', 'finder', 'push', 0)]],
  card={'big': 'FOUND IT!', 'sub': 'IN THE ATTIC', 'at': 'there', 'color': 'mint'}, level=2, fx='shake')
b('payoff', AUCTION, "In twenty twenty, it sold for three hundred sixty thousand dollars. Not bad for a seventy-five dollar box.",
  [c('auctioneer', [1.2, 0.4], 'slam', ['point', 'sold'], prop='sign:SOLD!', face=-1), c('finder', [-1.0, 0.6], 'dizzy', ['dance', 'Not'])],
  cam('wide', ['auctioneer', 'finder'], 'in', 0), [['three', cam('close', 'finder', 'push', 10)], ['Not', cam('mid', ['auctioneer', 'finder'], 'orbitL', 10)]],
  card={'big': '$360,000', 'sub': 'FOR A $75 BOX', 'at': 'three', 'color': 'lemon'}, level=3, fx='flash')
outro(AUCTION, [c('finder', [-1.0, 0.6], 'wave', prop='console'), c('auctioneer', [1.2, 0.4], 'cheer', face=-1)], ['finder', 'auctioneer'])
make('2026-12-09-t3', {'highlight': ['seventy-five', 'Play', 'Station', 'dumped', 'vanished', 'attic', 'three', 'sixty', 'thousand'], 'caps': CAPS})
