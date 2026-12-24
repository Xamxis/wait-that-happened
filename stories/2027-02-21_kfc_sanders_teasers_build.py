# Generator for the 3 teaser Shorts of the 2027-02-21 KFC / Colonel Sanders long video (vertical, cine). Made 2026-12-24 as stock (Vorrat), Lang-Thread A.
# python3 stories/2027-02-21_kfc_sanders_teasers_build.py <jobs root>   -> <root>/2027-02-21-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_kfc_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-02-21_kfc_sanders_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
CAPS = [['one hundred and five dollars', '$105'], ['one hundred five dollars', '$105'], ['two million dollars', '$2 million'], ['one hundred twenty-two million dollars', '$122 million'], ['one million dollars', '$1 million'],
        ['thirty-eight', '38'], ['nineteen eighty-five', '1985'], ['nineteen sixty-four', '1964'], ['two thousand twenty-three', '2023'], ['two thousand nine', '2009'], ['twenty thousand', '20,000'], ['one thousand', '1,000'], ['sixty-five', '65']]
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam={'shot': 'wide', 'on': on, 'move': 'out', 'yaw': 0}, cams=[])
def make(name, slug, extra):
    s = {'style': 'cine', 'slug': slug, 'length': 'teaser', 'teaser_for': '2027-02-21_1_kfc_colonel_sanders_no',
         'follow': FOLLOW, 'cast': CAST, 'caps': CAPS, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, '2027-02-21-' + name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1, ensure_ascii=False)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()
L, R = [-1.15, 0.4], [1.2, 0.4]

# ---------------- T1: the nos
B.clear(); _n[0] = 0
bb('hook', STREET2, "The legend says a broke old man heard no about one thousand times. Then he built a giant chicken empire.",
   [('sanders', L, ['sad', 'present', 'determined', 'cheer'], dict(prop=COOKER)), ('owner1', R, ['cross', 'laugh', 'point'], dict(face=-1, enter=[6, 0.4]))],
   card={'big': '1,000 NOs?', 'sub': 'SAYS THE LEGEND', 'at': 0, 'color': 'berry'}, fx='shake')
bb('setup', STATION, "At sixty-five, Harland Sanders lost his restaurant when a new highway skipped his town. All he had was a check for one hundred five dollars a month.",
   [('sanders', L, ['sad', 'shock', 'shrug', 'present'], dict(prop='cheque:$105'))],
   card={'big': '$105 A MONTH', 'at': 'check', 'color': 'lemon'},
   vehicles=[{'id': 'car2', 'type': 'car', 'col': '#d8302a', 'from': [-45, 7], 'to': [45, 7], 'dur': 8, 'cruise': True}])
bb('mock', DESERT, "So he packed a pressure cooker and secret spices into his car, and drove from restaurant to restaurant.",
   [('sanders', L, ['determined', 'present', 'point', 'cheer'], dict(prop=COOKER, enter=[-6, 0.4]))],
   card={'big': 'SECRET SPICES', 'at': 'spices', 'color': 'mint'})
bb('esc1', STREET, "Many owners shook their heads. He slept in his car, then knocked on the next door.",
   [('sanders', L, ['pitch', 'sad', 'sleep', 'cheer'], dict(prop=COOKER)), ('owner2', R, ['cross', 'shrug', 'laugh'], dict(face=-1, enter=[6, 0.4]))],
   card={'big': 'NO, THANKS', 'at': 'shook', 'color': 'berry'})
bb('esc2', SLC, "Then, in Utah, a man named Pete Harman took one bite of the chicken. And Harman said yes.",
   [('sanders', L, ['present', 'point', 'cheer', 'dance'], dict(prop=CK)), ('harman', R, ['think', 'surprised', 'cheer'], dict(face=-1, prop=CK))],
   card={'big': 'YES!', 'sub': 'PETE HARMAN, 1952', 'at': 'yes', 'color': 'mint'}, fx='flash')
bb('payoff', NEWS, "Today, his face smiles from about twenty thousand restaurants. Every owner who said no probably walks past one.",
   [('anchor', [0.7, -0.5], ['talk', 'present', 'point', 'shock'], dict(prop=BUCKET, face=-1))],
   card={'big': '~20,000 RESTAURANTS', 'at': 'twenty', 'color': 'mint'}, fx='shake')
outro(LOT, [c('sanders', [-1.1, 0.0], ['wave'], 'x', prop=BUCKET), c('owner1', [1.1, 0.2], ['facepalm'], 'x', prop=BUCKET, face=-1)], ['sanders', 'owner1'])
make('t1', 'kfc_t1_no_a_thousand_times', {'highlight': ['broke', 'thousand', 'chicken', 'empire', 'Harman', 'twenty']})

# ---------------- T2: wallpaper paste
B.clear(); _n[0] = 0
bb('hook', CAFE, "He sold his chicken company for two million dollars. Then he called its gravy wallpaper paste.",
   [('sanders', L, ['angry', 'point', 'disgust', 'slam'], dict(prop='coffee')), ('owner2', R, ['scared', 'nervous', 'sad'], dict(face=-1, prop=BUCKET))],
   card={'big': '"WALLPAPER PASTE"', 'at': 0, 'color': 'berry'}, fx='shake')
bb('setup', BOARD, "In nineteen sixty-four, Harland Sanders sold his company for two million dollars. He stayed on as its smiling face.",
   [('sanders', L, ['present', 'cheer', 'dance', 'proud'], dict(prop='cheque:$2 MILLION')), ('brown', R, ['clap', 'present', 'cheer'], dict(face=-1, prop='contract'))],
   card={'big': '$2 MILLION', 'sub': '1964', 'at': 'sold', 'color': 'mint'})
bb('esc1', CAFE, "But he kept visiting the restaurants by surprise. He tasted the gravy. And he did not hold back.",
   [('sanders', L, ['suspicious', 'point', 'disgust', 'angry'], dict(prop='coffee', enter=[-6, 0.4])), ('owner2', R, ['nervous', 'scared', 'sad'], dict(face=-1, prop=BUCKET))],
   card={'big': 'SURPRISE VISIT!', 'at': 'surprise', 'color': 'berry'})
bb('esc2', CAFE, "He told reporters it tasted like wallpaper paste. The new owners were not amused. They took him to court.",
   [('sanders', L, ['angry', 'slam', 'cross', 'shrug'], dict(prop='coffee')), ('brown', R, ['facepalm', 'shock', 'angry'], dict(face=-1, prop='paper', enter=[6, 0.4]))],
   card={'big': 'SUED!', 'at': 'court', 'color': 'berry'})
bb('esc3', COURT, "So Harland sued them back, for one hundred twenty-two million dollars. In the end, they settled for one million.",
   [('sanders', L, ['angry', 'slam', 'point', 'shrug'], dict(prop='contract')), ('massey', R, ['cross', 'think', 'facepalm'], dict(face=-1, prop='paper'))],
   card={'big': 'HE SUES BACK: $122M', 'sub': 'SETTLED FOR $1 MILLION', 'at': 'sued', 'color': 'lemon'}, fx='shake')
bb('payoff', CAFE, "Even after selling everything, the Colonel still wanted his gravy right. And nobody could tell him it was fine.",
   [('sanders', L, ['proud', 'point', 'cross', 'cheer'], dict(prop=BUCKET)), ('owner2', R, ['sad', 'facepalm', 'cry'], dict(face=-1, prop='coffee'))],
   card={'big': 'GRAVY MATTERS', 'at': 'gravy', 'color': 'lemon'})
outro(CAFE, [c('sanders', [-1.1, 0.0], ['wave'], 'x', prop=BUCKET), c('owner2', [1.1, 0.2], ['facepalm'], 'x', prop=BUCKET, face=-1)], ['sanders', 'owner2'])
make('t2', 'kfc_t2_wallpaper_paste_gravy', {'highlight': ['gravy', 'wallpaper', 'paste', 'million', 'sued', 'Colonel']})

# ---------------- T3: statue curse
B.clear(); _n[0] = 0
bb('hook', RIVER, "A plastic Colonel Sanders statue once cursed a baseball team for thirty-eight years.",
   [('fan', L, ['cheer', 'present', 'laugh', 'cheer'], dict(prop='doll')), ('fan2', R, ['laugh', 'point', 'clap'], dict(face=-1))],
   card={'big': 'THE COLONEL CURSE', 'sub': '38 YEARS', 'at': 0, 'color': 'berry'}, fx='shake')
bb('setup', RIVER, "In nineteen eighty-five, the Hanshin Tigers won a big game in Osaka, Japan. Fans jumped around on a bridge to celebrate.",
   [('fan', L, ['cheer', 'dance', 'clap'], dict(enter=[-6, 0.4])), ('fan2', R, ['dance', 'cheer', 'clap'], dict(face=-1, enter=[6, 0.4]))],
   card={'big': 'OSAKA, 1985', 'at': 'Osaka', 'color': 'sky'})
bb('esc1', RIVER, "Their star player had a beard. So fans grabbed a Colonel Sanders statue from a KFC, because the Colonel had a beard too.",
   [('fan', L, ['point', 'laugh', 'present', 'cheer'], dict(prop='doll')), ('fan2', R, ['laugh', 'clap', 'point'], dict(face=-1))],
   card={'big': 'A STATUE WITH A BEARD', 'at': 'statue', 'color': 'lemon'})
bb('esc2', RIVER, "They threw it into the river. Splash! The team never won the title again, and fans whispered about the Colonel's curse.",
   [('fan', L, ['cheer', 'slam', 'shock', 'scared'], dict()), ('fan2', R, ['laugh', 'fall', 'scared'], dict(face=-1))],
   card={'big': 'SPLASH!', 'at': 'river', 'color': 'sky'}, fx='shake')
bb('esc3', RIVER, "In two thousand nine, divers found it in the mud. First they thought it was a barrel. Then a person.",
   [('fan', L, ['point', 'surprised', 'shock', 'clap'], dict(prop='shovel')), ('fan2', R, ['scared', 'surprised', 'laugh'], dict(face=-1))],
   card={'big': 'FOUND IN 2009', 'at': 'divers', 'color': 'sky'})
bb('payoff', STADIUM, "And in two thousand twenty-three, the Tigers finally won the title. The curse was broken. The Colonel was smiling the whole time.",
   [('fan', L, ['cheer', 'dance', 'cheer'], dict()), ('fan2', R, ['dance', 'cheer', 'clap'], dict(face=-1))],
   card={'big': 'CURSE BROKEN!', 'at': 'curse', 'color': 'mint'}, fx='shake')
outro(STADIUM, [c('fan', [-1.1, 0.0], ['wave'], 'x', prop='doll'), c('fan2', [1.1, 0.2], ['wave'], 'x', face=-1)], ['fan', 'fan2'])
make('t3', 'kfc_t3_colonel_statue_curse', {'highlight': ['Colonel', 'statue', 'curse', 'river', 'Tigers', 'thirty-eight']})
