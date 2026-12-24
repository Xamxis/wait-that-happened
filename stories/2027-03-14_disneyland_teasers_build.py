# Generator for the 3 teaser Shorts of the 2027-03-14 Disneyland long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread G).
# python3 stories/2027-03-14_disneyland_teasers_build.py <jobs root>   -> <root>/2027-03-14-t1/story.json ... (t3 = 2027-03-15)
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_disneyland_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-03-14_disneyland_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def make(name, date, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-03-14_1_disneyland_worst_opening_day',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, date + '-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[])
CAPS = [['nineteen fifty-five', '1955'], ['seventeen million dollars', '$17 million'], ['three point six million', '3.6 million'], ['fifteen thousand', '15,000'], ['twenty-eight thousand', '28,000'],
        ['five dollars', '$5'], ['seventy million', '70 million'], ['one hundred degrees', '100 degrees'], ['one million', '1 million'], ['seven weeks', '7 weeks']]
BR = lambda a, b_: (a, b_)
B.clear(); _n[0] = 0
# ---------------- T1: everyone said it would ruin him
beat('hook', BANK, "Everyone said Disneyland would ruin Walt Disney.",
  [p('banker', R1, ['laugh', 'smug', 'cross', 'laugh'], prop='money'), p('walt', R2, ['idle', 'smug', 'determined'], prop='paper')],
  card={'big': "WALT'S FOLLY?", 'sub': 'THEY ALL SAID RUIN', 'at': 0, 'color': 'berry'}, fx='shake')
beat('setup', PARKLA, "Walt watched his daughters ride a merry-go-round, while the parents just sat there. So he dreamed up a park for kids and grown-ups together.",
  [p('kid2', L1, ['dance', 'cheer', 'excited'], prop='balloon'), p('walt', L2, ['think', 'idle', 'surprised', 'cheer'], face=-1, prop='paper')],
  card={'big': 'A PARK FOR EVERYONE', 'at': 'merry-go-round', 'color': 'mint'})
beat('mock', BANK, "Bankers thought it would lead to ruin. Even his brother Roy worried. Some people in Hollywood called it Walt's folly.",
  [p('banker', R1, ['cross', 'shake', 'laugh', 'cross'], prop='money'), p('roy', R2, ['nervous', 'sad', 'facepalm'], face=-1, prop='paper')],
  card={'big': '"WALT\'S FOLLY"', 'at': 'folly', 'color': 'berry'})
beat('esc1', HOUSE, "So Walt sold his holiday house, and borrowed money against his life insurance. He bet everything he had.",
  [p('walt', P1, ['sad', 'present', 'point', 'determined'], prop='sign:FOR SALE'), p('roy', P2, ['shock', 'facepalm', 'nervous'], prop='contract')],
  card={'big': 'ALL IN', 'sub': 'HOUSE SOLD + INSURANCE LOAN', 'at': 'house', 'color': 'lemon'})
beat('esc2', SITE, "Workers had one year to build it. The whole park cost seventeen million dollars.",
  [p('worker', L1, ['point', 'present', 'cheer', 'excited'], prop='shovel', enter=[-6, 0.0]), p('worker2', L2, ['idle', 'sad', 'wave'], prop='toolbox', enter=[6, 0.0])],
  card={'big': '$17 MILLION', 'sub': 'ONE YEAR', 'at': 'seventeen', 'color': 'lemon'})
beat('payoff', CASTLE, "Then it opened. Three point six million people came in the first year. The folly was a hit.",
  [p('walt', L1, ['cheer', 'present', 'dance', 'cheer'], prop='paper'), p('kid', L2, ['cheer', 'dance', 'cheer'], prop='balloon', enter=[6, 0.0])],
  card={'big': '3.6 MILLION GUESTS', 'sub': 'IN YEAR ONE', 'at': 'million', 'color': 'mint'}, fx='shake')
outro(CASTLE, [c('walt', [-1.4, 0.0], ['wave'], '', prop='paper'), c('banker', [1.4, 0.0], ['facepalm'], '', face=-1, prop='money')], ['walt', 'banker'])
make('t1', '2027-03-14', 'disneyland_walts_folly_bankers', {'caps': CAPS, 'highlight': ['Disneyland', 'ruin', 'folly', 'bankers', 'million', 'Walt']})

# ---------------- T2: fake tickets
beat('hook', GATE, "Fake tickets almost wrecked Disneyland's opening day.",
  [p('fake', L1, ['present', 'count', 'smug', 'cheer'], prop='paper'), p('guest', L2, ['cheer', 'present', 'dance'], prop='paper', enter=[6, 0.0])],
  card={'big': 'FAKE TICKETS', 'sub': 'OPENING DAY 1955', 'at': 0, 'color': 'berry'}, fx='shake')
beat('setup', GATE, "Walt invited about fifteen thousand guests, each with a real ticket. But counterfeiters made fakes, and thousands more walked right in.",
  [p('walt', L1, ['wave', 'present', 'cheer', 'shock'], prop='paper'), p('guest', L2, ['cheer', 'clap', 'excited'], prop='paper', enter=[6, 0.0])],
  card={'big': '15,000 INVITED', 'at': 'fifteen', 'color': 'mint'})
beat('mock', GATE, "In the end, about twenty-eight thousand people got in. One guy even charged five dollars to climb a ladder over the fence.",
  [p('fake', L1, ['present', 'point', 'smug', 'count'], prop='money'), p('guest', L2, ['excited', 'cheer', 'point'], prop='money', enter=[6, 0.0])],
  card={'big': '28,000 GUESTS', 'sub': '$5 TO CLIMB IN', 'at': 'twenty-eight', 'color': 'lemon'})
beat('esc1', MAIN2, "It was almost one hundred degrees. The fresh asphalt turned sticky, and high heels got stuck.",
  [p('mom', L1, ['fall', 'scared', 'angry', 'facepalm']), p('guest', L2, ['shock', 'laugh', 'dizzy'])],
  card={'big': 'STUCK IN THE TAR', 'sub': '100 DEGREES', 'at': 'asphalt', 'color': 'berry'}, fx='shake')
beat('esc2', DINER, "The restaurants ran out of food. And many water fountains were dry.",
  [p('cook', (-1.4, -1.2), ['shock', 'facepalm', 'cry', 'slam'], prop='sign:SOLD OUT'), p('dad', (1.2, -1.2), ['sad', 'angry', 'shrug'], enter=[6, -1.2])],
  card={'big': 'NO FOOD. NO WATER.', 'at': 'restaurants', 'color': 'berry'})
beat('payoff', CASTLE, "Workers called it Black Sunday. But within seven weeks, one million guests had visited.",
  [p('worker', L1, ['sad', 'facepalm', 'cheer', 'dance'], prop='shovel'), p('kid', L2, ['cheer', 'dance', 'cheer'], prop='balloon', enter=[6, 0.0])],
  card={'big': '1 MILLION GUESTS', 'sub': 'IN 7 WEEKS', 'at': 'million', 'color': 'mint'}, fx='shake')
outro(CASTLE, [c('walt', [-1.4, 0.0], ['wave'], '', prop='paper'), c('fake', [1.4, 0.0], ['facepalm'], '', face=-1, prop='paper')], ['walt', 'fake'])
make('t2', '2027-03-14', 'disneyland_fake_tickets_opening_day', {'caps': CAPS, 'highlight': ['Fake', 'tickets', 'Disneyland', 'twenty-eight', 'Black', 'Sunday', 'million']})

# ---------------- T3: toilets or fountains (online next day)
beat('hook', FOUNT, "Walt Disney had to choose: toilets or water fountains.",
  [p('walt', L1, ['think', 'present', 'point', 'nervous']), p('kid', L2, ['sad', 'cry', 'shrug'], face=-1)],
  card={'big': 'TOILETS OR FOUNTAINS?', 'at': 0, 'color': 'sky'}, fx='shake')
beat('setup', FOUNT, "On opening day, a plumbers' strike left many drinking fountains dry. Walt could finish only one of the two jobs.",
  [p('worker', L1, ['angry', 'cross', 'slam', 'cross'], prop='sign:STRIKE'), p('walt', L2, ['nervous', 'think', 'sad'], face=-1)],
  card={'big': 'PLUMBERS\' STRIKE', 'at': 'strike', 'color': 'berry'})
beat('mock', FOUNT, "He picked the toilets. Some reporters grumbled that he just wanted to sell more soda.",
  [p('walt', L1, ['nod', 'present', 'shrug', 'wink'], prop='sodabottle'), p('guest', L2, ['angry', 'laugh', 'shrug'], face=-1, prop='sodabottle')],
  card={'big': 'TOILETS WIN', 'sub': '"MORE SODA!"', 'at': 'toilets', 'color': 'mint'})
beat('esc1', TV, "And it was all live on TV, with about seventy million people watching. Hosts messed up lines, and people tripped over cables.",
  [p('host', (-0.8, -0.5), ['talk', 'point', 'nervous', 'facepalm'], prop='mic'), p('cam', (0.9, -0.5), ['shock', 'fall', 'sad'], face=-1)],
  card={'big': '70 MILLION WATCHING', 'sub': 'LIVE TV CHAOS', 'at': 'seventy', 'color': 'lemon'})
beat('esc2', RIVER, "A riverboat leaned to one side. A gas leak closed Fantasyland. Some rides were not even finished.",
  [p('captain', (-1.4, -0.4), ['shock', 'point', 'nervous', 'facepalm']), p('guest', (1.2, -0.4), ['scared', 'wave', 'dizzy'], face=-1)],
  card={'big': 'LEANING BOAT. GAS LEAK.', 'at': 'riverboat', 'color': 'berry'}, fx='shake')
beat('payoff', CASTLE, "Still, three point six million people came in the first year. Thirsty, sticky, and happy.",
  [p('walt', L1, ['cheer', 'present', 'dance', 'cheer'], prop='paper'), p('kid2', L2, ['excited', 'clap', 'cheer'], prop='balloon', enter=[6, 0.0])],
  card={'big': '3.6 MILLION GUESTS', 'sub': 'THIRSTY + HAPPY', 'at': 'million', 'color': 'mint'}, fx='shake')
outro(CASTLE, [c('walt', [-1.4, 0.0], ['wave'], '', prop='paper'), c('kid2', [1.4, 0.0], ['cheer'], '', face=-1, prop='balloon')], ['walt', 'kid2'])
make('t3', '2027-03-15', 'disneyland_toilets_or_fountains', {'caps': CAPS, 'highlight': ['toilets', 'fountains', 'Walt', 'seventy', 'million', 'Disneyland']})
