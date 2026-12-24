# Generator for the 3 teaser Shorts of the 2027-03-17 Air Jordan long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread H).
# python3 stories/2027-03-17_air_jordan_teasers_build.py <jobs root>   -> <root>/2027-03-17-t1/story.json ... (t3 = 2027-03-18)
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_airjordan_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-17_air_jordan_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def make(name, date, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-03-17_1_air_jordan_banned_shoes',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, date + '-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[])

CAPS = [['nineteen eighty-four', '1984'], ['twenty nineteen', '2019'], ['three million dollars', '$3 million'], ['three million', '3 million'], ['one hundred million dollars', '$100 million'],
        ['one hundred million', '100 million'], ['seventy million dollars', '$70 million'], ['Seventy million', '70 million']]
B.clear(); _n[0] = 0
# ---------------- T1: three companies said no
beat('hook', ADI2, "He wanted Adidas. Adidas said no.",
  [('adi', -5.0, -3.6, ['cross', 'shake', 'wave', 'cross'], {'prop': 'paper'}), ('mjs', -3.6, -2.6, ['pitch', 'sad', 'shrug'], {'face': -1, 'prop': 'shoe:#e9e9ef'})],
  card={'big': 'ADIDAS SAID NO', 'at': 0, 'color': 'berry'}, fx='shake')
beat('setup', ADI, "Michael Jordan dreamed of Adidas. But Adidas was a mess, and could not give him a shoe with his own name.",
  [('adi', -5.0, -3.6, ['angry', 'point', 'facepalm', 'shrug'], {'prop': 'paper'}), ('adi2', -3.6, -2.6, ['angry', 'cross', 'sad'], {'face': -1})],
  card={'big': 'NO SHOE OF HIS OWN', 'at': 'mess', 'color': 'berry'})
beat('mock', CONV, "Converse said a rookie will never be bigger than Magic and Bird. Jordan walked out.",
  [('conv', -5.0, -3.6, ['laugh', 'smug', 'cross', 'laugh'], {'prop': 'shoe:#1d3f8f'}), ('mjs', -3.6, -2.6, ['sad', 'shrug', 'think'], {'face': -1})],
  card={'big': '"JUST A ROOKIE"', 'at': 'rookie', 'color': 'berry'})
beat('esc1', NIKE3, "Then a small company from Oregon called Nike offered him a shoe of his very own.",
  [('knight', -5.0, -3.6, ['pitch', 'present', 'point', 'cheer'], {'prop': SH}), ('mjs', -3.6, -2.6, ['think', 'surprised', 'excited'], {'face': -1})],
  card={'big': 'NIKE: YOUR OWN SHOE', 'at': 'Oregon', 'color': 'sky'})
beat('esc2', NIKE4, "Jordan said yes. Nike hoped to sell three million dollars of Air Jordans. Just three million.",
  [('mjs', -5.0, -3.6, ['write', 'cheer', 'proud', 'wave'], {'prop': 'contract'}), ('knight', -3.6, -2.6, ['nervous', 'count', 'shrug'], {'face': -1, 'prop': 'money'})],
  card={'big': 'GOAL: $3 MILLION', 'at': 'three', 'color': 'lemon'})
beat('payoff', NIKE5, "They sold more than one hundred million dollars in the first year. Adidas and Converse waved goodbye to every cent.",
  [('knight', -5.0, -3.6, ['cheer', 'dance', 'count', 'laugh'], {'prop': 'money'}), ('conv', -3.6, -2.6, ['cry', 'facepalm', 'sad'], {'face': -1, 'prop': 'shoe:#1d3f8f'})],
  card={'big': '$100 MILLION', 'sub': 'YEAR ONE', 'at': 'hundred', 'color': 'mint'}, fx='shake')
outro(NIKE5, [c('knight', [-5.0, -3.6], ['wave'], '', prop=SH), c('conv', [-3.6, -2.6], ['facepalm'], '', face=-1)], ['knight', 'conv'])
make('t1', '2027-03-17', 'air_jordan_three_companies_said_no', {'caps': CAPS, 'highlight': ['Adidas', 'Converse', 'Nike', 'Jordan', 'million', 'rookie']})

# ---------------- T2: the number
beat('hook', NIKE4, "Nike planned three million dollars. It sold one hundred million.",
  [('knight', -5.0, -3.6, ['nervous', 'count', 'shock', 'cheer'], {'prop': 'money'}), ('stras', -3.6, -2.6, ['nervous', 'clap', 'cheer', 'dance'], {'face': -1, 'prop': 'cheque:$100M'})],
  card={'big': '$3M PLAN, $100M SOLD', 'at': 0, 'color': 'lemon'}, fx='shake')
beat('setup', COURT, "A rookie named Michael Jordan wore black and red Nike shoes. The league said, shoes must be mostly white.",
  [('mj', -1.4, 0.4, ['present', 'dance', 'point', 'wink'], {'prop': SHB}), ('boss', 1.4, 0.6, ['angry', 'point', 'cross'], {'face': -1})],
  card={'big': 'BLACK + RED = BANNED', 'at': 'rookie', 'color': 'berry'})
beat('mock', LEAGUE2, "The story says it fined him five thousand dollars every game. Nike happily paid it.",
  [('boss', -5.0, -3.6, ['point', 'count', 'cross', 'smug'], {'prop': 'money'}), ('knight', -3.6, -2.6, ['laugh', 'cheer', 'thumbs'], {'face': -1, 'prop': 'cheque:PAID'})],
  card={'big': 'FINE: $5,000 A GAME?', 'at': 'fined', 'color': 'lemon'})
beat('esc1', NIKE3, "Then Nike made an ad. The league threw them out of the game. Fortunately, the league can't stop you from wearing them.",
  [('knight', -5.0, -3.6, ['present', 'point', 'wink', 'cheer'], {'prop': SHB}), ('stras', -3.6, -2.6, ['clap', 'laugh', 'dance'], {'face': -1, 'prop': 'clapper'})],
  card={'big': '"CAN\'T STOP YOU"', 'at': 'Fortunately', 'color': 'sky'})
beat('esc2', SHOP2, "Kids lined up. By May, Nike had sold seventy million dollars of shoes.",
  [('clerk', -1.4, -0.4, ['shock', 'count', 'cheer', 'dance'], {'prop': 'money'}), ('kid', 1.2, -0.4, ['surprised', 'clap', 'cheer'], {'face': -1, 'prop': SHB, 'enter': [6, -0.4]})],
  card={'big': '$70 MILLION BY MAY', 'at': 'Kids', 'color': 'mint'}, fx='shake')
beat('payoff', LEAGUE, "The league banned the shoes. And gave Nike the best advertisement money could not buy.",
  [('boss', -5.0, -3.6, ['sad', 'facepalm', 'cry', 'sad'], {'prop': 'paper'}), ('knight', -3.6, -2.6, ['laugh', 'cheer', 'dance'], {'face': -1, 'prop': SHB})],
  card={'big': 'THE BEST AD EVER', 'at': 'advertisement', 'color': 'mint'}, fx='shake')
outro(LEAGUE, [c('boss', [-5.0, -3.6], ['facepalm'], ''), c('knight', [-3.6, -2.6], ['wave'], '', prop=SHB, face=-1)], ['boss', 'knight'])
make('t2', '2027-03-17', 'air_jordan_banned_shoes_sold_out', {'caps': CAPS, 'highlight': ['Nike', 'league', 'banned', 'million', 'shoes', 'ad']})

# ---------------- T3: mom (online next day)
beat('hook', HOME, "His mom forced him onto the plane.",
  [('mom', -1.4, -3.6, ['angry', 'point', 'hips', 'point'], {'prop': 'phone'}), ('mjs', 0.8, -3.6, ['sad', 'shrug', 'nervous'], {'face': -1, 'prop': 'bag'})],
  card={'big': 'MOM SAID GO', 'at': 0, 'color': 'mint'}, fx='shake')
beat('setup', OFFICE, "Michael Jordan did not want to visit Nike. His agent could not even get him to go. So the agent called his parents.",
  [('falk', -1.4, -0.4, ['facepalm', 'phone', 'point', 'wink'], {'prop': 'phone'}), ('mjs', 1.2, -0.4, ['cross', 'shake', 'bored', 'idle'], {'face': -1})],
  card={'big': 'WOULDN\'T GO', 'at': 'agent', 'color': 'lemon'})
beat('mock', HOME, "His mother said, you may not like it, but you are going to go and listen.",
  [('mom', -1.4, -3.6, ['angry', 'point', 'hips', 'point'], {}), ('mjs', 0.8, -3.6, ['sad', 'think', 'shrug'], {'face': -1, 'prop': 'bag'})],
  card={'big': '"YOU\'RE GOING TO LISTEN"', 'at': 'listen', 'color': 'mint'})
beat('esc1', NIKE2, "At Nike, they showed him a video of his best plays. And the boss promised him a shoe of his very own.",
  [('stras', -5.0, -3.6, ['present', 'cheer', 'dance', 'clap'], {'prop': 'clapper'}), ('mjs', -3.6, -2.6, ['idle', 'surprised', 'excited', 'laugh'], {'face': -1})],
  card={'big': 'HIS OWN SHOE', 'at': 'video', 'color': 'sky'})
beat('esc2', NIKE3, "His father said, you'd have to be a fool to say no. So Jordan signed.",
  [('dad', -5.0, -3.6, ['talk', 'thumbs', 'cheer', 'wave'], {'prop': 'coffee'}), ('mjs', -3.6, -2.6, ['write', 'cheer', 'proud'], {'face': -1, 'prop': 'contract'})],
  card={'big': 'HE SIGNED', 'at': 'father', 'color': 'lemon'})
beat('payoff', NEWS, "Today Jordan Brand has made a billion dollars in just three months. All because a mom said, just go and listen.",
  [('anchor', 0.7, -0.5, ['talk', 'point', 'cheer', 'shock'], {'face': -1, 'prop': 'money'})],
  card={'big': '$1 BILLION', 'sub': 'IN 3 MONTHS', 'at': 'billion', 'color': 'mint'}, fx='shake')
outro(HOME, [c('mom', [-1.4, -3.6], ['wave'], ''), c('mjs', [0.8, -3.6], ['cheer'], '', face=-1, prop=SH)], ['mom', 'mjs'])
make('t3', '2027-03-18', 'air_jordan_moms_orders', {'caps': CAPS, 'highlight': ['mom', 'Jordan', 'Nike', 'billion', 'listen', 'plane']})
