# Generator for the 3 teaser Shorts of the 2027-03-21 "Mario movie" long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread I).
# python3 stories/2027-03-21_mario_movie_teasers_build.py <jobs root>   -> <root>/2027-03-21-t1/story.json ... (t3 = 2027-03-22)
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_mario_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-21_mario_movie_long_build.py')).read())
POS['boardroom'] = [(-5.0, -3.4), (-3.6, -2.6)]
FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def make(name, date, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-03-21_1_mario_movie_flop_then_billion',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, date + '-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
def outro(loc, a, b2):
    ps = POS[loc['type']]
    cast = [c(a[0], list(ps[0]), [a[1]], ''), c(b2[0], list(ps[1]), [b2[1]], '', face=-1)]
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': [a[0], b2[0]], 'move': 'out', 'yaw': 0}, cams=[])
CAPS = [['nineteen ninety-three', '1993'], ['two thousand twenty-three', '2023'], ['two million dollars', '$2 million'], ['forty million dollars', '$40 million'], ['thirty-nine million dollars', '$39 million'],
        ['five hundred million dollars', '$500 million'], ['one point three billion dollars', '$1.3 billion'], ['a billion dollars', '$1 billion'], ['thirty times', '30x'], ['nine writers', '9 writers']]
B.clear(); _n[0] = 0
# ---------------- T1: the weird movie
D('hook', LABDINO, "Mario's first movie turned Goombas into tiny-headed lizards.",
  ('dir2', ['present', 'laugh', 'point', 'proud'], {'prop': 'sign:GOOMBA'}), ('kid', ['shock', 'scared', 'surprised'], {'in': True}),
  card=K('TINY-HEAD GOOMBAS', 0, 'berry', 'MARIO MOVIE, 1993'), fx='shake')
D('setup', STUDIO, "In nineteen ninety-three, Mario got a live-action movie. Nintendo let the filmmakers do almost whatever they wanted.",
  ('joffe', ['present', 'point', 'cheer', 'proud'], {'prop': 'contract'}), ('nexec', ['nod', 'shrug', 'wave'], {'in': True}),
  card=K('1993', 'nineteen', 'sky', 'LIVE-ACTION MARIO'))
D('mock', SCRIPT, "A producer said the game has no story. So at least nine writers invented one, and the script kept changing.",
  ('w1', ['type', 'think', 'facepalm', 'type'], {'prop': 'laptop'}), ('w2', ['write', 'shrug', 'think'], {'in': True, 'prop': 'paper'}),
  card=K('9 WRITERS', 'nine', 'lemon', 'NO STORY IN THE GAME'))
D('esc1', SETS, "The result was Dinohattan, a New York where dinosaurs turned into people. Kids went: wait, that's not Mario.",
  ('dir1', ['present', 'point', 'cheer', 'proud'], {'prop': 'clapper'}), ('kid', ['confused', 'shock', 'sad'], {'in': True}),
  card=K('DINOHATTAN', 'Dinohattan', 'sky', 'DINOSAUR NEW YORK'))
D('esc2', NEWS2, "Fans did not show up. It earned about thirty-nine million dollars. It had cost over forty million.",
  ('anchor', ['talk', 'point', 'shrug', 'sad'], {'prop': 'cheque:$39 MILLION'}), ('critic', ['laugh', 'smug', 'cross'], {'in': True}),
  card=K('$39M vs $40M+', 'thirty-nine', 'berry', 'A FLOP'), fx='shake')
D('payoff', CINEMA2, "The star later said it was the worst thing he ever did. Even a warp pipe couldn't save that one.",
  ('actor', ['sad', 'facepalm', 'shrug', 'cry'], {'prop': 'paper'}), ('actor2', ['laugh', 'shrug', 'facepalm'], {'in': True}),
  card=K('"WORST THING I EVER DID"', 'worst', 'berry'), fx='shake')
outro(CINEMA2, ('actor', 'facepalm'), ('actor2', 'shrug'))
make('t1', '2027-03-21', 'mario_movie_goombas_tiny_heads', {'caps': CAPS, 'highlight': ['Mario', 'Goombas', 'Dinohattan', 'nine', 'million', 'worst']})
# ---------------- T2: the numbers
D('hook', PARTY, "One Mario movie flopped. Another made a billion dollars.",
  ('mario', ['cheer', 'dance', 'present', 'cheer'], {'prop': 'trophy'}), ('luigi', ['clap', 'cheer', 'dance'], {'in': True}),
  card=K('FLOP vs $1 BILLION', 0, 'lemon', 'TWO MARIO MOVIES'), fx='shake')
D('setup', NEWS2, "The first came out in nineteen ninety-three. It cost more than forty million dollars and earned about thirty-nine million.",
  ('anchor', ['talk', 'present', 'point', 'sad'], {'prop': 'cheque:$39 MILLION'}), ('critic', ['think', 'smug', 'cross'], {'in': True}),
  card=K('COST $40M+. EARNED $39M.', 'forty', 'berry'))
D('mock', MUSEUM, "Critics did not like it. And two weeks later, Jurassic Park arrived, with dinosaurs that looked much more real.",
  ('kid2', ['sad', 'point', 'shock', 'scared'], {}), ('kid', ['shock', 'surprised', 'clap'], {'in': True}),
  card=K('JURASSIC PARK', 'Jurassic', 'mint', 'TWO WEEKS LATER'))
D('esc1', NINT3, "Nintendo got nervous about Mario movies. For many years, Mario stayed in video games. Mario Kart was a lot safer.",
  ('nboss', ['sad', 'think', 'cross', 'shrug'], {'prop': 'trophy'}), ('nexec', ['sad', 'nod', 'facepalm'], {'in': True}),
  card=K('MARIO STAYS HOME', 'nervous', 'sky'))
D('esc2', NEWS3, "Then in two thousand twenty-three, Mario came back as a cartoon. In just a few weeks, it passed five hundred million dollars.",
  ('anchor', ['talk', 'present', 'cheer', 'point'], {'prop': 'cheque:$500 MILLION'}), ('critic', ['shock', 'surprised', 'clap'], {'in': True}),
  card=K('$500 MILLION', 'five hundred', 'mint', 'IN A FEW WEEKS'), fx='shake')
D('payoff', NEWS4, "In the end it earned more than one point three billion dollars. That's over thirty times the old movie. Same plumber.",
  ('anchor', ['shock', 'present', 'cheer', 'dance'], {'prop': 'cheque:$1.3 BILLION'}), ('critic', ['scared', 'shock', 'cheer'], {'in': True}),
  card=K('30X THE MONEY', 'thirty', 'mint', 'SAME PLUMBER'), fx='shake')
outro(NEWS4, ('anchor', 'cheer'), ('critic', 'shock'))
make('t2', '2027-03-21', 'mario_movie_flop_vs_billion', {'caps': CAPS, 'highlight': ['Mario', 'billion', 'million', 'thirty', 'flopped', 'Jurassic']})
# ---------------- T3: the tea (online next day)
D('hook', STUDIO, "He visited Nintendo every day with a different kind of tea.",
  ('joffe', ['present', 'cheer', 'wink', 'proud'], {'prop': 'coffee'}), ('nexec', ['bored', 'cross', 'shrug'], {'in': True}),
  card=K('A NEW TEA EVERY DAY', 0, 'lemon', 'FOR THE MARIO MOVIE'), fx='shake')
D('setup', STUDIO, "Producer Roland Joffé wanted the Mario movie so badly, he flew to Japan and kept coming back. Different tea, same pitch.",
  ('joffe', ['pitch', 'present', 'point', 'cheer'], {'prop': 'paper'}), ('nexec', ['bored', 'shrug', 'think'], {'in': True}),
  card=K('ROLAND JOFFÉ', 'Joffé', 'sky', 'TEA. TEA. TEA.'))
D('esc1', NINT2, "In the end, Nintendo said yes. About two million dollars, and a lot of freedom for the filmmakers.",
  ('nboss', ['think', 'smile', 'thumbs', 'cheer'], {'prop': 'contract'}), ('joffe', ['cheer', 'clap', 'dance'], {'in': True, 'prop': 'cheque:$2 MILLION'}),
  card=K('$2 MILLION + FREEDOM', 'two', 'mint'))
D('esc2', SETS, "That freedom made Dinohattan, Goombas with tiny heads, and a giant Yoshi puppet that needed a whole team.",
  ('dir1', ['present', 'point', 'laugh', 'proud'], {'prop': 'sign:YOSHI'}), ('dir2', ['clap', 'cheer', 'laugh'], {'in': True}),
  card=K('GIANT YOSHI', 'Yoshi', 'lemon', 'NEEDED A WHOLE TEAM'))
D('esc3', NINT3, "Later, Miyamoto explained it. Nintendo had only licensed Mario, so the people who made Mario had no say.",
  ('miya', ['talk', 'point', 'think', 'shrug'], {'prop': 'paper'}), ('nboss', ['sad', 'think', 'cross'], {'in': True}),
  card=K('ONLY A LICENSE', 'licensed', 'sky', 'NO SAY'))
D('payoff', STUDIO, "So the tea worked. The movie did not.",
  ('joffe', ['sad', 'shrug', 'cry', 'facepalm'], {'prop': 'coffee'}), ('nexec', ['laugh', 'smug', 'point'], {'in': True}),
  card=K('THE TEA WORKED', 'tea', 'berry', 'THE MOVIE DID NOT'), fx='shake')
outro(STUDIO, ('joffe', 'facepalm'), ('nexec', 'laugh'))
make('t3', '2027-03-22', 'mario_movie_producer_tea', {'caps': CAPS, 'highlight': ['Nintendo', 'tea', 'Yoshi', 'Mario', 'two']})
