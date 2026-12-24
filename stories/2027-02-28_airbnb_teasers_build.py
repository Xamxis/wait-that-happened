# Generator for the 3 teaser Shorts of the 2027-02-28 Airbnb long video (vertical, cine). Made 2026-12-24 as stock (Lang-Thread C).
# python3 stories/2027-02-28_airbnb_teasers_build.py <jobs root>   -> <root>/2027-02-28-t1/story.json, -t2, -t3
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_airbnb_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-02-28_airbnb_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
LONG = '2027-02-28_1_airbnb_air_mattress_cereal'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[])
def make(name, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': LONG, 'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, '2027-02-28-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['two thousand eight', '2008'], ['two thousand nine', '2009'], ['eighty dollars', '$80'], ['forty dollars', '$40'], ['forty-dollar', '$40'], ['thirty thousand dollars', '$30,000'],
        ['twenty thousand dollars', '$20,000'], ['four hundred sixty dollars', '$460'], ['fourteen hundred twenty-eight', '$1,428'], ['one hundred billion', '100 billion'],
        ['hundred-billion-dollar', '$100-billion'], ['four thousand dollars', '$4,000'], ['twenty investors', '20 investors']]
B.clear()
# ---------------- T1: every investor said no
T('hook', BOARD, "Every investor said no to this air mattress.",
  A('inv1', [-5.0, -3.4], ['laugh', 'cross', 'laugh'], prop='paper'), A('brian', [-3.4, -2.4], ['present', 'sad', 'present'], prop=AB, face=-1),
  card={'big': '"NO!"', 'sub': 'EVERY INVESTOR', 'at': 0, 'color': 'berry'}, fx='shake')
T('setup', FLAT, "Two broke friends in San Francisco rented out their living floor to strangers. Three air beds, eighty dollars a night. And it worked!",
  A('brian', [-1.0, -3.6], ['pitch', 'present', 'cheer', 'dance'], prop=AB), A('joe', [0.5, -3.6], ['wave', 'clap', 'cheer'], face=-1, prop=AB),
  card={'big': '3 AIR BEDS', 'sub': '$80 A NIGHT', 'at': 'eighty', 'color': 'sky'})
T('mock', SFSTART, "So they asked about twenty investors for money. One of them stood up in the middle of the meeting and walked out. He didn't even finish his smoothie.",
  A('inv1', [-1.2, -0.4], ['cross', 'angry', 'run'], face=1, move=[['walked', [-6.0, -0.4]]]), A('brian', [1.0, -0.4], ['nervous', 'shock', 'sad'], face=-1),
  card={'big': 'HE WALKED OUT', 'sub': 'SMOOTHIE UNFINISHED', 'at': 'stood', 'color': 'lemon'}, fx='shake')
T('esc1', BOARD, "Sleep at a stranger's house? Who would do that? The investors laughed. Out of all of them, how many said yes? Zero.",
  A('inv2', [-5.0, -3.4], ['laugh', 'smug', 'laugh', 'cross'], prop='coffee'), A('joe', [-3.4, -2.4], ['count', 'sad', 'cry'], face=-1, prop='paper'),
  card={'big': '0 SAID YES', 'at': 'Zero', 'color': 'berry'}, level=1)
T('esc2', NEWS2, "Today that company is worth almost one hundred billion dollars. More than Marriott and Hilton put together.",
  A('anchor', [0.5, -0.5], ['talk', 'shock', 'cheer', 'present'], face=-1, prop='paper'),
  card={'big': '~$100 BILLION', 'sub': '> MARRIOTT + HILTON', 'at': 'billion', 'color': 'mint'}, fx='shake', level=2)
T('payoff', BOARD, "And one of those investors wrote years later: we missed Airbnb even though we loved the team. Big mistake.",
  A('inv1', [-5.0, -3.4], ['facepalm', 'cry', 'sad'], prop='paper'), A('inv2', [-3.4, -2.4], ['sad', 'cry'], face=-1),
  card={'big': '"BIG MISTAKE"', 'at': 'mistake', 'color': 'lemon'}, fx='shake')
outro(BOARD, [c('inv1', [-5.0, -3.4], ['facepalm'], ''), c('brian', [-3.4, -2.4], ['wave'], '', prop=AB, face=-1)], ['inv1', 'brian'])
make('t1', 'airbnb_every_investor_said_no', {'caps': CAPS, 'highlight': ['investor', 'said', 'Zero', 'billion', 'smoothie', 'mistake', 'Marriott', 'Hilton']})

# ---------------- T2: the $40 cereal
T('hook', STREET, "They sold cereal for forty dollars a box.",
  A('brian', [-0.8, 0.0], ['cheer', 'present', 'dance'], prop=OB), A('joe', [0.8, 0.0], ['excited', 'present', 'cheer'], face=-1, prop=MC),
  card={'big': '$40 CEREAL', 'sub': 'A NORMAL BOX: $4', 'at': 0, 'color': 'lemon'}, fx='shake')
T('setup', FLAT2, "Brian and Joe were out of money. Their credit cards were maxed out, and every investor had said no. So Joe had a silly idea.",
  A('brian', [-1.0, -3.6], ['sad', 'facepalm', 'cry'], prop='cheque:MAXED OUT'), A('joe', [0.5, -3.6], ['think', 'excited', 'point'], face=-1),
  card={'big': 'OUT OF MONEY', 'at': 'credit', 'color': 'berry'})
T('mock', PRINT, "It was election year. So they made two cereals: Obama O's and Cap'n McCain's. Limited edition, numbered by hand.",
  A('brian', [-0.8, -0.4], ['present', 'point', 'cheer'], prop=OB), A('joe', [0.8, -0.4], ['present', 'laugh', 'clap'], face=-1, prop=MC),
  card={'big': "OBAMA O'S", 'sub': "CAP'N McCAIN'S", 'at': 'cereals', 'color': 'sky'})
T('esc1', STREET, "Everyone said: forty dollars for cereal? Are you crazy? But collectors bought them. Box after box after box.",
  A('fan', [-0.8, 0.0], ['shock', 'laugh', 'point'], prop='money'), A('joe', [0.8, 0.0], ['present', 'cheer', 'dance'], face=-1, prop=MC),
  card={'big': 'BOX AFTER BOX', 'at': 'collectors', 'color': 'mint'}, level=1)
T('esc2', FLAT2, "The cereal made about thirty thousand dollars. Enough to keep the company alive.",
  A('brian', [-1.0, -3.6], ['count', 'cheer', 'dance'], prop='money'), A('joe', [0.5, -3.6], ['cheer', 'clap', 'dance'], face=-1, prop='money'),
  card={'big': '$30,000', 'sub': 'FROM CEREAL', 'at': 'thirty', 'color': 'mint'}, fx='shake', level=2)
T('esc3', YC, "Then a famous investor saw the box and said: if people pay forty dollars for cereal, maybe they will sleep in strangers' homes. And he said yes.",
  A('graham', [-0.9, -0.4], ['point', 'laugh', 'think', 'thumbs']), A('brian', [0.7, -0.4], ['present', 'cheer', 'dance'], face=-1, prop=OB),
  card={'big': 'HE SAID YES', 'at': 'famous', 'color': 'lemon'}, level=3)
T('payoff', LOT, "A forty-dollar cereal box. And it paid for the start of a hundred-billion-dollar company.",
  A('brian', [-0.8, 0.0], ['proud', 'present', 'cheer', 'dance'], prop=OB), A('joe', [0.8, 0.0], ['cheer', 'dance', 'excited'], face=-1, prop=MC),
  card={'big': '$40 → $100 BILLION', 'at': 'start', 'color': 'lemon'}, fx='shake')
outro(LOT, [c('brian', [-0.8, 0.0], ['wave'], '', prop=OB), c('joe', [0.8, 0.0], ['wave'], '', prop=MC, face=-1)], ['brian', 'joe'])
make('t2', 'airbnb_forty_dollar_cereal', {'caps': CAPS, 'highlight': ['cereal', 'forty', 'Obama', 'McCain', 'thirty', 'strangers', 'billion']})

# ---------------- T3 (online next day): better photos
T('hook', NYC, "Better photos tripled their money in three weeks.",
  A('brian', [-0.8, 0.0], ['present', 'cheer', 'dance'], prop='tablet'), A('joe', [0.8, 0.0], ['count', 'excited', 'cheer'], face=-1, prop='money'),
  card={'big': 'x3 IN 3 WEEKS', 'sub': 'BECAUSE OF PHOTOS', 'at': 0, 'color': 'mint'}, fx='shake')
T('setup', YC, "Airbnb's founders had just joined a famous startup school. The teacher, Paul Graham, gave them homework: go meet your customers.",
  A('graham', [-0.9, -0.4], ['talk', 'point', 'present']), A('brian', [0.7, -0.4], ['nervous', 'write', 'nod' if False else 'think'], face=-1, prop='paper'),
  card={'big': 'HOMEWORK', 'sub': 'MEET YOUR CUSTOMERS', 'at': 'homework', 'color': 'sky'})
T('mock', AIRPORT, "So Brian and Joe flew to New York and knocked on doors. At every home they saw the same thing: the pictures online were not good enough.",
  A('brian', [-0.8, 0.0], ['run', 'wave', 'point'], prop='bag', enter=[-6, 0.0]), A('joe', [0.8, 0.0], ['wave', 'shrug', 'think'], face=-1, prop='bag', enter=[6, 0.0]),
  card={'big': 'BAD PHOTOS', 'at': 'pictures', 'color': 'berry'})
T('esc1', FLAT, "So they rented a fancy camera and photographed the apartments themselves. Click! Click! Click!",
  A('brian', [-1.0, -3.6], ['present', 'point', 'excited', 'cheer'], prop='tablet'), A('host', [0.5, -3.6], ['wave', 'clap', 'cheer'], face=-1),
  card={'big': 'CLICK! CLICK!', 'at': 'camera', 'color': 'sky'}, fx='flash', level=1)
T('esc2', NYC, "First week: four hundred sixty dollars. Second week: almost nine hundred. Third week: fourteen hundred twenty-eight dollars!",
  A('brian', [-0.8, 0.0], ['count', 'cheer', 'dance'], prop='money'), A('joe', [0.8, 0.0], ['clap', 'shock', 'cheer'], face=-1, prop='tablet'),
  card={'big': '$460 → $1,428', 'sub': 'THREE WEEKS', 'at': 'Third', 'color': 'mint'}, fx='shake', level=2)
T('esc3', YC, "That was enough to pay their rent and buy noodles. Startups call it ramen profitable. Their company could finally feed itself.",
  A('brian', [-0.9, -0.4], ['cheer', 'dance', 'present'], prop='cheque:RAMEN $$$'), A('graham', [0.7, -0.4], ['laugh', 'clap', 'thumbs'], face=-1),
  card={'big': 'RAMEN PROFITABLE', 'at': 'noodles', 'color': 'lemon'}, level=3)
T('payoff', SFSTART, "And a month later, the name got shorter too: no more AirBed and Breakfast. Just Airbnb.",
  A('nathan', [-0.9, -0.4], ['present', 'type', 'cheer', 'dance'], prop='laptop'), A('joe', [0.7, -0.4], ['present', 'cheer', 'clap'], face=-1, prop='laptop'),
  card={'big': 'AIRBNB', 'sub': 'NEW SHORT NAME', 'at': 'Airbnb', 'color': 'mint'}, fx='flash')
outro(SFSTART, [c('nathan', [-0.9, -0.4], ['wave'], '', prop='laptop'), c('joe', [0.7, -0.4], ['wave'], '', prop='laptop', face=-1)], ['nathan', 'joe'])
make('t3', 'airbnb_better_photos_tripled', {'caps': CAPS, 'highlight': ['photos', 'camera', 'ramen', 'Airbnb', 'four', 'fourteen']})
