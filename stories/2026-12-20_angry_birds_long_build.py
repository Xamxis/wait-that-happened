# Generator for the 2026-12-20 long video (Rovio made 51 games nobody remembers, nearly went broke, game #52 = Angry Birds), 3D "cine" style, landscape.
# python3 stories/2026-12-20_angry_birds_long_build.py <out.json>
import json, sys
B = []
def b(part, loc, say, cast, cam, cams=None, card=None, **kw):
    d = {'part': part, 'loc': loc, 'cam': cam, 'cast': cast, 'say': say}
    if cams: d['cams'] = cams
    if card: d['card'] = card
    d.update(kw); B.append(d)
def c(id, at, pose='idle', then=None, **kw):
    d = {'id': id, 'at': at, 'pose': pose}
    if then: d['then'] = then
    d.update(kw); return d
def cam(shot, on, move='in', yaw=0, **kw):
    d = {'shot': shot, 'on': on, 'move': move, 'yaw': yaw}; d.update(kw); return d

BIRD = 'bird'; YBIRD = 'bird:#f2c230'; BBIRD = 'bird:#4aa8e8'; PIG = 'pig'
# ---------------- locations
OFFICE = {'type': 'startup', 'sign': 'ROVIO', 'board': 'GAME #52\n???'}
OFFICE_N = {**OFFICE, 'night': True} if False else {'type': 'startup', 'sign': 'ROVIO', 'board': 'MONEY LEFT:\nALMOST ZERO'}
OFFICE_B = {'type': 'startup', 'sign': 'ROVIO', 'board': 'ROUND BIRDS\nNO LEGS\nNO WINGS'}
OFFICE_W = {'type': 'startup', 'sign': 'ROVIO', 'board': '1 BILLION\nDOWNLOADS'}
CONTEST = {'type': 'school', 'board': 'GAME CONTEST\n2003'}
SNOW = {'type': 'snowvillage'}
SNOW_N = {'type': 'snowvillage', 'night': True}
BIGCO = {'type': 'boardroom', 'sign': 'BIG GAME CO.', 'screen': 'MAKE US\nA GAME'}
STORE = {'type': 'supermarket', 'sign': 'PHONE SHOP', 'props': [{'type': 'phone3d', 'at': [-2.6, -1.4], 's': 2}]}
LAB = {'type': 'lab', 'board': '1 PHONE = 1 VERSION\n100 PHONES = ???'}
CASTLE = {'type': 'castle', 'flag': '#7fc94a', 'props': [{'type': 'cardboardBox', 'at': [3.2, -1.4], 's': 1.3}, {'type': 'cardboardBox', 'at': [3.6, -2.2], 's': 1.1}, {'type': 'pallet', 'at': [-3.4, -1.6]}]}
STATION = {'type': 'station', 'trainCol': '#2f6fd8'}
PARK = {'type': 'park', 'props': [{'type': 'bubbleRoll', 'at': [99, 99]}]}
PARK = {'type': 'park'}
NEWS = {'type': 'newsroom', 'screen': 'APP CHARTS\n#1 FINLAND', 'sign': 'GAME NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': '#1 UK\n#1 USA', 'sign': 'GAME NEWS'}
NEWS3 = {'type': 'newsroom', 'screen': '1,000,000,000\nDOWNLOADS', 'sign': 'GAME NEWS'}
TOYS = {'type': 'supermarket', 'sign': 'TOY SHOP', 'props': [{'type': 'teddyBear', 'at': [-2.6, -1.2]}, {'type': 'giftBox', 'at': [2.8, -1.2]}]}
CINEMA = {'type': 'concert', 'screen': 'THE MOVIE\n2016'}
BOARD = {'type': 'boardroom', 'sign': 'ROVIO', 'screen': 'GAME #52\nOR GOODBYE'}
AIRPORT = {'type': 'airport', 'dest': 'TOKYO'}
LOT = {'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-3.6, -1.4], 's': 1.3}, {'type': 'pallet', 'at': [3.6, -1.6]}]}

CAST = {
 'niklas': {'preset': 'founder1', 'hair': '#d9a040', 'hairStyle': 'spiky', 'shirt': '#2f6fd8', 'glasses': False},
 'jarno': {'preset': 'coder1', 'hair': '#6b4630', 'shirt': '#3fae5a'},
 'kim': {'preset': 'student1', 'hair': '#1d1433', 'shirt': '#ff8a3d', 'hairStyle': 'curly'},
 'mikael': {'preset': 'ceo2', 'hair': '#c89040', 'hairStyle': 'slick', 'jacket': '#3a3356', 'tie': '#d8302a', 'earrings': False, 'lashes': False, 'glasses': True},
 'jaakko': {'preset': 'artist2', 'hair': '#e8c050', 'hairStyle': 'swoop', 'shirt': '#d8302a', 'hat': {'type': 'beanie', 'color': '#1d1d24'}, 'earrings': False, 'lashes': False},
 'boss': {'preset': 'ceo1', 'jacket': '#1d1d24', 'tie': '#2f6fd8'},
 'banker': {'preset': 'banker2'},
 'gamer': {'preset': 'gamer1', 'shirt': '#6b4de6'},
 'gamer2': {'preset': 'gamer2', 'shirt': '#ffd23f'},
 'commuter': {'preset': 'clerk2'},
 'grandma': {'preset': 'grandma2'},
 'reporter': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'clerk': {'preset': 'clerk1'},
 'pilot': {'preset': 'pilot1'},
 'host': {'preset': 'host2'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', CASTLE, "A tiny game company made fifty-one games. Then it was almost broke.",
  [c('niklas', [-1.0, 0.6], 'cry', ['shock', 'almost', 'sad', 'broke'], prop='money'), c('jaakko', [1.6, 0.6], 'nervous', ['facepalm', 'broke'], face=-1, prop=BIRD)],
  cam('mid', ['niklas', 'jaakko'], 'in', 10, focus='niklas'), [['almost', cam('close', 'niklas', 'push', 0)]],
  card={'big': '51 GAMES', 'sub': 'THEN ALMOST BROKE', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', OFFICE_B, "So they bet everything on game number fifty-two. A silly game about round, angry birds, with no legs and no wings. What could go wrong?",
  [c('jaakko', [-1.0, 0.4], 'present', ['excited', 'fifty-two', 'pitch', 'silly', 'laugh', 'wings'], prop=BIRD), c('mikael', [1.6, 0.4], 'confused', ['suspicious', 'silly', 'shrug', 'wings'], face=-1)],
  cam('mid', 'jaakko', 'in', 10), [['fifty-two', cam('close', 'jaakko', 'push', 0)], ['wings', cam('mid', ['jaakko', 'mikael'], 'orbitR', 0)]],
  card={'big': 'GAME #52', 'sub': 'LAST CHANCE', 'at': 'fifty-two', 'color': 'lemon'})
b('hook', NEWS3, "That game was Angry Birds. And it became the first mobile game series ever to be downloaded one billion times. This is the true story of the birds that saved a company.",
  [c('reporter', [-1.0, 0.2], 'talk', ['present', 'Angry', 'shock', 'billion', 'excited', 'saved'], prop=BIRD), c('gamer', [1.6, 0.2], 'cheer', ['dance', 'billion'], face=-1, prop='phone', enter=[6, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['Angry', cam('close', 'reporter', 'push', 0)], ['billion', cam('mid', ['reporter', 'gamer'], 'orbitL', 0)]],
  card={'big': '1 BILLION DOWNLOADS', 'sub': 'A WORLD RECORD', 'at': 'billion', 'color': 'mint'}, fx='shake')

# ================= SETUP
b('setup', SNOW, "Let's go to Finland. A cold country way up in the north of Europe. Lots of snow. Lots of lakes. And, it turns out, lots of game makers.",
  [c('niklas', [-1.4, 0.4], 'wave', ['scared', 'cold', 'cheer', 'game'], enter=[-6, 0.4]), c('jarno', [1.4, 0.4], 'wave', ['scared', 'cold', 'present', 'game'], face=-1, prop='laptop', enter=[6, 0.4])],
  cam('wide', ['niklas', 'jarno'], 'crane', 0), [['cold', cam('mid', 'niklas', 'in', 10)], ['game', cam('wide', ['niklas', 'jarno'], 'orbitR', 0)]],
  card={'big': 'FINLAND', 'sub': 'SNOW · LAKES · GAMES', 'at': 'Finland', 'color': 'mint'})
b('setup', CONTEST, "In two thousand three, years before the iPhone even exists, three university students, Niklas, Jarno and Kim, enter a game-making competition.",
  [c('niklas', [-1.6, -4.2], 'type', ['excited', 'Niklas'], prop='laptop'), c('jarno', [0.25, -4.5], 'think', ['wave', 'Jarno'], prop='tablet'), c('kim', [2.0, -4.2], 'nervous', ['wave', 'Kim'], face=-1, prop='paper')],
  cam('wide', 'board', 'in', 0, h=2.2), [['Niklas', cam('mid', ['niklas', 'jarno', 'kim'], 'in', 0)]],
  card={'big': '2003', 'sub': '3 STUDENTS, 1 CONTEST', 'at': 'two', 'color': 'lemon'})
b('setup', CONTEST, "And they win. So they think: hey, we're good at this. Let's start our own game company.",
  [c('niklas', [-1.6, -4.2], 'cheer', ['dance', 'win', 'point', 'company'], prop='trophy'), c('jarno', [0.25, -4.5], 'cheer', ['clap', 'win', 'thumbs', 'company']), c('kim', [2.0, -4.2], 'cheer', ['excited', 'company'], face=-1)],
  cam('mid', ['niklas', 'jarno', 'kim'], 'in', 0), [['win', cam('close', 'niklas', 'push', 0)], ['company', cam('wide', 'board', 'out', 0, h=2.2)]], fx='shake',
  card={'big': 'WINNERS!', 'at': 'win', 'color': 'mint'})
b('setup', OFFICE, "They call it Relude. Two years later, they change the name to Rovio. That's Finnish for a campfire, a bonfire.",
  [c('niklas', [-1.2, 0.4], 'write', ['proud', 'Rovio', 'point', 'campfire'], prop='sign:ROVIO'), c('kim', [1.4, 0.4], 'clap', ['excited', 'campfire'], face=-1)],
  cam('mid', 'niklas', 'in', 10), [['Rovio', cam('close', 'niklas', 'push', 0)], ['campfire', cam('mid', ['niklas', 'kim'], 'orbitR', 0)]],
  card={'big': 'RELUDE → ROVIO', 'sub': 'FINNISH FOR: BONFIRE', 'at': 'Rovio', 'color': 'lemon'})
b('setup', OFFICE, "Soon, Niklas's cousin Mikael joins to help run the business side. Now the team is ready to make games. Lots of games.",
  [c('mikael', [1.4, 0.4], 'wave', ['present', 'business', 'cheer', 'Lots'], face=-1, prop='briefcase', enter=[6, 0.4]), c('niklas', [-1.2, 0.4], 'clap', ['excited', 'Lots'], prop='laptop')],
  cam('mid', 'mikael', 'in', -10), [['business', cam('close', 'mikael', 'push', -10)], ['Lots', cam('wide', ['niklas', 'mikael'], 'crane', 0)]],
  card={'big': 'COUSIN MIKAEL', 'sub': 'THE BUSINESS GUY', 'at': 'Mikael', 'color': 'mint'})
b('setup', BIGCO, "Now, a new game company has a problem. Nobody knows you. So Rovio does what lots of small studios do. They make games for other, bigger companies.",
  [c('boss', [-5.0, -3.4], 'smug', ['point', 'bigger', 'cross', 'companies'], prop='contract'), c('niklas', [-3.6, -2.6], 'nervous', ['pitch', 'Nobody', 'write', 'companies'], face=-1, prop='laptop', enter=[0, -2.0])],
  cam('mid', ['boss', 'niklas'], 'in', 20), [['Nobody', cam('close', 'niklas', 'push', -10)], ['companies', cam('close', 'boss', 'push', 15)]],
  card={'big': 'GAMES FOR OTHERS', 'at': 'bigger', 'color': 'mint'})
b('setup', BIGCO, "The big company says: make us a game. Rovio makes it. The big company sells it, and puts its own name on the box.",
  [c('boss', [-5.0, -3.4], 'point', ['count', 'sells', 'smug', 'name'], prop='money'), c('niklas', [-3.6, -2.6], 'type', ['present', 'makes', 'sad', 'name'], face=-1, prop='phone')],
  cam('mid', ['boss', 'niklas'], 'orbitL', 20), [['makes', cam('close', 'niklas', 'push', -10)], ['name', cam('close', 'boss', 'push', 15)]])
b('setup', BIGCO, "It's a bit like baking amazing cakes for a bakery. And then the bakery puts its own name on them, and everybody thinks the bakery made them.",
  [c('boss', [-5.0, -3.4], 'smug', ['present', 'bakery', 'proud', 'everybody'], prop='cheque:OUR GAME!'), c('niklas', [-3.6, -2.6], 'sad', ['shrug', 'bakery', 'facepalm', 'everybody'], face=-1, prop='phone')],
  cam('mid', ['boss', 'niklas'], 'in', 20), [['bakery', cam('close', 'niklas', 'push', -10)], ['everybody', cam('close', 'boss', 'push', 15)]],
  card={'big': 'YOUR CAKE. THEIR NAME.', 'at': 'cakes', 'color': 'lemon'})
b('setup', OFFICE, "Over the next six years, Rovio makes game after game after game. Racing games. Action games. Games for old phones with tiny screens and real buttons. Even phone versions of famous games for big publishers.",
  [c('jarno', [-1.2, 0.4], 'type', ['excited', 'Racing', 'count', 'Action', 'present', 'famous'], prop='laptop'), c('kim', [1.4, 0.4], 'type', ['tired' if False else 'bored', 'Action', 'nervous', 'famous'], face=-1, prop='phone')],
  cam('mid', ['jarno', 'kim'], 'in', 10), [['Racing', cam('close', 'jarno', 'push', 0)], ['famous', cam('close', 'kim', 'push', -10)]],
  card={'big': 'GAME AFTER GAME', 'at': 'game', 'color': 'lemon'})
b('setup', OFFICE, "Fifty-one games in total. Fifty-one! And here's the question: can you name a single one of them?",
  [c('niklas', [-1.2, 0.4], 'count', ['proud', 'Fifty-one!', 'shrug', 'single'], prop='paper'), c('gamer', [1.4, 0.4], 'confused', ['shrug', 'single'], face=-1, prop='phone', enter=[6, 0.4])],
  cam('mid', 'niklas', 'in', 10), [['Fifty-one!', cam('close', 'niklas', 'push', 0)], ['single', cam('mid', 'gamer', 'in', -10)]],
  card={'big': '51 GAMES', 'sub': 'NAME ONE?', 'at': 'Fifty-one', 'color': 'berry'}, fx='shake')
b('setup', OFFICE, "Exactly. Neither can most people. Making games for other people pays the bills. But it doesn't make you famous. And it doesn't make you rich.",
  [c('gamer', [1.4, 0.4], 'shrug', ['laugh', 'Exactly', 'bored', 'famous'], face=-1, prop='phone'), c('niklas', [-1.2, 0.4], 'sad', ['facepalm', 'famous', 'cry', 'rich'])],
  cam('mid', ['niklas', 'gamer'], 'orbitR', 10), [['Exactly', cam('close', 'gamer', 'push', -10)], ['rich', cam('close', 'niklas', 'push', 0)]])
b('setup', LAB, "And there's another headache. Back then, every phone is different. A game that works on one phone doesn't work on the next one.",
  [c('jarno', [-1.2, 0.2], 'confused', ['point', 'different', 'facepalm', 'next'], prop='phone'), c('kim', [1.4, 0.2], 'dizzy', ['nervous', 'next'], face=-1, prop='phone')],
  cam('mid', ['jarno', 'kim'], 'in', 10), [['different', cam('close', 'jarno', 'push', 0)], ['next', cam('mid', 'kim', 'in', -10)]],
  card={'big': 'EVERY PHONE IS DIFFERENT', 'at': 'every', 'color': 'berry'})
b('setup', LAB, "So you have to make a new version for each phone. Again. And again. It costs a ton of time, and a ton of money.",
  [c('jarno', [-1.2, 0.2], 'type', ['angry', 'Again', 'slam', 'money'], prop='laptop'), c('kim', [1.4, 0.2], 'count', ['cry', 'money'], face=-1, prop='money')],
  cam('mid', 'jarno', 'orbitL', 10), [['Again', cam('close', 'jarno', 'push', 0)], ['money', cam('close', 'kim', 'push', -10)]], fx='shake')
b('setup', BOARD, "By two thousand nine, Rovio is in big trouble. The money is running out. The company is close to going bankrupt.",
  [c('mikael', [-5.0, -3.4], 'shock', ['count', 'running', 'cry', 'bankrupt'], prop='money'), c('niklas', [-3.6, -2.6], 'scared', ['facepalm', 'bankrupt'], face=-1)],
  cam('mid', ['mikael', 'niklas'], 'in', 20), [['running', cam('close', 'mikael', 'push', 15)], ['bankrupt', cam('mid', ['mikael', 'niklas'], 'orbitR', 15)]],
  card={'big': 'ALMOST BANKRUPT', 'at': 'bankrupt', 'color': 'berry'}, fx='shake')
b('setup', BOARD, "Bankrupt means a company has no money left to pay its bills. Game over. Not the fun kind.",
  [c('mikael', [-5.0, -3.4], 'sad', ['shrug', 'bills', 'cry', 'Game'], prop='cheque:$0'), c('niklas', [-3.6, -2.6], 'sad', ['fall', 'over'], face=-1)],
  cam('close', 'mikael', 'in', 15), [['bills', cam('mid', ['mikael', 'niklas'], 'orbitL', 15)], ['Game', cam('close', 'niklas', 'push', -10)]],
  card={'big': 'GAME OVER?', 'at': 'Game', 'color': 'lemon'})
b('setup', BOARD, "They have enough money left for just one more game. One. If it flops, Rovio is finished.",
  [c('mikael', [-5.0, -3.4], 'determined', ['point', 'one', 'slam', 'finished'], prop='sign:1 MORE GAME'), c('niklas', [-3.6, -2.6], 'nervous', ['scared', 'finished'], face=-1)],
  cam('mid', ['mikael', 'niklas'], 'in', 20), [['One.', cam('close', 'mikael', 'push', 15)], ['finished', cam('close', 'niklas', 'push', -10)]],
  card={'big': 'ONE LAST GAME', 'at': 'one', 'color': 'berry'}, fx='shake')
b('setup', STORE, "But there's a little bit of hope. A new phone has just come out. The iPhone. And it has an app store.",
  [c('clerk', [-0.8, 0.4], 'present', ['excited', 'iPhone', 'point', 'store'], prop='phone'), c('mikael', [1.6, 0.4], 'surprised', ['think', 'store'], face=-1, enter=[6, 0.4])],
  cam('mid', 'clerk', 'in', 10), [['iPhone', cam('close', 'clerk', 'push', 0)], ['store', cam('mid', ['clerk', 'mikael'], 'orbitR', 0)]],
  card={'big': 'THE APP STORE', 'at': 'store', 'color': 'mint'})
b('setup', STORE, "An app store is like a giant shop that lives inside your phone. You tap a button, and a new game lands on your screen.",
  [c('clerk', [-0.8, 0.4], 'type', ['present', 'shop', 'cheer', 'screen'], prop='phone'), c('mikael', [1.6, 0.4], 'think', ['excited', 'screen'], face=-1, prop='phone')],
  cam('mid', 'clerk', 'orbitL', 10), [['shop', cam('close', 'clerk', 'push', 0)], ['screen', cam('mid', ['clerk', 'mikael'], 'in', 0)]],
  card={'big': 'A SHOP IN YOUR PHONE', 'at': 'shop', 'color': 'lemon'})
b('setup', STORE, "That means you can make your game once, and people all over the world can download it. No more new version for every phone.",
  [c('mikael', [1.6, 0.4], 'excited', ['cheer', 'once', 'dance', 'every'], face=-1, prop='phone'), c('clerk', [-0.8, 0.4], 'thumbs', ['present', 'world'], prop='phone')],
  cam('mid', 'mikael', 'in', -10), [['once', cam('close', 'mikael', 'push', -10)], ['every', cam('wide', ['clerk', 'mikael'], 'out', 0)]],
  card={'big': 'MAKE IT ONCE', 'sub': 'SELL IT EVERYWHERE', 'at': 'once', 'color': 'lemon'})

# ================= MOCK
b('mock', OFFICE, "So the team starts throwing around ideas for game number fifty-two. Idea after idea gets rejected.",
  [c('kim', [-1.2, 0.4], 'pitch', ['present', 'ideas', 'sad', 'rejected'], prop='paper'), c('mikael', [1.6, 0.4], 'cross', ['shrug', 'Idea', 'angry', 'rejected'], face=-1)],
  cam('mid', ['kim', 'mikael'], 'in', 10), [['Idea', cam('close', 'mikael', 'push', -10)], ['rejected', cam('close', 'kim', 'push', 0)]],
  card={'big': 'NO. NO. NOPE.', 'at': 'rejected', 'color': 'berry'})
b('mock', OFFICE_B, "Then a game designer named Jaakko Iisalo shows them a picture. Round little birds. No legs. No wings. Just big angry eyebrows. They look furious.",
  [c('jaakko', [-1.0, 0.4], 'present', ['pitch', 'Round', 'angry', 'eyebrows', 'laugh', 'furious'], prop=BIRD, enter=[-6, 0.4]), c('mikael', [1.6, 0.4], 'suspicious', ['confused', 'legs', 'laugh', 'furious'], face=-1)],
  cam('mid', 'jaakko', 'in', 10), [['Round', cam('close', 'jaakko', 'push', 0)], ['furious', cam('mid', ['jaakko', 'mikael'], 'orbitR', 0)]],
  card={'big': 'NO LEGS. NO WINGS.', 'sub': 'JUST EYEBROWS', 'at': 'legs', 'color': 'lemon'}, fx='shake')
b('mock', OFFICE_B, "Birds with no wings? How are they supposed to fly? That's the funny part. They don't fly. They get launched.",
  [c('mikael', [1.6, 0.4], 'confused', ['shrug', 'wings', 'shock', 'launched'], face=-1), c('jaakko', [-1.0, 0.4], 'wink', ['present', 'funny', 'excited', 'launched'], prop=BIRD)],
  cam('mid', ['jaakko', 'mikael'], 'in', 10), [['wings', cam('close', 'mikael', 'push', -10)], ['launched', cam('close', 'jaakko', 'push', 0)]],
  card={'big': 'LAUNCHED!', 'at': 'launched', 'color': 'mint'})
b('mock', OFFICE_B, "And where did Jaakko get the idea? He says it came from birds he used to draw when he was about ten years old. A kid's doodle, all grown up.",
  [c('jaakko', [-1.0, 0.4], 'think', ['write', 'draw', 'laugh', 'doodle'], prop='paper'), c('mikael', [1.6, 0.4], 'surprised', ['laugh', 'doodle'], face=-1)],
  cam('mid', 'jaakko', 'orbitL', 10), [['draw', cam('close', 'jaakko', 'push', 0)], ['doodle', cam('mid', ['jaakko', 'mikael'], 'in', 0)]],
  card={'big': 'A DOODLE FROM AGE 10', 'at': 'ten', 'color': 'mint'})
b('mock', CASTLE, "The idea: the birds are angry because some greedy green pigs stole their eggs. So you fling the birds with a slingshot at the pigs' wobbly towers.",
  [c('jaakko', [-1.2, 0.6], 'angry', ['point', 'pigs', 'present', 'slingshot', 'cheer', 'towers'], prop=BIRD), c('kim', [1.6, 0.6], 'smug', ['laugh', 'stole', 'scared', 'towers'], face=-1, prop=PIG)],
  cam('wide', ['jaakko', 'kim'], 'crane', 0), [['pigs', cam('mid', 'kim', 'in', -10)], ['slingshot', cam('mid', 'jaakko', 'in', 10)], ['towers', cam('wide', ['jaakko', 'kim'], 'orbitR', 0)]],
  card={'big': 'BIRDS vs PIGS', 'at': 'pigs', 'color': 'lemon'})
b('mock', CASTLE, "Boom. Crash. Down they go. That's the whole game. Simple enough for anyone to play with one finger. Pull back, aim, and let go.",
  [c('kim', [1.6, 0.6], 'fall', ['dizzy', 'Crash'], face=-1, prop=PIG), c('jaakko', [-1.2, 0.6], 'cheer', ['dance', 'Crash', 'present', 'finger'], prop='phone')],
  cam('mid', ['jaakko', 'kim'], 'in', 0), [['Crash', cam('close', 'kim', 'push', -10)], ['finger', cam('close', 'jaakko', 'push', 10)]],
  card={'big': 'BOOM! CRASH!', 'at': 'Boom', 'color': 'berry'}, fx='shake')
b('mock', CASTLE, "The towers are built from wood, ice and stone. And they wobble and fall almost like real blocks would. Hit the right spot, and the whole thing tumbles.",
  [c('jaakko', [-1.2, 0.6], 'point', ['present', 'wood', 'excited', 'wobble', 'cheer', 'tumbles'], prop=BIRD), c('kim', [1.6, 0.6], 'scared', ['nervous', 'wobble', 'fall', 'tumbles'], face=-1, prop=PIG)],
  cam('wide', ['jaakko', 'kim'], 'orbitL', 0), [['wood', cam('mid', 'jaakko', 'in', 10)], ['tumbles', cam('mid', 'kim', 'in', -10)]],
  card={'big': 'WOOD · ICE · STONE', 'at': 'wood', 'color': 'mint'}, fx='shake')
b('mock', OFFICE, "The team likes it. So they start building. And it takes way longer than planned. Eight whole months of work on one little bird game.",
  [c('jarno', [-1.2, 0.4], 'type', ['excited', 'building', 'nervous', 'longer', 'sleep', 'months'], prop='laptop'), c('jaakko', [1.4, 0.4], 'write', ['present', 'building', 'bored', 'months'], face=-1, prop=BIRD)],
  cam('mid', ['jarno', 'jaakko'], 'in', 10), [['building', cam('close', 'jarno', 'push', 0)], ['months', cam('mid', ['jarno', 'jaakko'], 'orbitL', 0)]],
  card={'big': '8 MONTHS', 'at': 'Eight', 'color': 'lemon'})
b('mock', SNOW_N, "Late nights. Lots of changes. Testing, fixing, testing again. All with a bank account that's almost empty.",
  [c('jarno', [-1.2, 0.4], 'sleep', ['type', 'changes', 'dizzy', 'empty'], prop='laptop'), c('mikael', [1.4, 0.4], 'nervous', ['count', 'bank', 'cry', 'empty'], face=-1, prop='money')],
  cam('mid', 'jarno', 'in', 10), [['changes', cam('mid', ['jarno', 'mikael'], 'orbitR', 0)], ['empty', cam('close', 'mikael', 'push', -10)]],
  card={'big': 'BANK ACCOUNT: ~0', 'at': 'bank', 'color': 'berry'})
b('mock', OFFICE, "Finally, on the eleventh of December, two thousand nine, Angry Birds comes out on the iPhone. And then... almost nothing happens.",
  [c('niklas', [-1.2, 0.4], 'cheer', ['present', 'Angry', 'bored', 'nothing'], prop='phone'), c('jaakko', [1.4, 0.4], 'excited', ['dance', 'Angry', 'sad', 'nothing'], face=-1, prop=BIRD)],
  cam('wide', ['niklas', 'jaakko'], 'crane', 0), [['Angry', cam('mid', ['niklas', 'jaakko'], 'in', 0)], ['nothing', cam('close', 'niklas', 'push', 0)]],
  card={'big': 'DEC 11, 2009', 'sub': 'RELEASE DAY', 'at': 'eleventh', 'color': 'lemon'})
b('mock', OFFICE, "In the big countries, like America and Britain, hardly anyone notices. For weeks. The birds are just one more game in a giant pile of games.",
  [c('niklas', [-1.2, 0.4], 'sad', ['facepalm', 'hardly', 'cry', 'pile'], prop='phone'), c('gamer', [1.6, 0.4], 'bored', ['shrug', 'pile'], face=-1, prop='phone', enter=[6, 0.4])],
  cam('mid', 'niklas', 'in', 10), [['hardly', cam('mid', 'gamer', 'in', -10)], ['pile', cam('close', 'niklas', 'push', 0)]],
  card={'big': 'NOBODY NOTICES', 'at': 'hardly', 'color': 'berry'}, fx='shake')

# ================= ESC1: small countries first
b('esc1', NEWS, "But Rovio has a sneaky plan. Instead of fighting for attention in the biggest countries, they start small. Very small.",
  [c('reporter', [-1.0, 0.2], 'talk', ['wink', 'sneaky', 'point', 'small'], prop='mic'), c('mikael', [1.6, 0.2], 'smug', ['wink', 'small'], face=-1, prop='phone', enter=[6, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['sneaky', cam('close', 'reporter', 'push', 0)], ['small', cam('close', 'mikael', 'push', -10)]],
  card={'big': 'THE SNEAKY PLAN', 'at': 'sneaky', 'color': 'mint'}, level=1)
b('esc1', NEWS, "Finland. Sweden. Denmark. Greece. The Czech Republic. In small countries, a game needs far fewer downloads to get to the top of the charts.",
  [c('reporter', [-1.0, 0.2], 'count', ['point', 'Finland', 'present', 'Greece', 'excited', 'top'], prop='paper')],
  cam('mid', 'reporter', 'orbitR', 10), [['Greece', cam('close', 'reporter', 'push', 0)], ['top', cam('mid', 'reporter', 'in', 10)]],
  card={'big': 'START SMALL', 'sub': 'FINLAND · SWEDEN · DENMARK · GREECE', 'at': 'Finland', 'color': 'lemon'}, level=1)
b('esc1', NEWS, "The charts are like a leaderboard for apps. The more people download your game, the higher it climbs. And the higher it climbs, the more people see it.",
  [c('reporter', [-1.0, 0.2], 'present', ['point', 'leaderboard', 'excited', 'climbs', 'cheer', 'see'], prop='tablet')],
  cam('mid', 'reporter', 'in', 10), [['leaderboard', cam('close', 'reporter', 'push', 0)], ['see', cam('mid', 'reporter', 'orbitL', 10)]],
  card={'big': 'THE LEADERBOARD', 'at': 'leaderboard', 'color': 'mint'}, level=1)
b('esc1', SNOW, "And it works. In Finland, Angry Birds shoots up to number one. And according to Rovio, that took just a few hundred downloads.",
  [c('niklas', [-1.4, 0.4], 'cheer', ['dance', 'number', 'laugh', 'hundred'], prop='phone'), c('grandma', [1.4, 0.4], 'excited', ['type', 'number', 'cheer', 'hundred'], face=-1, prop='phone')],
  cam('wide', ['niklas', 'grandma'], 'crane', 0), [['number', cam('mid', 'grandma', 'in', -10)], ['hundred', cam('mid', ['niklas', 'grandma'], 'orbitR', 0)]],
  card={'big': '#1 IN FINLAND', 'at': 'number', 'color': 'mint'}, fx='shake', level=1)
b('esc1', STATION, "Then people in the other small countries start playing. On the train. On the bus. In waiting rooms. Everyone is flinging birds at pigs. And telling their friends about it.",
  [c('commuter', [-1.2, 0.4], 'type', ['laugh', 'train', 'cheer', 'pigs'], prop='phone'), c('gamer2', [1.4, 0.4], 'type', ['excited', 'bus', 'dance', 'pigs'], face=-1, prop='phone', enter=[6, 0.4])],
  cam('wide', ['commuter', 'gamer2'], 'truckR', 0), [['train', cam('mid', 'commuter', 'in', 10)], ['pigs', cam('mid', ['commuter', 'gamer2'], 'orbitL', 0)]],
  card={'big': 'EVERYONE IS PLAYING', 'at': 'Everyone', 'color': 'lemon'}, level=1)
b('esc1', NEWS2, "And all those happy players get noticed. In February twenty ten, Angry Birds climbs to number one of the paid games in the UK.",
  [c('reporter', [-1.0, 0.2], 'surprised', ['present', 'February', 'cheer', 'UK'], prop='mic'), c('niklas', [1.6, 0.2], 'shock', ['dance', 'UK'], face=-1, prop=BIRD, enter=[6, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['February', cam('mid', ['reporter', 'niklas'], 'orbitR', 0)], ['UK', cam('close', 'niklas', 'push', -10)]],
  card={'big': '#1 IN THE UK', 'sub': 'FEBRUARY 2010', 'at': 'number', 'color': 'mint'}, fx='shake', level=1)
b('esc1', NEWS2, "Paid games cost a little money to download. So every single one of those downloads means money for Rovio. Finally.",
  [c('niklas', [1.6, 0.2], 'count', ['cheer', 'money', 'dance', 'Finally'], face=-1, prop='money'), c('reporter', [-1.0, 0.2], 'talk', ['present', 'Paid', 'point', 'money'], prop='phone')],
  cam('mid', 'reporter', 'in', 10), [['money', cam('close', 'niklas', 'push', -10)], ['Finally', cam('mid', ['reporter', 'niklas'], 'orbitR', 0)]],
  card={'big': 'FINALLY: MONEY', 'at': 'Finally', 'color': 'mint'}, level=1)
b('esc1', NEWS2, "A few weeks later, it's number one in America too. And then it just stays there. For months.",
  [c('reporter', [-1.0, 0.2], 'excited', ['point', 'America', 'shock', 'months'], prop='paper'), c('mikael', [1.6, 0.2], 'cheer', ['dance', 'America', 'proud', 'months'], face=-1, prop='phone')],
  cam('mid', ['reporter', 'mikael'], 'in', 0), [['America', cam('close', 'mikael', 'push', -10)], ['months', cam('mid', ['reporter', 'mikael'], 'orbitL', 0)]],
  card={'big': '#1 IN THE USA', 'at': 'America', 'color': 'lemon'}, level=1)
b('esc1', OFFICE_W, "The company that almost went broke a few months ago suddenly can't believe what's happening. Every day, more downloads. And more. And more.",
  [c('mikael', [-1.2, 0.4], 'shock', ['count', 'downloads', 'excited', 'more.'], prop='money'), c('jaakko', [1.4, 0.4], 'cheer', ['dance', 'downloads'], face=-1, prop=BIRD)],
  cam('mid', ['mikael', 'jaakko'], 'in', 10), [['downloads', cam('close', 'mikael', 'push', 0)], ['more.', cam('wide', ['mikael', 'jaakko'], 'crane', 0)]], level=1)

# ================= ESC2: explosion
b('esc2', AIRPORT, "But it gets even crazier. The game goes everywhere. Students play it. Office workers play it. Grandmas play it.",
  [c('pilot', [-1.2, 0.4], 'type', ['laugh', 'everywhere', 'cheer', 'Grandmas'], prop='phone'), c('grandma', [1.4, 0.4], 'type', ['excited', 'Grandmas', 'dance', 'it.'], face=-1, prop='phone', enter=[6, 0.4])],
  cam('wide', ['pilot', 'grandma'], 'truckR', 0), [['Students', cam('mid', 'pilot', 'in', 10)], ['Grandmas', cam('mid', 'grandma', 'in', -10)]],
  card={'big': 'EVERYONE PLAYS', 'at': 'everywhere', 'color': 'lemon'}, level=2)
b('esc2', STATION, "People say: just one more level. Then one more. And then one more. And suddenly it's midnight, and the pigs are still laughing at you.",
  [c('commuter', [-1.2, 0.4], 'type', ['determined', 'one', 'dizzy', 'midnight', 'angry', 'laughing'], prop='phone'), c('kim', [1.6, 0.4], 'laugh', ['smug', 'laughing'], face=-1, prop=PIG, enter=[6, 0.4])],
  cam('mid', 'commuter', 'in', 10), [['midnight', cam('close', 'commuter', 'push', 0)], ['laughing', cam('mid', 'kim', 'in', -10)]],
  card={'big': 'JUST ONE MORE LEVEL...', 'at': 'just', 'color': 'lemon'}, level=2)
b('esc2', OFFICE, "Rovio keeps adding new levels and new birds. A yellow bird that shoots forward like a rocket. A blue bird that splits into three.",
  [c('jaakko', [-1.2, 0.4], 'present', ['point', 'yellow', 'excited', 'blue', 'cheer', 'three'], prop=YBIRD), c('kim', [1.4, 0.4], 'present', ['laugh', 'blue', 'dance', 'three'], face=-1, prop=BBIRD)],
  cam('mid', ['jaakko', 'kim'], 'in', 10), [['yellow', cam('close', 'jaakko', 'push', 0)], ['blue', cam('close', 'kim', 'push', -10)]],
  card={'big': 'NEW BIRDS!', 'at': 'yellow', 'color': 'mint'}, level=2)
b('esc2', OFFICE_W, "By December twenty ten, just one year after release, Rovio announces fifty million downloads.",
  [c('mikael', [-1.2, 0.4], 'cheer', ['count', 'fifty', 'dance', 'downloads'], prop='sign:50,000,000'), c('niklas', [1.4, 0.4], 'shock', ['cheer', 'downloads'], face=-1, prop=BIRD)],
  cam('wide', ['mikael', 'niklas'], 'crane', 0), [['fifty', cam('mid', 'mikael', 'in', 10)], ['downloads', cam('mid', ['mikael', 'niklas'], 'orbitR', 0)]],
  card={'big': '50 MILLION', 'sub': 'DOWNLOADS IN 1 YEAR', 'at': 'fifty', 'color': 'lemon'}, fx='shake', level=2)
b('esc2', OFFICE_W, "Fifty million. That's about nine times the number of people living in all of Finland.",
  [c('niklas', [1.4, 0.4], 'surprised', ['count', 'nine', 'dizzy', 'Finland'], face=-1, prop='paper'), c('mikael', [-1.2, 0.4], 'laugh', ['point', 'Finland'], prop=BIRD)],
  cam('mid', 'niklas', 'in', -10), [['nine', cam('close', 'niklas', 'push', -10)], ['Finland', cam('mid', ['mikael', 'niklas'], 'orbitL', 0)]],
  card={'big': '9x ALL OF FINLAND', 'at': 'nine', 'color': 'mint'}, level=2)
b('esc2', OFFICE, "And Rovio keeps the birds busy. Angry Birds Seasons, with holiday levels. Later, even Angry Birds Star Wars, with birds holding glowing swords.",
  [c('jaakko', [-1.2, 0.4], 'present', ['excited', 'Seasons', 'cheer', 'Wars', 'laugh', 'swords'], prop=BIRD), c('gamer2', [1.4, 0.4], 'excited', ['dance', 'Wars', 'shock', 'swords'], face=-1, prop='phone', enter=[6, 0.4])],
  cam('mid', 'jaakko', 'in', 10), [['Seasons', cam('close', 'jaakko', 'push', 0)], ['swords', cam('mid', ['jaakko', 'gamer2'], 'orbitR', 0)]],
  card={'big': 'MORE BIRD GAMES', 'sub': 'SEASONS · STAR WARS', 'at': 'Seasons', 'color': 'lemon'}, level=2)
b('esc2', TOYS, "And then the birds jump off the screen. Plush toys. T-shirts. Lunch boxes. Suddenly angry birds are in every toy shop.",
  [c('clerk', [-0.8, 0.4], 'present', ['count', 'Plush', 'excited', 'toy'], prop=BIRD), c('gamer2', [1.6, 0.4], 'excited', ['cheer', 'T-shirts', 'dance', 'toy'], face=-1, prop=PIG, enter=[6, 0.4])],
  cam('mid', 'clerk', 'in', 10), [['Plush', cam('close', 'clerk', 'push', 0)], ['toy', cam('wide', ['clerk', 'gamer2'], 'orbitR', 0)]],
  card={'big': 'PLUSH TOYS', 'sub': 'SINCE 2010', 'at': 'Plush', 'color': 'lemon'}, level=2)
b('esc2', TOYS, "A game that was made because the company was almost broke now sells toys and clothes all over the world. Those birds are everywhere.",
  [c('gamer2', [1.6, 0.4], 'proud', ['present', 'broke', 'cheer', 'world'], face=-1, prop=BIRD), c('clerk', [-0.8, 0.4], 'count', ['dance', 'world'], prop='money')],
  cam('mid', ['clerk', 'gamer2'], 'orbitL', 10), [['broke', cam('close', 'gamer2', 'push', -10)], ['world', cam('wide', ['clerk', 'gamer2'], 'in', 0)]], level=2)
b('esc2', NEWS3, "And the downloads keep coming. In May twenty twelve, Rovio announces one billion downloads of its Angry Birds games.",
  [c('reporter', [-1.0, 0.2], 'shock', ['present', 'May', 'cheer', 'billion'], prop='sign:1 BILLION'), c('niklas', [1.6, 0.2], 'cheer', ['dance', 'billion'], face=-1, prop=BIRD)],
  cam('mid', 'reporter', 'in', 10), [['May', cam('close', 'reporter', 'push', 0)], ['billion', cam('wide', ['reporter', 'niklas'], 'crane', 0)]],
  card={'big': '1,000,000,000', 'sub': 'DOWNLOADS · MAY 2012', 'at': 'billion', 'color': 'mint'}, fx='shake', level=2)
b('esc2', NEWS3, "A billion. That's a one with nine zeros. Guinness World Records calls it the first mobile game series ever to reach a billion downloads.",
  [c('reporter', [-1.0, 0.2], 'count', ['point', 'nine', 'present', 'Guinness', 'proud', 'first'], prop='trophy')],
  cam('mid', 'reporter', 'orbitR', 10), [['nine', cam('close', 'reporter', 'push', 0)], ['first', cam('mid', 'reporter', 'in', 10)]],
  card={'big': 'WORLD RECORD', 'sub': 'FIRST MOBILE GAME SERIES TO 1 BILLION', 'at': 'Guinness', 'color': 'lemon'}, level=2)

# ================= ESC3: movie, Sega
b('esc3', CINEMA, "And then comes the biggest jump of all. The birds go to the movies.",
  [c('host', [-2.4, 0.6], 'present', ['wave', 'movies'], prop='mic'), c('gamer', [2.6, 0.6], 'surprised', ['excited', 'movies'], face=-1, prop='popcorn')],
  cam('wide', ['host', 'gamer'], 'crane', 0), [['movies', cam('full', ['host', 'gamer'], 'in', 10)]],
  card={'big': 'THE MOVIE', 'at': 'movies', 'color': 'berry'}, level=3)
b('esc3', NEWS, "But first, in twenty thirteen, the birds get their own cartoon series, Angry Birds Toons. More than a hundred episodes.",
  [c('reporter', [-1.0, 0.2], 'present', ['point', 'cartoon', 'excited', 'hundred'], prop=BIRD), c('gamer', [1.6, 0.2], 'cheer', ['dance', 'hundred'], face=-1, prop='popcorn', enter=[6, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['cartoon', cam('close', 'reporter', 'push', 0)], ['hundred', cam('mid', ['reporter', 'gamer'], 'orbitL', 0)]],
  card={'big': 'ANGRY BIRDS TOONS', 'sub': '2013 · 100+ EPISODES', 'at': 'cartoon', 'color': 'mint'}, level=3)
b('esc3', CINEMA, "In twenty sixteen, The Angry Birds Movie comes out in cinemas. According to Rovio, it opens at number one in fifty countries.",
  [c('gamer', [2.6, 0.6], 'cheer', ['dance', 'cinemas', 'excited', 'fifty'], face=-1, prop='popcorn'), c('gamer2', [-2.2, 0.6], 'excited', ['clap', 'fifty'], prop=BIRD, enter=[-6, 0.6])],
  cam('mid', 'gamer', 'in', -10), [['cinemas', cam('wide', ['gamer2', 'gamer'], 'orbitR', 0)], ['fifty', cam('mid', 'gamer2', 'in', 10)]],
  card={'big': '#1 IN 50 COUNTRIES', 'sub': '2016', 'at': 'fifty', 'color': 'lemon'}, fx='shake', level=3)
b('esc3', CINEMA, "A whole movie. About round birds with no legs and no wings. That started as one drawing in a nearly broke company.",
  [c('jaakko', [-0.4, 0.6], 'proud', ['present', 'movie', 'laugh', 'wings', 'wink', 'drawing'], prop=BIRD, enter=[-6, 0.6])],
  cam('mid', 'jaakko', 'in', 10), [['wings', cam('close', 'jaakko', 'push', 0)], ['drawing', cam('wide', 'jaakko', 'out', 0)]],
  card={'big': 'FROM 1 DRAWING', 'at': 'drawing', 'color': 'mint'}, level=3)
b('esc3', CINEMA, "Three years later, there's even a second movie. Because one wasn't enough for those birds.",
  [c('gamer', [2.6, 0.6], 'laugh', ['cheer', 'second', 'dance', 'enough'], face=-1, prop='popcorn'), c('host', [-2.4, 0.6], 'present', ['point', 'second'], prop='sign:MOVIE 2')],
  cam('wide', ['host', 'gamer'], 'orbitL', 0), [['second', cam('mid', 'host', 'in', 10)], ['enough', cam('mid', 'gamer', 'in', -10)]],
  card={'big': 'MOVIE NUMBER 2', 'sub': '2019', 'at': 'second', 'color': 'lemon'}, level=3)
b('esc3', BOARD, "Rovio grows from a tiny studio into a big company, with hundreds of people from all over the world.",
  [c('mikael', [-5.0, -3.4], 'proud', ['present', 'tiny', 'cheer', 'hundreds'], prop=BIRD), c('niklas', [-3.6, -2.6], 'clap', ['dance', 'hundreds'], face=-1, prop='phone', enter=[0, -2.0])],
  cam('mid', ['mikael', 'niklas'], 'in', 20), [['tiny', cam('close', 'mikael', 'push', 15)], ['hundreds', cam('mid', ['mikael', 'niklas'], 'orbitR', 15)]],
  card={'big': 'FROM TINY TO BIG', 'at': 'hundreds', 'color': 'mint'}, level=3)
b('esc3', NEWS, "And in twenty twenty-three, the famous Japanese game company Sega buys Rovio. The company behind Sonic the Hedgehog now owns the angry birds. A blue hedgehog and a bunch of furious birds, in one family.",
  [c('reporter', [-1.0, 0.2], 'talk', ['present', 'Sega', 'surprised', 'Sonic', 'excited', 'birds'], prop=BIRD), c('pilot', [1.6, 0.2], 'wave', ['cheer', 'birds'], face=-1, prop='briefcase', enter=[6, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['Sega', cam('close', 'reporter', 'push', 0)], ['birds', cam('mid', ['reporter', 'pilot'], 'orbitL', 0)]],
  card={'big': 'SEGA BUYS ROVIO', 'sub': '2023', 'at': 'Sega', 'color': 'lemon'}, fx='shake', level=3)
b('esc3', OFFICE_W, "Not bad for a company that, just a few years earlier, had money for only one more game. One more try. And it worked.",
  [c('niklas', [-1.2, 0.4], 'smug', ['laugh', 'earlier', 'wink', 'game'], prop=BIRD)],
  cam('mid', 'niklas', 'orbitR', 10), [['earlier', cam('close', 'niklas', 'push', 0)]], level=3)

# ================= YOU SEE
b('yousee', OFFICE, "You see, those fifty-one games weren't a waste. Every one of them taught the team something. How to make games fun. How to make them work on phones.",
  [c('jarno', [-1.2, 0.4], 'think', ['count', 'fifty-one', 'present', 'fun', 'type', 'phones'], prop='laptop'), c('kim', [1.4, 0.4], 'proud', ['thumbs', 'fun'], face=-1, prop='phone')],
  cam('mid', ['jarno', 'kim'], 'in', 10), [['fifty-one', cam('close', 'jarno', 'push', 0)], ['phones', cam('mid', ['jarno', 'kim'], 'orbitR', 0)]],
  card={'big': '51 LESSONS', 'at': 'taught', 'color': 'mint'})
b('yousee', OFFICE_B, "Without the fifty-one games nobody remembers, there would be no game number fifty-two that everybody remembers.",
  [c('jaakko', [-1.0, 0.4], 'proud', ['shrug', 'nobody', 'present', 'everybody'], prop=BIRD), c('mikael', [1.6, 0.4], 'thumbs', ['laugh', 'everybody'], face=-1)],
  cam('mid', 'jaakko', 'in', 10), [['nobody', cam('mid', ['jaakko', 'mikael'], 'orbitL', 0)], ['everybody', cam('close', 'jaakko', 'push', 0)]],
  card={'big': '51 FORGOTTEN → 1 LEGEND', 'at': 'everybody', 'color': 'lemon'})

# ================= PAYOFF
b('yousee', PARK, "It's like learning to ride a bike. You fall. And fall. And fall again. Fifty-one times. And on try number fifty-two, you ride away.",
  [c('niklas', [-1.4, 0.4], 'fall', ['dizzy', 'fall', 'determined', 'Fifty-one', 'run', 'ride'], prop=BIRD, move=[['ride', [3.0, 0.4]]])],
  cam('wide', 'niklas', 'truckR', 0), [['Fifty-one', cam('mid', 'niklas', 'in', 10)], ['ride', cam('wide', 'niklas', 'truckR', 0)]],
  card={'big': 'TRY #52', 'at': 'fifty-two', 'color': 'mint'})
b('payoff', CASTLE, "So the next time a pig tower comes crashing down on your phone, remember: it almost never happened.",
  [c('gamer', [-1.2, 0.6], 'type', ['laugh', 'crashing', 'surprised', 'never'], prop='phone'), c('kim', [1.6, 0.6], 'fall', ['dizzy', 'never'], face=-1, prop=PIG)],
  cam('mid', ['gamer', 'kim'], 'in', 0), [['crashing', cam('close', 'kim', 'push', -10)], ['never', cam('close', 'gamer', 'push', 10)]],
  card={'big': 'IT ALMOST NEVER HAPPENED', 'at': 'almost', 'color': 'berry'}, fx='shake')
b('payoff', CASTLE, "A tiny company made fifty-one games. Then it was almost broke. And it was saved by angry birds with no legs and no wings.",
  [c('niklas', [-1.2, 0.6], 'cry', ['shock', 'broke', 'cheer', 'saved', 'present', 'wings'], prop=BIRD), c('jaakko', [1.6, 0.6], 'wink', ['present', 'saved', 'proud', 'wings'], face=-1, prop=YBIRD)],
  cam('mid', ['niklas', 'jaakko'], 'in', 10, focus='niklas'), [['saved', cam('wide', ['niklas', 'jaakko'], 'crane', 0)], ['wings', cam('close', 'niklas', 'push', 0)]],
  card={'big': 'SAVED BY BIRDS', 'at': 'saved', 'color': 'mint'})
b('outro', LOT, "Follow for more true stories like this.",
  [c('jaakko', [-1.6, 0.4], 'wave', prop=BIRD), c('niklas', [0.0, 0.5], 'wave', prop='phone'), c('kim', [1.6, 0.6], 'laugh', face=-1, prop=PIG)],
  cam('wide', ['jaakko', 'niklas', 'kim'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'angry_birds_game_52', 'long': True,
  'highlight': ['Angry', 'Birds', 'Rovio', 'fifty-one', 'fifty-two', 'broke', 'bankrupt', 'pigs', 'billion', 'Finland', 'wings', 'legs', 'iPhone'],
  'caps': [['two thousand three', '2003'], ['two thousand nine', '2009'], ['twenty ten', '2010'], ['twenty twelve', '2012'], ['twenty sixteen', '2016'], ['twenty thirteen', '2013'], ['twenty twenty-three', '2023'],
           ['fifty-one', '51'], ['fifty-two', '52'], ['fifty million', '50 million'], ['one billion', '1 billion'], ['fifty countries', '50 countries'], ['Eight whole months', '8 whole months']],
  'cast': CAST,
  'thumb': {'top': '51 GAMES FLOPPED', 'big': 'GAME #52', 'pill': 'SAVED THE WHOLE COMPANY', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'jaakko', 'pose': 'present', 'prop': 'bird', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
