# Generator for the 3 teaser Shorts of the 2027-03-10 "Google for sale" long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread F).
# python3 stories/2027-03-10_google_for_sale_teasers_build.py <jobs root>   -> <root>/2027-03-10-t1/story.json ... (t3 = 2027-03-11)
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_google_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-10_google_for_sale_long_build.py')).read())
POS['boardroom'] = [(-5.0, -3.4), (-3.6, -2.6)]
FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def make(name, date, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-03-10_1_google_for_sale_one_million',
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
CAPS = [['seven hundred fifty thousand dollars', '$750,000'], ['one million dollars', '$1 million'], ['nineteen ninety-nine', '1999'], ['two thousand four', '2004'], ['two thousand one', '2001'],
        ['twenty-three billion dollars', '$23 billion'], ['ten million dollars', '$10 million'], ['eighty-five dollars', '$85'], ['thirty thousand', '30,000'], ['four gigabytes', '4 GB']]
B.clear(); _n[0] = 0
# ---------------- T1: the boss who said no
D('hook', EXC3, "This boss said no to Google. For less than a million dollars.",
  ('bell', ['cross', 'laugh', 'smug', 'angry'], {}), ('page', ['sad', 'present', 'shrug'], {'in': True, 'prop': P1}),
  card=K('SAID NO TO GOOGLE', 0, 'berry', '$750,000'), fx='shake')
D('setup', CAMPUS, "Two Stanford students built a search engine called BackRub. They needed money, so they tried to sell it.",
  ('page', ['pitch', 'present', 'point', 'cheer'], {'prop': 'laptop'}), ('brin', ['excited', 'clap', 'think'], {'in': True}),
  card=K('BACKRUB', 'BackRub', 'sky', 'A SCHOOL PROJECT'))
D('mock', EXC, "In nineteen ninety-nine they asked Excite for one million dollars. An investor talked them down to seven hundred fifty thousand.",
  ('khosla', ['talk', 'point', 'present', 'shrug'], {'prop': 'paper'}), ('bell', ['cross', 'bored', 'smug'], {'in': True}),
  card=K('$1M -> $750,000', 'investor', 'lemon'))
D('esc1', EXC3, "The Excite boss, George Bell, still said no. One story says he threw the investor right out of his office.",
  ('bell', ['angry', 'slam', 'cross', 'laugh'], {}), ('khosla', ['scared', 'shock', 'facepalm'], {'in': True}),
  card=K('GET OUT!', 'threw', 'berry'), fx='shake')
D('esc2', EXC4, "Two years later, Excite's parent company went bankrupt. The website was sold for about ten million dollars.",
  ('bell', ['sad', 'present', 'shrug', 'cry'], {'prop': 'cheque:$10 MILLION'}), ('exec', ['sad', 'facepalm', 'cry'], {'in': True}),
  card=K('BANKRUPT', 'bankrupt', 'berry', 'SOLD: $10 MILLION'))
D('payoff', NEWS2, "Google? By two thousand four, it was worth more than twenty-three billion dollars. Oops.",
  ('anchor', ['talk', 'shock', 'present', 'cheer'], {'prop': 'cheque:$23 BILLION'}),
  card=K('$23 BILLION', 'billion', 'mint', 'GOOGLE, 2004'), fx='shake')
outro(EXC3, ('bell', 'facepalm'), ('exec', 'shrug'))
make('t1', '2027-03-10', 'google_boss_said_no_excite', {'caps': CAPS, 'highlight': ['Google', 'Excite', 'no', 'million', 'billion', 'bankrupt', 'Bell']})
# ---------------- T2: the numbers
D('hook', NEWS2, "Google went from a one million dollar price tag to twenty-three billion in five years.",
  ('anchor', ['talk', 'shock', 'present', 'cheer'], {'prop': 'cheque:$23 BILLION'}),
  card=K('$1M -> $23 BILLION', 0, 'lemon', 'IN 5 YEARS'), fx='shake')
D('setup', EXC, "In early nineteen ninety-nine, two students offered Google to Excite for one million dollars. Nobody wanted it.",
  ('page', ['pitch', 'present', 'point', 'shrug'], {'prop': P1}), ('bell', ['cross', 'bored', 'smug'], {'in': True}),
  card=K('$1,000,000', 'million', 'lemon', 'NOBODY WANTED IT'))
D('mock', EXC3, "The boss turned down even seven hundred fifty thousand dollars. Other search companies passed too, reports say.",
  ('bell', ['laugh', 'smug', 'cross', 'angry'], {}), ('page', ['sad', 'cry', 'facepalm'], {'in': True}),
  card=K('$750,000? NO.', 'seven', 'berry'))
D('esc1', YAH, "Later, Yahoo wanted to buy Google, too. Reports say it offered billions. The founders asked for more, and said no.",
  ('semel', ['pitch', 'point', 'angry', 'facepalm'], {'prop': 'contract'}), ('page', ['cross', 'smug', 'wink'], {'in': True}),
  card=K('YAHOO: BILLIONS', 'billions', 'sky', 'GOOGLE: NO'))
D('esc2', PARTY, "Then in August two thousand four, Google sold its first shares for eighty-five dollars each. That made it worth over twenty-three billion.",
  ('page', ['cheer', 'jump', 'dance', 'cheer'], {}), ('brin', ['cheer', 'dance', 'clap'], {'in': True}),
  card=K('$85 A SHARE', 'August', 'lemon', 'IPO 2004'), fx='shake')
D('payoff', EXC3, "That's about thirty thousand times the price Excite turned down. Best no in history.",
  ('bell', ['facepalm', 'sad', 'cry', 'shock'], {'prop': 'cheque:$750,000'}), ('exec', ['shock', 'scared', 'cry'], {'in': True}),
  card=K('30,000 TIMES MORE', 'thirty', 'berry'), fx='shake')
outro(EXC3, ('bell', 'cry'), ('exec', 'facepalm'))
make('t2', '2027-03-10', 'google_one_million_to_23_billion', {'caps': CAPS, 'highlight': ['Google', 'million', 'billion', 'Yahoo', 'no', 'thirty']})
# ---------------- T3: funny details (online next day)
D('hook', LEGO, "Google's first computer was built out of Lego.",
  ('brin', ['present', 'point', 'cheer', 'proud'], {'prop': 'brick'}), ('page', ['excited', 'clap', 'present'], {'in': True, 'prop': 'brick'}),
  card=K('A LEGO COMPUTER', 0, 'sky', 'REALLY!'), fx='shake')
D('setup', LEGO, "Two students at Stanford built the case from colorful bricks. Inside were ten disk drives, four gigabytes each.",
  ('page', ['point', 'present', 'cheer', 'proud'], {}), ('brin', ['clap', 'think', 'cheer'], {'in': True}),
  card=K('10 DISKS', 'ten', 'mint'))
D('esc1', LEGO, "It grew so fast that it used nearly half of the whole university's internet connection.",
  ('page', ['shock', 'scared', 'nervous', 'facepalm'], {}), ('exec', ['angry', 'cross', 'slam'], {'in': True}),
  card=K('HALF THE INTERNET', 'half', 'berry'))
D('esc2', LEGO2, "The name? A classmate suggested googol, a one with a hundred zeros. He typed it wrong, and google stuck.",
  ('page', ['laugh', 'point', 'confused', 'cheer'], {}), ('kid', ['type', 'shrug', 'embarrassed'], {'in': True, 'prop': 'laptop'}),
  card=K('A TYPO!', 'wrong', 'lemon'))
D('esc3', GARAGE, "In September nineteen ninety-eight, Google officially began in a garage. The first Doodle was a stick figure gone to a desert festival.",
  ('page', ['present', 'cheer', 'dance', 'proud'], {}), ('wojcicki', ['clap', 'cheer', 'wave'], {'in': True}),
  card=K('FROM A GARAGE', 'garage', 'mint'))
D('payoff', OFFICE, "A Lego box, a typo, a garage. Today that company is worth more than two trillion dollars.",
  ('brin', ['proud', 'present', 'cheer', 'dance'], {'prop': 'brick'}), ('page', ['clap', 'cheer', 'dance'], {'in': True}),
  card=K('$2 TRILLION', 'trillion', 'mint', 'FROM LEGO'), fx='shake')
outro(OFFICE, ('brin', 'wave'), ('page', 'wave'))
make('t3', '2027-03-11', 'google_first_computer_lego', {'caps': CAPS + [['two trillion dollars', '$2 trillion'], ['nineteen ninety-eight', '1998']], 'highlight': ['Google', 'Lego', 'typo', 'garage', 'trillion', 'ten', 'half']})
