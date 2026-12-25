# Generator for the 3 teaser Shorts of the 2027-03-10 Back to the Future long video (vertical, cine). Made 2026-12-25 as stock (Lang-Thread F).
# python3 stories/2027-03-10_back_to_the_future_teasers_build.py <jobs root>   -> <root>/2027-03-10-t1/story.json ... (t3 = 2027-03-11)
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_bttf_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-10_back_to_the_future_long_build.py')).read())
POS['boardroom'] = [(-5.0, -3.4), (-3.6, -2.6)]
FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def make(name, date, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-03-10_1_back_to_the_future_forty_nos',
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
CAPS = [['nineteen eighty-five', '1985'], ['nineteen eighty-one', '1981'], ['nineteen eighty-four', '1984'], ['three hundred eighty million dollars', '$380 million'], ['three million dollars', '$3 million'], ['forty', '40']]
B.clear(); _n[0] = 0
# ---------------- T1: forty nos
D('hook', DISNEY, "Forty studios said no to Back to the Future. Even Disney.",
  ('disney', ['cross', 'angry', 'laugh', 'smug'], {}), ('gale', ['sad', 'present', 'shrug'], {'in': True, 'prop': SCR}),
  card=K('FORTY NOS', 0, 'berry', 'BACK TO THE FUTURE'), fx='shake')
D('setup', WRITE, "Two friends wrote a story about a teenager who travels back in time, and meets his own mom and dad when they were teenagers.",
  ('gale', ['write', 'present', 'point', 'cheer'], {'prop': 'pen'}), ('zem', ['type', 'think', 'excited'], {'in': True, 'prop': 'laptop'}),
  card=K('MEET YOUR PARENTS', 'teenager', 'lemon'))
D('mock', COL, "One studio said it wasn't naughty enough. Another said time travel flops. Disney said the plot was too awkward for them.",
  ('exec2', ['cross', 'smug', 'point', 'laugh'], {'prop': SCR}), ('zem', ['sad', 'confused', 'facepalm'], {'in': True}),
  card=K('"TOO SWEET"', 'naughty', 'berry'))
D('esc1', STUDIO, "More than forty times, over three years. The director worried his career was over.",
  ('exec', ['laugh', 'cross', 'count', 'smug'], {}), ('zem', ['sad', 'cry', 'facepalm'], {'in': True}),
  card=K('40+ REJECTIONS', 'forty', 'lemon', '1981 - 1984'))
D('esc2', UNI, "Then Steven Spielberg said yes. The movie came out in nineteen eighty-five.",
  ('spiel', ['cheer', 'present', 'thumbs', 'proud'], {'prop': SCR}), ('gale', ['jump', 'cheer', 'dance'], {'in': True}),
  card=K('YES!', 'yes', 'mint', 'UNIVERSAL'), fx='shake')
D('payoff', NEWS2, "It earned about three hundred eighty million dollars. The biggest movie of the year. Oops, Disney.",
  ('anchor', ['talk', 'shock', 'present', 'cheer'], {'prop': 'cheque:$381 MILLION'}),
  card=K('$381 MILLION', 'eighty', 'mint', 'BIGGEST OF 1985'), fx='shake')
outro(DISNEY, ('disney', 'facepalm'), ('exec', 'shrug'))
make('t1', '2027-03-10', 'back_to_the_future_forty_studios_said_no', {'caps': CAPS, 'highlight': ['Forty', 'Disney', 'million', 'Spielberg', 'no']})
# ---------------- T2: two jobs
D('hook', SET, "This actor filmed a movie all night, after filming a TV show all day.",
  ('fox', ['bored', 'sleep', 'sad', 'cheer'], {}), ('crew', ['clap', 'cheer', 'wave'], {'in': True, 'prop': 'clapper'}),
  card=K('TV BY DAY, MOVIE BY NIGHT', 0, 'sky'), fx='shake')
D('setup', SET, "In nineteen eighty-four, Eric Stoltz started as Marty in Back to the Future. After about five weeks, the director felt he wasn't right.",
  ('stoltz', ['nervous', 'sad', 'idle'], {}), ('zem', ['think', 'confused', 'sad'], {'in': True, 'prop': 'clapper'}),
  card=K('NOT RIGHT FOR MARTY', 'five', 'berry', 'AFTER 5 WEEKS'))
D('mock', SET, "They wanted Michael J. Fox. But he was busy with a TV show, Family Ties. So he said yes to both.",
  ('fox', ['present', 'point', 'cheer', 'wink'], {}), ('zem', ['present', 'point', 'cheer'], {'in': True}),
  card=K('MICHAEL J. FOX', 'Michael', 'lemon', 'BUSY: FAMILY TIES'))
D('esc1', HOME, "TV by day. Movie by night. He slept about five hours a night, for two months.",
  ('fox', ['type', 'dance', 'sleep', 'sad'], {'prop': 'laptop'}), ('lorraine', ['clap', 'cheer', 'wave'], {'in': True}),
  card=K('5 HOURS OF SLEEP', 'hours', 'mint'))
D('esc2', UNI3, "Switching actors cost about three million dollars, and weeks of reshooting. The studio bosses were not happy.",
  ('sheinberg', ['facepalm', 'sad', 'count', 'shrug'], {'prop': 'money'}), ('exec', ['shock', 'cry', 'sad'], {'in': True}),
  card=K('$3 MILLION EXTRA', 'million', 'berry'))
D('payoff', NEWS2, "But it worked. The movie earned about three hundred eighty million dollars. Best tired actor ever.",
  ('anchor', ['talk', 'shock', 'present', 'cheer'], {'prop': 'cheque:$381 MILLION'}),
  card=K('$381 MILLION', 'eighty', 'mint', 'WORTH THE NAPS'), fx='shake')
outro(SET, ('fox', 'sleep'), ('crew', 'wave'))
make('t2', '2027-03-10', 'back_to_the_future_actor_slept_five_hours', {'caps': CAPS, 'highlight': ['Fox', 'night', 'five', 'million', 'Marty']})
# ---------------- T3: funny details (online next day)
D('hook', UNI2, "Back to the Future was almost called Spaceman from Pluto.",
  ('sheinberg', ['write', 'present', 'proud', 'point'], {'prop': 'paper'}), ('gale', ['shock', 'confused', 'facepalm'], {'in': True}),
  card=K('SPACEMAN FROM PLUTO?!', 0, 'lemon'), fx='shake')
D('setup', UNI2, "A studio boss wrote a memo and asked to change the title. The writers hated it, but they were scared to say no.",
  ('zem', ['scared', 'nervous', 'facepalm', 'think'], {}), ('gale', ['nervous', 'shrug', 'sad'], {'in': True}),
  card=K('SCARED TO SAY NO', 'scared', 'berry'))
D('mock', UNI2, "So Steven Spielberg wrote back. Thanks for your most humorous memo. We all got a big laugh. Keep them coming.",
  ('spiel', ['write', 'smug', 'wink', 'laugh'], {'prop': 'paper'}), ('sheinberg', ['confused', 'think', 'nervous'], {'in': True}),
  card=K('"KEEP \'EM COMING"', 'humorous', 'lemon'))
D('esc1', FRIDGE, "The time machine was almost a refrigerator. Spielberg worried kids would climb inside and get stuck. So they chose a car.",
  ('doc', ['present', 'point', 'pitch', 'cheer'], {}), ('kid', ['excited', 'point', 'nervous'], {'in': True}),
  card=K('A FRIDGE?!', 'refrigerator', 'sky'))
D('esc2', SET2, "And Doc Brown's dog, Einstein? In early drafts, he was a chimpanzee named Shemp.",
  ('doc', ['present', 'point', 'laugh', 'cheer'], {}), ('kid', ['laugh', 'point', 'clap'], {'in': True}),
  card=K('A CHIMP NAMED SHEMP', 'chimpanzee', 'mint'), vehicles=[DELOR])
D('payoff', FRIDGE, "A fridge, a chimp, and Spaceman from Pluto. Glad none of them stayed.",
  ('marty', ['laugh', 'present', 'cheer', 'wink'], {}), ('doc', ['clap', 'laugh', 'cheer'], {'in': True}),
  card=K('GLAD THEY LEFT', 'Glad', 'lemon'), fx='shake')
outro(FRIDGE, ('marty', 'wave'), ('doc', 'wave'))
make('t3', '2027-03-11', 'back_to_the_future_spaceman_from_pluto', {'caps': CAPS, 'highlight': ['Spaceman', 'Pluto', 'fridge', 'Spielberg', 'chimpanzee']})
