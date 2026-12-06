# Generator for the 2026-12-06 long video (Monopoly / Lizzie Magie), 3D "cine" style, landscape.
# python3 stories/2026-12-06_monopoly_long_build.py <out.json>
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

BOARD = lambda y=.77: {'type': 'boardGame', 'at': [0.2, -3.6], 'y': y}
# ---------------- locations
LIZ_HOME = {'type': 'living', 'props': [{'type': 'kitchenTable', 'at': [0.2, -3.6]}, {'type': 'boardGame', 'at': [0.2, -3.6], 'y': .77}]}
LIZ_HOME_N = {**LIZ_HOME, 'night': True}
OFFICE = {'type': 'startup', 'sign': 'TYPING OFFICE', 'props': [{'type': 'filingCabinet', 'at': [2.6, -2.4]}, {'type': 'newspaperStack', 'at': [-3.4, -1.6]}]}
STREET = {'type': 'town', 'sign': 'RENT DUE', 'window': 'FOR RENT'}
PATENT = {'type': 'courtroom', 'sign': 'PATENT OFFICE'}
CLASS = {'type': 'school', 'board': 'RENT = MONEY\nFOR USING A HOUSE'}
BEACH = {'type': 'beach', 'sign': 'BOARDWALK', 'props': [{'type': 'boardGame', 'at': [0.0, 0.9], 's': 1.3}]}
PARK = {'type': 'park', 'props': [{'type': 'boardGame', 'at': [0.0, 1.8], 's': 1.3}]}
DARROW_HOME = {'type': 'living', 'props': [{'type': 'kitchenTable', 'at': [0.2, -3.6]}, {'type': 'boardGame', 'at': [0.2, -3.6], 'y': .77}, {'type': 'gameBoxStack', 'at': [1.6, -3.4], 'n': 5}]}
DARROW_HOME_N = {**DARROW_HOME, 'night': True}
CRASH = {'type': 'town', 'sign': 'HEATERS', 'window': 'CLOSED', 'closed': True, 'night': True}
STORE = {'type': 'supermarket', 'sign': "WANAMAKER'S", 'props': [{'type': 'gameBoxStack', 'at': [-0.2, -1.8], 'n': 8, 'text': 'MONOPOLY'}, {'type': 'gameBoxStack', 'at': [0.6, -1.9], 'n': 6}]}
BRADLEY = {'type': 'boardroom', 'sign': 'MILTON BRADLEY', 'screen': 'NO THANKS'}
PARKER = {'type': 'boardroom', 'sign': 'PARKER BROTHERS', 'screen': 'GAME TEST'}
PARKER_HQ = {'type': 'hq', 'sign': 'PARKER BROTHERS'}
FACTORY = {'type': 'factory', 'col': '#e03a3a', 'text': 'GAME FACTORY', 'props': [{'type': 'gameBoxStack', 'at': [2.6, -0.8], 'n': 9}, {'type': 'cardboardBox', 'at': [-3.0, -0.6]}]}
SNOW = {'type': 'snowvillage', 'sign': 'TOY SHOP', 'props': [{'type': 'giftBox', 'at': [2.4, -1.6]}, {'type': 'gameBoxStack', 'at': [-2.6, -1.8], 'n': 5}]}
FARM = {'type': 'park', 'golden': True, 'props': [{'type': 'tractor', 'at': [5.5, -3.5], 'ry': -.5}, {'type': 'moneyBag', 'at': [1.6, 0.6]}]}
NEWS = {'type': 'newsroom', 'screen': 'WHO REALLY\nINVENTED IT?', 'sign': 'EVENING NEWS'}
COURT = {'type': 'courtroom', 'sign': 'COURT'}
CAMPUS = {'type': 'school', 'board': 'ANTI-MONOPOLY'}
MUSEUM = {'type': 'museum', 'props': [{'type': 'boardGame', 'at': [0.0, -1.2], 'y': 0.9, 's': 1.2}, {'type': 'column', 'at': [0.0, -1.2], 's': .45}]}
LOT = {'type': 'lot', 'props': [{'type': 'gameBoxStack', 'at': [-2.4, -1.2], 'n': 9}, {'type': 'gameBoxStack', 'at': [2.4, -1.2], 'n': 9}]}

CAST = {
 'lizzie': {'preset': 'inventor1', 'outfit': 'dress', 'dress': '#2fd6a3', 'hairStyle': 'bun', 'hair': '#5a2e1a', 'lashes': True, 'glasses': True, 'earrings': '#ffd23f', 'build': 'slim'},
 'darrow': {'preset': 'clerk1', 'shirt': '#fff4e0', 'vest': '#ff8a3d', 'tie': '#3a3356', 'hairStyle': 'slick', 'hair': '#2b1d14', 'mustache': True},
 'parker': {'preset': 'ceo1', 'jacket': '#6b4de6', 'bowtie': '#ffd23f', 'tie': None, 'build': 'round', 'hairStyle': 'bald', 'mustache': True, 'glasses': True},
 'tester': {'preset': 'clerk2', 'shirt': '#ffd23f', 'vest': '#3a3356', 'glasses': True},
 'bradley': {'preset': 'investor2', 'jacket': '#2b3a5a', 'bowtie': '#ff4f7b'},
 'landlord': {'preset': 'investor1', 'jacket': '#3a3356', 'build': 'round'},
 'tenant': {'preset': 'student2', 'shirt': '#ff4f7b'},
 'friend1': {'preset': 'tourist1', 'shirt': '#ffd23f'},
 'friend2': {'preset': 'grandma1', 'shirt': '#6b4de6'},
 'clerk': {'preset': 'clerk1', 'shirt': '#2fd6a3', 'vest': '#ff4f7b', 'hairStyle': 'curly', 'hair': '#e0a050', 'mustache': False, 'freckles': True},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d', 'hairStyle': 'spiky', 'hair': '#3b2416', 'freckles': True},
 'reporter': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'anspach': {'preset': 'teacher2', 'outfit': None, 'jacket': '#ff8a3d', 'beard': True, 'glasses': True, 'hairStyle': 'curly', 'hair': '#3a2418'},
 'judge': {'preset': 'judge1'},
 'lawyer': {'preset': 'lawyer1', 'jacket': '#6b4de6'},
 'clerkp': {'preset': 'clerk2', 'shirt': '#2fd6a3'},
 'worker': {'preset': 'builder1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', PARKER, "A toy company said Monopoly had fifty-two big mistakes.",
  [c('parker', [-5.0, -3.4], 'laugh', ['smug', 'mistakes'], prop='sign:52 ERRORS')],
  cam('close', 'parker', 'in', 20), [['big', cam('mid', 'parker', 'orbitR', -10)]],
  card={'big': '52 MISTAKES', 'sub': 'SAID THE EXPERTS', 'at': 0, 'color': 'berry'})
b('hook', PARKER, "Too long. Too complicated. Nobody will ever want to play this. That's what the experts said, back in nineteen thirty-four.",
  [c('parker', [-5.0, -3.4], 'cross', ['laugh', 'nobody', 'smug', 'experts']), c('tester', [-3.6, -2.6], 'sleep', ['bored', 'complicated', 'laugh', 'nobody'], face=-1)],
  cam('mid', ['parker', 'tester'], 'in', 25, focus='parker'), [['nobody', cam('close', 'tester', 'push', -15)], ['experts', cam('close', 'parker', 'in', 15)]],
  card={'big': '1934', 'sub': '"TOO LONG TO PLAY"', 'at': 'nineteen', 'color': 'lemon'})
b('hook', DARROW_HOME, "Today, Monopoly is one of the most famous board games on the planet. Hundreds of millions of copies. But the man who sold it to them didn't invent it.",
  [c('darrow', [-0.6, -2.8], 'proud', ['count', 'hundreds', 'nervous', 'invent'], prop='money')],
  cam('wide', 'darrow', 'in', -15), [['hundreds', cam('mid', 'darrow', 'orbitL', 10)], ['invent', cam('close', 'darrow', 'push', 0)]],
  card={'big': 'HUNDREDS OF MILLIONS', 'sub': 'OF COPIES SOLD', 'at': 'hundreds', 'color': 'mint'})
b('hook', LIZ_HOME, "A woman did. Thirty years earlier. And for her idea, she got five hundred dollars. This is the true story of the game that made everybody angry at the dinner table.",
  [c('lizzie', [-0.6, -2.8], 'present', ['shock', 'five', 'shrug', 'true', 'laugh', 'angry'], prop='cheque:$500')],
  cam('mid', 'lizzie', 'in', 20), [['five', cam('close', 'lizzie', 'push', 10)], ['true', cam('wide', 'lizzie', 'out', -10)]],
  card={'big': '$500', 'sub': 'FOR INVENTING IT', 'at': 'five', 'color': 'lemon'})

# ================= SETUP 1: Lizzie
b('setup', OFFICE, "Let's go back more than a hundred years. Meet Lizzie Magie. She lives in America, and she works as a typist.",
  [c('lizzie', [-1.8, -1.2], 'wave', ['type', 'typist'], prop='laptop', enter=[-6, 0])],
  cam('wide', 'lizzie', 'truckR', 10), [['typist', cam('mid', 'lizzie', 'in', 20)]],
  card={'big': 'LIZZIE MAGIE', 'sub': 'TYPIST. INVENTOR. GAME MAKER.', 'at': 'Lizzie', 'color': 'mint'})
b('setup', OFFICE, "A typist is someone who writes letters on a typewriter, a loud metal machine that goes clack, clack, clack, ding! All day long.",
  [c('lizzie', [-1.8, -1.2], 'type', ['dizzy', 'ding', 'type', 'all'], prop='laptop')],
  cam('close', 'lizzie', 'push', -10), [['clack', cam('mid', 'lizzie', 'orbitL', 15)]], fx='shake')
b('setup', OFFICE, "But Lizzie is not just typing. She is also inventing. She even creates a little gadget that makes typewriters work better, and she gets it officially registered.",
  [c('lizzie', [-1.8, -1.2], 'think', ['excited', 'inventing', 'present', 'gadget', 'proud', 'registered'], prop='paper')],
  cam('mid', 'lizzie', 'in', 15), [['gadget', cam('close', 'lizzie', 'push', 0)]])
b('setup', STREET, "And Lizzie is annoyed about something. Look around her town. Some people own lots of houses and land. They are called landlords.",
  [c('lizzie', [-1.4, -1.4], 'suspicious', ['point', 'landlords'], face=1), c('landlord', [0.4, -1.6], 'smug', ['count', 'landlords'], prop='money', enter=[6, 0], enterAt='Some')],
  cam('wide', ['lizzie', 'landlord'], 'orbitR', -10, focus='lizzie'), [['landlords', cam('close', 'landlord', 'in', 15)]],
  card={'big': 'LANDLORDS', 'sub': 'PEOPLE WHO OWN LOTS OF HOUSES', 'at': 'landlords', 'color': 'lemon'})
b('setup', STREET, "Everyone else has to pay them rent. That's money you pay every month, just for living in somebody else's house.",
  [c('tenant', [-2.4, -0.8], 'sad', ['nervous', 'month'], prop='money', move=[['month', [-0.6, -1.4]]]), c('landlord', [0.4, -1.6], 'hips', ['count', 'month', 'laugh', 'living'], prop='money', face=-1)],
  cam('mid', ['tenant', 'landlord'], 'truckR', 15, focus='tenant'), [['living', cam('close', 'landlord', 'push', -10)]])
b('setup', CLASS, "So the landlords get richer and richer, just by owning stuff. And the people paying rent? They often stay poor. Lizzie thinks that is deeply unfair.",
  [c('lizzie', [-1.2, -1.0], 'point', ['angry', 'poor', 'determined', 'unfair'], prop='pen'), c('landlord', [1.2, -1.0], 'proud', ['dance', 'richer', 'smug', 'unfair'], prop='moneyBag' if False else 'money', face=-1)],
  cam('wide', ['lizzie', 'landlord'], 'in', 0), [['poor', cam('close', 'lizzie', 'push', 15)], ['unfair', cam('mid', 'lizzie', 'orbitL', 10)]])
b('setup', LIZ_HOME_N, "Now, how do you explain that to people? You could write a long, boring book about it. Or, Lizzie thinks, you could make a game.",
  [c('lizzie', [-0.6, -2.8], 'think', ['sleep', 'boring', 'excited', 'game'], prop='book')],
  cam('mid', 'lizzie', 'in', 20), [['game', cam('close', 'lizzie', 'push', 0)]],
  card={'big': 'A GAME!', 'sub': 'TO EXPLAIN UNFAIR RENT', 'at': 'game', 'color': 'mint'})
b('setup', LIZ_HOME_N, "So she draws a square board. Players walk around it, buy land, and when you land on someone else's property, you pay them rent.",
  [c('lizzie', [-0.6, -2.8], 'write', ['point', 'walk', 'count', 'pay'], prop='pen')],
  cam('insert', 'lizzie', 'in', -20), [['walk', cam('mid', 'lizzie', 'orbitR', 15)], ['pay', cam('close', 'lizzie', 'in', 0)]])
b('setup', LIZ_HOME_N, "Sound familiar? She calls it The Landlord's Game.",
  [c('lizzie', [-0.6, -2.8], 'wink', ['present', 'calls'], prop='gamebox:#2fd6a3')],
  cam('close', 'lizzie', 'push', 10),
  card={'big': "THE LANDLORD'S GAME", 'sub': 'BY LIZZIE MAGIE', 'at': 'calls', 'color': 'lemon'})
b('setup', PATENT, "In January nineteen-oh-four, Lizzie gets a patent for it. A patent is an official paper from the government that says: this is my invention, nobody copy it.",
  [c('lizzie', [-1.6, 1.4], 'proud', ['present', 'patent', 'cheer', 'invention'], prop='paper'), c('judge', [0.0, -4.8], 'write', ['thumbs', 'official'])],
  cam('wide', ['lizzie', 'judge'], 'in', 10, focus='lizzie'), [['official', cam('mid', 'lizzie', 'orbitL', -10)], ['nobody', cam('close', 'lizzie', 'push', 15)]],
  card={'big': 'PATENT 1904', 'sub': 'THIS IS MY INVENTION', 'at': 'January', 'color': 'mint'})
b('setup', LIZ_HOME, "And here is the clever part. Her game comes with two sets of rules.",
  [c('lizzie', [-0.6, -2.8], 'pitch', ['point', 'two'], prop='paper')],
  cam('mid', 'lizzie', 'orbitR', 15), [['two', cam('close', 'lizzie', 'in', 0)]],
  card={'big': 'TWO RULE SETS', 'sub': 'NICE VS. MEAN', 'at': 'two', 'color': 'lemon'})
b('setup', CLASS, "In one version, everybody gets a little richer when someone makes money. Teamwork! Hugs! Everyone wins.",
  [c('lizzie', [-1.2, -1.0], 'cheer', ['clap', 'teamwork', 'dance', 'wins']), c('tenant', [1.2, -1.0], 'cheer', ['dance', 'teamwork'], face=-1)],
  cam('wide', ['lizzie', 'tenant'], 'rise', 0), [['teamwork', cam('mid', ['lizzie', 'tenant'], 'in', 10)]])
b('setup', CLASS, "In the other version, you try to grab all the land, crush everyone, and take all their money until they go broke.",
  [c('landlord', [1.2, -1.0], 'smug', ['laugh', 'crush', 'count', 'money'], prop='money', face=-1), c('tenant', [-1.2, -1.0], 'shock', ['cry', 'broke'])],
  cam('mid', ['landlord', 'tenant'], 'in', -15, focus='landlord'), [['crush', cam('close', 'landlord', 'push', -10)], ['broke', cam('close', 'tenant', 'in', 10)]], fx='shake')
b('setup', CLASS, "Lizzie wants people to see how mean the second version is. Now guess which one people liked more.",
  [c('lizzie', [-1.2, -1.0], 'hips', ['facepalm', 'guess']), c('landlord', [1.2, -1.0], 'laugh', ['wink', 'guess'], face=-1)],
  cam('mid', ['lizzie', 'landlord'], 'orbitL', 10, focus='lizzie'), [['guess', cam('close', 'lizzie', 'push', 0)]])
b('setup', CLASS, "Yep. The mean one.",
  [c('lizzie', [-1.2, -1.0], 'facepalm'), c('landlord', [1.2, -1.0], 'dance', face=-1, prop='money')],
  cam('close', 'landlord', 'in', -10),
  card={'big': 'THE MEAN ONE', 'at': 'mean', 'color': 'berry'})

# ================= SETUP 2: game spreads by hand
b('setup', PARK, "Here is the strange thing. For years, most people don't buy her game in a shop. They make their own copies. By hand.",
  [c('friend1', [-1.2, 1.6], 'write', ['present', 'hand'], prop='pen'), c('friend2', [1.0, 1.6], 'think', ['clap', 'hand'], face=-1)],
  cam('wide', ['friend1', 'friend2'], 'orbitR', 10), [['own', cam('mid', 'friend1', 'in', 15)]],
  card={'big': 'HOMEMADE', 'sub': 'COPIED BY HAND', 'at': 'own', 'color': 'mint'})
b('setup', PARK, "Somebody draws the board on a piece of cloth, paints the houses, and teaches the rules to friends. Those friends copy it again. And again.",
  [c('friend1', [-1.2, 1.6], 'write', ['point', 'teaches', 'cheer', 'again'], prop='pen'), c('friend2', [1.0, 1.6], 'present', ['write', 'friends', 'laugh', 'again'], prop='paper', face=-1)],
  cam('mid', ['friend1', 'friend2'], 'truckL', -10), [['friends', cam('close', 'friend2', 'push', 10)]])
b('setup', PARK, "And every group changes the rules a little bit, like a giant game of telephone. Every board looks a bit different.",
  [c('friend1', [-1.2, 1.6], 'confused', ['shrug', 'different']), c('friend2', [1.0, 1.6], 'talk', ['laugh', 'telephone'], prop='phone', face=-1)],
  cam('mid', ['friend1', 'friend2'], 'in', 15), [['telephone', cam('close', 'friend2', 'push', -10)]])
b('setup', BEACH, "One group plays it in Atlantic City, a beach town in New Jersey with a famous wooden walkway by the sea, called the Boardwalk.",
  [c('friend1', [-1.4, 0.0], 'wave', ['point', 'Boardwalk']), c('friend2', [1.2, 0.2], 'excited', ['cheer', 'Boardwalk'], face=-1)],
  cam('establish', ['friend1', 'friend2'], 'out', 0), [['Boardwalk', cam('wide', ['friend1', 'friend2'], 'orbitL', 15)]],
  card={'big': 'ATLANTIC CITY', 'sub': 'NEW JERSEY, USA', 'at': 'Atlantic', 'color': 'lemon'})
b('setup', BEACH, "And they do something smart: they put the names of their own streets on the board. Including the most expensive spot, Boardwalk.",
  [c('friend1', [-1.4, 0.0], 'write', ['proud', 'expensive'], prop='pen'), c('friend2', [1.2, 0.2], 'count', ['shock', 'expensive'], prop='money', face=-1)],
  cam('mid', ['friend1', 'friend2'], 'in', 10), [['expensive', cam('close', 'friend2', 'push', 10)]],
  card={'big': 'BOARDWALK', 'sub': 'THE PRICIEST SQUARE', 'at': 'expensive', 'color': 'mint'})
b('setup', DARROW_HOME_N, "Years later, in the early nineteen-thirties, friends teach this homemade game to a man in Philadelphia. His name is Charles Darrow.",
  [c('friend1', [0.7, -3.7], 'talk', ['point', 'Charles'], face=-1), c('darrow', [-0.6, -2.8], 'confused', ['wave', 'Charles', 'excited', 'Darrow'], enter=[-4, -2.4])],
  cam('wide', ['darrow', 'friend1'], 'in', 0), [['Charles', cam('close', 'darrow', 'push', -10)]],
  card={'big': 'CHARLES DARROW', 'sub': 'PHILADELPHIA', 'at': 'Charles', 'color': 'lemon'})

# ================= SETUP 3: Darrow
b('setup', CRASH, "And Charles really needs some good news. He used to sell heating systems. But in nineteen twenty-nine, the stock market crashed.",
  [c('darrow', [-1.4, -1.4], 'present', ['shock', 'crashed'], prop='briefcase')],
  cam('mid', 'darrow', 'in', 15), [['crashed', cam('close', 'darrow', 'push', -10)]], fx='shake',
  card={'big': 'CRASH!', 'sub': '1929', 'at': 'crashed', 'color': 'berry'})
b('setup', CRASH, "That was the start of the Great Depression. Banks failed, companies closed, and millions of people lost their jobs. Charles was one of them.",
  [c('darrow', [-1.4, -1.4], 'sad', ['cry', 'Charles'], prop='sign:NEED A JOB'), c('tenant', [0.4, -1.6], 'sad', face=-1, move=[['companies', [2.6, -1.4]]])],
  cam('wide', 'darrow', 'drop', -10), [['Charles', cam('close', 'darrow', 'in', 10)]],
  card={'big': 'GREAT DEPRESSION', 'sub': 'MILLIONS LOST THEIR JOBS', 'at': 'Great', 'color': 'slate'})
b('setup', DARROW_HOME_N, "So, no job. Lots of time. And one fun game he keeps playing with his friends.",
  [c('darrow', [-0.6, -2.8], 'bored', ['think', 'fun', 'excited', 'friends'])],
  cam('mid', 'darrow', 'orbitL', 15), [['fun', cam('close', 'darrow', 'push', 0)]])
b('setup', DARROW_HOME_N, "Charles has an idea. What if I make copies of this game and sell them?",
  [c('darrow', [-0.6, -2.8], 'think', ['excited', 'idea', 'count', 'sell'], prop='money')],
  cam('close', 'darrow', 'in', -10), [['sell', cam('mid', 'darrow', 'orbitR', 10)]])
b('setup', DARROW_HOME, "He makes the boards at home, on oilcloth, a shiny kind of tablecloth, with paint and a few scraps of wood for the houses.",
  [c('darrow', [-0.6, -2.8], 'write', ['present', 'wood'], prop='pen')],
  cam('insert', 'darrow', 'in', 15), [['wood', cam('mid', 'darrow', 'truckR', -10)]],
  card={'big': 'OILCLOTH', 'sub': 'SHINY TABLECLOTH', 'at': 'oilcloth', 'color': 'mint'})
b('setup', DARROW_HOME, "He sells each set for about four dollars. And he gives it a big, important-sounding name: Monopoly.",
  [c('darrow', [-0.6, -2.8], 'count', ['proud', 'Monopoly'], prop='gamebox')],
  cam('mid', 'darrow', 'in', 10), [['Monopoly', cam('close', 'darrow', 'push', 0)]],
  card={'big': '$4 A SET', 'sub': 'HANDMADE', 'at': 'four', 'color': 'lemon'})
b('setup', CLASS, "A monopoly is when one person or company owns everything, so nobody else has a chance. Which is exactly how the game ends. Every single time.",
  [c('darrow', [-1.2, -1.0], 'point', ['smug', 'everything', 'laugh', 'every']), c('kid', [1.2, -1.0], 'confused', ['cry', 'every'], face=-1)],
  cam('wide', ['darrow', 'kid'], 'in', 0), [['nobody', cam('close', 'kid', 'push', 10)], ['every', cam('mid', ['darrow', 'kid'], 'orbitL', 10)]],
  card={'big': 'MONOPOLY', 'sub': 'ONE PLAYER OWNS EVERYTHING', 'at': 'monopoly', 'color': 'berry'})
b('setup', STORE, "And people love it. By nineteen thirty-four he is printing boards on cardboard, and a big Philadelphia department store, Wanamaker's, starts ordering his game.",
  [c('darrow', [-1.2, -0.6], 'present', ['cheer', 'Wanamaker'], prop='gamebox', enter=[-6, 0.4]), c('clerk', [1.0, -0.6], 'excited', ['write', 'ordering'], prop='paper', face=-1)],
  cam('wide', ['darrow', 'clerk'], 'truckR', 10), [['Wanamaker', cam('mid', ['darrow', 'clerk'], 'in', 15)]],
  card={'big': "WANAMAKER'S", 'sub': 'BIG DEPARTMENT STORE', 'at': 'Wanamaker', 'color': 'mint'})
b('setup', STORE, "Charles thinks: if one store loves it, the big game companies will love it even more. Easy money, right?",
  [c('darrow', [-1.2, -0.6], 'proud', ['wink', 'easy'], prop='money'), c('clerk', [1.0, -0.6], 'thumbs', face=-1)],
  cam('close', 'darrow', 'push', 15), [['easy', cam('mid', 'darrow', 'orbitR', -10)]])
b('setup', STORE, "Right?",
  [c('darrow', [-1.2, -0.6], 'nervous', emo='nervous')],
  cam('extreme', 'darrow', 'in', 0))

# ================= MOCK
b('mock', BRADLEY, "First he goes to Milton Bradley, one of the biggest game makers in America. In May nineteen thirty-four, they write back.",
  [c('darrow', [-3.6, -2.6], 'pitch', ['nervous', 'write'], prop='gamebox', face=-1), c('bradley', [-5.0, -3.4], 'think', ['write', 'write'], prop='paper')],
  cam('mid', ['bradley', 'darrow'], 'in', 25, focus='darrow'), [['write', cam('close', 'bradley', 'push', -10)]],
  card={'big': 'MILTON BRADLEY', 'sub': 'MAY 1934', 'at': 'Milton', 'color': 'lemon'})
b('mock', BRADLEY, "The answer: no thanks.",
  [c('bradley', [-5.0, -3.4], 'cross', ['laugh', 'thanks'], prop='sign:NO THANKS'), c('darrow', [-3.6, -2.6], 'sad', face=-1)],
  cam('close', 'bradley', 'in', 15), [['thanks', cam('close', 'darrow', 'push', -10)]],
  card={'big': 'NO!', 'at': 'no', 'color': 'berry'}, fx='shake')
b('mock', PARKER_HQ, "So Charles tries the other giant: Parker Brothers. Their bosses sit down, open the box, and try the game.",
  [c('darrow', [-1.0, -5.0], 'excited', ['present', 'box'], prop='gamebox', enter=[-7, -4]), c('parker', [0.6, -5.2], 'suspicious', ['think', 'box'], face=-1)],
  cam('wide', ['darrow', 'parker'], 'in', 10), [['box', cam('mid', ['darrow', 'parker'], 'orbitR', 15)]],
  card={'big': 'PARKER BROTHERS', 'sub': 'ANOTHER GAME GIANT', 'at': 'Parker', 'color': 'mint'})
b('mock', PARKER, "And they play. And play. And play some more. Mortgages! Interest! Little paper deeds for every street!",
  [c('parker', [-5.0, -3.4], 'think', ['confused', 'Mortgages', 'dizzy', 'deeds'], prop='paper'), c('tester', [-3.6, -2.6], 'bored', ['sleep', 'more', 'shock', 'Interest'], face=-1)],
  cam('mid', ['parker', 'tester'], 'orbitL', 20, focus='parker'), [['Mortgages', cam('close', 'parker', 'push', 10)], ['deeds', cam('close', 'tester', 'in', -10)]])
b('mock', PARKER, "A mortgage is when you borrow money for a house and pay it back over many years. That's not a game. That's homework for grown-ups.",
  [c('tester', [-3.6, -2.6], 'confused', ['facepalm', 'homework'], face=-1), c('parker', [-5.0, -3.4], 'disgust', ['laugh', 'homework'])],
  cam('close', 'tester', 'in', -15), [['homework', cam('mid', ['parker', 'tester'], 'in', 20)]],
  card={'big': 'MORTGAGE', 'sub': 'BORROW MONEY FOR A HOUSE', 'at': 'mortgage', 'color': 'lemon'})
b('mock', PARKER, "In October nineteen thirty-four, Parker Brothers sends their verdict. The game is too complicated, too technical, and it takes too long to play.",
  [c('parker', [-5.0, -3.4], 'write', ['smug', 'complicated', 'laugh', 'long'], prop='paper'), c('darrow', [-3.6, -2.6], 'nervous', ['sad', 'long'], face=-1, enter=[-1, 0])],
  cam('mid', ['parker', 'darrow'], 'in', 25, focus='parker'), [['complicated', cam('close', 'parker', 'push', -10)], ['long', cam('close', 'darrow', 'in', 10)]],
  card={'big': 'TOO LONG', 'sub': 'TOO COMPLICATED', 'at': 'complicated', 'color': 'berry'})
b('mock', PARKER, "And according to the famous story, they tell him his game has fifty-two fundamental errors. Fifty-two!",
  [c('parker', [-5.0, -3.4], 'laugh', ['point', 'fifty', 'laugh', 'Fifty'], prop='sign:52 ERRORS'), c('darrow', [-3.6, -2.6], 'shock', ['cry', 'Fifty'], face=-1)],
  cam('close', 'parker', 'in', 20), [['fifty', cam('mid', ['parker', 'darrow'], 'orbitR', 10)], ['Fifty', cam('close', 'darrow', 'push', -10)]],
  card={'big': '52 ERRORS', 'sub': 'FUNDAMENTAL ONES!', 'at': 'fifty', 'color': 'berry'}, fx='shake')
b('mock', PARKER, "Fundamental means basic. Not small stuff. They're saying: the whole game is broken. Nobody will ever buy this.",
  [c('parker', [-5.0, -3.4], 'smug', ['cross', 'broken', 'laugh', 'Nobody']), c('tester', [-3.6, -2.6], 'laugh', ['clap', 'Nobody'], face=-1)],
  cam('mid', ['parker', 'tester'], 'in', 25, focus='parker'), [['broken', cam('close', 'parker', 'push', 0)]])
b('mock', PARKER, "One of the Parker brothers says people simply won't sit at a table that long. A good game should be over in an evening, not take the whole evening.",
  [c('parker', [-5.0, -3.4], 'talk', ['point', 'table', 'smug', 'evening'], prop='coffee'), c('tester', [-3.6, -2.6], 'sleep', face=-1)],
  cam('close', 'parker', 'in', 15), [['table', cam('mid', ['parker', 'tester'], 'orbitL', 15)]])
b('mock', PARKER_HQ, "Charles walks out with his box under his arm. Two of the biggest game companies in America just told him no.",
  [c('darrow', [-1.0, -5.0], 'sad', ['cry', 'no'], prop='gamebox', move=[['walks', [-4.0, -3.6]]])],
  cam('wide', 'darrow', 'out', -10, h=2.5), [['no', cam('close', 'darrow', 'in', 10)]],
  card={'big': '0 FOR 2', 'sub': 'TWO GIANTS SAID NO', 'at': 'Two', 'color': 'slate'})

# ================= ESC 1: he does it himself
b('esc1', DARROW_HOME_N, "But Charles does not give up. He makes a pretty bold move.",
  [c('darrow', [-0.6, -2.8], 'sad', ['determined', 'not', 'excited', 'bold'])],
  cam('close', 'darrow', 'push', 15), [['bold', cam('mid', 'darrow', 'orbitR', -10)]], level=1)
b('esc1', FACTORY, "Instead of a few homemade sets, he orders five thousand copies printed. Five thousand! That's a whole mountain of boxes.",
  [c('darrow', [-1.4, 0.0], 'phone', ['shock', 'Five', 'cheer', 'mountain'], prop='phone'), c('worker', [1.2, 0.2], 'thumbs', ['present', 'mountain'], prop='gamebox', face=-1)],
  cam('wide', ['darrow', 'worker'], 'crane', 10), [['Five', cam('close', 'darrow', 'push', 10)], ['mountain', cam('wide', ['darrow', 'worker'], 'out', -10)]],
  card={'big': '5,000 COPIES', 'sub': 'NO COMPANY NEEDED', 'at': 'five', 'color': 'lemon'}, level=1)
b('esc1', STORE, "And he sells them to shops himself. Wanamaker's orders more, and other Philadelphia stores want it too.",
  [c('darrow', [-1.2, -0.6], 'present', ['count', 'more'], prop='gamebox'), c('clerk', [1.0, -0.6], 'write', ['excited', 'stores'], prop='paper', face=-1)],
  cam('mid', ['darrow', 'clerk'], 'truckL', 10), [['stores', cam('close', 'clerk', 'push', -10)]], level=1)
b('esc1', STORE, "Kids want it. Parents want it. Grandparents want it, even though they will lose to the kids.",
  [c('kid', [-1.2, -0.6], 'excited', ['cheer', 'Kids'], prop='gamebox', enter=[-6, 0.4]), c('friend2', [1.0, -0.6], 'excited', ['laugh', 'lose'], face=-1, enter=[6, 0.4], enterAt='Grandparents')],
  cam('wide', ['kid', 'friend2'], 'in', 0), [['Grandparents', cam('close', 'friend2', 'push', 10)]], level=1)
b('esc1', STORE, "Remember: this is during the Great Depression. Almost nobody has spare money. And they are still buying a board game that takes all evening.",
  [c('clerk', [1.0, -0.6], 'count', ['shock', 'still'], prop='money', face=-1), c('darrow', [-1.2, -0.6], 'proud', ['dance', 'evening'])],
  cam('mid', ['clerk', 'darrow'], 'orbitR', 15), [['still', cam('close', 'clerk', 'push', -10)]], level=1)
b('esc1', STORE, "Maybe that's the secret. When you are broke in real life, it feels pretty great to buy a whole street with paper money.",
  [c('kid', [-1.2, -0.6], 'count', ['proud', 'street'], prop='money'), c('darrow', [1.0, -0.6], 'wink', face=-1)],
  cam('close', 'kid', 'in', 10), [['street', cam('mid', ['kid', 'darrow'], 'orbitL', 10)]], level=1)
b('esc1', PARKER, "And guess who hears about it? Parker Brothers. The very same company that found fifty-two errors.",
  [c('parker', [-5.0, -3.4], 'phone', ['shock', 'same', 'nervous', 'errors'], prop='phone'), c('tester', [-3.6, -2.6], 'shock', face=-1)],
  cam('mid', ['parker', 'tester'], 'in', 25, focus='parker'), [['same', cam('close', 'parker', 'push', 10)]],
  card={'big': 'UH-OH', 'sub': 'IT IS SELLING!', 'at': 'Parker', 'color': 'berry'}, level=1, fx='shake')

# ================= ESC 2: Parker buys it, it explodes
b('esc2', PARKER, "Suddenly, the game that was too long, too complicated and totally broken doesn't look so bad anymore.",
  [c('parker', [-5.0, -3.4], 'nervous', ['think', 'bad', 'embarrassed', 'anymore'])],
  cam('close', 'parker', 'orbitL', 15), [['broken', cam('mid', 'parker', 'in', -10)]], level=2)
b('esc2', PARKER_HQ, "In early nineteen thirty-five, Parker Brothers calls Charles back. And this time, they want to buy it.",
  [c('parker', [0.6, -5.2], 'phone', ['pitch', 'buy'], prop='phone', face=-1), c('darrow', [-1.0, -5.0], 'smug', ['cross', 'buy'], enter=[-7, -4])],
  cam('wide', ['darrow', 'parker'], 'in', 15), [['buy', cam('close', 'darrow', 'push', -10)]],
  card={'big': '1935', 'sub': 'NOW THEY WANT IT', 'at': 'nineteen', 'color': 'mint'}, level=2)
b('esc2', PARKER, "The deal: Parker Brothers makes and sells the game, and Charles gets royalties. That means a little bit of money for every single box they sell.",
  [c('darrow', [-3.6, -2.6], 'write', ['count', 'royalties', 'cheer', 'every'], prop='pen', face=-1), c('parker', [-5.0, -3.4], 'present', ['nervous', 'every'], prop='contract')],
  cam('mid', ['parker', 'darrow'], 'in', 25, focus='darrow'), [['royalties', cam('close', 'darrow', 'push', -10)]],
  card={'big': 'ROYALTIES', 'sub': 'MONEY FOR EVERY BOX', 'at': 'royalties', 'color': 'lemon'}, level=2)
b('esc2', PARKER, "And the fifty-two fundamental errors? Parker Brothers keeps almost all of them. The game is still long. Still complicated. Still about mortgages.",
  [c('tester', [-3.6, -2.6], 'shrug', ['laugh', 'long'], face=-1), c('parker', [-5.0, -3.4], 'embarrassed', ['facepalm', 'Still'])],
  cam('mid', ['parker', 'tester'], 'orbitR', 20, focus='parker'), [['long', cam('close', 'parker', 'push', 0)]], level=2)
b('esc2', PARKER, "But here's the crazy part: even now, the bosses think Monopoly is just a fad. A fad is something everybody loves for a few months and then forgets, like a silly dance.",
  [c('parker', [-5.0, -3.4], 'smug', ['dance', 'silly'], prop='coffee'), c('tester', [-3.6, -2.6], 'dance', face=-1)],
  cam('close', 'parker', 'in', 15), [['fad', cam('mid', ['parker', 'tester'], 'orbitL', 10)]],
  card={'big': 'JUST A FAD?', 'sub': 'GONE IN A FEW MONTHS?', 'at': 'fad', 'color': 'berry'}, level=2)
b('esc2', FACTORY, "They are very, very wrong. Within a year, their factory is making about twenty thousand Monopoly sets. Every week.",
  [c('worker', [-1.4, 0.0], 'present', ['shock', 'twenty'], prop='gamebox'), c('parker', [1.2, 0.2], 'shock', ['dizzy', 'week'], face=-1)],
  cam('wide', ['worker', 'parker'], 'crane', 10), [['twenty', cam('mid', 'worker', 'in', 15)], ['week', cam('close', 'parker', 'push', -10)]],
  card={'big': '20,000', 'sub': 'SETS EVERY WEEK', 'at': 'twenty', 'color': 'lemon'}, level=2, fx='shake')
b('esc2', FACTORY, "Twenty thousand a week! That's enough for a whole small town to get a new Monopoly game, every single week.",
  [c('worker', [-1.4, 0.0], 'run', ['present', 'town'], prop='gamebox', move=[['town', [0.2, 0.1]]]), c('parker', [1.2, 0.2], 'count', ['cheer', 'single'], prop='money', face=-1)],
  cam('mid', ['worker', 'parker'], 'truckR', 0), [['town', cam('wide', ['worker', 'parker'], 'out', 10)]], level=2)
b('esc2', SNOW, "At Christmas, everybody wants one. In just one year, they sell more than a million sets.",
  [c('kid', [-1.2, -1.4], 'excited', ['cheer', 'Christmas', 'present', 'million'], prop='gamebox'), c('friend2', [1.0, -1.0], 'present', ['laugh', 'million'], prop='gamebox', face=-1)],
  cam('wide', ['kid', 'friend2'], 'in', 0), [['million', cam('close', 'kid', 'push', 10)]],
  card={'big': '1 MILLION+', 'sub': 'SETS IN ONE YEAR', 'at': 'million', 'color': 'mint'}, level=2)
b('esc2', SNOW, "And families discover the true power of Monopoly: starting arguments. Who stole from the bank? Who flipped the board? Why is Grandma hiding hotels?",
  [c('kid', [-1.2, -1.4], 'angry', ['point', 'flipped', 'shock', 'Grandma']), c('friend2', [1.0, -1.0], 'wink', ['nervous', 'Grandma'], prop='money', face=-1)],
  cam('mid', ['kid', 'friend2'], 'orbitR', 10), [['flipped', cam('close', 'kid', 'push', -10)], ['Grandma', cam('close', 'friend2', 'in', 10)]], level=2)
b('esc2', FARM, "And Charles Darrow? The man with no job becomes a millionaire. He is called the first person ever to become a millionaire by designing a game.",
  [c('darrow', [-1.2, 0.6], 'cheer', ['count', 'millionaire', 'proud', 'game'], prop='money')],
  cam('wide', 'darrow', 'crane', -10), [['millionaire', cam('mid', 'darrow', 'in', 15)], ['first', cam('close', 'darrow', 'push', 0)]],
  card={'big': 'MILLIONAIRE', 'sub': 'FIRST ONE FROM A GAME', 'at': 'millionaire', 'color': 'lemon'}, level=2)
b('esc2', FARM, "He retires young and moves to the countryside. He will never have to sell a heater again.",
  [c('darrow', [-1.2, 0.6], 'sit', ['sleep', 'heater', 'wink', 'again'])],
  cam('mid', 'darrow', 'orbitL', 15), [['heater', cam('close', 'darrow', 'in', 0)]], level=2)
b('esc2', FARM, "For years, the story everyone tells is simple: an unemployed man invented a game in his house, and became rich. A perfect fairy tale.",
  [c('darrow', [-1.2, 0.6], 'proud', ['wave', 'fairy'], prop='trophy')],
  cam('mid', 'darrow', 'in', -15), [['fairy', cam('wide', 'darrow', 'rise', 10)]],
  card={'big': 'THE OFFICIAL STORY', 'sub': 'ONE MAN, ONE BIG IDEA', 'at': 'story', 'color': 'mint'}, level=2)
b('esc2', FARM, "But it gets weirder.",
  [c('darrow', [-1.2, 0.6], 'nervous', emo='nervous')],
  cam('extreme', 'darrow', 'in', 0), level=2)

# ================= ESC 3: Lizzie
b('esc3', LIZ_HOME, "Remember Lizzie Magie? The woman with the patent? She is still around. And Parker Brothers finds out about her.",
  [c('lizzie', [-0.6, -2.8], 'hips', ['suspicious', 'Parker'], prop='paper')],
  cam('mid', 'lizzie', 'in', 20), [['Parker', cam('close', 'lizzie', 'push', -10)]], level=3)
b('esc3', PARKER, "That's a problem. If her patent says the game is hers, then the hit Monopoly game looks an awful lot like somebody else's idea.",
  [c('parker', [-5.0, -3.4], 'scared', ['nervous', 'somebody'], prop='paper'), c('lawyer', [-3.6, -2.6], 'think', ['point', 'idea'], prop='briefcase', face=-1)],
  cam('mid', ['parker', 'lawyer'], 'orbitR', 25, focus='parker'), [['somebody', cam('close', 'parker', 'push', 10)]], level=3, fx='shake')
b('esc3', LIZ_HOME, "So they buy her patent too. For her game, and her rights, Lizzie gets five hundred dollars.",
  [c('lizzie', [-0.6, -2.8], 'present', ['confused', 'five'], prop='cheque:$500'), c('lawyer', [0.7, -3.7], 'smug', ['present', 'buy'], prop='contract', face=-1)],
  cam('mid', ['lizzie', 'lawyer'], 'in', 15, focus='lizzie'), [['five', cam('close', 'lizzie', 'push', 0)]],
  card={'big': '$500', 'sub': 'FOR THE ORIGINAL GAME', 'at': 'five', 'color': 'berry'}, level=3)
b('esc3', LIZ_HOME, "Five hundred dollars. For the original idea behind one of the best-selling board games in history. Charles gets millions. Lizzie gets a nice dinner.",
  [c('lizzie', [-0.6, -2.8], 'sad', ['facepalm', 'Charles', 'shrug', 'dinner'], prop='cheque:$500')],
  cam('close', 'lizzie', 'in', -10), [['Charles', cam('mid', 'lizzie', 'orbitL', 15)]], level=3)
b('esc3', LIZ_HOME, "Parker Brothers also promises to sell her own version, The Landlord's Game. Spoiler: it never becomes a hit.",
  [c('lizzie', [-0.6, -2.8], 'excited', ['present', 'Landlord', 'sad', 'Spoiler'], prop='gamebox:#2fd6a3')],
  cam('mid', 'lizzie', 'in', 15), [['Spoiler', cam('close', 'lizzie', 'push', 0)]], level=3)
b('esc3', NEWS, "But Lizzie is not the quiet type. In nineteen thirty-six, she goes to the newspapers in Washington and tells everyone her side of the story.",
  [c('lizzie', [-1.6, -0.6], 'angry', ['point', 'newspapers', 'determined', 'story'], prop='paper'), c('reporter', [1.6, -0.6], 'write', ['shock', 'story'], prop='mic', face=-1)],
  cam('wide', ['lizzie', 'reporter'], 'in', 0), [['newspapers', cam('close', 'lizzie', 'push', 15)], ['story', cam('mid', ['lizzie', 'reporter'], 'orbitR', 10)]],
  card={'big': '1936', 'sub': 'LIZZIE TELLS HER STORY', 'at': 'nineteen', 'color': 'lemon'}, level=3)
b('esc3', NEWS, "She basically says: hey, I made this game more than thirty years ago. Look at my board. Look at his board. Spot the difference.",
  [c('lizzie', [-1.6, -0.6], 'present', ['point', 'my', 'hips', 'difference'], prop='gamebox:#2fd6a3'), c('reporter', [1.6, -0.6], 'think', ['confused', 'difference'], face=-1)],
  cam('mid', ['lizzie', 'reporter'], 'orbitL', 15, focus='lizzie'), [['Look', cam('close', 'lizzie', 'in', 0)], ['difference', cam('close', 'reporter', 'push', -10)]], level=3)
b('esc3', NEWS, "The newspapers print it. And then? Not much happens. For decades, the official story still says Charles Darrow invented Monopoly.",
  [c('reporter', [1.6, -0.6], 'talk', ['shrug', 'Not'], prop='mic', face=-1), c('lizzie', [-1.6, -0.6], 'sad', ['facepalm', 'decades'])],
  cam('mid', ['reporter', 'lizzie'], 'in', 10), [['decades', cam('close', 'lizzie', 'push', 10)]], level=3)
b('esc3', MUSEUM, "Lizzie's name almost disappears from history. Most people who play the game for the next forty years have never heard of her.",
  [c('lizzie', [-1.2, 0.6], 'sad', ['cry', 'forty']), c('tourist', [1.2, 0.6], 'confused', ['shrug', 'never'], face=-1)],
  cam('wide', ['lizzie', 'tourist'], 'drop', 0), [['forty', cam('close', 'lizzie', 'in', 10)]], level=3)

# ================= YOU SEE
b('yousee', CAMPUS, "You see, the truth only comes out decades later, thanks to an economics professor named Ralph Anspach. And, of course, it starts with a fight about a board game.",
  [c('anspach', [-1.2, -1.0], 'think', ['excited', 'Anspach', 'point', 'fight'], prop='book')],
  cam('mid', 'anspach', 'in', 15), [['Anspach', cam('close', 'anspach', 'push', 0)], ['fight', cam('wide', 'anspach', 'orbitR', -10)]],
  card={'big': 'RALPH ANSPACH', 'sub': 'ECONOMICS PROFESSOR', 'at': 'Ralph', 'color': 'mint'})
b('yousee', CAMPUS, "In nineteen seventy-three, he makes his own game called Anti-Monopoly. In his game, you win by breaking monopolies up, not by building them.",
  [c('anspach', [-1.2, -1.0], 'present', ['proud', 'Anti', 'cheer', 'breaking'], prop='gamebox:#ffd23f'), c('kid', [1.2, -1.0], 'excited', ['clap', 'breaking'], face=-1)],
  cam('wide', ['anspach', 'kid'], 'in', 0), [['Anti', cam('close', 'anspach', 'push', 10)]])
b('yousee', COURT, "The company that owns Monopoly is not amused, and they take him to court. They say: Monopoly is our name, and our game.",
  [c('lawyer', [1.6, 1.4], 'angry', ['point', 'court', 'slam', 'our'], prop='briefcase', face=-1), c('anspach', [-1.6, 1.4], 'shock', ['nervous', 'court'], face=1), c('judge', [0.0, -4.8], 'think')],
  cam('wide', ['lawyer', 'anspach'], 'in', 10, focus='lawyer'), [['court', cam('close', 'lawyer', 'push', -10)], ['our', cam('mid', ['lawyer', 'anspach'], 'orbitL', 10)]],
  card={'big': 'SEE YOU IN COURT', 'sub': 'MONOPOLY VS ANTI-MONOPOLY', 'at': 'court', 'color': 'berry'}, fx='shake')
b('yousee', CAMPUS, "So Ralph starts digging into the history of the game. Old letters. Old boards. And there it is: Lizzie Magie's patent, from nineteen-oh-four.",
  [c('anspach', [-1.2, -1.0], 'think', ['suspicious', 'letters', 'shock', 'there', 'present', 'patent'], prop='paper')],
  cam('close', 'anspach', 'in', -10), [['there', cam('extreme', 'anspach', 'push', 0)], ['patent', cam('mid', 'anspach', 'orbitR', 15)]],
  card={'big': 'FOUND IT!', 'sub': 'THE 1904 PATENT', 'at': 'there', 'color': 'lemon'})
b('yousee', COURT, "The court case drags on for about ten years. Which, honestly, is still shorter than most games of Monopoly.",
  [c('anspach', [-1.6, 1.4], 'sleep', ['bored', 'honestly']), c('lawyer', [1.6, 1.4], 'sleep', ['laugh', 'shorter'], face=-1), c('judge', [0.0, -4.8], 'sleep')],
  cam('wide', ['anspach', 'lawyer'], 'in', 0), [['honestly', cam('close', 'anspach', 'push', 10)]],
  card={'big': '~10 YEARS', 'sub': 'IN COURT', 'at': 'ten', 'color': 'slate'})
b('yousee', COURT, "And in the end, Ralph wins. The court says Monopoly is not one man's invention. Charles Darrow learned the game from other people, who got it from Lizzie Magie.",
  [c('anspach', [-1.6, 1.4], 'cheer', ['dance', 'wins', 'point', 'Lizzie']), c('lawyer', [1.6, 1.4], 'shock', ['facepalm', 'wins'], face=-1), c('judge', [0.0, -4.8], 'slam', ['talk', 'court'])],
  cam('mid', ['anspach', 'lawyer'], 'orbitR', 10, focus='anspach'), [['wins', cam('close', 'anspach', 'push', 10)], ['court', cam('wide', ['anspach', 'lawyer', 'judge'], 'out', 0)]],
  card={'big': 'RALPH WINS', 'sub': 'NOT ONE MAN\'S INVENTION', 'at': 'wins', 'color': 'mint'}, fx='shake')
b('yousee', MUSEUM, "Today, Lizzie Magie's story is finally told. The woman who tried to show that greed is bad, accidentally invented the world's favorite game about being greedy.",
  [c('lizzie', [-1.2, 0.6], 'proud', ['wave', 'finally', 'facepalm', 'accidentally', 'laugh', 'greedy']), c('tourist', [1.2, 0.6], 'clap', ['laugh', 'greedy'], face=-1)],
  cam('wide', ['lizzie', 'tourist'], 'in', 0), [['finally', cam('mid', 'lizzie', 'orbitL', 10)], ['accidentally', cam('close', 'lizzie', 'push', 0)]],
  card={'big': 'LIZZIE MAGIE', 'sub': 'THE REAL INVENTOR', 'at': 'Lizzie', 'color': 'lemon'})

# ================= PAYOFF
b('payoff', LOT, "And Parker Brothers? The company that said nobody would ever play a game this long?",
  [c('parker', [-1.0, 0.0], 'nervous', ['embarrassed', 'long'])],
  cam('mid', 'parker', 'in', 15), [['long', cam('close', 'parker', 'push', 0)]])
b('payoff', LOT, "Monopoly became the most important game they ever had. Hundreds of millions of copies, played by more than half a billion people around the world.",
  [c('parker', [-1.0, 0.0], 'count', ['shock', 'Hundreds', 'cheer', 'world'], prop='money'), c('kid', [1.0, 0.0], 'excited', ['dance', 'world'], prop='gamebox', face=-1, enter=[6, 0])],
  cam('wide', ['parker', 'kid'], 'crane', 0), [['Hundreds', cam('mid', ['parker', 'kid'], 'in', 10)], ['world', cam('wide', ['parker', 'kid'], 'out', 0)]],
  card={'big': 'HALF A BILLION', 'sub': 'PEOPLE HAVE PLAYED IT', 'at': 'half', 'color': 'mint'})
b('payoff', PARKER, "And those fifty-two fundamental errors? Nobody ever fixed them.",
  [c('parker', [-5.0, -3.4], 'facepalm', ['shrug', 'Nobody'], prop='sign:52 ERRORS'), c('tester', [-3.6, -2.6], 'laugh', face=-1)],
  cam('close', 'parker', 'in', 20), [['Nobody', cam('mid', ['parker', 'tester'], 'orbitR', 10)]],
  card={'big': '52 ERRORS', 'sub': 'STILL IN THE BOX', 'at': 'fifty', 'color': 'berry'})
b('payoff', LIZ_HOME_N, "The game is still too long, still complicated, still full of mortgages. And somewhere tonight, a family is still playing it. Probably arguing.",
  [c('kid', [-0.6, -2.8], 'angry', ['point', 'family', 'laugh', 'arguing'], prop='money'), c('friend2', [0.7, -3.7], 'wink', ['slam', 'arguing'], face=-1)],
  cam('mid', ['kid', 'friend2'], 'in', 10), [['family', cam('close', 'kid', 'push', -10)], ['arguing', cam('wide', ['kid', 'friend2'], 'out', 0)]],
  card={'big': 'STILL TOO LONG', 'sub': 'AND STILL LOVED', 'at': 'still', 'color': 'lemon'})
b('outro', LOT, "Follow for more true stories like this.",
  [c('lizzie', [-1.6, 0.0], 'wave'), c('darrow', [0.0, 0.1], 'wave', prop='gamebox'), c('parker', [1.6, 0.2], 'facepalm', face=-1)],
  cam('wide', ['lizzie', 'darrow', 'parker'], 'out', 0))

# living room: TV sits at [0, 1.2] in front of the sofa -> keep the camera off-axis and close
def fixcam(cm):
    if cm['shot'] in ('wide', 'insert', 'establish'): cm['shot'] = 'mid'
    cm['yaw'] = -30 if cm['yaw'] >= 0 else min(cm['yaw'], -25)
for x in B:
    if x['loc']['type'] == 'living':
        fixcam(x['cam'])
        for _, cm in x.get('cams', []): fixcam(cm)
story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'monopoly_52_errors', 'long': True,
  'highlight': ['Monopoly', 'fifty-two', 'errors', 'Lizzie', 'patent', 'no', 'five', 'thousand', 'million', 'millionaire', 'Boardwalk', 'mean', 'royalties', 'fad', 'court', 'wins'],
  'caps': [['fifty-two', '52'], ['nineteen thirty-four', '1934'], ['nineteen-oh-four', '1904'], ['nineteen twenty-nine', '1929'], ['nineteen thirty-five', '1935'],
           ['nineteen thirty-six', '1936'], ['nineteen seventy-three', '1973'], ['five hundred dollars', '$500'], ['four dollars', '$4'], ['five thousand', '5,000'],
           ['twenty thousand', '20,000'], ['nineteen-thirties', '1930s'], ['a hundred years', '100 years'], ['thirty years', '30 years'], ['forty years', '40 years'], ['ten years', '10 years']],
  'cast': CAST,
  'thumb': {'top': 'THEY CALLED IT BROKEN', 'big': '52 ERRORS', 'pill': 'MONOPOLY', 'stamp': 'REJECTED', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'parker', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
CAST.setdefault('tourist', {'preset': 'tourist2', 'shirt': '#2fd6a3'})
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
