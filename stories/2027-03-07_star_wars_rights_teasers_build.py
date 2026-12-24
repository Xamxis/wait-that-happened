# Generator for the 3 teaser Shorts of the 2027-03-07 Star Wars toy-rights long video (vertical, cine). Made 2026-12-24 as stock.
# python3 stories/2027-03-07_star_wars_rights_teasers_build.py <jobs root>   -> <root>/2027-03-07-t1/story.json ... (t3 = 2027-03-08)
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_starwars_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-07_star_wars_rights_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def make(name, date, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-03-07_1_star_wars_toy_rights',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, date + '-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[])

CAPS = [['five hundred thousand dollars', '$500,000'], ['half a million dollars', '$500,000'], ['twenty billion dollars', '$20 billion'], ['nineteen seventy-seven', '1977'],
        ['one hundred million dollars', '$100 million'], ['two hundred fifty million', '250 million'], ['four point oh five billion dollars', '$4.05 billion'], ['twenty twelve', '2012'], ['twenty years', '20 years']]
B.clear(); _n[0] = 0
FB = {'type': 'boardroom', 'sign': 'FOX', 'screen': 'THE DEAL'}
# ---------------- T1: the deal Fox laughed about
beat('hook', FB, "Fox saved five hundred thousand dollars. Then it lost billions.",
  [('fox', -5.0, -3.4, ['cheer', 'present', 'laugh'], {'prop': 'cheque:$500,000'}), ('fox2', -3.6, -2.6, ['clap', 'laugh', 'facepalm'], {'prop': 'money'})],
  card={'big': 'SAVED $500,000', 'sub': 'LOST BILLIONS', 'at': 0, 'color': 'lemon'}, fx='shake')
beat('setup', OFFICE2, "George Lucas made a strange offer. Skip the big paycheck. Give me the toy rights and the sequel rights instead.",
  [('lucas', -1.4, -0.4, ['pitch', 'point', 'present', 'wink'], {'prop': FIG}), ('ladd', 1.2, -0.4, ['idle', 'confused', 'shrug'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'TOYS INSTEAD OF CASH', 'at': 'paycheck', 'color': 'sky'})
beat('mock', FB, "The Fox bosses grinned, and shook on it. Toys from a space movie? Who would ever buy those?",
  [('fox', -5.0, -3.4, ['laugh', 'smug', 'cheer', 'laugh'], {'prop': 'contract'}), ('lucas', -3.6, -2.6, ['wink', 'proud', 'smug'], {'face': -1, 'enter': [0, -0.8]})],
  card={'big': '"WHO BUYS TOYS?"', 'at': 'grinned', 'color': 'berry'})
beat('esc1', SET, "Then the filming went badly. Robots broke. Costs grew. Even Lucas thought the movie would flop.",
  [('lucas', -1.4, -0.4, ['sad', 'facepalm', 'cry', 'think'], {'prop': 'clapper'}), ('crew', 1.2, -0.4, ['sad', 'shrug', 'angry'], {'face': -1, 'prop': 'toolbox', 'enter': [6, -0.4]})],
  card={'big': 'IT WILL FLOP', 'at': 'flop', 'color': 'berry'})
beat('esc2', LINE, "But in May nineteen seventy-seven, it opened. And kids waited in lines around the block.",
  [('kid', -1.4, 0.0, ['cheer', 'jump', 'dance', 'cheer'], {}), ('kid2', 1.4, 0.0, ['excited', 'clap', 'cheer'], {'face': -1})],
  card={'big': 'LINES AROUND THE BLOCK', 'at': 'lines', 'color': 'lemon'}, fx='shake')
beat('payoff', FB, "Fox kept five hundred thousand dollars. Star Wars toys and products earned over twenty billion.",
  [('fox', -5.0, -3.4, ['cry', 'facepalm', 'sad', 'fall'], {'prop': 'cheque:$500,000'}), ('fox2', -3.6, -2.6, ['sad', 'facepalm', 'cry'], {'face': -1})],
  card={'big': '$20 BILLION', 'sub': 'OUCH', 'at': 'twenty', 'color': 'mint'}, fx='shake')
outro(FB, [c('fox', [-5.0, -3.4], ['facepalm'], ''), c('fox2', [-3.6, -2.6], ['shrug'], '', face=-1)], ['fox', 'fox2'])
make('t1', '2027-03-07', 'star_wars_fox_laughed_at_toys', {'caps': CAPS, 'highlight': ['Fox', 'billions', 'toy', 'rights', 'Lucas', 'twenty', 'flop', 'lines']})

# ---------------- T2: the empty box
beat('hook', KIDROOM, "Kids opened their Star Wars present. And found an empty box.",
  [('kid', -1.4, -3.6, ['excited', 'present', 'confused', 'sad'], {'prop': 'cardboardBox'}), ('mom', 0.8, -3.6, ['laugh', 'shrug', 'facepalm'], {'face': -1, 'prop': 'coffee'})],
  card={'big': 'AN EMPTY BOX', 'sub': 'STAR WARS PRESENT', 'at': 0, 'color': 'lemon'}, fx='shake')
beat('setup', MEGO, "First, a big toy company called Mego saw the movie plans. It was unimpressed, and said no to the toys.",
  [('mego', -5.0, -3.4, ['cross', 'shrug', 'shake', 'cross'], {'prop': FIG}), ('lucas', -3.6, -2.6, ['pitch', 'sad', 'facepalm'], {'face': -1, 'enter': [0, -0.8]})],
  card={'big': 'MEGO SAYS NO', 'at': 'unimpressed', 'color': 'berry'})
beat('mock', KENNER, "So a cereal company, Kenner, took the job. Its own boss thought the toys would be a fleeting thing.",
  [('loomis', -1.4, -0.4, ['shrug', 'think', 'laugh', 'present'], {'prop': 'cereal'}), ('crew', 1.2, -0.4, ['laugh', 'shrug', 'clap'], {'face': -1, 'prop': FIG, 'enter': [6, -0.4]})],
  card={'big': '"A FLEETING THING"', 'at': 'fleeting', 'color': 'berry'})
beat('esc1', KENNER, "Then the movie became a hit. But toys take months. And Christmas was coming. So Kenner sold an empty box with a certificate.",
  [('loomis', -1.4, -0.4, ['shock', 'nervous', 'present', 'point'], {'prop': 'cardboardBox'}), ('crew', 1.2, -0.4, ['confused', 'laugh', 'shrug'], {'face': -1, 'prop': 'paper'})],
  card={'big': 'IOU: TOYS LATER', 'at': 'certificate', 'color': 'sky'})
beat('esc2', TOYS2, "Mail it in, and four figures would arrive next year. By then, every shop was sold out.",
  [('clerk', -1.4, -0.4, ['shock', 'sad', 'shrug', 'facepalm'], {'prop': 'sign:SOLD OUT'}), ('mom', 1.2, -0.4, ['angry', 'point', 'shrug'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'SOLD OUT', 'at': 'sold', 'color': 'berry'}, fx='shake')
beat('payoff', KENNER, "Over one hundred million dollars in the first year. Mego said no to every bit of it.",
  [('loomis', -1.4, -0.4, ['cheer', 'dance', 'present', 'laugh'], {'prop': 'money'}), ('mego', 1.2, -0.4, ['facepalm', 'cry', 'sad'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': '$100 MILLION', 'sub': 'IN YEAR ONE', 'at': 'hundred', 'color': 'mint'}, fx='shake')
outro(KENNER, [c('loomis', [-1.4, -0.4], ['wave'], '', prop=FIG), c('mego', [1.2, -0.4], ['facepalm'], '', face=-1)], ['loomis', 'mego'])
make('t2', '2027-03-07', 'star_wars_empty_box_christmas', {'caps': CAPS, 'highlight': ['empty', 'box', 'Mego', 'Kenner', 'Christmas', 'million', 'sold', 'figures']})

# ---------------- T3: where are they now (online next day)
beat('hook', KENNER, "A breakfast cereal company made the first Star Wars toys.",
  [('loomis', -1.4, -0.4, ['laugh', 'present', 'cheer'], {'prop': 'cereal'}), ('crew', 1.2, -0.4, ['laugh', 'present', 'clap'], {'face': -1, 'prop': FIG})],
  card={'big': 'CEREAL + SPACE TOYS', 'at': 0, 'color': 'lemon'}, fx='shake')
beat('setup', KIDROOM, "Kids lined them up, built bases, and fought battles. About two hundred fifty million figures were sold by nineteen eighty-five.",
  [('kid', -1.4, -3.6, ['cheer', 'present', 'dance', 'excited'], {'prop': FIG}), ('kid2', 0.8, -3.6, ['excited', 'present', 'cheer'], {'face': -1, 'prop': FIG})],
  card={'big': '250 MILLION FIGURES', 'at': 'million', 'color': 'sky'})
beat('mock', FB, "Fox had said yes to all this, to save half a million dollars. It thought toys were nothing.",
  [('fox', -5.0, -3.4, ['laugh', 'smug', 'present', 'laugh'], {'prop': 'cheque:$500,000'}), ('fox2', -3.6, -2.6, ['clap', 'laugh', 'cheer'], {'face': -1})],
  card={'big': 'SAVE $500,000!', 'at': 'save', 'color': 'berry'})
beat('esc1', STUDIO, "Lucas used the money to start his own effects company, Industrial Light and Magic. It made magic for many other movies.",
  [('lucas', -1.4, -0.4, ['present', 'point', 'cheer', 'proud'], {'prop': 'clapper'}), ('crew', 1.2, -0.4, ['type', 'excited', 'cheer'], {'face': -1, 'prop': 'laptop', 'enter': [6, -0.4]})],
  card={'big': 'HIS OWN MAGIC SHOP', 'at': 'effects', 'color': 'mint'})
beat('esc2', OFFICE2, "Meanwhile the shoot had worn him out. He promised never to direct again, and kept that promise for over twenty years.",
  [('lucas', -1.4, -0.4, ['sad', 'facepalm', 'laugh', 'cross'], {}), ('actor', 1.2, -0.4, ['laugh', 'clap', 'cheer'], {'face': -1, 'enter': [6, -0.4]})],
  card={'big': 'NEVER AGAIN?', 'sub': '20+ YEARS', 'at': 'promised', 'color': 'sky'})
beat('payoff', NEWS2, "In twenty twelve, Lucas sold Lucasfilm to Disney for four point oh five billion dollars. Fox saved half a million.",
  [('anchor', 0.7, -0.5, ['talk', 'shock', 'present', 'cheer'], {'face': -1, 'prop': 'cheque:$4.05 BILLION'})],
  card={'big': '$4.05 BILLION', 'sub': 'SOLD TO DISNEY', 'at': 'billion', 'color': 'lemon'}, fx='shake')
outro(FB, [c('fox', [-5.0, -3.4], ['facepalm'], ''), c('fox2', [-3.6, -2.6], ['shrug'], '', face=-1)], ['fox', 'fox2'])
make('t3', '2027-03-08', 'star_wars_cereal_company_toys', {'caps': CAPS, 'highlight': ['cereal', 'Star', 'Wars', 'million', 'Lucas', 'Disney', 'billion', 'half']})
