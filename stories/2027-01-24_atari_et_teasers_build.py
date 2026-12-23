# Generator for the 3 teaser Shorts of the 2027-01-24 Atari E.T. long video (vertical, cine). Made 2026-12-23 as stock.
# python3 stories/2027-01-24_atari_et_teasers_build.py <jobs root>   -> <root>/2027-01-24-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_atari_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-24_atari_et_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cm=cam('wide', on, 'out', 0), cms=[])
def make(name, extra):
    s = {'style': 'cine', 'slug': 'atari_' + name, 'length': 'teaser', 'teaser_for': '2027-01-24_1_atari_et_buried_game',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, '2027-01-24-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['twenty-five million dollars', '$25 million'], ['five weeks', '5 weeks'], ['nineteen eighty-three', '1983'], ['two thousand fourteen', '2014'],
        ['thirteen hundred', '1,300'], ['fifteen hundred dollars', '$1,500'], ['two hundred thousand dollars', '$200,000'], ['three and a half million', '3.5 million']]
B.clear(); _n[0] = 0
# ---------------- T1: 25 million + 5 weeks + dumb idea
b('hook', ATARI_HQ, "Atari paid twenty-five million dollars for one game license. Then gave one man five weeks.",
  [C('kassar', [-5.0, -3.4], 'count', 'present proud', prop='money'), C('wars', [-3.6, -2.6], 'shock', 'nervous', face=-1, enter=[0, -0.8])],
  card=('$25 MILLION', '5 WEEKS', 'lemon', 0), fx='shake')
b('mock', ATARI_HQ, "Even Atari's own boss thought it was a dumb idea. But the deal was signed. So Howard Warshaw got to work.",
  [C('kassar', [-5.0, -3.4], 'cross', 'laugh smug', prop='money'), C('wars', [-3.6, -2.6], 'determined', 'wave', face=-1)],
  card=('"A DUMB IDEA"', None, 'berry', .2))
b('setup', OFFICE_N, "A game normally takes months. Warshaw had five weeks. He worked day and night, and never tested it with kids.",
  [C('wars', [-1.4, -0.8], 'type', 'nervous sleep shock', prop='laptop')],
  card=('NEVER TESTED', None, 'slate', .6))
b('esc1', STUDIO, "Steven Spielberg asked: couldn't you do something more like Pac-Man? But Warshaw kept his plan.",
  [C('wars', [-1.6, 1.0], 'pitch', 'present shrug', prop='tablet'), C('spiel', [1.6, 0.9], 'think', 'point confused', face=-1, enter=[6, 0.9])],
  card=('"MORE LIKE PAC-MAN?"', None, 'berry', .5))
b('esc2', TOYSTORE, "Atari made about five million copies. Christmas shoppers bought about one and a half million.",
  [C('clerk', [-1.6, 0.4], 'count', 'cheer shrug', prop='cart:E.T.'), C('gran', [1.6, 0.4], 'excited', 'point', face=-1, prop='money')],
  card=('5M MADE', '1.5M SOLD', 'lemon', .5))
b('payoff', TOYSTORE_R, "Then millions came back. Five weeks of work. Twenty-five million dollars. And a mountain of games nobody wanted.",
  [C('clerk', [-1.6, 0.4], 'facepalm', 'cry slam', prop='cart:E.T.'), C('trucker', [1.6, 0.4], 'shrug', 'laugh', face=-1, prop='cardboardBox', enter=[6, 0.4])],
  card=('MILLIONS RETURNED', None, 'berry', .45), fx='shake')
outro(ATARI_BAD, [C('kassar', [-5.0, -3.4], 'facepalm', ''), C('wars', [-3.6, -2.6], 'wave', '', prop='cart:E.T.', face=-1)], ['kassar', 'wars'])
make('t1', {'caps': CAPS, 'highlight': ['Atari', 'five', 'weeks', 'million', 'game', 'dumb']})

# ---------------- T2: the dig and the auction
b('hook', DIG2, "Gamers once dug up a desert to find a game Atari buried.",
  [C('arch', [-1.6, 0.8], 'cheer', 'dance point', prop='shovel'), C('digger', [1.6, 0.8], 'present', 'excited', prop='cart:E.T.', face=-1)],
  card=('DUG UP', 'A BURIED GAME', 'lemon', 0), fx='shake')
b('setup', DESERT_N, "In nineteen eighty-three, Atari dumped truckloads of unsold games in a New Mexico landfill. And poured concrete on top.",
  [C('trucker', [-1.6, 0.8], 'present', 'slam point', prop='cart:E.T.'), C('digger', [1.6, 0.8], 'determined', 'slam', face=-1, prop='shovel')],
  card=('CONCRETE', 'ON TOP', 'slate', .6))
b('setup', LIVING_N, "The rumor? Three and a half million E.T. games. For thirty years, nobody knew if it was true.",
  [C('fan', [-0.8, -3.6], 'think', 'confused shrug', prop='cart:E.T.'), C('fan2', [0.8, -3.6], 'suspicious', 'think', face=-1, prop='coffee')],
  card=('TRUE OR LEGEND?', None, 'slate', .6))
b('esc1', DIG, "In two thousand fourteen, a crowd watched diggers go thirty feet down. And then a worker pulled out a cartridge!",
  [C('digger', [-1.6, 0.8], 'cheer', 'present dance', prop='cart:E.T.'), C('wars', [1.6, 0.8], 'shock', 'cheer', face=-1)],
  card=('FOUND IT!', None, 'lemon', .75), fx='shake')
b('esc2', DIG2, "They found about thirteen hundred games. But only one in ten was E.T. The myth was only half true.",
  [C('arch', [-1.6, 0.8], 'present', 'point shrug', prop='cart:E.T.'), C('digger', [1.6, 0.8], 'laugh', 'cheer', face=-1, prop='shovel')],
  card=('1 IN 10 WAS E.T.', None, 'mint', .5))
b('payoff', LOT, "Then the city sold them online. One E.T. cartridge went for over fifteen hundred dollars. More than thirty times its price. Maybe burying it was the best thing that ever happened to it.",
  [C('bidder', [-1.6, 0.4], 'count', 'cheer present', prop='money', enter=[-6, 0.4]), C('fan', [1.6, 0.4], 'excited', 'cheer', face=-1, prop='cart:E.T.')],
  card=('$1,500', 'FOR ONE E.T. GAME', 'lemon', .5))
outro(LOT, [C('digger', [-1.6, 0.0], 'wave', '', prop='shovel'), C('bidder', [1.6, 0.1], 'cheer', '', face=-1, prop='cart:E.T.')], ['digger', 'bidder'])
make('t2', {'caps': CAPS, 'highlight': ['Atari', 'buried', 'concrete', 'desert', 'games', 'E.T.', 'million']})

# ---------------- T3: Warshaw's side story (online the next day)
b('hook', AIRPORT, "A free trip to Hawaii. For making the worst game ever?",
  [C('wars', [-1.4, 0.8], 'excited', 'cheer dance', prop='briefcase', enter=[-6, 0.8])],
  card=('FREE HAWAII TRIP', None, 'sky', 0), fx='shake')
b('setup', OFFICE, "Howard Warshaw was Atari's star programmer. He had already made Yars' Revenge, and the game of Raiders of the Lost Ark.",
  [C('wars', [-1.4, -0.8], 'type', 'proud present', prop='laptop')],
  card=('STAR PROGRAMMER', None, 'mint', .4))
b('setup', OFFICE, "For E.T., Atari offered him two hundred thousand dollars, a trip to Hawaii, and just five weeks.",
  [C('wars', [-1.4, -0.8], 'phone', 'cheer shock', prop='phone'), C('kassar', [1.6, -0.6], 'present', 'proud', face=-1, prop='cheque:$200,000', enter=[6, -0.6])],
  card=('$200,000', '+ HAWAII', 'lemon', .5))
b('esc1', LIVING_N, "He finished on time. But kids kept falling into holes in the game. And it flopped.",
  [C('kid', [-0.8, -3.6], 'angry', 'sad facepalm', prop='gamepad'), C('kid2', [0.8, -3.6], 'laugh', 'point', face=-1, prop='popcorn')],
  card=('FALL. CLIMB. FALL.', None, 'slate', .6))
b('esc2', OFFICE, "Warshaw jokes that he has the greatest range of any game designer ever. One of Atari's best games, and one of its worst.",
  [C('wars', [-1.4, -0.8], 'laugh', 'wink proud', prop='cart:E.T.')],
  card=('"GREATEST RANGE"', None, 'mint', .3))
b('esc3', MUSEUM, "Today, an E.T. cartridge sits in the Smithsonian. And Warshaw became a therapist, a doctor who helps people with their feelings.",
  [C('curator', [-1.6, 0.6], 'present', 'proud point', prop='cart:E.T.', enter=[-6, 0.6]), C('wars', [1.6, 0.6], 'wave', 'proud', face=-1, enter=[6, 0.6], prop='book')],
  card=('IN A MUSEUM', None, 'sky', .3))
b('payoff', OFFICE, "Perfect job. Plenty of gamers need help after falling into all those holes.",
  [C('wars', [-1.4, -0.8], 'laugh', 'wink shrug', prop='book'), C('fan', [1.6, -0.6], 'facepalm', 'laugh', face=-1, prop='gamepad', enter=[6, -0.6])],
  card=('PERFECT JOB', None, 'lemon', .1))
outro(OFFICE, [C('wars', [-1.4, -0.8], 'wave', '', prop='book'), C('fan', [1.6, -0.6], 'facepalm', '', face=-1, prop='gamepad')], ['wars', 'fan'])
make('t3', {'caps': CAPS, 'highlight': ['Hawaii', 'Warshaw', 'worst', 'game', 'holes', 'therapist']})
