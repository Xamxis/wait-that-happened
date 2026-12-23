# Generator for the 2027-01-13 long video (Mars vs Hershey: M&M's were born with Hershey chocolate, 1982 Mars said no to E.T., Hershey said yes -> Reese's Pieces), cine style, landscape.
# python3 stories/2027-01-13_mars_hershey_long_build.py <out.json>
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

MM = 'candies'; RP = 'candies:reese'; BAR = 'candybar'; KISS = 'popcorn'
# ---------------- locations
HTOWN = {'type': 'factory', 'col': '#7a4a2a', 'text': 'CHOCOLATE'}
HTOWN2 = {'type': 'town', 'sign': 'HERSHEY CHOCOLATE', 'golden': True}
OFFICE = {'type': 'startup', 'sign': 'MARS CANDY', 'board': 'MILKY WAY\nSNICKERS'}
OFFICE2 = {'type': 'startup', 'sign': 'MARS CANDY', 'board': 'NEW IDEA:\nMELT-PROOF'}
FARM = {'type': 'park', 'props': [{'type': 'doghouse', 'at': [-3.8, -2.0]}]}
HARBOUR = {'type': 'harbour'}
UKFAC = {'type': 'factory', 'col': '#2f6fd8', 'text': 'MARS BAR'}
SPAIN = {'type': 'desert'}
LAB = {'type': 'lab', 'board': 'SHELL TEST:\nMELT? NO!'}
BOARDH = {'type': 'boardroom', 'sign': 'HERSHEY', 'screen': 'CHOCOLATE\n+ SUGAR'}
NEWARK = {'type': 'factory', 'col': '#e03a3a', 'text': 'M&M'}
CAMP = {'type': 'park', 'props': [{'type': 'tent', 'at': [-3.6, -2.4]}, {'type': 'campfire', 'at': [3.4, -1.6]}]}
SHOP = {'type': 'supermarket', 'sign': 'CANDY SHOP'}
PRINT = {'type': 'factory', 'col': '#f2c230', 'text': 'M ON EVERY ONE'}
FILM = {'type': 'newsroom', 'screen': 'NEW MOVIE\nFRIENDLY ALIEN', 'sign': 'MOVIE STUDIO'}
FILM2 = {'type': 'newsroom', 'screen': 'CANDY?\nM&M? PIECES?', 'sign': 'MOVIE STUDIO'}
MARSB = {'type': 'boardroom', 'sign': 'MARS', 'screen': 'ALIEN + CANDY?\nNO THANKS'}
HERSHEYB = {'type': 'boardroom', 'sign': 'HERSHEY', 'screen': 'REESE\'S PIECES\nIN A MOVIE?'}
HOUSE = {'type': 'living', 'tv': False, 'night': True}
CINEMA = {'type': 'concert', 'screen': 'E.T.\nJUNE 1982'}
LOBBY = {'type': 'supermarket', 'sign': 'MOVIE SNACKS'}
CHARTS = {'type': 'newsroom', 'screen': 'REESE\'S PIECES\nSALES UP!', 'sign': 'CANDY NEWS'}
SHELF = {'type': 'supermarket', 'sign': 'CANDY AISLE'}

SK = {'skin': '#8fd16a', 'hairStyle': 'bald'}
CAST = {
 'milton': {'preset': 'ceo1', 'jacket': '#5a3a24', 'tie': '#e8c070', 'hair': '#d8d4cc', 'mustache': True, 'beard': False},
 'frank': {'preset': 'inventor1', 'hair': '#6b4630', 'mustache': True},
 'forrest': {'preset': 'founder1', 'hair': '#3a2418', 'hairStyle': 'slick', 'shirt': '#2f6fd8', 'glasses': False},
 'bruce': {'preset': 'banker1', 'hair': '#6b4630', 'vest': '#7a2a2a', 'tie': '#ffd23f'},
 'soldier': {'preset': 'guard1', 'jacket': '#5a6b3a', 'hat': {'type': 'helmet', 'color': '#5a6b3a'}},
 'marsboss': {'preset': 'investor2', 'jacket': '#2f6fd8', 'bowtie': '#ff4f7b'},
 'dowd': {'preset': 'lawyer1', 'jacket': '#7a2a2a', 'tie': '#f2c230'},
 'director': {'preset': 'artist1', 'hat': {'type': 'beret', 'color': '#1d1d24'}, 'hair': '#3a2418', 'beard': True},
 'producer': {'preset': 'founder2', 'hair': '#c8c0b0', 'shirt': '#ff8a3d'},
 'kid': {'preset': 'student2', 'shirt': '#e03a3a'},
 'alien': {'preset': 'student1', 'shirt': '#8a5a3c', **SK},
 'reporter': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'clerk': {'preset': 'clerk1'},
 'host': {'preset': 'host2'},
 'gamer': {'preset': 'gamer1', 'shirt': '#6b4de6'},
 'sailor': {'preset': 'captain1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', MARSB, "One candy company said no to E.T. Its rival said yes.",
  [c('marsboss', [-5.0, -3.4], 'smug', ['cross', 'no', 'laugh', 'rival'], prop=MM), c('dowd', [-3.6, -2.6], 'cheer', ['wink', 'yes'], face=-1, prop=RP, enter=[0, -2.0])],
  cam('mid', ['marsboss', 'dowd'], 'in', 20, focus='marsboss'), [['rival', cam('close', 'dowd', 'push', -10)]],
  card={'big': 'NO TO E.T.', 'sub': 'THE CANDY THAT SAID NO', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', CHARTS, "The rival's candy sold like crazy. And here is the funny part. These two companies once made candy together.",
  [c('reporter', [-1.0, 0.2], 'talk', ['present', 'crazy', 'shock', 'together'], prop=RP), c('clerk', [1.6, 0.2], 'cheer', ['dance', 'crazy', 'thumbs', 'together'], face=-1, prop=MM, enter=[6, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['crazy', cam('close', 'reporter', 'push', 0)], ['together', cam('mid', ['reporter', 'clerk'], 'orbitR', 0)]],
  card={'big': 'SALES UP!', 'sub': 'AFTER E.T.', 'at': 'crazy', 'color': 'mint'}, fx='shake')
b('hook', SHOP, "Welcome to the sweet and sticky true story of Mars and Hershey.",
  [c('clerk', [-1.0, 0.4], 'present', ['wave', 'sweet', 'excited', 'Hershey'], prop=BAR), c('kid', [1.6, 0.4], 'excited', ['cheer', 'Hershey'], face=-1, prop=MM, enter=[6, 0.4])],
  cam('mid', 'clerk', 'in', 10), [['sweet', cam('close', 'clerk', 'push', 0)], ['Hershey', cam('wide', ['clerk', 'kid'], 'crane', 0)]],
  card={'big': 'MARS vs HERSHEY', 'sub': 'TWO CANDY GIANTS', 'at': 'Mars', 'color': 'lemon'})

# ================= SETUP: Hershey
b('setup', HTOWN2, "Let's start with the chocolate king. His name is Milton Hershey. He lives in the United States, in Pennsylvania.",
  [c('milton', [-1.0, 0.4], 'wave', ['proud', 'chocolate', 'point', 'Pennsylvania'], prop=BAR, enter=[-6, 0.4])],
  cam('mid', 'milton', 'in', 10), [['Milton', cam('close', 'milton', 'push', 0)], ['Pennsylvania', cam('wide', 'milton', 'crane', 0)]],
  card={'big': 'MILTON HERSHEY', 'sub': 'THE CHOCOLATE KING', 'at': 'Milton', 'color': 'lemon'})
b('setup', HTOWN, "Around nineteen hundred, Milton sells his caramel business for about one million dollars. A huge pile of money back then.",
  [c('milton', [-1.0, 0.4], 'count', ['cheer', 'sells', 'present', 'million'], prop='money'), c('bruce', [1.6, 0.4], 'surprised', ['clap', 'million'], face=-1, enter=[6, 0.4])],
  cam('mid', 'milton', 'in', 10), [['sells', cam('close', 'milton', 'push', 0)], ['million', cam('mid', ['milton', 'bruce'], 'orbitL', 0)]],
  card={'big': '$1 MILLION', 'sub': 'ABOUT 1900', 'at': 'million', 'color': 'mint'}, fx='shake')
b('setup', HTOWN, "Then he does something unusual. He uses the money to make chocolate. Milk chocolate, for everybody, and not too expensive.",
  [c('milton', [-1.0, 0.4], 'present', ['proud', 'chocolate', 'pitch', 'everybody'], prop=BAR), c('clerk', [1.6, 0.4], 'cheer', ['dance', 'everybody'], face=-1, prop=BAR, enter=[6, 0.4])],
  cam('mid', 'milton', 'orbitR', 10), [['chocolate', cam('close', 'milton', 'push', 0)], ['everybody', cam('mid', ['milton', 'clerk'], 'in', 0)]],
  card={'big': 'CHOCOLATE FOR ALL', 'at': 'chocolate', 'color': 'lemon'})
b('setup', HTOWN2, "He even builds a whole town around his factory. It's called Hershey, Pennsylvania. A town that smells like chocolate.",
  [c('milton', [-1.0, 0.4], 'point', ['proud', 'town', 'wave', 'chocolate'], prop='sign:HERSHEY, PA'), c('kid', [1.6, 0.4], 'excited', ['cheer', 'chocolate'], face=-1, prop=BAR, enter=[6, 0.4])],
  cam('wide', ['milton', 'kid'], 'crane', 0), [['town', cam('mid', 'milton', 'in', 10)], ['chocolate', cam('close', 'kid', 'push', -10)]],
  card={'big': 'HERSHEY, PA', 'sub': 'A TOWN OF CHOCOLATE', 'at': 'town', 'color': 'mint'})
b('setup', HTOWN, "In nineteen oh seven comes his little chocolate drops with the pointy tip. He calls them Kisses.",
  [c('milton', [-1.0, 0.4], 'present', ['wink', 'seven', 'point', 'Kisses'], prop='cookie:plate'), c('clerk', [1.6, 0.4], 'wave', ['thumbs', 'Kisses'], face=-1, prop=BAR)],
  cam('mid', 'milton', 'in', 10), [['seven', cam('close', 'milton', 'push', 0)], ['Kisses', cam('mid', ['milton', 'clerk'], 'orbitL', 0)]],
  card={'big': 'KISSES', 'sub': '1907', 'at': 'Kisses', 'color': 'berry'})

b('setup', HTOWN, "Picture the factory. Giant machines stir warm chocolate. Conveyor belts carry thousands of candies. Workers in paper hats check every single one.",
  [c('milton', [-1.0, 0.4], 'point', ['proud', 'Giant', 'present', 'thousands', 'wave', 'check'], prop=BAR), c('clerk', [1.6, 0.4], 'type', ['count', 'thousands', 'thumbs', 'check'], face=-1, prop='paper')],
  cam('wide', ['milton', 'clerk'], 'crane', 0), [['Giant', cam('mid', 'milton', 'in', 10)], ['thousands', cam('mid', 'clerk', 'in', -10)]],
  card={'big': 'THOUSANDS OF CANDIES', 'at': 'thousands', 'color': 'mint'})
b('setup', HTOWN2, "Soon, Hershey is one of the best-known candy names in America. Kids know it. Parents know it. If you want to sell chocolate, you have to beat Milton.",
  [c('milton', [-1.0, 0.4], 'cross', ['smug', 'Kids', 'point', 'beat'], prop=BAR), c('kid', [1.6, 0.4], 'cheer', ['dance', 'beat'], face=-1, prop=BAR, enter=[6, 0.4])],
  cam('mid', 'milton', 'orbitL', 10), [['Kids', cam('close', 'milton', 'push', 0)], ['beat', cam('mid', ['milton', 'kid'], 'in', 0)]],
  card={'big': 'BEAT MILTON?', 'at': 'beat', 'color': 'lemon'})

# ================= SETUP: Mars
b('setup', OFFICE, "Now let's meet the other side. Frank Mars also makes candy. His company is called Mars. Just like his last name.",
  [c('frank', [-1.0, 0.4], 'wave', ['proud', 'candy', 'point', 'name'], prop=BAR, enter=[-6, 0.4]), c('clerk', [1.6, 0.4], 'wave', ['thumbs', 'name'], face=-1, prop='paper')],
  cam('mid', 'frank', 'in', 10), [['Frank', cam('close', 'frank', 'push', 0)], ['name', cam('mid', ['frank', 'clerk'], 'orbitR', 0)]],
  card={'big': 'FRANK MARS', 'sub': 'CANDY MAKER', 'at': 'Frank', 'color': 'lemon'})
b('setup', OFFICE, "In nineteen twenty-three, the Mars company launches a candy bar called Milky Way. Chocolate outside, soft and fluffy stuff inside.",
  [c('frank', [-1.0, 0.4], 'present', ['cheer', 'Milky', 'point', 'inside'], prop=BAR), c('clerk', [1.6, 0.4], 'cheer', ['dance', 'inside'], face=-1, prop=BAR)],
  cam('mid', 'frank', 'in', 10), [['Milky', cam('close', 'frank', 'push', 0)], ['inside', cam('mid', ['frank', 'clerk'], 'orbitL', 0)]],
  card={'big': 'MILKY WAY', 'sub': '1923', 'at': 'Milky', 'color': 'mint'})
b('setup', FARM, "And in nineteen thirty comes the Snickers bar. Fun fact: it is named after the family's favorite horse.",
  [c('frank', [-1.4, 0.6], 'present', ['proud', 'Snickers', 'point', 'horse'], prop=BAR), c('kid', [1.6, 0.6], 'laugh', ['cheer', 'horse'], face=-1, prop='sign:SNICKERS')],
  cam('wide', ['frank', 'kid'], 'crane', 0), [['Snickers', cam('mid', 'frank', 'in', 10)], ['horse', cam('mid', 'kid', 'in', -10)]],
  card={'big': 'NAMED AFTER A HORSE', 'sub': 'SNICKERS, 1930', 'at': 'horse', 'color': 'lemon'}, fx='shake')
b('setup', OFFICE, "Frank loves trying new recipes. A bar with nuts. A bar with caramel. A bar with fluffy stuff in the middle. Some become hits. Some go straight in the trash.",
  [c('frank', [-1.0, 0.4], 'think', ['present', 'nuts', 'point', 'caramel', 'shrug', 'trash'], prop=BAR), c('clerk', [1.6, 0.4], 'type', ['laugh', 'caramel', 'wave', 'trash'], face=-1, prop='paper')],
  cam('mid', ['frank', 'clerk'], 'in', 10), [['nuts', cam('close', 'frank', 'push', 0)], ['trash', cam('mid', ['frank', 'clerk'], 'orbitR', 0)]],
  card={'big': 'HIT OR TRASH?', 'at': 'trash', 'color': 'berry'})
b('setup', OFFICE2, "Frank has a son, Forrest. A clever young man who studied engineering. He joins his father's company, full of big ideas.",
  [c('forrest', [-1.0, 0.4], 'pitch', ['excited', 'clever', 'present', 'ideas'], prop='paper', enter=[-6, 0.4]), c('frank', [1.6, 0.4], 'cross', ['think', 'ideas'], face=-1, prop=BAR)],
  cam('mid', 'forrest', 'in', 10), [['Forrest', cam('close', 'forrest', 'push', 0)], ['ideas', cam('mid', ['forrest', 'frank'], 'orbitR', 0)]],
  card={'big': 'FORREST MARS', 'sub': 'THE SON WITH IDEAS', 'at': 'Forrest', 'color': 'mint'})
b('setup', OFFICE2, "But father and son don't agree. Forrest wants to take the candy business to other countries. His father says no.",
  [c('forrest', [-1.0, 0.4], 'angry', ['point', 'countries', 'slam', 'no'], prop='paper'), c('frank', [1.6, 0.4], 'cross', ['angry', 'says', 'shrug', 'no'], face=-1)],
  cam('mid', ['forrest', 'frank'], 'in', 10), [['countries', cam('close', 'forrest', 'push', 0)], ['no', cam('close', 'frank', 'push', -10)]],
  card={'big': 'FATHER vs SON', 'at': 'agree', 'color': 'berry'}, fx='shake')
b('setup', OFFICE2, "After a big quarrel, Forrest gets a payout and leaves. He sails off to Europe to try it on his own.",
  [c('forrest', [-1.0, 0.4], 'sad', ['count', 'payout', 'wave', 'sails'], prop='money', move=[['sails', [-5.0, 0.4]]]), c('frank', [1.6, 0.4], 'facepalm', ['sad', 'sails'], face=-1)],
  cam('mid', ['forrest', 'frank'], 'in', 10), [['payout', cam('close', 'forrest', 'push', 0)], ['sails', cam('wide', ['forrest', 'frank'], 'out', 0)]],
  card={'big': 'LEFT FOR EUROPE', 'at': 'Europe', 'color': 'lemon'})
b('setup', HARBOUR, "In Europe he learns from candy makers in Switzerland. Then he moves to England and starts his own company.",
  [c('forrest', [-1.2, 0.4], 'wave', ['present', 'Switzerland', 'point', 'England'], prop='briefcase', enter=[-6, 0.4]), c('sailor', [1.6, 0.4], 'wave', ['point', 'England'], face=-1)],
  cam('wide', ['forrest', 'sailor'], 'crane', 0), [['Switzerland', cam('mid', 'forrest', 'in', 10)], ['England', cam('wide', ['forrest', 'sailor'], 'orbitL', 0)]],
  card={'big': 'NEW COMPANY IN ENGLAND', 'at': 'England', 'color': 'mint'})
b('setup', HARBOUR, "Swiss chocolate is world famous. Forrest takes notes on everything: how to mix it, how to melt it, how to wrap it. A secret recipe book, written in his head.",
  [c('forrest', [-1.2, 0.4], 'write', ['think', 'notes', 'present', 'melt', 'cheer', 'wrap'], prop='paper'), c('sailor', [1.6, 0.4], 'wave', ['laugh', 'wrap'], face=-1)],
  cam('mid', 'forrest', 'in', 10), [['notes', cam('close', 'forrest', 'push', 0)], ['wrap', cam('mid', ['forrest', 'sailor'], 'orbitL', 0)]],
  card={'big': 'LEARNING THE TRICKS', 'at': 'notes', 'color': 'mint'})
b('setup', UKFAC, "There he makes a new chocolate bar. He simply calls it the Mars bar. A few years later he adds little chocolate balls called Maltesers.",
  [c('forrest', [-1.0, 0.4], 'present', ['proud', 'Mars', 'cheer', 'Maltesers'], prop=BAR), c('clerk', [1.6, 0.4], 'cheer', ['dance', 'Maltesers'], face=-1, prop=MM)],
  cam('mid', 'forrest', 'in', 10), [['Mars', cam('close', 'forrest', 'push', 0)], ['Maltesers', cam('mid', ['forrest', 'clerk'], 'orbitR', 0)]],
  card={'big': 'MARS BAR + MALTESERS', 'sub': '1930s ENGLAND', 'at': 'Mars', 'color': 'lemon'})

# ================= MOCK: the idea (melt-proof candy) and the deal
b('mock', SPAIN, "Then comes Forrest's big idea. Legend says he saw soldiers in Spain munching little chocolate bits inside a hard candy shell.",
  [c('forrest', [-1.2, 0.4], 'shock', ['point', 'saw', 'excited', 'shell'], prop=MM, enter=[-6, 0.4]), c('soldier', [1.6, 0.4], 'cheer', ['present', 'munching', 'thumbs', 'shell'], face=-1, prop=MM)],
  cam('mid', ['forrest', 'soldier'], 'in', 10), [['saw', cam('close', 'forrest', 'push', 0)], ['shell', cam('close', 'soldier', 'push', -10)]],
  card={'big': 'CHOCOLATE IN A SHELL', 'at': 'chocolate', 'color': 'lemon'})
b('mock', SPAIN, "And the shell is the clever part. In the hot sun, normal chocolate melts into a mess. But this chocolate stays in its shell.",
  [c('soldier', [1.6, 0.4], 'present', ['shock', 'melts', 'cheer', 'shell'], face=-1, prop=MM), c('forrest', [-1.2, 0.4], 'think', ['point', 'melts', 'excited', 'shell'], prop=BAR)],
  cam('wide', ['forrest', 'soldier'], 'orbitL', 0), [['melts', cam('close', 'forrest', 'push', 0)], ['shell', cam('close', 'soldier', 'push', -10)]],
  card={'big': 'NO MELTING!', 'at': 'melts', 'color': 'berry'}, fx='shake')
b('mock', LAB, "Back in the United States, Forrest tries to copy it. Test after test. Round candies. A little hard coat. No mess on the fingers.",
  [c('forrest', [-1.2, 0.2], 'think', ['write', 'Test', 'present', 'coat'], prop=MM), c('bruce', [1.4, 0.2], 'confused', ['laugh', 'coat'], face=-1, prop='paper')],
  cam('mid', ['forrest', 'bruce'], 'in', 10), [['Test', cam('close', 'forrest', 'push', 0)], ['coat', cam('mid', ['forrest', 'bruce'], 'orbitR', 0)]],
  card={'big': 'TESTS, TESTS, TESTS', 'at': 'Test', 'color': 'lemon'})
b('mock', OFFICE2, "Think about a chocolate bar in your pocket on a hot day. By lunchtime, it's a brown puddle. A candy that stays solid would be a dream.",
  [c('forrest', [-1.0, 0.4], 'present', ['think', 'pocket', 'shock', 'puddle', 'cheer', 'dream'], prop=BAR), c('clerk', [1.6, 0.4], 'disgust', ['sad', 'puddle', 'excited', 'dream'], face=-1, prop='paper')],
  cam('mid', ['forrest', 'clerk'], 'in', 10), [['pocket', cam('close', 'forrest', 'push', 0)], ['puddle', cam('close', 'clerk', 'push', -10)]],
  card={'big': 'POCKET PUDDLE', 'at': 'puddle', 'color': 'berry'})
b('mock', OFFICE2, "But there is a problem. It's about nineteen forty, and the world is in a big mess. Sugar and chocolate are getting hard to buy.",
  [c('forrest', [-1.0, 0.4], 'scared', ['nervous', 'problem', 'count', 'buy'], prop='money'), c('clerk', [1.6, 0.4], 'shrug', ['sad', 'buy'], face=-1, prop='sign:NO SUGAR')],
  cam('mid', ['forrest', 'clerk'], 'in', 10), [['problem', cam('close', 'forrest', 'push', 0)], ['buy', cam('close', 'clerk', 'push', -10)]],
  card={'big': 'NOT ENOUGH SUGAR', 'sub': 'AND NOT ENOUGH CHOCOLATE', 'at': 'Sugar', 'color': 'berry'})
b('mock', OFFICE2, "Forrest needs a partner who can get plenty of chocolate. And who is the biggest chocolate maker in the country? Hershey.",
  [c('forrest', [-1.0, 0.4], 'think', ['point', 'partner', 'excited', 'Hershey'], prop='paper'), c('bruce', [1.6, 0.4], 'wave', ['cheer', 'Hershey'], face=-1, prop=BAR, enter=[6, 0.4])],
  cam('mid', 'forrest', 'in', 10), [['partner', cam('close', 'forrest', 'push', 0)], ['Hershey', cam('mid', ['forrest', 'bruce'], 'orbitL', 0)]],
  card={'big': 'HERSHEY', 'sub': 'BIGGEST CHOCOLATE MAKER', 'at': 'Hershey', 'color': 'lemon'})
b('mock', BOARDH, "So he looks for a way in. And finds one. A young man named Bruce Murrie, whose father runs Hershey.",
  [c('bruce', [-5.0, -3.4], 'wave', ['proud', 'Bruce', 'point', 'runs'], prop=BAR), c('forrest', [-3.6, -2.6], 'wave', ['wink', 'finds'], face=-1, prop='briefcase', enter=[0, -2.0])],
  cam('mid', ['bruce', 'forrest'], 'in', 20), [['Bruce', cam('close', 'bruce', 'push', 15)], ['runs', cam('mid', ['bruce', 'forrest'], 'orbitR', 15)]],
  card={'big': 'BRUCE MURRIE', 'sub': 'SON OF A HERSHEY BOSS', 'at': 'Bruce', 'color': 'mint'})
b('mock', BOARDH, "Why would Bruce help? A slice of a brand-new candy sounds like a good deal. And Bruce can open doors at Hershey that stay shut for everybody else.",
  [c('bruce', [-5.0, -3.4], 'think', ['nervous', 'slice', 'smug', 'doors', 'cheer', 'else'], prop='contract'), c('forrest', [-3.6, -2.6], 'wink', ['point', 'slice', 'excited', 'doors'], face=-1, prop=MM)],
  cam('mid', ['bruce', 'forrest'], 'in', 20), [['slice', cam('close', 'bruce', 'push', 15)], ['doors', cam('close', 'forrest', 'push', -10)]],
  card={'big': 'A GOOD DEAL', 'at': 'deal', 'color': 'lemon'})
b('mock', BOARDH, "Forrest makes an offer. I'll make the candy, and I'll own most of it. You get a small slice. And your family's factory gives us the chocolate and sugar.",
  [c('forrest', [-3.6, -2.6], 'pitch', ['present', 'offer', 'point', 'slice', 'cheer', 'sugar'], face=-1, prop=MM), c('bruce', [-5.0, -3.4], 'think', ['nervous', 'offer', 'cross', 'slice', 'surprised', 'sugar'], prop='contract')],
  cam('mid', ['bruce', 'forrest'], 'orbitL', 20), [['offer', cam('close', 'forrest', 'push', -10)], ['slice', cam('close', 'bruce', 'push', 15)]],
  card={'big': '80 / 20', 'sub': 'MARS 80 · MURRIE 20', 'at': 'slice', 'color': 'lemon'})
b('mock', BOARDH, "Bruce says yes. Forrest gets his chocolate. And the new candy gets a name made from both of them. Mars and Murrie. M and M.",
  [c('bruce', [-5.0, -3.4], 'write', ['cheer', 'yes', 'present', 'Murrie', 'cheer', 'M'], prop='contract'), c('forrest', [-3.6, -2.6], 'cheer', ['dance', 'chocolate', 'point', 'both', 'clap', 'M'], face=-1, prop=MM)],
  cam('mid', ['bruce', 'forrest'], 'in', 20), [['yes', cam('close', 'bruce', 'push', 15)], ['Mars', cam('wide', ['bruce', 'forrest'], 'crane', 15)]],
  card={'big': 'M&M', 'sub': 'MARS + MURRIE', 'at': 'Mars', 'color': 'berry'}, fx='shake')
b('mock', BOARDH, "Yes, you heard that right. The very first M&M's were made with chocolate from Hershey, the rival that Mars would one day battle.",
  [c('bruce', [-5.0, -3.4], 'present', ['proud', 'Hershey', 'wink', 'battle'], prop=BAR), c('forrest', [-3.6, -2.6], 'smug', ['laugh', 'rival', 'point', 'battle'], face=-1, prop=MM)],
  cam('mid', ['bruce', 'forrest'], 'orbitR', 20), [['Hershey', cam('close', 'bruce', 'push', 15)], ['battle', cam('close', 'forrest', 'push', -10)]],
  card={'big': 'HERSHEY INSIDE', 'sub': 'THE FIRST M&M\'S', 'at': 'Hershey', 'color': 'mint'})

# ================= ESC1: M&M's take off
b('esc1', NEWARK, "In March nineteen forty-one, Forrest gets his patent, his official papers, for the candy. The first factory opens in Newark, New Jersey.",
  [c('forrest', [-1.0, 0.4], 'present', ['proud', 'March', 'write', 'Newark'], prop='contract'), c('bruce', [1.6, 0.4], 'clap', ['cheer', 'Newark'], face=-1, prop=MM)],
  cam('mid', 'forrest', 'in', 10), [['patent', cam('close', 'forrest', 'push', 0)], ['Newark', cam('wide', ['forrest', 'bruce'], 'crane', 0)]],
  card={'big': 'PATENT 1941', 'sub': 'NEWARK, NEW JERSEY', 'at': 'March', 'color': 'lemon'}, level=1)
b('esc1', NEWARK, "Rationing means the government limits how much sugar and chocolate a business can buy. So having a partner like Hershey is like holding a golden ticket.",
  [c('forrest', [-1.0, 0.4], 'present', ['proud', 'limits', 'point', 'partner', 'cheer', 'ticket'], prop='sign:GOLDEN TICKET'), c('bruce', [1.6, 0.4], 'wink', ['thumbs', 'ticket'], face=-1, prop=BAR)],
  cam('mid', ['forrest', 'bruce'], 'in', 10), [['limits', cam('close', 'forrest', 'push', 0)], ['ticket', cam('mid', ['forrest', 'bruce'], 'orbitR', 0)]],
  card={'big': 'RATIONING', 'sub': 'LIMITS ON SUGAR + CHOCOLATE', 'at': 'Rationing', 'color': 'mint'}, level=1)
b('esc1', CAMP, "Soon the soldiers of the United States get M&M's in their packs. Easy to carry. Chocolate that doesn't melt on the way.",
  [c('soldier', [-1.2, 0.4], 'cheer', ['present', 'packs', 'thumbs', 'melt'], prop=MM), c('clerk', [1.6, 0.4], 'excited', ['wave', 'melt'], face=-1, prop=MM)],
  cam('mid', ['soldier', 'clerk'], 'in', 10), [['packs', cam('close', 'soldier', 'push', 0)], ['melt', cam('mid', ['soldier', 'clerk'], 'orbitL', 0)]],
  card={'big': 'IN EVERY PACK', 'at': 'packs', 'color': 'mint'}, level=1)
b('esc1', HTOWN, "Hershey also helps the soldiers. It makes special chocolate bars for them. Billions of bars, by some counts. The two companies are almost teammates.",
  [c('milton', [-1.0, 0.4], 'present', ['proud', 'special', 'count', 'teammates'], prop=BAR), c('soldier', [1.6, 0.4], 'cheer', ['thumbs', 'teammates'], face=-1, prop=BAR)],
  cam('mid', ['milton', 'soldier'], 'in', 10), [['special', cam('close', 'milton', 'push', 0)], ['teammates', cam('mid', ['milton', 'soldier'], 'orbitR', 0)]],
  card={'big': 'BILLIONS OF BARS', 'at': 'Billions', 'color': 'lemon'}, level=1)
b('esc1', OFFICE, "But when the rationing ends, Forrest wants the whole candy for himself. So he buys Bruce's twenty percent. Now M&M's belongs to Mars alone.",
  [c('forrest', [-1.0, 0.4], 'smug', ['count', 'rationing', 'present', 'percent', 'cheer', 'alone'], prop='money'), c('bruce', [1.6, 0.4], 'sad', ['shrug', 'percent', 'wave', 'alone'], face=-1, prop='cheque:20%')],
  cam('mid', ['forrest', 'bruce'], 'in', 10), [['buys', cam('close', 'forrest', 'push', 0)], ['alone', cam('close', 'bruce', 'push', -10)]],
  card={'big': 'MARS BUYS IT ALL', 'sub': 'MURRIE\'S 20% GONE', 'at': 'buys', 'color': 'berry'}, level=1)
b('esc1', OFFICE, "Forrest does very well. When he dies in nineteen ninety-nine, at the age of ninety-five, a magazine says he was worth about four billion dollars.",
  [c('forrest', [-1.0, 0.4], 'proud', ['count', 'well', 'present', 'ninety', 'cheer', 'billion'], prop='money'), c('clerk', [1.6, 0.4], 'shock', ['surprised', 'billion'], face=-1, prop='paper')],
  cam('mid', ['forrest', 'clerk'], 'in', 10), [['well', cam('close', 'forrest', 'push', 0)], ['billion', cam('mid', ['forrest', 'clerk'], 'orbitL', 0)]],
  card={'big': '~$4 BILLION', 'sub': 'FORBES, 1999', 'at': 'billion', 'color': 'mint'}, fx='shake', level=1)
b('esc1', PRINT, "In nineteen fifty, the company prints a little M on every candy, so nobody can mix them up. Four years later come the peanut ones.",
  [c('forrest', [-1.0, 0.4], 'present', ['proud', 'prints', 'point', 'peanut'], prop=MM), c('clerk', [1.6, 0.4], 'cheer', ['thumbs', 'peanut'], face=-1, prop=MM)],
  cam('mid', 'forrest', 'in', 10), [['prints', cam('close', 'forrest', 'push', 0)], ['peanut', cam('mid', ['forrest', 'clerk'], 'orbitL', 0)]],
  card={'big': '1950: THE "M"', 'sub': '1954: PEANUT M&M\'S', 'at': 'fifty', 'color': 'lemon'}, level=1)
b('esc1', SHOP, "By nineteen fifty-eight, Americans are eating more than a million pounds of M&M's every week. About the weight of a hundred and fifty elephants.",
  [c('clerk', [-1.0, 0.4], 'count', ['present', 'million', 'shock', 'elephants'], prop=MM), c('kid', [1.6, 0.4], 'cheer', ['dance', 'elephants'], face=-1, prop=MM, enter=[6, 0.4])],
  cam('mid', 'clerk', 'in', 10), [['million', cam('close', 'clerk', 'push', 0)], ['elephants', cam('wide', ['clerk', 'kid'], 'crane', 0)]],
  card={'big': '1 MILLION POUNDS', 'sub': 'EVERY WEEK', 'at': 'million', 'color': 'mint'}, fx='shake', level=1)
b('esc1', HTOWN, "Meanwhile Hershey keeps selling its own bars and Kisses. Two giants of candy, both rich, both proud, side by side.",
  [c('milton', [-1.0, 0.4], 'proud', ['present', 'bars', 'cross', 'proud'], prop=BAR), c('forrest', [1.6, 0.4], 'smug', ['cross', 'giants', 'point', 'side'], face=-1, prop=MM)],
  cam('mid', ['milton', 'forrest'], 'orbitR', 0), [['bars', cam('mid', 'milton', 'in', 10)], ['giants', cam('mid', 'forrest', 'in', -10)]],
  card={'big': 'TWO GIANTS', 'at': 'giants', 'color': 'lemon'}, level=1)

# ================= ESC2: E.T. 1982
b('esc2', FILM, "Now jump forward to nineteen eighty-two. A film crew is making a movie about a boy and a friendly alien. It's called E.T.",
  [c('director', [-1.2, 0.2], 'point', ['pitch', 'crew', 'present', 'alien'], prop='clapper', enter=[-6, 0.2]), c('producer', [1.6, 0.2], 'wave', ['excited', 'alien'], face=-1, prop='paper')],
  cam('mid', ['director', 'producer'], 'in', 10), [['crew', cam('close', 'director', 'push', 0)], ['alien', cam('mid', ['director', 'producer'], 'orbitR', 0)]],
  card={'big': 'E.T.', 'sub': 'JUNE 1982', 'at': 'E.T.', 'color': 'mint'}, level=2)
b('esc2', FILM, "The director is Steven Spielberg. The producer is Kathleen Kennedy. They want the film to feel real: a kid's house, a kid's snacks, a kid's problems. Real candy for real life.",
  [c('director', [-1.2, 0.2], 'point', ['pitch', 'Spielberg', 'wave', 'producer', 'present', 'snacks'], prop='clapper'), c('producer', [1.6, 0.2], 'wave', ['proud', 'Kennedy', 'cheer', 'snacks'], face=-1, prop=MM)],
  cam('mid', ['director', 'producer'], 'in', 10), [['Spielberg', cam('close', 'director', 'push', 0)], ['producer', cam('close', 'producer', 'push', -10)]],
  card={'big': 'SPIELBERG + KENNEDY', 'sub': 'DIRECTOR + PRODUCER', 'at': 'Spielberg', 'color': 'mint'}, level=2)
b('esc2', HOUSE, "In one scene, the boy wants to make friends with the shy alien. So he leaves a trail of candy. The alien follows it, nibbling along.",
  [c('kid', [-1.0, -3.2], 'point', ['think', 'friends', 'present', 'trail'], prop=MM), c('alien', [1.0, -3.7], 'confused', ['excited', 'trail', 'dance', 'nibbling'], face=-1, prop=RP)],
  cam('mid', ['kid', 'alien'], 'in', -30), [['friends', cam('close', 'alien', 'push', -30)], ['trail', cam('mid', ['kid', 'alien'], 'orbitL', -30)]],
  card={'big': 'A TRAIL OF CANDY', 'at': 'trail', 'color': 'lemon'}, level=2)
b('esc2', FILM2, "In movies, there's a trick called product placement. A brand shows up on screen on purpose. A hero drinks a certain soda. Millions of people see it. Companies love that.",
  [c('producer', [-1.0, 0.2], 'present', ['pitch', 'trick', 'point', 'soda', 'cheer', 'love'], prop=MM), c('director', [1.6, 0.2], 'cheer', ['clap', 'Millions', 'thumbs', 'love'], face=-1, prop='coffee')],
  cam('mid', ['producer', 'director'], 'in', 10), [['trick', cam('close', 'producer', 'push', 0)], ['Millions', cam('close', 'director', 'push', -10)]],
  card={'big': 'PRODUCT PLACEMENT', 'sub': 'A BRAND ON SCREEN, ON PURPOSE', 'at': 'product', 'color': 'lemon'}, level=2)
b('esc2', FILM2, "Which candy? The script says M&M's. Bright, colorful, perfect for the screen. So the producers ask Mars for permission.",
  [c('producer', [-1.0, 0.2], 'present', ['pitch', 'script', 'point', 'ask'], prop=MM), c('director', [1.6, 0.2], 'cross', ['think', 'ask'], face=-1, prop='paper')],
  cam('mid', ['producer', 'director'], 'in', 10), [['script', cam('close', 'producer', 'push', 0)], ['ask', cam('mid', ['producer', 'director'], 'orbitR', 0)]],
  card={'big': 'ASKING MARS', 'sub': 'MAY WE USE M&M\'S?', 'at': 'ask', 'color': 'mint'}, level=2)
b('esc2', MARSB, "Here comes the big moment. Mars looks at the idea. A candy next to an alien? A movie nobody has seen yet? That sounds risky.",
  [c('marsboss', [-5.0, -3.4], 'smug', ['think', 'alien', 'cross', 'risky'], prop=MM), c('producer', [-3.6, -2.6], 'pitch', ['present', 'Mars', 'nervous', 'risky'], face=-1, prop='paper', enter=[0, -2.0])],
  cam('mid', ['marsboss', 'producer'], 'in', 20), [['alien', cam('close', 'marsboss', 'push', 15)], ['risky', cam('close', 'producer', 'push', -10)]],
  card={'big': 'CANDY + ALIEN?', 'sub': 'SOUNDS RISKY', 'at': 'alien', 'color': 'berry'}, level=2)
b('esc2', MARSB, "According to reports, Mars wants to read the script first. The filmmakers keep their story secret. In the end, Mars doesn't say yes.",
  [c('marsboss', [-5.0, -3.4], 'cross', ['shrug', 'script', 'laugh', 'yes'], prop=MM), c('producer', [-3.6, -2.6], 'sad', ['facepalm', 'secret', 'shock', 'yes'], face=-1, prop='paper')],
  cam('mid', ['marsboss', 'producer'], 'orbitL', 20), [['script', cam('close', 'marsboss', 'push', 15)], ['yes', cam('close', 'producer', 'push', -10)]],
  card={'big': 'MARS SAYS NO', 'at': 'yes', 'color': 'berry'}, fx='shake', level=2)
b('esc2', MARSB, "Why exactly did Mars say no? Stories differ. One says Mars worried the alien might scare kids off its candy. Another says it feared for its good name if the movie flopped.",
  [c('marsboss', [-5.0, -3.4], 'think', ['shrug', 'differ', 'scared', 'nervous', 'facepalm', 'flopped'], prop=MM), c('producer', [-3.6, -2.6], 'confused', ['shrug', 'Stories', 'think', 'flopped'], face=-1, prop='paper')],
  cam('mid', ['marsboss', 'producer'], 'in', 20), [['differ', cam('close', 'marsboss', 'push', 15)], ['flopped', cam('close', 'producer', 'push', -10)]],
  card={'big': 'WHY NO?', 'sub': 'THE STORIES DIFFER', 'at': 'differ', 'color': 'mint'}, level=2)
b('esc2', MARSB, "Imagine that meeting. A candy next to an alien? Who would want to watch that? It sounded silly then. It sounds a lot sillier now.",
  [c('marsboss', [-5.0, -3.4], 'laugh', ['smug', 'Imagine', 'cross', 'silly', 'sad', 'sillier'], prop=MM), c('forrest', [-3.6, -2.6], 'laugh', ['cheer', 'alien', 'shrug', 'sillier'], face=-1, prop='paper', enter=[0, -2.0])],
  cam('mid', ['marsboss', 'forrest'], 'orbitR', 20), [['Imagine', cam('close', 'marsboss', 'push', 15)], ['silly', cam('close', 'forrest', 'push', -10)]],
  card={'big': 'WHO WATCHES THAT?', 'at': 'Imagine', 'color': 'lemon'}, level=2)
b('esc2', FILM2, "So the filmmakers need a plan B. Another candy. One that won't make a fuss about aliens. Who has one?",
  [c('director', [-1.2, 0.2], 'think', ['point', 'plan', 'shrug', 'aliens', 'surprised', 'one'], prop='clapper'), c('producer', [1.6, 0.2], 'confused', ['think', 'Another', 'wink', 'one'], face=-1, prop=RP)],
  cam('mid', ['director', 'producer'], 'in', 10), [['plan', cam('close', 'director', 'push', 0)], ['one', cam('close', 'producer', 'push', -10)]],
  card={'big': 'PLAN B', 'at': 'plan', 'color': 'lemon'}, level=2)
b('esc2', HERSHEYB, "Hershey does. A small candy called Reese's Pieces. Peanut butter inside, a crunchy shell outside. Orange, yellow and brown.",
  [c('dowd', [-5.0, -3.4], 'present', ['proud', 'Reese', 'wave', 'brown'], prop=RP), c('producer', [-3.6, -2.6], 'excited', ['surprised', 'Pieces'], face=-1, prop='paper', enter=[0, -2.0])],
  cam('mid', ['dowd', 'producer'], 'in', 20), [['Reese', cam('close', 'dowd', 'push', 15)], ['brown', cam('mid', ['dowd', 'producer'], 'orbitR', 15)]],
  card={'big': 'REESE\'S PIECES', 'sub': 'PEANUT BUTTER CANDY', 'at': 'Reese', 'color': 'lemon'}, level=2)
b('esc2', HERSHEYB, "The candy came out in nineteen seventy-eight, but not many people bought it. Now it has a shot at a spot in a big movie.",
  [c('dowd', [-5.0, -3.4], 'sad', ['shrug', 'seventy', 'think', 'movie'], prop=RP), c('producer', [-3.6, -2.6], 'present', ['pitch', 'shot', 'point', 'movie'], face=-1, prop='sign:E.T.')],
  cam('mid', ['dowd', 'producer'], 'orbitL', 20), [['seventy', cam('close', 'dowd', 'push', 15)], ['shot', cam('close', 'producer', 'push', -10)]],
  card={'big': 'SALES: SO-SO', 'sub': 'UNTIL THE MOVIE', 'at': 'seventy', 'color': 'mint'}, level=2)
b('esc2', HERSHEYB, "A Hershey boss, Jack Dowd, isn't sure. Then he sees pictures from the film. And he is in. Hershey pays about a million dollars for a big candy promotion.",
  [c('dowd', [-5.0, -3.4], 'confused', ['think', 'pictures', 'cheer', 'million'], prop='paper'), c('producer', [-3.6, -2.6], 'clap', ['cheer', 'million'], face=-1, prop='cheque:$1 MILLION')],
  cam('mid', ['dowd', 'producer'], 'in', 20), [['pictures', cam('close', 'dowd', 'push', 15)], ['million', cam('wide', ['dowd', 'producer'], 'crane', 15)]],
  card={'big': 'HERSHEY SAYS YES', 'sub': 'ABOUT $1 MILLION PROMO', 'at': 'million', 'color': 'mint'}, fx='shake', level=2)
b('esc2', HERSHEYB, "The deal is bigger than one scene. There are T-shirts, posters and ads tied to the film. Reese's Pieces will be everywhere this summer.",
  [c('dowd', [-5.0, -3.4], 'present', ['proud', 'bigger', 'point', 'posters', 'cheer', 'everywhere'], prop='sign:E.T. + REESE\'S'), c('producer', [-3.6, -2.6], 'thumbs', ['clap', 'everywhere'], face=-1, prop='paper')],
  cam('mid', ['dowd', 'producer'], 'in', 20), [['bigger', cam('close', 'dowd', 'push', 15)], ['everywhere', cam('wide', ['dowd', 'producer'], 'crane', 15)]],
  card={'big': 'POSTERS + SHIRTS', 'at': 'posters', 'color': 'mint'}, level=2)
b('esc2', HOUSE, "So in the movie the boy leaves a trail of Reese's Pieces. Orange, yellow and brown candy, rolling across the screen.",
  [c('kid', [-1.0, -3.2], 'point', ['excited', 'trail', 'present', 'rolling'], prop=RP), c('alien', [1.0, -3.7], 'excited', ['dance', 'Pieces', 'wave', 'rolling'], face=-1, prop=RP)],
  cam('mid', ['kid', 'alien'], 'in', -30), [['trail', cam('close', 'kid', 'push', -30)], ['rolling', cam('close', 'alien', 'push', -30)]],
  card={'big': 'REESE\'S PIECES', 'sub': 'ON THE BIG SCREEN', 'at': 'Reese', 'color': 'lemon'}, level=2)

# ================= ESC3: the movie hits
b('esc3', CINEMA, "In June nineteen eighty-two, E.T. hits the cinemas. And people love it. Kids laugh, grown-ups cry, everybody wants to go again.",
  [c('host', [-2.4, 0.6], 'present', ['wave', 'cinemas', 'cheer', 'again'], prop='mic'), c('gamer', [2.6, 0.6], 'cheer', ['laugh', 'cry', 'dance', 'again'], face=-1, prop=KISS)],
  cam('wide', ['host', 'gamer'], 'crane', 0), [['cinemas', cam('full', ['host', 'gamer'], 'in', 10)], ['again', cam('mid', 'gamer', 'in', -10)]],
  card={'big': 'E.T. IS A HIT', 'at': 'hits', 'color': 'mint'}, fx='shake', level=3)
b('esc3', CINEMA, "Lines wind around the block. Parents say: one more time, please. And every kid walking out of the theater has one thought. Candy. Orange and yellow and brown.",
  [c('gamer', [2.6, 0.6], 'cheer', ['dance', 'Lines', 'excited', 'candy'], face=-1, prop=RP), c('host', [-2.4, 0.6], 'present', ['wave', 'please', 'point', 'brown'], prop='sign:SOLD OUT')],
  cam('wide', ['host', 'gamer'], 'orbitL', 0), [['Lines', cam('mid', 'gamer', 'in', -10)], ['candy', cam('mid', 'host', 'in', 10)]],
  card={'big': 'SOLD OUT', 'at': 'Lines', 'color': 'berry'}, fx='shake', level=3)
b('esc3', LOBBY, "And then everybody wants the candy from the movie. For the first time, movie theaters start selling Reese's Pieces.",
  [c('clerk', [-1.0, 0.4], 'present', ['cheer', 'candy', 'point', 'selling'], prop=RP), c('kid', [1.6, 0.4], 'excited', ['dance', 'selling'], face=-1, prop=RP, enter=[6, 0.4])],
  cam('mid', 'clerk', 'in', 10), [['candy', cam('close', 'clerk', 'push', 0)], ['selling', cam('mid', ['clerk', 'kid'], 'orbitR', 0)]],
  card={'big': 'IN THEATERS NOW', 'at': 'first', 'color': 'lemon'}, level=3)
b('esc3', SHELF, "Stores can hardly keep the shelves full. Reese's Pieces fly out of the aisles faster than the staff can restock them.",
  [c('clerk', [-1.0, 0.4], 'shock', ['scared', 'shelves', 'run', 'restock'], prop='cardboardBox', move=[['restock', [-3.0, 0.4]]]), c('kid', [1.6, 0.4], 'cheer', ['dance', 'fly', 'excited', 'restock'], face=-1, prop=RP)],
  cam('wide', ['clerk', 'kid'], 'orbitL', 0), [['shelves', cam('mid', 'clerk', 'in', 10)], ['restock', cam('mid', 'kid', 'in', -10)]],
  card={'big': 'SHELVES EMPTY', 'at': 'shelves', 'color': 'berry'}, fx='shake', level=3)
b('esc3', CHARTS, "Within a couple of weeks, sales jump. One magazine says they tripled. Other reports say up by sixty-five percent. Either way, a giant leap.",
  [c('reporter', [-1.0, 0.2], 'talk', ['present', 'weeks', 'excited', 'tripled', 'point', 'percent'], prop=RP), c('dowd', [1.6, 0.2], 'cheer', ['dance', 'Either', 'clap', 'leap'], face=-1, prop=RP, enter=[6, 0.2])],
  cam('mid', 'reporter', 'in', 10), [['jump', cam('close', 'reporter', 'push', 0)], ['Either', cam('mid', ['reporter', 'dowd'], 'orbitR', 0)]],
  card={'big': 'SALES: UP BIG', 'sub': 'TRIPLED, SOME REPORTS SAY', 'at': 'tripled', 'color': 'mint'}, fx='shake', level=3)
b('esc3', SHELF, "In the movie, the alien famously wants to phone home. Reese's Pieces didn't need a phone. The cash registers were already ringing all by themselves.",
  [c('clerk', [-1.0, 0.4], 'phone', ['laugh', 'phone', 'count', 'registers', 'cheer', 'themselves'], prop='phone'), c('kid', [1.6, 0.4], 'excited', ['dance', 'themselves'], face=-1, prop=RP)],
  cam('mid', ['clerk', 'kid'], 'in', 10), [['phone', cam('close', 'clerk', 'push', 0)], ['registers', cam('mid', ['clerk', 'kid'], 'orbitR', 0)]],
  card={'big': 'PHONE HOME... AND THE BANK', 'at': 'phone', 'color': 'lemon'}, level=3)
b('esc3', HERSHEYB, "Over at Hershey, people high-five in the hallways. A candy that almost nobody noticed has become a star. All thanks to an alien.",
  [c('dowd', [-5.0, -3.4], 'cheer', ['dance', 'high', 'present', 'star'], prop=RP), c('producer', [-3.6, -2.6], 'clap', ['cheer', 'alien'], face=-1, prop=RP, enter=[0, -2.0])],
  cam('mid', ['dowd', 'producer'], 'in', 20), [['high', cam('close', 'dowd', 'push', 15)], ['star', cam('wide', ['dowd', 'producer'], 'crane', 15)]],
  card={'big': 'A CANDY STAR', 'at': 'star', 'color': 'lemon'}, fx='shake', level=3)
b('esc3', HERSHEYB, "Hershey had hoped for a nice little boost. What it got was a rocket launch. A candy that was nearly forgotten suddenly had its own fan club.",
  [c('dowd', [-5.0, -3.4], 'excited', ['shock', 'hoped', 'present', 'rocket', 'cheer', 'club'], prop=RP), c('producer', [-3.6, -2.6], 'laugh', ['clap', 'club'], face=-1, prop=RP)],
  cam('mid', ['dowd', 'producer'], 'in', 20), [['hoped', cam('close', 'dowd', 'push', 15)], ['rocket', cam('wide', ['dowd', 'producer'], 'crane', 15)]],
  card={'big': 'A ROCKET LAUNCH', 'at': 'rocket', 'color': 'lemon'}, fx='shake', level=3)
b('esc3', MARSB, "And at Mars? Probably a very quiet meeting. The company that turned down the alien watches its rival's candy fly off the shelves.",
  [c('marsboss', [-5.0, -3.4], 'facepalm', ['sad', 'quiet', 'cry', 'shelves'], prop=MM), c('forrest', [-3.6, -2.6], 'shrug', ['confused', 'rival', 'sad', 'shelves'], face=-1, prop='paper', enter=[0, -2.0])],
  cam('mid', ['marsboss', 'forrest'], 'in', 20), [['quiet', cam('close', 'marsboss', 'push', 15)], ['shelves', cam('close', 'forrest', 'push', -10)]],
  card={'big': 'OOPS.', 'at': 'quiet', 'color': 'berry'}, level=3)
b('esc3', SHOP, "Now, don't feel too sorry for Mars. M&M's stay one of the best-selling candies of all time. They did fine without any alien.",
  [c('clerk', [-1.0, 0.4], 'present', ['thumbs', 'sorry', 'cheer', 'alien'], prop=MM), c('kid', [1.6, 0.4], 'laugh', ['cheer', 'fine'], face=-1, prop=MM)],
  cam('mid', ['clerk', 'kid'], 'in', 10), [['sorry', cam('close', 'clerk', 'push', 0)], ['alien', cam('mid', ['clerk', 'kid'], 'orbitL', 0)]],
  card={'big': 'M&M\'S ARE FINE', 'at': 'fine', 'color': 'mint'}, level=3)

# ================= YOU SEE
b('yousee', SHOP, "Let's play it back. Mars and Hershey start out as helpers in the same chocolate story. Mars grows huge with M&M's. Then one movie flips the table.",
  [c('clerk', [-1.0, 0.4], 'present', ['think', 'helpers', 'point', 'huge', 'shock', 'flips'], prop=MM), c('kid', [1.6, 0.4], 'surprised', ['laugh', 'flips'], face=-1, prop=RP)],
  cam('mid', ['clerk', 'kid'], 'in', 10), [['helpers', cam('close', 'clerk', 'push', 0)], ['flips', cam('close', 'kid', 'push', -10)]],
  card={'big': 'ONE MOVIE FLIPS THE TABLE', 'at': 'flips', 'color': 'berry'})
b('yousee', SHOP, "You see, that's the twist. Hershey's chocolate helped M&M's get started. And forty years later, Mars handed Hershey the best candy advertisement in the world.",
  [c('clerk', [-1.0, 0.4], 'think', ['present', 'twist', 'point', 'forty', 'shrug', 'world'], prop=BAR), c('kid', [1.6, 0.4], 'surprised', ['laugh', 'world'], face=-1, prop=RP)],
  cam('mid', ['clerk', 'kid'], 'in', 10), [['twist', cam('close', 'clerk', 'push', 0)], ['forty', cam('mid', ['clerk', 'kid'], 'orbitR', 0)]],
  card={'big': 'HERSHEY HELPED MARS', 'sub': 'THEN MARS HELPED HERSHEY', 'at': 'twist', 'color': 'lemon'})
b('yousee', SHOP, "Was Mars silly? Not really. It looked at what it knew and made a careful choice. But sometimes the careful choice means you miss the best ride.",
  [c('clerk', [-1.0, 0.4], 'think', ['shrug', 'silly', 'present', 'careful', 'point', 'ride'], prop=MM), c('kid', [1.6, 0.4], 'surprised', ['think', 'ride'], face=-1, prop=RP)],
  cam('mid', ['clerk', 'kid'], 'orbitL', 10), [['silly', cam('close', 'clerk', 'push', 0)], ['ride', cam('close', 'kid', 'push', -10)]],
  card={'big': 'THE CAREFUL CHOICE', 'at': 'careful', 'color': 'mint'})
b('yousee', SHOP, "One company said no to a spaceship. The other opened the door. That's all it took.",
  [c('clerk', [-1.0, 0.4], 'proud', ['shrug', 'no', 'point', 'door'], prop=MM), c('kid', [1.6, 0.4], 'cheer', ['dance', 'door'], face=-1, prop=RP)],
  cam('mid', ['clerk', 'kid'], 'in', 10), [['no', cam('close', 'clerk', 'push', 0)], ['door', cam('close', 'kid', 'push', -10)]],
  card={'big': 'NO. vs YES.', 'at': 'no', 'color': 'mint'})

# ================= PAYOFF
b('payoff', MARSB, "So the next time you hold a handful of orange, yellow and brown candy, remember: it might have been M&M's.",
  [c('marsboss', [-5.0, -3.4], 'cry', ['facepalm', 'handful', 'sad', 'M'], prop=MM), c('dowd', [-3.6, -2.6], 'laugh', ['cheer', 'remember', 'wink', 'M'], face=-1, prop=RP)],
  cam('mid', ['marsboss', 'dowd'], 'in', 20), [['handful', cam('close', 'dowd', 'push', -10)], ['M', cam('close', 'marsboss', 'push', 15)]],
  card={'big': 'IT COULD BE M&M\'S', 'at': 'might', 'color': 'berry'}, fx='shake')
b('payoff', CHARTS, "One candy company said no to E.T. Its rival said yes. And the rival's candy took off like a spaceship.",
  [c('reporter', [-1.0, 0.2], 'talk', ['present', 'No', 'point', 'rival', 'cheer', 'spaceship'], prop=RP), c('dowd', [1.6, 0.2], 'cheer', ['dance', 'rival', 'clap', 'spaceship'], face=-1, prop=RP)],
  cam('mid', ['reporter', 'dowd'], 'in', 10), [['No', cam('close', 'reporter', 'push', 0)], ['spaceship', cam('wide', ['reporter', 'dowd'], 'crane', 0)]],
  card={'big': 'NO TO E.T. = OOPS', 'at': 'No', 'color': 'lemon'})
b('outro', SHOP, "Follow for more true stories like this.",
  [c('clerk', [-1.6, 0.4], 'wave', prop=BAR), c('kid', [0.0, 0.5], 'wave', prop=RP), c('alien', [1.6, 0.6], 'wave', face=-1, prop=RP)],
  cam('wide', ['clerk', 'kid', 'alien'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'mars_hershey_et_no_yes', 'long': True,
  'highlight': ['Mars', 'Hershey', 'M&M', 'E.T.', 'Reese', 'Pieces', 'no', 'yes', 'alien', 'million', 'chocolate', 'candy'],
  'caps': [['nineteen hundred', '1900'], ['nineteen oh seven', '1907'], ['nineteen twenty-three', '1923'], ['nineteen thirty', '1930'], ['nineteen forty-one', '1941'], ['nineteen forty', '1940'],
           ['nineteen fifty-eight', '1958'], ['nineteen fifty', '1950'], ['nineteen seventy-eight', '1978'], ['nineteen eighty-two', '1982'], ['one million dollars', '$1 million'],
           ['twenty percent', '20%'], ['sixty-five percent', '65%'], ['E.T.', 'E.T.']],
  'cast': CAST,
  'thumb': {'top': 'MARS SAID NO TO E.T.', 'big': 'HERSHEY SAID YES', 'pill': 'THE CANDY THAT FLEW', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'marsboss', 'pose': 'laugh', 'prop': 'candies', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
