# Generator for the 3 teaser Shorts of the 2026-12-27 Disney/Oswald long video (vertical, cine). Other studios' characters only as text.
# python3 stories/2026-12-27_disney_teasers_build.py <jobs root>
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_disney_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-27_disney_oswald_long_build.py')).read())
FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'disney_' + name, 'length': 'teaser', 'teaser_for': '2026-12-27_1_disney_lost_oswald',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
CAPS = story['caps']
B.clear()
# ---------------- T1: the meeting that took everything
b('hook', NYOFFICE2, "Walt Disney lost his first big cartoon star in one meeting.",
  [c('mintz', [-5.0, -3.4], 'smug', ['laugh', 'lost'], prop='sign:OSWALD'), c('walt', [-3.6, -2.6], 'shock', ['cry', 'meeting'], face=-1)],
  cam('mid', ['mintz', 'walt'], 'in', 20, focus='walt'), [['lost', cam('close', 'walt', 'push', -10)]],
  card={'big': 'LOST HIS STAR', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', CINEMA, "Nineteen twenty-seven. Walt creates Oswald the Lucky Rabbit, and the cartoons are a hit.",
  [c('fan2', [1.6, 0.6], 'laugh', ['cheer', 'hit'], prop='sign:OSWALD', face=-1), c('walt', [-1.0, 0.2], 'proud', ['dance', 'hit'], prop='paper', enter=[-6, 0.2])],
  cam('wide', ['walt', 'fan2'], 'in', 0, focus='walt'), [['Oswald', cam('mid', 'fan2', 'in', -10)], ['hit', cam('close', 'walt', 'push', 10)]],
  card={'big': 'OSWALD', 'sub': 'A HIT', 'at': 'Oswald', 'color': 'mint'})
b('mock', NYOFFICE, "So Walt asks businessman Charles Mintz for more money. Mintz says: no. You get less.",
  [c('walt', [-3.6, -2.6], 'pitch', ['shock', 'less'], prop='briefcase', face=-1, enter=[0, -1.0]), c('mintz', [-5.0, -3.4], 'cross', ['laugh', 'no', 'point', 'less'], prop='contract')],
  cam('mid', ['mintz', 'walt'], 'in', 20, focus='mintz'), [['no', cam('close', 'mintz', 'push', 10)], ['less', cam('close', 'walt', 'in', -15)]],
  card={'big': 'LESS MONEY', 'at': 'less', 'color': 'berry'})
b('esc1', NYOFFICE2, "Then the shock. Mintz had hired away most of Walt's artists. And the rabbit belonged to Universal.",
  [c('mintz', [-5.0, -3.4], 'present', ['smug', 'artists', 'laugh', 'Universal'], prop='sign:OSWALD'), c('walt', [-3.6, -2.6], 'scared', ['cry', 'Universal'], face=-1)],
  cam('mid', ['mintz', 'walt'], 'orbitR', 15, focus='mintz'), [['artists', cam('close', 'walt', 'push', -10)], ['Universal', cam('close', 'mintz', 'in', 10)]], level=1,
  card={'big': 'NOT HIS RABBIT', 'at': 'belonged', 'color': 'slate'}, fx='shake')
b('esc2', STATION_N, "On the long train ride home, Walt comes up with a new character. A mouse.",
  [c('walt', [-1.0, 0.0], 'write', ['think', 'new', 'excited', 'mouse'], prop='sign:MOUSE!', move=[['train', [-0.2, 0.0]]])],
  cam('mid', 'walt', 'in', 10), [['mouse', cam('close', 'walt', 'push', 0)]], level=2,
  card={'big': 'A MOUSE', 'at': 'mouse', 'color': 'lemon'}, fx='flash')
b('esc3', CINEMA2, "Months later, Mickey Mouse becomes a star overnight.",
  [c('fan', [-1.6, 0.6], 'cheer', ['dance', 'star'], prop='sign:MICKEY'), c('walt', [0.4, 0.2], 'proud', ['wave', 'overnight'], face=-1, enter=[6, 0.2])],
  cam('wide', ['fan', 'walt'], 'crane', 0), [['star', cam('close', 'walt', 'push', -10)]], level=3,
  card={'big': 'STAR OVERNIGHT', 'at': 'star', 'color': 'mint'})
b('payoff', UNIBOARD, "And Mintz? About a year later, Universal took the rabbit away from him too.",
  [c('boss', [-5.0, -3.4], 'point', ['smug', 'took'], prop='sign:OSWALD'), c('mintz', [-3.6, -2.6], 'shock', ['cry', 'too'], face=-1, enter=[0, -1.0])],
  cam('mid', ['boss', 'mintz'], 'in', 15, focus='mintz'), [['took', cam('close', 'boss', 'push', 10)], ['too', cam('close', 'mintz', 'in', -10)]],
  card={'big': 'KARMA', 'at': 'too', 'color': 'lemon'}, fx='shake')
outro(UNIBOARD, [c('boss', [-5.0, -3.4], 'wave', prop='sign:OSWALD'), c('mintz', [-3.6, -2.6], 'facepalm', face=-1)], ['boss', 'mintz'])
make('2026-12-27-t1', {'highlight': ['lost', 'Oswald', 'less', 'Universal', 'mouse', 'star', 'too'], 'caps': CAPS})

# ---------------- T2: the craziest twist – traded for a sportscaster
b('hook', STADIUM, "Disney once traded a sports announcer for a cartoon rabbit.",
  [c('michaels', [-0.8, 0.2], 'shock', ['laugh', 'traded'], prop='mic'), c('iger', [1.4, 0.2], 'smug', ['present', 'rabbit'], prop='sign:OSWALD', face=-1)],
  cam('mid', ['michaels', 'iger'], 'in', 10, focus='michaels'), [['rabbit', cam('close', 'iger', 'push', -10)]],
  card={'big': 'TRADED!', 'sub': 'FOR A RABBIT', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', NYOFFICE2, "Back in nineteen twenty-eight, Walt Disney lost his rabbit Oswald to Universal in a nasty contract fight.",
  [c('mintz', [-5.0, -3.4], 'smug', ['laugh', 'lost'], prop='sign:OSWALD'), c('walt', [-3.6, -2.6], 'sad', ['cry', 'fight'], face=-1, enter=[0, -1.0])],
  cam('mid', ['mintz', 'walt'], 'in', 20, focus='walt'), [['lost', cam('close', 'walt', 'push', -10)]],
  card={'big': '1928', 'sub': 'OSWALD LOST', 'at': 'nineteen', 'color': 'slate'})
b('mock', NEWS06, "For seventy-eight years, the rabbit belonged to someone else.",
  [c('boss', [1.6, -0.6], 'smug', ['wink', 'someone'], prop='sign:OSWALD', face=-1), c('anchor', [-1.6, -0.6], 'talk', ['sad', 'years'], prop='mic')],
  cam('mid', ['boss', 'anchor'], 'in', 10, focus='boss'), [['someone', cam('close', 'boss', 'push', -10)]],
  card={'big': '78 YEARS', 'at': 'seventy-eight', 'color': 'slate'})
b('esc1', STADIUM, "Then in twenty oh six, sportscaster Al Michaels wanted to leave Disney's channel for NBC, which is part of the same company as Universal.",
  [c('michaels', [-0.8, 0.2], 'pitch', ['wave', 'leave', 'nervous', 'Universal'], prop='contract', enter=[-6, 0.2]), c('iger', [1.4, 0.2], 'think', ['suspicious', 'NBC'], face=-1)],
  cam('wide', ['michaels', 'iger'], 'in', 10, focus='michaels'), [['leave', cam('mid', 'michaels', 'in', 10)], ['Universal', cam('close', 'iger', 'push', -10)]], level=1,
  card={'big': 'AL MICHAELS', 'sub': 'SPORTS ANNOUNCER', 'at': 'Al', 'color': 'mint'})
b('esc2', STADIUM, "Disney's boss Bob Iger said: fine. Take Al. But we want a few golf rights, some Olympic clips, and the rabbit.",
  [c('iger', [1.4, 0.2], 'smug', ['count', 'golf', 'point', 'rabbit'], prop='contract', face=-1), c('michaels', [-0.8, 0.2], 'surprised', ['laugh', 'rabbit'], prop='mic')],
  cam('mid', ['iger', 'michaels'], 'orbitR', 10, focus='iger'), [['golf', cam('close', 'iger', 'push', -10)], ['rabbit', cam('close', 'michaels', 'in', 10)]], level=2,
  card={'big': '...AND THE RABBIT', 'at': 'rabbit', 'color': 'berry'}, fx='shake')
b('esc3', NEWS06, "Deal. Al went to NBC. And Oswald came home to Disney.",
  [c('anchor', [-1.6, -0.6], 'present', ['cheer', 'home'], prop='sign:OSWALD'), c('iger', [1.6, -0.6], 'proud', ['clap', 'home'], face=-1, enter=[6, -0.6])],
  cam('mid', ['anchor', 'iger'], 'in', 10, focus='anchor'), [['home', cam('wide', ['anchor', 'iger'], 'crane', 0)]], level=3,
  card={'big': 'HOME AGAIN', 'at': 'home', 'color': 'lemon'}, fx='flash')
b('payoff', STADIUM, "A famous announcer, traded for a cartoon rabbit. One reporter called it the prodigal rabbit coming home.",
  [c('michaels', [-0.8, 0.2], 'shrug', ['facepalm', 'rabbit', 'laugh', 'home'], prop='mic'), c('iger', [1.4, 0.2], 'present', ['wink', 'home'], prop='sign:OSWALD', face=-1)],
  cam('wide', ['michaels', 'iger'], 'orbitR', 10), [['rabbit', cam('close', 'michaels', 'push', 10)], ['home', cam('close', 'iger', 'in', -10)]],
  card={'big': '"THE PRODIGAL RABBIT"', 'at': 'prodigal', 'color': 'mint'})
outro(STADIUM, [c('michaels', [-0.8, 0.2], 'wave', prop='mic'), c('iger', [1.4, 0.2], 'wave', prop='sign:OSWALD', face=-1)], ['michaels', 'iger'])
make('2026-12-27-t2', {'highlight': ['traded', 'rabbit', 'Oswald', 'Al', 'golf', 'home', 'prodigal'], 'caps': CAPS})

# ---------------- T3: side story – "Disney's Folly"
b('hook', NEWS, "Hollywood called Walt Disney's first movie a folly.",
  [c('critic', [1.6, -0.6], 'laugh', ['point', 'folly'], prop='paper', face=-1)],
  cam('mid', 'critic', 'in', 10), [['folly', cam('close', 'critic', 'push', -10)]],
  card={'big': '"DISNEY\'S FOLLY"', 'at': 0, 'color': 'slate'}, fx='shake')
b('setup', STUDIO2, "In the nineteen-thirties, Walt wanted a cartoon as long as a real movie. Snow White and the Seven Dwarfs.",
  [c('walt', [-1.4, -1.0], 'pitch', ['present', 'Snow'], prop='sign:SNOW WHITE', enter=[-6, -1.0]), c('roy', [1.4, -1.0], 'shock', ['nervous', 'movie'], prop='money', face=-1)],
  cam('mid', ['walt', 'roy'], 'in', 10, focus='walt'), [['movie', cam('close', 'roy', 'push', -10)], ['Snow', cam('close', 'walt', 'in', 10)]],
  card={'big': 'SNOW WHITE', 'at': 'Snow', 'color': 'mint'})
b('mock', NEWS, "People laughed. A folly means a crazy mistake. Who would watch a cartoon for over an hour?",
  [c('critic', [1.6, -0.6], 'laugh', ['smug', 'mistake', 'shrug', 'hour'], prop='paper', face=-1), c('anchor', [-1.6, -0.6], 'talk', ['laugh', 'hour'], prop='mic')],
  cam('mid', ['critic', 'anchor'], 'in', 10, focus='critic'), [['mistake', cam('close', 'critic', 'push', -10)]],
  card={'big': 'A CRAZY MISTAKE?', 'at': 'folly', 'color': 'slate'})
b('esc1', STUDIO2, "It took about three years, seven hundred fifty artists, and about one and a half million dollars.",
  [c('walt', [-1.4, -1.0], 'write', ['count', 'artists', 'determined', 'million'], prop='paper'), c('roy', [1.4, -1.0], 'count', ['dizzy', 'million'], prop='money', face=-1)],
  cam('mid', ['walt', 'roy'], 'orbitR', 10), [['artists', cam('close', 'walt', 'push', 10)], ['million', cam('close', 'roy', 'in', -10)]], level=1,
  card={'big': '~$1.5 MILLION', 'at': 'half', 'color': 'berry'})
b('esc2', CINEMA3, "At the premiere in nineteen thirty-seven, the audience stood up and cheered.",
  [c('fan2', [1.6, 0.6], 'cry', ['cheer', 'stood'], prop='popcorn', face=-1), c('walt', [-1.2, 0.2], 'nervous', ['proud', 'cheered'], enter=[-6, 0.2])],
  cam('wide', ['walt', 'fan2'], 'in', 0, focus='walt'), [['cheered', cam('mid', 'fan2', 'in', -10)]], level=2,
  card={'big': '1937', 'sub': 'STANDING OVATION', 'at': 'premiere', 'color': 'lemon'}, fx='flash')
b('esc3', NEWS, "The folly made about eight million dollars.",
  [c('anchor', [-1.6, -0.6], 'talk', ['cheer', 'eight'], prop='mic'), c('critic', [1.6, -0.6], 'shock', ['facepalm', 'eight'], prop='paper', face=-1)],
  cam('mid', ['anchor', 'critic'], 'in', 10, focus='critic'), [['eight', cam('close', 'critic', 'push', -10)]], level=3,
  card={'big': '~$8 MILLION', 'at': 'eight', 'color': 'lemon'})
b('payoff', OSCARS, "And Walt got an Oscar for it. One normal statue, plus seven tiny ones. One for each dwarf. Some folly.",
  [c('presenter', [-1.6, 0.4], 'present', ['clap', 'Oscar'], prop='trophy', face=1), c('walt', [0.6, 0.2], 'surprised', ['cheer', 'seven', 'wink', 'folly'], prop='trophy', face=-1, enter=[6, 0.2])],
  cam('wide', ['presenter', 'walt'], 'in', 0, focus='walt'), [['seven', cam('close', 'walt', 'push', -10)], ['folly', cam('mid', 'walt', 'orbitL', 10)]],
  card={'big': '1 + 7 OSCARS', 'at': 'seven', 'color': 'lemon'}, fx='shake')
outro(OSCARS, [c('walt', [0.6, 0.2], 'wave', prop='trophy', face=-1), c('presenter', [-1.6, 0.4], 'clap', face=1)], ['walt', 'presenter'])
make('2026-12-28-t3', {'highlight': ['folly', 'Snow', 'laughed', 'million', 'cheered', 'Oscar', 'seven'], 'caps': CAPS + [['three years', '3 years']]})
