# Generator for the 3 teaser Shorts of the 2027-01-31 Simpsons long video (vertical, cine). Made 2026-12-23 as stock.
# python3 stories/2027-01-31_simpsons_teasers_build.py <jobs root>   -> <root>/2027-01-31-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_simpsons_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-31_simpsons_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cm=cam('wide', on, 'out', 0), cms=[])
def make(name, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-01-31_1_simpsons_waiting_room_doodle',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, '2027-01-31-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['nineteen eighty-seven', '1987'], ['nineteen ninety', '1990'], ['two billion dollars', '$2 billion'], ['one million', '1 million'],
        ['thirty-five years', '35 years'], ['fourteen months', '14 months']]
B.clear(); _n[0] = 0
# ---------------- T1: the doodle + the doubting bosses
b('hook', LOBBY, "He drew a whole cartoon family while he waited. In a hurry.",
  [C('gro', [-1.0, 0.8], 'write', 'excited cheer', prop='pen', enter=[-6, 0.8])],
  card=('WAITING-ROOM DOODLE', None, 'lemon', 0), fx='shake')
b('setup', LOBBY, "Matt Groening feared he would lose the rights to his own comic characters. So he made up brand-new ones on the spot. Homer, Marge, Bart, Lisa, and Maggie.",
  [C('gro', [-1.0, 0.8], 'shock', 'think excited point', prop='paper')],
  card=('LOSE THE RIGHTS?', None, 'berry', .3))
b('mock', BOARD2, "The TV bosses at Fox were not sure. A cartoon for grown-ups, in prime time? They worried it could not even fill one full episode.",
  [C('diller', [-5.0, -3.4], 'cross', 'laugh shrug', prop='money'), C('fox2', [-3.6, -2.6], 'smug', 'point', face=-1, enter=[0, -0.8])],
  card=('"NOT A FULL EPISODE"', None, 'berry', .5))
b('esc1', SHORTS, "The animators had to rush. The first episode came back looking so bad that much of it had to be drawn again.",
  [C('anim', [-1.6, 0.4], 'sad', 'cry facepalm', prop='paper'), C('brooks', [1.6, 0.4], 'angry', 'point slam', face=-1, enter=[6, 0.4])],
  card=('DO IT AGAIN!', None, 'slate', .6), fx='shake')
b('esc2', LIVING, "But when it finally aired, millions of families laughed together on the couch. Thirty-five years later, they still do.",
  [C('kid', [-0.8, -3.6], 'cheer', 'dance clap', prop='popcorn', enter=[-6, -3.6]), C('dad', [0.8, -3.6], 'laugh', 'cheer', face=-1, prop='coffee', enter=[6, -3.6])],
  card=('35 YEARS LATER', None, 'mint', .5))
b('payoff', BOARD3, "The bosses who said it could not fill one episode? They have now seen more than eight hundred.",
  [C('diller', [-5.0, -3.4], 'facepalm', 'cry', prop='money'), C('fox2', [-3.6, -2.6], 'shock', 'sad', face=-1, enter=[0, -0.8])],
  card=('800+ EPISODES', None, 'lemon', .5))
outro(BOARD3, [C('diller', [-5.0, -3.4], 'facepalm', ''), C('fox2', [-3.6, -2.6], 'shrug', '', face=-1)], ['diller', 'fox2'])
make('t1', 'simpsons_doodle_doubted', {'caps': CAPS, 'highlight': ['Simpsons', 'Groening', 'family', 'cartoon', 'rights', 'episode', 'episodes', 'doodle']})

# ---------------- T2: Bartmania + the First Lady
b('hook', SHOP, "One million Bart T-shirts. Sold in a single day.",
  [C('clerk', [-1.6, 0.4], 'present', 'excited cheer', prop='sign:BART', enter=[-6, 0.4]), C('kid', [1.6, 0.4], 'cheer', 'dance', face=-1, prop='bag', enter=[6, 0.4])],
  card=('1 MILLION', 'SHIRTS IN A DAY', 'lemon', 0), fx='shake')
b('setup', SHOP, "In nineteen ninety, kids everywhere wanted Bart. Mugs, posters, lunch boxes. In fourteen months, it earned about two billion dollars.",
  [C('clerk', [-1.6, 0.4], 'count', 'cheer proud', prop='money'), C('kid2', [1.6, 0.4], 'excited', 'point clap', face=-1, prop='bag')],
  card=('$2 BILLION', 'IN 14 MONTHS', 'mint', .5))
b('mock', SCHOOL, "But some schools banned the shirts. They said Bart was a bad role model.",
  [C('teacher', [-0.6, -3.6], 'angry', 'point slam', prop='sign:UNDERACHIEVER', enter=[-6, -3.6]), C('kid', [1.0, -3.6], 'smug', 'laugh', face=-1, enter=[6, -3.6])],
  cm=cam('mid', ['teacher', 'kid'], 'in', 10), card=('BANNED!', None, 'berry', .5))
b('esc1', NEWS2, "Then the First Lady, Barbara Bush, called the show the dumbest thing she had ever seen.",
  [C('mom', [0.7, -0.5], 'smug', 'point shrug', prop='paper', enter=[5, -0.5])],
  card=('"DUMBEST THING"', None, 'berry', .5), fx='shake')
b('esc2', WRITERS, "The writers answered with a letter, signed Marge Simpson. It said: if we are the dumbest thing you ever saw, Washington must be a good deal different.",
  [C('writer', [-1.4, -0.8], 'write', 'laugh point', prop='pen', enter=[-6, -0.8]), C('writer2', [1.6, -0.6], 'laugh', 'clap', face=-1, prop='paper', enter=[6, -0.6])],
  card=('SIGNED: MARGE', None, 'lemon', .3))
b('payoff', WHITE, "And the First Lady wrote back. She said she was glad they spoke their mind. She just never knew a cartoon had one.",
  [C('mom', [-1.6, 1.0], 'write', 'proud wave', prop='pen', enter=[-6, 1.0]), C('pres', [1.6, 0.9], 'laugh', 'point', face=-1, enter=[6, 0.9])],
  card=('SHE WROTE BACK', None, 'mint', .5))
outro(WHITE, [C('mom', [-1.6, 0.6], 'wave', ''), C('pres', [1.6, 0.6], 'laugh', '', face=-1)], ['mom', 'pres'])
make('t2', 'simpsons_bartmania_first_lady', {'caps': CAPS, 'highlight': ['million', 'Bart', 'billion', 'dumbest', 'Marge', 'Washington', 'letter', 'banned']})

# ---------------- T3: funny side details (online the next day)
b('hook', ART, "Bart is just the word brat, with the letters scrambled.",
  [C('gro', [-1.4, -0.8], 'think', 'wink laugh point', prop='pen', enter=[-6, -0.8]), C('kid', [1.6, -0.6], 'cheer', 'dance', face=-1, enter=[6, -0.6])],
  card=('BRAT → BART', 'SAME LETTERS!', 'lemon', 0), fx='shake')
b('setup', ART, "Matt Groening named the family after his own. His dad is Homer. His mom is Marge. His sisters are Lisa and Maggie.",
  [C('gro', [-1.4, -0.8], 'present', 'point proud', prop='paper'), C('dad', [1.6, -0.6], 'laugh', 'wave', face=-1, enter=[6, -0.6])],
  card=('HOMER · MARGE', 'LISA · MAGGIE', 'mint', .5))
b('setup', ART, "The town, Springfield, is one of the most common town names in America. Almost everybody lives near one.",
  [C('gro', [-1.4, -0.8], 'present', 'point shrug', prop='sign:SPRINGFIELD'), C('kid2', [1.6, -0.6], 'surprised', 'think', face=-1, enter=[6, -0.6])],
  card=('SPRINGFIELD', 'A VERY COMMON NAME', 'sky', .4))
b('esc1', SHORTS, "Why is the family yellow? A colorist picked it, because the kids had no hairline and normal skin color looked strange.",
  [C('anim', [-1.6, 0.4], 'present', 'proud point', prop='paper'), C('anim2', [1.6, 0.4], 'excited', 'think cheer', face=-1)],
  card=('WHY YELLOW?', None, 'lemon', .1))
b('esc2', STUDIO, "And the voice of Bart? Nancy Cartwright came to try out for Lisa. But she liked the boy's part better.",
  [C('actor', [0.7, -0.5], 'surprised', 'excited wink cheer', prop='mic')],
  card=('TRIED FOR LISA', None, 'sky', .4))
b('payoff', STUDIO, "So she asked to read for Bart instead. And she got the part. Best switch ever.",
  [C('actor', [0.7, -0.5], 'cheer', 'laugh clap', prop='mic')],
  card=('GOT BART!', None, 'lemon', .4))
outro(STUDIO, [C('actor', [0.7, -0.5], 'wave', '', prop='mic')], ['actor'])
make('t3', 'simpsons_bart_scrambled_name', {'caps': CAPS, 'highlight': ['Bart', 'brat', 'Homer', 'Marge', 'Springfield', 'yellow', 'Lisa', 'Nancy']})
