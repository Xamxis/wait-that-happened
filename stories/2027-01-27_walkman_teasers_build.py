# Generator for the 3 teaser Shorts of the 2027-01-27 Sony Walkman long video (vertical, cine). Made 2026-12-23 as stock.
# python3 stories/2027-01-27_walkman_teasers_build.py <jobs root>   -> <root>/2027-01-27-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_walkman_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-27_walkman_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0), [])
def make(name, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-01-27_1_sony_walkman_no_record_button',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, '2027-01-27-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['nineteen seventy-nine', '1979'], ['nineteen ninety-nine', '1999'], ['nineteen eighty', '1980'], ['two hundred million', '200 million'],
        ['a hundred and eighty-six million', '186 million'], ['thirty thousand', '30,000'], ['five thousand', '5,000']]
B.clear()
# ---------------- T1: everybody said it would flop
b('hook', BOARD2, "Everyone at Sony said this gadget would flop.",
  [c('doubt', [-5.0, -3.4], 'cross', ['laugh', 'flop'], prop='paper'), c('morita', [-3.4, -2.4], 'present', ['proud'], prop='walkman', face=-1)],
  cam('mid', ['doubt', 'morita'], 'in', 15, focus='doubt'), [['flop', cam('close', 'doubt', 'push', 10)]],
  card={'big': '"IT WILL FLOP"', 'sub': 'SAID EVERYBODY', 'at': 0, 'color': 'berry'}, fx='shake')
b('mock', BOARD2, "It had no speaker, and it could not record a single sound. A tape player that can't record? That's like selling a bicycle with no pedals!",
  [c('doubt2', [-5.0, -3.4], 'pitch', ['shrug', 'speaker', 'laugh', 'bicycle'], prop='walkman'), c('doubt', [-3.4, -2.4], 'cross', ['laugh', 'bicycle'], face=-1)],
  cam('mid', ['doubt2', 'doubt'], 'orbitR', 10, focus='doubt2'), [['bicycle', cam('close', 'doubt', 'in', -10)]],
  card={'big': 'NO RECORD BUTTON', 'sub': 'A BICYCLE WITH NO PEDALS?', 'at': 'record', 'color': 'slate'})
b('esc1', NEWS, "The reporters shrugged too. So Sony workers walked through Tokyo and handed headphones to strangers. Just try it, they said.",
  [c('anchor', [-1.0, 0.2], 'talk', ['shrug', 'shrugged'], prop='paper'), c('staff', [1.2, 0.2], 'wave', ['cheer', 'try'], face=-1, enter=[6, 0.2], enterAt='workers', prop='walkman')],
  cam('wide', ['anchor', 'staff'], 'in', 10, focus='anchor'), [['headphones', cam('close', 'staff', 'push', 10)]],
  card={'big': '"JUST TRY IT"', 'at': 'try', 'color': 'lemon'})
b('esc2', SHOP2, "And people tried it. Their eyes went wide. Sony expected five thousand sales a month. In two months, it sold about thirty thousand.",
  [c('clerk', [-1.2, -0.2], 'cheer', ['shock', 'thirty'], prop='walkman'), c('fan', [1.4, -0.2], 'excited', ['dance', 'sold'], face=-1, enter=[6, -0.2], enterAt='people')],
  cam('wide', ['clerk', 'fan'], 'truckR', 10, focus='clerk'), [['thirty', cam('close', 'clerk', 'push', 10)]],
  card={'big': '5,000 → 30,000', 'sub': 'EXPECTED vs REAL', 'at': 'five', 'color': 'mint'}, fx='flash')
b('payoff', BOARD2, "And the people who said it would flop? They very politely asked Morita: can we order more?",
  [c('doubt', [-5.0, -3.4], 'facepalm', ['cry', 'order', 'sad'], prop='paper'), c('morita', [-3.4, -2.4], 'laugh', ['proud', 'order'], face=-1, prop='walkman')],
  cam('mid', ['doubt', 'morita'], 'in', 15, focus='doubt'), [['order', cam('close', 'doubt', 'push', 10)]],
  card={'big': 'CAN WE ORDER MORE?', 'at': 'order', 'color': 'lemon'}, fx='shake')
outro(BOARD2, [c('doubt', [-5.0, -3.4], 'facepalm'), c('morita', [-3.4, -2.4], 'wave', prop='walkman', face=-1)], ['doubt', 'morita'])
make('t1', 'walkman_everyone_said_flop', {'caps': CAPS, 'highlight': ['flop', 'Sony', 'speaker', 'record', 'bicycle', 'thirty', 'sold', 'order']})

# ---------------- T2: the big number
b('hook', FACTORY, "No record button. Two hundred million sold.",
  [c('staff', [-1.2, -0.2], 'count', ['cheer', 'million'], prop='walkman', hat=HP)],
  cam('mid', 'staff', 'in', 10), [['million', cam('close', 'staff', 'push', 10)]],
  card={'big': '200 MILLION', 'sub': 'NO RECORD BUTTON', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', AIR, "It began on a plane. Sony's inventor Masaru Ibuka loved opera, but his tape recorder was far too heavy to carry around.",
  [c('ibuka', [-1.4, 0.6], 'sad', ['shrug', 'heavy'], prop='cardboardBox'), c('opera', [1.4, 0.6], 'laugh', ['dance', 'opera'], face=-1, enter=[6, 0.6], enterAt='opera')],
  cam('wide', ['ibuka', 'opera'], 'in', 10, focus='ibuka'), [['heavy', cam('close', 'ibuka', 'push', 10)]],
  card={'big': 'OPERA FAN', 'sub': 'ON LONG FLIGHTS', 'at': 'opera', 'color': 'sky'})
b('setup', LAB, "So his engineers took a tiny recorder and removed the part that records. Smaller, cheaper, just for listening.",
  [c('ohsone', [-1.2, -0.8], 'present', ['proud', 'removed', 'point', 'listening'], prop='walkman'), c('tech2', [1.4, -0.8], 'cheer', ['clap', 'listening'], face=-1, enter=[6, -0.8], enterAt='engineers')],
  cam('wide', ['ohsone', 'tech2'], 'in', 10, focus='ohsone'), [['removed', cam('close', 'ohsone', 'push', 10)]],
  card={'big': 'NO RECORDING', 'sub': 'JUST LISTENING', 'at': 'removed', 'color': 'berry'})
b('esc1', HARBOUR, "In nineteen eighty, the Walkman sailed around the world. People jogged with it, danced with it, rode trains with it.",
  [c('staff', [-1.2, 0.2], 'wave', ['cheer', 'sailed', 'dance'], prop='walkman'), c('jog', [1.4, 0.2], 'dance', ['run', 'jogged'], face=-1, enter=[6, 0.2], enterAt='jogged', prop='walkman')],
  cam('wide', ['staff', 'jog'], 'truckL', 10), [['jogged', cam('close', 'jog', 'push', 10)]],
  card={'big': '1980', 'sub': 'THE WALKMAN GOES WORLDWIDE', 'at': 'eighty', 'color': 'mint'})
b('esc2', NEWS3, "By nineteen ninety-nine, Sony had sold a hundred and eighty-six million cassette Walkmans. More than Germany and France put together.",
  [c('anchor', [-1.0, 0.2], 'cheer', ['present', 'count', 'million'])],
  cam('mid', 'anchor', 'in', 10), [['million', cam('close', 'anchor', 'push', 10)]],
  card={'big': '186 MILLION', 'sub': 'BY 1999', 'at': 'hundred', 'color': 'lemon'}, fx='flash')
b('payoff', AIR, "All because one man wanted to listen to opera on a plane without bothering anyone.",
  [c('ibuka', [-1.4, 0.6], 'dance', ['cheer', 'bothering'], hat=HP, prop='walkman'), c('opera', [1.4, 0.6], 'laugh', ['clap', 'plane'], face=-1)],
  cam('wide', ['ibuka', 'opera'], 'in', 10, focus='ibuka'), [['bothering', cam('close', 'ibuka', 'push', 10)]],
  card={'big': 'ONE QUIET FLIGHT', 'at': 'plane', 'color': 'mint'})
outro(AIR, [c('ibuka', [-1.4, 0.6], 'wave', hat=HP, prop='walkman'), c('opera', [1.4, 0.6], 'laugh', face=-1)], ['ibuka', 'opera'])
make('t2', 'walkman_two_hundred_million', {'caps': CAPS, 'highlight': ['record', 'million', 'opera', 'plane', 'Walkman', 'Walkmans', 'Ibuka', 'sold']})

# ---------------- T3: three names + monkey (online the next day)
b('hook', BOARD4, "This gadget had three different names.",
  [c('doubt2', [-5.0, -3.4], 'shrug', ['confused', 'three'], prop='walkman'), c('morita', [-3.4, -2.4], 'laugh', ['wink', 'three'], face=-1)],
  cam('mid', ['doubt2', 'morita'], 'in', 15, focus='doubt2'), [['three', cam('close', 'morita', 'in', -10)]],
  card={'big': '3 NAMES', 'sub': 'FOR ONE GADGET', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', BOARD3, "Sony called it the Walkman, a play on its tiny recorder, the Pressman. A man who walks and listens.",
  [c('morita', [-3.4, -2.4], 'present', ['think', 'name', 'proud', 'walks'], prop='walkman', face=-1), c('ohsone', [-5.0, -3.4], 'cheer', ['clap', 'walks'])],
  cam('mid', ['morita', 'ohsone'], 'orbitL', 10, focus='morita'), [['Pressman', cam('close', 'morita', 'push', 10)]],
  card={'big': 'WALKMAN', 'sub': 'A PLAY ON "PRESSMAN"', 'at': 'Walkman', 'color': 'sky'}, fx='flash')
b('mock', BOARD4, "But Sony's offices abroad said it sounded odd. So in America it was the Soundabout. In England, the Stowaway. In Sweden, the Freestyle.",
  [c('doubt2', [-5.0, -3.4], 'shrug', ['confused', 'odd', 'point', 'Soundabout', 'laugh', 'Freestyle'], prop='walkman'), c('doubt', [-3.4, -2.4], 'cross', ['shrug', 'Freestyle'], face=-1)],
  cam('mid', ['doubt2', 'doubt'], 'orbitR', 10, focus='doubt2'), [['Stowaway', cam('close', 'doubt', 'in', -10)]],
  card={'big': 'SOUNDABOUT · STOWAWAY', 'sub': 'FREESTYLE', 'at': 'Soundabout', 'color': 'slate'})
b('esc1', LAB, "It had two headphone jacks, so two friends could share a song. And a Hotline button let them talk without taking the headphones off.",
  [c('ohsone', [-1.2, -0.8], 'present', ['proud', 'jacks', 'point', 'Hotline'], prop='walkman', hat=HP), c('tech2', [1.4, -0.8], 'cheer', ['dance', 'talk'], face=-1, hat=HP, enter=[6, -0.8], enterAt='friends')],
  cam('wide', ['ohsone', 'tech2'], 'in', 10, focus='ohsone'), [['Hotline', cam('close', 'tech2', 'push', 10)]],
  card={'big': '2 JACKS + HOTLINE', 'sub': 'LISTEN TOGETHER', 'at': 'two', 'color': 'mint'})
b('esc2', NEWS2, "Sony even made an ad with a calm monkey, listening with headphones on. If it works for a monkey, it works for you.",
  [c('anchor', [-1.0, 0.2], 'laugh', ['point', 'monkey', 'cheer', 'works'])],
  cam('mid', 'anchor', 'in', 10), [['monkey', cam('close', 'anchor', 'push', 10)]],
  card={'big': 'THE MONKEY AD', 'at': 'monkey', 'color': 'lemon'})
b('payoff', PARK, "In the end, the whole world just said Walkman. Even the monkey.",
  [c('fan', [-1.2, 0.2], 'dance', ['cheer', 'Walkman'], prop='walkman', hat=HP), c('comm', [1.4, 0.2], 'laugh', ['clap', 'monkey'], face=-1, prop='walkman', hat=HP)],
  cam('wide', ['fan', 'comm'], 'in', 10, focus='fan'), [['monkey', cam('close', 'comm', 'in', 0)]],
  card={'big': 'JUST "WALKMAN"', 'at': 'Walkman', 'color': 'mint'})
outro(PARK, [c('fan', [-1.2, 0.2], 'wave', prop='walkman', hat=HP), c('comm', [1.4, 0.2], 'laugh', face=-1, hat=HP)], ['fan', 'comm'])
make('t3', 'walkman_three_names_monkey', {'caps': CAPS, 'highlight': ['Walkman', 'Soundabout', 'Stowaway', 'Freestyle', 'monkey', 'Pressman', 'names', 'Hotline']})
