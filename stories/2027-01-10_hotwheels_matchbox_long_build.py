# Generator for the 2027-01-10 long video (Hot Wheels vs Matchbox), 3D "cine" style, landscape. Made 2026-12-23 as stock (Vorrat).
# python3 stories/2027-01-10_hotwheels_matchbox_long_build.py <out.json>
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

ORG, BLUE, RED, GREY = '#ff8a1c', '#2a6fd8', '#e03a3a', '#9a9aa6'
OLD = 'toycar:old'          # slow old-style Matchbox car
HOT = 'toycar:' + ORG       # Hot Wheels hot rod
# ---------------- locations
PUB = {'type': 'town', 'sign': 'THE RIFLEMAN', 'window': 'PUB', 'props': [{'type': 'barrier', 'at': [3.6, -1.0]}]}
WORK = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [-2.4, -1.6]}, {'type': 'toolbox', 'at': [-2.8, -0.8]}, {'type': 'cardboardBox', 'at': [2.4, -1.2]}]}
FACT = {'type': 'factory', 'col': '#4a78c8', 'text': 'LESNEY', 'props': [{'type': 'conveyor', 'at': [0, -3.2]}, {'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'cardboardBox', 'at': [3.2, -0.8], 's': 1.2}]}
SHOP = {'type': 'supermarket', 'sign': 'TOY SHOP', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'giftBox', 'at': [2.6, -1.4]}]}
SCHOOL = {'type': 'school', 'board': 'ART CLASS'}
LESB = {'type': 'boardroom', 'sign': 'LESNEY', 'screen': 'SALES: OUCH'}
LESB2 = {'type': 'boardroom', 'sign': 'LESNEY', 'screen': 'SUPERFAST?'}
LESB3 = {'type': 'boardroom', 'sign': 'LESNEY', 'screen': 'NO MONEY\nLEFT'}
MATHQ = {'type': 'startup', 'sign': 'MATTEL', 'board': 'HOT WHEELS?'}
MATB = {'type': 'boardroom', 'sign': 'MATTEL', 'screen': 'TOO LATE!'}
MATB2 = {'type': 'boardroom', 'sign': 'MATTEL', 'screen': 'WOW: 50 MILLION'}
LAB = {'type': 'lab', 'board': 'LESS RUBBING'}
GAR = {'type': 'garage', 'carCol': '#ff8a1c', 'props': [{'type': 'toolbox', 'at': [-2.8, -0.8]}, {'type': 'oilDrum', 'at': [3.0, -1.0]}]}
FAIR = {'type': 'startup', 'sign': 'TOY FAIR', 'board': 'NEW YORK 1968', 'props': [{'type': 'balloons', 'at': [-3.4, -1.6]}, {'type': 'giftBox', 'at': [3.2, -1.6]}]}
BIGSTORE = {'type': 'supermarket', 'sign': 'BIG STORE', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'cardboardBox', 'at': [2.7, -1.4], 's': 1.2}]}
PLAY = {'type': 'park', 'props': [{'type': 'flowerBed', 'at': [-3.4, -2.2]}]}
NEWS = {'type': 'newsroom', 'screen': 'MATTEL BUYS\nMATCHBOX', 'sign': 'NEWS 1997'}
ASIA = {'type': 'factory', 'col': '#c8352b', 'text': 'HONG KONG', 'props': [{'type': 'conveyor', 'at': [0, -3.2]}, {'type': 'cardboardBox', 'at': [3.0, -0.8]}]}
LOT = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [2.8, -1.4]}]}

CAST = {
 'odell': {'preset': 'inventor2', 'skin': '#f5d0b0', 'hair': '#9a9aa6', 'hairStyle': 'swoop', 'glasses': True, 'shirt': '#7a5a38', 'outfit': None, 'earrings': False, 'lashes': False},
 'smith': {'preset': 'builder1', 'skin': '#e8b890', 'shirt': '#2a6fd8'},
 'rodney': {'preset': 'mechanic1', 'skin': '#f2c4a0'},
 'lboss': {'preset': 'banker2', 'vest': '#2a6fd8', 'tie': '#ffd23f', 'hairStyle': 'bald', 'glasses': True, 'build': 'round', 'lashes': False, 'earrings': False},
 'lexec': {'preset': 'lawyer1', 'jacket': '#3a4a6a', 'tie': '#e03a3a'},
 'elliot': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#d8d8e0', 'hairStyle': 'slick', 'jacket': '#ff8a1c', 'tie': '#1d1d24', 'mustache': False, 'beard': False},
 'ruth': {'preset': 'ceo2', 'dress': '#e03a8a'},
 'ryan': {'preset': 'scientist1', 'skin': '#d9a37a'},
 'bradley': {'preset': 'artist2', 'skin': '#8a5a3a', 'shirt': '#1d1d24'},
 'engineer': {'preset': 'mechanic2', 'skin': '#f5d0b0', 'shirt': '#2fd6a3'},
 'marketer': {'preset': 'banker1', 'vest': '#6b4de6', 'tie': '#ffd23f', 'glasses': True},
 'marketer2': {'preset': 'lawyer2', 'jacket': '#2f6f4a', 'tie': '#ff7eb6'},
 'buyer': {'preset': 'investor1', 'jacket': '#2f6fd8', 'tie': '#e03a3a'},
 'anchor': {'preset': 'reporter2', 'jacket': '#6b4de6'},
 'kid': {'preset': 'student1', 'shirt': '#e03a3a'},
 'queen': {'preset': 'queen1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', FACT, "The biggest toy car brand in the world got bought by its rival.",
  [c('odell', [-1.2, 0.0], 'present', ['sad', 'bought'], prop=OLD), c('elliot', [1.2, 0.0], 'smug', ['present', 'rival'], prop=HOT, face=-1)],
  cam('mid', ['odell', 'elliot'], 'in', 10), [['bought', cam('close', 'odell', 'push', 0)], ['rival', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'MATCHBOX', 'sub': 'BOUGHT BY ITS RIVAL', 'at': 0, 'color': 'lemon'}, fx='shrug')
b('hook', BIGSTORE, "A store buyer set two toy cars side by side. One tumbled off the track. The other nearly flew.",
  [c('buyer', [-1.2, -0.2], 'point', ['shock', 'tumbled', 'excited', 'flew'], prop=OLD), c('kid', [0.6, -0.4], 'cheer', ['present', 'tumbled', 'dance', 'flew'], prop=HOT, face=-1)],
  cam('mid', ['buyer', 'kid'], 'in', 10), [['tumbled', cam('close', 'buyer', 'push', 10)], ['flew', cam('close', 'kid', 'in', -10)]],
  card={'big': 'ONE FLEW!', 'at': 'flew', 'color': 'berry'}, fx='shrug')
b('hook', MATB2, "Then he ordered fifty million. Ten times more than Mattel's own experts had guessed.",
  [c('buyer', [-5.0, -3.4], 'count', ['cheer', 'fifty'], prop='money'), c('marketer', [-3.6, -2.6], 'shock', ['fall', 'guessed'], face=-1)],
  cam('mid', ['buyer', 'marketer'], 'in', 15), [['fifty', cam('close', 'buyer', 'push', 10)], ['guessed', cam('close', 'marketer', 'in', -10)]],
  card={'big': '50 MILLION', 'sub': 'CARS ORDERED', 'at': 'fifty', 'color': 'lemon'}, fx='flash')
b('hook', LOT, "This is the true story of Hot Wheels versus Matchbox. The tiny cars that made a whole company fall apart.",
  [c('elliot', [-0.8, 0.0], 'proud', ['wink', 'versus', 'dance', 'fall'], prop=HOT), c('odell', [1.4, 0.0], 'sad', ['think', 'versus', 'cry', 'fall'], prop=OLD, face=-1)],
  cam('wide', ['elliot', 'odell'], 'crane', 0), [['versus', cam('mid', ['elliot', 'odell'], 'in', 10)], ['fall', cam('close', 'odell', 'push', 0)]],
  card={'big': 'HOT WHEELS', 'sub': 'VS MATCHBOX', 'at': 'Hot', 'color': 'mint'})

# ================= SETUP A: how Matchbox started
b('setup', PUB, "Let's go back to nineteen forty-seven, in London. Three friends rent a damaged old pub, called The Rifleman, and turn it into a tiny factory.",
  [c('odell', [-1.6, -1.2], 'wave', ['proud', 'friends', 'point', 'factory'], enter=[-6, -1.2]), c('smith', [0.0, -1.2], 'cheer', ['wave', 'friends', 'present', 'factory'], face=-1, enter=[6, -1.2]), c('rodney', [1.8, -1.2], 'wave', ['clap', 'factory'], face=-1, enter=[7, -1.2])],
  cam('wide', ['odell', 'smith', 'rodney'], 'truckR', 10), [['pub', cam('mid', ['odell', 'smith'], 'in', 10)], ['factory', cam('wide', ['odell', 'smith', 'rodney'], 'crane', 0)]],
  card={'big': '1947', 'sub': 'LONDON', 'at': 'forty-seven', 'color': 'lemon'})
b('setup', PUB, "Two of the friends are named Leslie Smith and Rodney Smith. No relation. They mash their first names together, and get the company name: Lesney.",
  [c('smith', [-1.0, -1.2], 'point', ['think', 'Leslie', 'point', 'Rodney', 'laugh', 'mash'], face=1), c('rodney', [0.8, -1.2], 'present', ['shrug', 'relation', 'cheer', 'Lesney'], face=-1)],
  cam('mid', ['smith', 'rodney'], 'orbitR', 10), [['Rodney', cam('close', 'rodney', 'push', -10)], ['Lesney', cam('close', 'smith', 'in', 10)]],
  card={'big': 'LES + NEY', 'sub': 'LESLIE + RODNEY', 'at': 'Lesney', 'color': 'sky'})
b('setup', WORK, "The third friend is the engineer, Jack Odell. He can build almost anything out of metal, even with his eyes closed.",
  [c('odell', [-1.0, -0.4], 'type', ['proud', 'engineer', 'wink', 'closed'], prop='toolbox' if False else 'tablet', enter=[-6, -0.4])],
  cam('mid', 'odell', 'in', 10), [['engineer', cam('close', 'odell', 'push', 0)], ['closed', cam('wide', 'odell', 'out', 10)]],
  card={'big': 'JACK ODELL', 'sub': 'THE ENGINEER', 'at': 'Jack', 'color': 'mint'})
b('setup', WORK, "First they make machine parts. Then toys. Their first toy is a tiny metal road roller, like the big machine that flattens roads.",
  [c('odell', [-1.0, -0.4], 'present', ['count', 'parts', 'cheer', 'toys', 'point', 'roller'], prop='toycar:#e0b020'), c('smith', [1.0, -0.4], 'clap', ['wave', 'roller'], face=-1, enter=[6, -0.4])],
  cam('mid', ['odell', 'smith'], 'in', 10, focus='odell'), [['toys', cam('close', 'odell', 'push', 10)], ['roller', cam('close', 'smith', 'in', -10)]])
b('setup', WORK, "A few years later, Rodney decides to leave and sells his share to his friends. The company keeps going, and the name Lesney stays.",
  [c('rodney', [-1.4, -0.4], 'wave', ['sad', 'leave', 'wave', 'stays'], prop='briefcase', move=[['leave', [-5.0, -0.4]]]), c('odell', [0.6, -0.4], 'think', ['shrug', 'share', 'proud', 'stays'], face=-1), c('smith', [2.2, -0.4], 'wave', ['nod', 'stays'], face=-1)],
  cam('mid', ['rodney', 'odell', 'smith'], 'in', 10), [['leave', cam('close', 'rodney', 'push', 10)], ['stays', cam('close', 'odell', 'in', -10)]],
  card={'big': 'RODNEY LEAVES', 'sub': 'THE NAME STAYS', 'at': 'leave', 'color': 'slate'})
b('setup', FACT, "Their very first toy copies a road roller from a bigger toy brand. But Lesney's version is smaller, and it costs only a third as much. Shops love that, because they can sell it to anyone.",
  [c('smith', [-1.2, 0.0], 'count', ['point', 'copies', 'present', 'smaller', 'cheer', 'anyone'], prop='money'), c('odell', [1.0, 0.0], 'proud', ['wink', 'third', 'wave', 'anyone'], prop='toycar:#e0b020', face=-1)],
  cam('mid', ['smith', 'odell'], 'in', 10), [['smaller', cam('close', 'smith', 'push', 10)], ['third', cam('close', 'odell', 'in', -10)]],
  card={'big': '1/3 THE PRICE', 'at': 'third', 'color': 'mint'})
b('setup', SHOP, "In nineteen fifty-three, they make a small copy of the royal coach for the new queen. More than a million are sold. That money lets Lesney grow.",
  [c('queen', [-1.2, -0.2], 'wave', ['cheer', 'coach', 'wave', 'queen'], enter=[-6, -0.2]), c('smith', [0.6, -0.4], 'count', ['cheer', 'million', 'dance', 'grow'], prop='money', face=-1)],
  cam('mid', ['queen', 'smith'], 'in', 10), [['million', cam('close', 'smith', 'push', -10)], ['grow', cam('wide', ['queen', 'smith'], 'crane', 0)]],
  card={'big': '1,000,000', 'sub': 'ROYAL COACHES', 'at': 'million', 'color': 'lemon'})
b('setup', SCHOOL, "Then comes Jack's big idea. A popular story says his little daughter's school only allowed toys small enough to fit inside a matchbox.",
  [c('odell', [0.25, -4.5], 'think', ['point', 'daughter', 'shrug', 'matchbox'], prop='matchbox', enter=[-6, -4.5])],
  cam('wide', 'board', 'in', 0, h=2.2), [['school', cam('mid', 'odell', 'push', 10)], ['matchbox', cam('close', 'odell', 'in', 0)]],
  card={'big': 'FITS A MATCHBOX', 'at': 'matchbox', 'color': 'sky'})
b('setup', WORK, "Odell told it differently. He said his daughter kept spiders in matchboxes to scare her classmates. So he built her a toy to make her stop.",
  [c('odell', [-1.0, -0.4], 'laugh', ['present', 'spiders', 'scared', 'scare', 'proud', 'toy'], prop='matchbox:' + BLUE)],
  cam('mid', 'odell', 'orbitL', 15), [['spiders', cam('close', 'odell', 'push', 0)], ['toy', cam('mid', 'odell', 'out', 10)]],
  card={'big': 'SPIDERS?!', 'at': 'spiders', 'color': 'berry'}, fx='shrug')
b('setup', WORK, "Either way, he builds a road roller so small that it fits inside a matchbox. And that gives him a name: Matchbox toys.",
  [c('odell', [-1.0, -0.4], 'present', ['wink', 'small', 'cheer', 'Matchbox'], prop='matchbox:' + BLUE), c('smith', [1.0, -0.4], 'surprised', ['clap', 'Matchbox'], face=-1, enter=[6, -0.4])],
  cam('mid', ['odell', 'smith'], 'in', 10, focus='odell'), [['small', cam('close', 'odell', 'push', 0)], ['Matchbox', cam('close', 'smith', 'in', -10)]],
  card={'big': 'MATCHBOX', 'sub': 'TOYS THAT FIT A BOX', 'at': 'Matchbox', 'color': 'lemon'})
b('setup', FACT, "Here is how a toy car like that is made. Workers melt metal until it is hot and runny. They pour it into a mold. When it cools, out pops a tiny car.",
  [c('smith', [-1.2, 0.0], 'present', ['point', 'melt', 'point', 'pour', 'cheer', 'pops'], prop='cup' if False else 'coffee'), c('odell', [1.0, 0.0], 'proud', ['wave', 'mold', 'present', 'pops'], prop=OLD, face=-1)],
  cam('mid', ['smith', 'odell'], 'orbitL', 10), [['melt', cam('close', 'smith', 'push', 10)], ['pops', cam('close', 'odell', 'in', -10)]],
  card={'big': 'DIE-CAST', 'sub': 'POURED INTO A MOLD', 'at': 'pour', 'color': 'sky'}, fx='flash')
b('setup', SHOP, "Soon they make tiny model cars, buses, dump trucks and tractors. Perfect little copies of real vehicles. And they are cheap enough to buy with your pocket money.",
  [c('kid', [-1.2, -0.2], 'excited', ['cheer', 'cars', 'point', 'trucks', 'present', 'money'], prop=OLD), c('buyer', [0.6, -0.4], 'cheer', ['clap', 'money'], prop='money', face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['trucks', cam('close', 'kid', 'push', 10)], ['money', cam('close', 'buyer', 'in', -10)]],
  card={'big': 'POCKET MONEY', 'at': 'pocket', 'color': 'mint'})
b('setup', FACT, "Kids all over the world collect them. By the middle of the nineteen sixties, Matchbox is the biggest die-cast toy car brand on Earth. Die-cast just means poured in metal.",
  [c('odell', [-1.2, 0.0], 'proud', ['cheer', 'collect', 'dance', 'biggest', 'point', 'metal'], prop=OLD), c('smith', [1.0, 0.0], 'thumbs', ['clap', 'biggest'], prop='money', face=-1)],
  cam('wide', ['odell', 'smith'], 'crane', 0), [['collect', cam('mid', ['odell', 'smith'], 'in', 10)], ['biggest', cam('close', 'odell', 'push', 0)]],
  card={'big': '#1 IN THE WORLD', 'at': 'biggest', 'color': 'lemon'}, fx='flash')
b('setup', PLAY, "Kids trade them on the playground and line them up on the shelf. Everybody wants the whole set, all seventy-five models.",
  [c('kid', [-1.4, -1.0], 'excited', ['present', 'trade', 'point', 'shelf', 'cheer', 'seventy-five'], prop=OLD), c('buyer', [0.6, -1.0], 'wave', ['clap', 'whole'], prop=OLD + ':#e03a3a' if False else OLD, face=-1)],
  cam('mid', ['kid', 'buyer'], 'orbitR', 10), [['trade', cam('close', 'kid', 'push', 10)], ['seventy-five', cam('wide', ['kid', 'buyer'], 'out', 0)]],
  card={'big': '75 MODELS', 'sub': 'GOTTA COLLECT THEM ALL', 'at': 'seventy-five', 'color': 'mint'})
b('setup', SHOP, "In America, kids even say 'Matchbox' when they mean any toy car. That is how famous it is.",
  [c('kid', [-1.2, -0.2], 'point', ['cheer', 'Matchbox', 'wave', 'famous'], prop=OLD), c('buyer', [0.6, -0.4], 'laugh', ['thumbs', 'famous'], face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['any', cam('close', 'kid', 'push', 10)]],
  card={'big': '"A MATCHBOX"', 'sub': '= ANY TOY CAR', 'at': 'Matchbox', 'color': 'sky'})
b('setup', PLAY, "There is just one little problem. Matchbox cars are great to look at, but they are not built to go fast. They have thin little wheels that rub and wobble.",
  [c('kid', [-1.4, -1.0], 'sad', ['shrug', 'problem', 'present', 'wheels', 'sad', 'wobble'], prop=OLD), c('odell', [0.6, -1.0], 'nervous', ['think', 'fast'], face=-1)],
  cam('mid', ['kid', 'odell'], 'orbitL', 10), [['wheels', cam('close', 'kid', 'push', 10)], ['wobble', cam('wide', ['kid', 'odell'], 'out', 0)]],
  card={'big': 'NOT BUILT FOR SPEED', 'at': 'fast', 'color': 'slate'})

# ================= SETUP B: Mattel
b('setup', SHOP, "But there is one thing nobody in the toy shop can do. They can not make a Matchbox car win a race. It was made to look pretty, not to be fast.",
  [c('kid', [-1.2, -0.2], 'sad', ['shrug', 'nobody', 'point', 'race', 'sad', 'fast'], prop=OLD), c('buyer', [0.6, -0.4], 'laugh', ['shrug', 'pretty'], face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['race', cam('close', 'kid', 'push', 10)], ['fast', cam('close', 'buyer', 'in', -10)]])
b('setup', MATHQ, "Meanwhile, in California, a toy company named Mattel is rich from selling Barbie dolls. Its boss Elliot Handler wants a hit toy for boys, too.",
  [c('elliot', [-1.4, 0.0], 'think', ['point', 'Barbie', 'wink', 'boys'], enter=[-6, 0.0]), c('ruth', [0.8, 0.0], 'proud', ['present', 'Barbie', 'shrug', 'boys'], prop='doll', face=-1)],
  cam('wide', ['elliot', 'ruth'], 'truckR', 10), [['Barbie', cam('mid', ['elliot', 'ruth'], 'in', 10)], ['boys', cam('close', 'elliot', 'push', 10)]],
  card={'big': 'MATTEL', 'sub': 'CALIFORNIA', 'at': 'California', 'color': 'berry'})
b('setup', PLAY, "He watches kids roll toy cars across the floor. Nice and detailed. But slow, plain, and easy to break.",
  [c('elliot', [-1.4, -1.0], 'think', ['nervous', 'slow', 'disgust', 'break'], prop=OLD), c('kid', [0.6, -1.0], 'idle', ['sad', 'plain'], prop=OLD, face=-1)],
  cam('mid', ['elliot', 'kid'], 'in', 10, focus='elliot'), [['slow', cam('close', 'elliot', 'push', 10)], ['break', cam('mid', ['elliot', 'kid'], 'out', 0)]],
  card={'big': 'SLOW + PLAIN', 'at': 'slow', 'color': 'slate'})
b('setup', PLAY, "And it is personal. Elliot's own grandson would rather play with a rival's toy car than with anything from Mattel. Ouch! The boss of a giant toy company, beaten by a tiny metal car.",
  [c('kid', [-1.4, -1.0], 'smug', ['wave', 'grandson', 'present', 'rival', 'laugh', 'tiny'], prop=OLD), c('elliot', [0.6, -1.0], 'embarrassed', ['facepalm', 'Ouch', 'shock', 'beaten'], face=-1)],
  cam('mid', ['kid', 'elliot'], 'orbitL', 10), [['grandson', cam('close', 'kid', 'push', 10)], ['Ouch', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'OUCH!', 'sub': 'HIS GRANDSON CHOSE A RIVAL', 'at': 'Ouch', 'color': 'berry'})
b('setup', MATHQ, "And Elliot has an idea. What if toy cars were wild? Bright colors! Fat wheels! And they really zoomed?",
  [c('elliot', [-1.0, 0.0], 'excited', ['point', 'wild', 'cheer', 'zoomed'], prop=HOT, move=[['wild', [0.6, 0.0]]]), c('ruth', [1.8, 0.0], 'surprised', ['laugh', 'zoomed'], face=-1)],
  cam('mid', ['elliot', 'ruth'], 'in', 10), [['wild', cam('close', 'elliot', 'push', 0)], ['zoomed', cam('wide', ['elliot', 'ruth'], 'out', 10)]],
  card={'big': 'WILD + FAST', 'at': 'wild', 'color': 'lemon'})
b('mock', MATB, "But the marketing team says: forget it. British brands like Matchbox already sell tens of millions of cars every year.",
  [c('marketer', [-5.0, -3.4], 'cross', ['laugh', 'forget', 'count', 'millions'], prop=OLD), c('marketer2', [-3.6, -2.6], 'laugh', ['thumbs', 'millions'], face=-1), c('elliot', [-2.0, -1.8], 'sad', ['nervous', 'millions'], face=-1, enter=[0, -1.0])],
  cam('mid', ['marketer', 'marketer2', 'elliot'], 'in', 15, focus='marketer'), [['forget', cam('close', 'marketer', 'push', 10)], ['millions', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'FORGET IT', 'at': 'forget', 'color': 'berry'})
b('mock', MATB, "They say Mattel is way too late. By almost a whole generation. Even Elliot's own wife is not sure it is a good idea.",
  [c('marketer', [-5.0, -3.4], 'smug', ['laugh', 'late', 'cross', 'generation'], prop='sign:TOO LATE'), c('ruth', [-3.6, -2.6], 'suspicious', ['shrug', 'wife', 'think', 'sure'], face=-1), c('elliot', [-2.0, -1.8], 'sad', ['facepalm', 'sure'], face=-1)],
  cam('mid', ['marketer', 'ruth', 'elliot'], 'orbitR', 10, focus='marketer'), [['late', cam('close', 'marketer', 'push', 10)], ['wife', cam('close', 'ruth', 'in', -10)]],
  card={'big': 'TOO LATE!', 'sub': 'BY A WHOLE GENERATION', 'at': 'late', 'color': 'berry'}, fx='shrug')
b('setup', MATHQ, "But Elliot does not give up. And here is the secret. He hires people from outside the toy world, mostly from the car world.",
  [c('elliot', [-1.2, 0.0], 'determined', ['point', 'secret', 'wink', 'outside'], prop=HOT), c('ryan', [0.8, 0.0], 'wave', ['wave', 'world'], face=-1, enter=[6, 0.0])],
  cam('mid', ['elliot', 'ryan'], 'in', 10), [['secret', cam('close', 'elliot', 'push', 10)], ['outside', cam('close', 'ryan', 'in', -10)]],
  card={'big': 'THE SECRET', 'at': 'secret', 'color': 'lemon'})
b('setup', MATHQ, "Elliot's wife Ruth had already shocked the toy world once, with Barbie. So people had learned never to bet against the Handlers. Still, cars? Really?",
  [c('ruth', [-1.0, 0.0], 'proud', ['wave', 'Barbie', 'wink', 'bet'], prop='doll'), c('elliot', [0.8, 0.0], 'shrug', ['think', 'Handlers', 'confused', 'Really'], face=-1, prop=HOT)],
  cam('mid', ['ruth', 'elliot'], 'in', 10), [['Barbie', cam('close', 'ruth', 'push', 10)], ['Really', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'CARS? REALLY?', 'at': 'Really', 'color': 'slate'})
b('setup', LAB, "Jack Ryan, who used to build missile systems. Harry Bentley Bradley, a car designer from General Motors. And engineers who love to tinker.",
  [c('ryan', [-1.6, 0.0], 'point', ['proud', 'missile'], prop='tablet'), c('bradley', [0.0, 0.0], 'present', ['wave', 'Bradley'], prop='paper', face=-1), c('engineer', [1.6, 0.0], 'type', ['cheer', 'tinker'], face=-1)],
  cam('mid', ['ryan', 'bradley', 'engineer'], 'orbitL', 10), [['Jack', cam('close', 'ryan', 'in', 10)], ['Bradley', cam('close', 'bradley', 'push', -10)], ['engineers', cam('close', 'engineer', 'in', -10)]],
  card={'big': 'CAR EXPERTS', 'sub': 'NOT TOY EXPERTS', 'at': 'missile', 'color': 'sky'})
b('setup', LAB, "Why wide wheels? Think of a pencil rolling on a table. Now think of a scooter wheel. Wide, smooth wheels spin freely, so the car keeps rolling and rolling.",
  [c('ryan', [-1.4, 0.0], 'pitch', ['point', 'pencil', 'present', 'scooter', 'cheer', 'rolling'], prop='pen', enter=[-6, 0.0]), c('engineer', [0.6, 0.0], 'laugh', ['think', 'smooth', 'clap', 'rolling'], prop=HOT, face=-1)],
  cam('mid', ['ryan', 'engineer'], 'in', 10), [['scooter', cam('close', 'ryan', 'push', 10)], ['rolling', cam('close', 'engineer', 'in', -10)]],
  card={'big': 'WIDE WHEELS', 'sub': 'ROLL FARTHER', 'at': 'Wide', 'color': 'mint'})
b('setup', LAB, "Here is the plan. Make the cars wild and fast, so a kid who sees one on a shelf simply has to have it. Then make the wheels so slick that the car wins every race.",
  [c('elliot', [-1.4, 0.0], 'pitch', ['point', 'wild', 'present', 'shelf', 'slam', 'wins'], prop=HOT), c('ryan', [0.6, 0.0], 'clap', ['cheer', 'slick', 'wave', 'wins'], face=-1)],
  cam('mid', ['elliot', 'ryan'], 'in', 10), [['plan', cam('close', 'elliot', 'push', 10)], ['wins', cam('close', 'ryan', 'in', -10)]],
  card={'big': 'THE PLAN', 'sub': 'WILD LOOKS + SLICK WHEELS', 'at': 'plan', 'color': 'lemon'})
b('setup', LAB, "They start with the wheels. Friction is the rubbing that slows things down. Rub your hands together and you can feel it. Hot Wheels needed almost none.",
  [c('engineer', [-1.4, 0.0], 'present', ['think', 'Friction', 'point', 'rubbing', 'cheer', 'none'], prop=HOT), c('ryan', [0.6, 0.0], 'clap', ['think', 'none'], face=-1)],
  cam('mid', ['engineer', 'ryan'], 'in', 10), [['Friction', cam('close', 'engineer', 'push', 10)], ['none', cam('close', 'ryan', 'in', -10)]],
  card={'big': 'LESS FRICTION', 'sub': 'MORE SPEED', 'at': 'Friction', 'color': 'mint'})
b('setup', LAB, "So they use slick plastic parts and thin wire axles, almost like guitar strings. Each wheel is wide and springy. Red stripes on the tires make them look fast.",
  [c('engineer', [-1.4, 0.0], 'type', ['present', 'plastic', 'point', 'guitar', 'cheer', 'stripes'], prop=HOT), c('ryan', [0.6, 0.0], 'idle', ['wink', 'stripes'], prop='guitar', face=-1)],
  cam('mid', ['engineer', 'ryan'], 'orbitR', 10), [['wire', cam('close', 'engineer', 'push', 10)], ['stripes', cam('close', 'ryan', 'in', -10)]],
  card={'big': 'GUITAR-STRING AXLES', 'at': 'guitar', 'color': 'lemon'})
b('setup', GAR, "Bradley designs the looks, and he draws eleven of the first sixteen cars himself. Low, wild, California hot rods, with big engines and giant back tires. And a shiny paint that sparkles like candy, called Spectraflame.",
  [c('bradley', [-1.4, -0.4], 'present', ['point', 'wild', 'cheer', 'sparkles', 'dance', 'Spectraflame'], prop=HOT, enter=[-6, -0.4])],
  cam('mid', 'bradley', 'in', 10), [['wild', cam('close', 'bradley', 'push', 10)], ['Spectraflame', cam('wide', 'bradley', 'crane', 0)]],
  card={'big': 'SPECTRAFLAME', 'sub': 'PAINT LIKE CANDY', 'at': 'Spectraflame', 'color': 'berry'}, fx='flash')
b('setup', GAR, "Bradley builds his own custom cars at home, with wild paint and fat tires. And he shrinks those dreams down to fit in a kid's hand.",
  [c('bradley', [-1.4, -0.4], 'present', ['type', 'custom', 'point', 'tires', 'wink', 'hand'], prop=HOT), c('engineer', [0.8, -0.4], 'clap', ['cheer', 'shrinks'], face=-1, enter=[6, -0.4])],
  cam('mid', ['bradley', 'engineer'], 'in', 10), [['custom', cam('close', 'bradley', 'push', 10)], ['hand', cam('close', 'engineer', 'in', -10)]],
  card={'big': 'DREAM CARS', 'sub': 'SHRUNK TO FIT A HAND', 'at': 'dreams', 'color': 'berry'})
b('setup', MATHQ, "One day, a finished prototype rolls across Elliot's desk. According to one story, someone shouts: those are some hot wheels! And there is the name.",
  [c('elliot', [-1.0, 0.0], 'surprised', ['point', 'prototype', 'laugh', 'wheels', 'cheer', 'name'], prop=HOT), c('bradley', [0.8, 0.0], 'cheer', ['wave', 'wheels'], face=-1)],
  cam('mid', ['elliot', 'bradley'], 'in', 10), [['wheels', cam('close', 'elliot', 'push', 0)], ['name', cam('close', 'bradley', 'in', -10)]],
  card={'big': 'HOT WHEELS!', 'at': 'wheels', 'color': 'lemon'}, fx='flash')
b('setup', MATHQ, "The first sixteen cars are called the Sweet Sixteen. They have names like Custom Camaro, Python, Deora and Beatnik Bandit. Each one looks like a rolling rocket.",
  [c('elliot', [-1.0, 0.0], 'pitch', ['present', 'Sweet', 'point', 'Python', 'cheer', 'rocket'], prop=HOT), c('ruth', [0.8, 0.0], 'laugh', ['clap', 'Deora', 'wink', 'rocket'], prop='paper', face=-1)],
  cam('mid', ['elliot', 'ruth'], 'orbitL', 10), [['Sweet', cam('close', 'elliot', 'push', 10)], ['rocket', cam('close', 'ruth', 'in', -10)]],
  card={'big': 'SWEET 16', 'at': 'Sweet', 'color': 'lemon'})
b('setup', MATHQ, "Mattel also sells bright orange track, with loops and jumps, and a little machine that launches the cars. It is like a race set, without any electricity.",
  [c('elliot', [-1.4, 0.0], 'present', ['point', 'orange', 'dance', 'loops', 'cheer', 'launches'], prop=HOT), c('bradley', [0.6, 0.0], 'excited', ['wave', 'race'], face=-1, prop=HOT)],
  cam('mid', ['elliot', 'bradley'], 'in', 10), [['orange', cam('close', 'elliot', 'push', 10)], ['launches', cam('wide', ['elliot', 'bradley'], 'crane', 0)]],
  card={'big': 'ORANGE TRACK', 'sub': 'LOOPS + JUMPS', 'at': 'orange', 'color': 'berry'}, fx='flash')
b('setup', FAIR, "In nineteen sixty-eight, Mattel shows its first sixteen cars at the big toy fair in New York. They cost about ninety-eight cents each.",
  [c('elliot', [-1.6, 0.0], 'pitch', ['present', 'sixteen', 'point', 'cents'], prop=HOT), c('buyer', [0.4, 0.0], 'think', ['shrug', 'toy', 'think', 'cents'], face=-1, enter=[6, 0.0])],
  cam('wide', ['elliot', 'buyer'], 'truckR', 10), [['sixteen', cam('mid', ['elliot', 'buyer'], 'in', 10)], ['cents', cam('close', 'elliot', 'push', 10)]],
  card={'big': '16 CARS', 'sub': 'NEW YORK, 1968', 'at': 'sixteen', 'color': 'sky'})

# ================= THE BIG TEST
b('setup', MATB2, "Now comes the big test. A buyer from a giant store chain visits Mattel. Time to find out if the cars are any good.",
  [c('buyer', [-5.0, -3.4], 'think', ['point', 'visits', 'suspicious', 'good'], prop='paper', enter=[-9, -3.4]), c('elliot', [-3.6, -2.6], 'nervous', ['present', 'test', 'wave', 'good'], prop=HOT, face=-1, enter=[0, -1.0], enterAt='Now')],
  cam('mid', ['buyer', 'elliot'], 'in', 15), [['visits', cam('close', 'buyer', 'push', 10)], ['good', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'THE BIG TEST', 'at': 'test', 'color': 'berry'})
b('esc1', MATB2, "On the table, two cars. A Matchbox car, and a Hot Wheels car. Same track. Same little push.",
  [c('buyer', [-5.0, -3.4], 'point', ['think', 'Matchbox', 'point', 'Hot'], prop=OLD), c('elliot', [-3.6, -2.6], 'present', ['wink', 'Same'], prop=HOT, face=-1)],
  cam('mid', ['buyer', 'elliot'], 'orbitR', 10), [['Matchbox', cam('close', 'buyer', 'push', 10)], ['Hot', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'MATCHBOX VS HOT WHEELS', 'at': 'Matchbox', 'color': 'sky'}, level=1)
b('esc2', MATB2, "The Matchbox car wobbles, slows, and tumbles right off the track. The Hot Wheels car shoots down the track so fast it nearly flies.",
  [c('buyer', [-5.0, -3.4], 'shock', ['scared', 'wobbles', 'surprised', 'flies'], prop=OLD), c('elliot', [-3.6, -2.6], 'cheer', ['dance', 'shoots', 'cheer', 'flies'], prop=HOT, face=-1)],
  cam('mid', ['buyer', 'elliot'], 'in', 10), [['tumbles', cam('close', 'buyer', 'push', 10)], ['nearly', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'IT NEARLY FLEW', 'at': 'nearly', 'color': 'lemon'}, level=2, fx='shrug')
b('esc3', MATB2, "The buyer says: I'll take fifty million. Mattel's own marketing team had guessed five million. So he orders ten times more.",
  [c('buyer', [-5.0, -3.4], 'count', ['cheer', 'fifty', 'present', 'ten'], prop='cheque:50 MILLION'), c('marketer', [-3.6, -2.6], 'shock', ['fall', 'five', 'cry', 'ten'], face=-1, enter=[0, -1.0]), c('elliot', [-2.2, -1.8], 'cheer', ['dance', 'ten'], face=-1)],
  cam('mid', ['buyer', 'marketer', 'elliot'], 'in', 10, focus='buyer'), [['fifty', cam('close', 'buyer', 'push', 10)], ['five', cam('close', 'marketer', 'in', -10)], ['ten', cam('wide', ['buyer', 'marketer', 'elliot'], 'crane', 0)]],
  card={'big': '5M GUESSED', 'sub': '50M ORDERED', 'at': 'fifty', 'color': 'lemon'}, level=3, fx='flash')

b('payoff' if False else 'esc3', MATB2, "The marketing team that said Mattel was too late? Totally speechless. Elliot Handler just smiles, and waves a Hot Wheels car at them.",
  [c('marketer', [-5.0, -3.4], 'embarrassed', ['facepalm', 'speechless'], prop='sign:TOO LATE'), c('marketer2', [-3.6, -2.6], 'shock', ['scared', 'speechless'], face=-1), c('elliot', [-2.2, -1.8], 'smug', ['wink', 'smiles', 'present', 'waves'], prop=HOT, face=-1)],
  cam('mid', ['marketer', 'marketer2', 'elliot'], 'in', 15, focus='elliot'), [['speechless', cam('close', 'marketer', 'push', 10)], ['waves', cam('close', 'elliot', 'in', -10)]],
  card={'big': 'SPEECHLESS', 'at': 'speechless', 'color': 'mint'}, level=3)
b('setup', SHOP, "In May nineteen sixty-eight, the first Hot Wheels cars roll onto the store shelves. And kids go wild for them.",
  [c('kid', [-1.2, -0.2], 'excited', ['cheer', 'May', 'dance', 'wild'], prop=HOT, enter=[-6, -0.2]), c('buyer', [0.6, -0.4], 'surprised', ['clap', 'shelves', 'thumbs', 'wild'], prop=HOT, face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['May', cam('close', 'kid', 'push', 10)], ['wild', cam('wide', ['kid', 'buyer'], 'crane', 0)]],
  card={'big': 'MAY 1968', 'sub': 'ON THE SHELVES', 'at': 'May', 'color': 'lemon'})
# ================= LESNEY IN SHOCK
b('esc1', LESB, "Back in London, Lesney gets terrible news. Kids in America are trading in their Matchbox cars for flashy Hot Wheels.",
  [c('lboss', [-5.0, -3.4], 'phone', ['shock', 'news', 'sad', 'Hot'], prop='phone'), c('odell', [-3.6, -2.6], 'nervous', ['think', 'trading', 'facepalm', 'Hot'], prop=OLD, face=-1, enter=[0, -1.0])],
  cam('mid', ['lboss', 'odell'], 'in', 15, focus='lboss'), [['terrible', cam('close', 'lboss', 'push', 10)], ['flashy', cam('close', 'odell', 'in', -10)]],
  card={'big': 'TRADING UP', 'sub': 'KIDS WANT HOT WHEELS', 'at': 'trading', 'color': 'berry'}, level=1)
b('esc1', PLAY, "Picture the playground. Two kids race their cars down a slope. The Hot Wheels car wins. Every. Single. Time.",
  [c('kid', [-1.4, -1.0], 'cheer', ['dance', 'Hot', 'cheer', 'Time'], prop=HOT), c('lexec', [0.6, -1.0], 'sad', ['facepalm', 'wins', 'cry', 'Time'], prop=OLD, face=-1)],
  cam('mid', ['kid', 'lexec'], 'orbitL', 10), [['wins', cam('close', 'kid', 'push', 10)], ['Time', cam('close', 'lexec', 'in', -10)]],
  card={'big': 'EVERY TIME', 'at': 'Every', 'color': 'mint'})
b('esc1', FACT, "Picture Jack Odell, holding a Hot Wheels car. He flicks a wheel with his thumb. It spins, and spins, and spins. Now he flicks the wheel on his own car. It stops almost at once.",
  [c('odell', [-1.2, 0.0], 'surprised', ['shock', 'flicks', 'dizzy', 'spins', 'sad', 'stops'], prop=HOT), c('engineer', [1.0, 0.0], 'present', ['think', 'own', 'shrug', 'stops'], prop=OLD, face=-1)],
  cam('mid', ['odell', 'engineer'], 'in', 10), [['flicks', cam('close', 'odell', 'push', 10)], ['stops', cam('close', 'engineer', 'in', -10)]],
  card={'big': 'SPINS... AND STOPS', 'at': 'spins', 'color': 'slate'})
b('esc1', FACT, "It is like racing in sneakers against someone on roller skates. Matchbox is about to lose, and everybody can see it.",
  [c('odell', [-1.2, 0.0], 'laugh', ['sad', 'sneakers', 'point', 'skates', 'facepalm', 'see'], prop=OLD), c('smith', [1.0, 0.0], 'nervous', ['shrug', 'lose'], face=-1)],
  cam('mid', ['odell', 'smith'], 'orbitR', 10), [['sneakers', cam('close', 'odell', 'push', 10)], ['lose', cam('close', 'smith', 'in', -10)]],
  card={'big': 'SNEAKERS VS SKATES', 'at': 'sneakers', 'color': 'sky'})
b('esc1', LESB, "One writer later called it a sudden and brutal shock. Lesney's bosses had never even thought that anyone could beat them.",
  [c('lboss', [-5.0, -3.4], 'shock', ['scared', 'sudden', 'cry', 'beat'], prop='paper'), c('lexec', [-3.6, -2.6], 'nervous', ['facepalm', 'beat'], face=-1)],
  cam('mid', ['lboss', 'lexec'], 'in', 15), [['brutal', cam('close', 'lboss', 'push', 10)], ['beat', cam('close', 'lexec', 'in', -10)]],
  card={'big': '"BRUTAL SHOCK"', 'at': 'brutal', 'color': 'slate'}, fx='shrug')
b('esc2', LESB2, "So Lesney panics. In nineteen sixty-nine, it launches a brand new line, called Superfast. It has low-friction wheels, just like Hot Wheels.",
  [c('odell', [-5.0, -3.4], 'present', ['sad', 'panics', 'determined', 'Superfast', 'point', 'wheels'], prop='toycar:old#e03a3a'), c('lboss', [-3.6, -2.6], 'slam', ['angry', 'Superfast'], face=-1)],
  cam('mid', ['odell', 'lboss'], 'in', 15, focus='odell'), [['Superfast', cam('close', 'odell', 'push', 10)], ['wheels', cam('close', 'lboss', 'in', -10)]],
  card={'big': 'SUPERFAST', 'sub': 'LESNEY FIGHTS BACK, 1969', 'at': 'Superfast', 'color': 'lemon'}, level=2, fx='flash')
b('esc2', FACT, "But there is a problem. Lesney's old metal molds were made for old, thin wheels. So the new, wider wheels have to be squeezed onto cars that were never built for them.",
  [c('odell', [-1.4, 0.0], 'facepalm', ['angry', 'molds', 'present', 'wheels', 'shrug', 'built'], prop=OLD), c('engineer', [0.8, 0.0], 'nervous', ['type', 'squeezed', 'shock', 'built'], prop='toolbox' if False else 'tablet', face=-1)],
  cam('mid', ['odell', 'engineer'], 'orbitR', 10), [['molds', cam('close', 'odell', 'push', 10)], ['squeezed', cam('close', 'engineer', 'in', -10)]],
  card={'big': 'WHEELS DON\'T FIT', 'at': 'squeezed', 'color': 'berry'}, fx='shrug')
b('esc2', LESB2, "Meanwhile, Hot Wheels keeps getting new cars every year. Lesney is always one step behind, and kids can tell.",
  [c('lboss', [-5.0, -3.4], 'worried' if False else 'nervous', ['facepalm', 'new', 'sad', 'behind'], prop='paper'), c('odell', [-3.6, -2.6], 'sad', ['shrug', 'behind'], face=-1, prop=OLD)],
  cam('mid', ['lboss', 'odell'], 'in', 15), [['new', cam('close', 'lboss', 'push', 10)], ['behind', cam('close', 'odell', 'in', -10)]],
  card={'big': 'ONE STEP BEHIND', 'at': 'behind', 'color': 'slate'})
b('esc2', FACT, "The first Superfast wheels are also pretty fragile. And throwing out the old tools costs a fortune. Jack Odell is appalled, but he has no choice.",
  [c('odell', [-1.4, 0.0], 'angry', ['sad', 'fragile', 'count', 'fortune', 'cry', 'choice'], prop=OLD), c('lboss', [0.8, 0.0], 'smug', ['count', 'fortune', 'shrug', 'choice'], prop='money', face=-1)],
  cam('mid', ['odell', 'lboss'], 'in', 10), [['fragile', cam('close', 'odell', 'push', 10)], ['fortune', cam('close', 'lboss', 'in', -10)]],
  card={'big': 'COSTS A FORTUNE', 'at': 'fortune', 'color': 'slate'})
b('esc2', SHOP, "Lesney tries everything. Fantasy cars. Giant Speed Kings. Even little cars of Disney characters. But kids keep reaching for the orange track and the loops.",
  [c('kid', [-1.2, -0.2], 'point', ['dance', 'Fantasy', 'cheer', 'orange'], prop=HOT), c('buyer', [0.6, -0.4], 'present', ['wave', 'Disney', 'shrug', 'loops'], prop=OLD, face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['Fantasy', cam('close', 'buyer', 'push', -10)], ['orange', cam('close', 'kid', 'in', 10)]],
  card={'big': 'TRY EVERYTHING', 'at': 'everything', 'color': 'sky'})
b('esc3', LESB3, "And then it gets worse. Making toys in England is getting more and more expensive. Prices go up. The British economy is in a slump. And Lesney starts losing money.",
  [c('lboss', [-5.0, -3.4], 'count', ['sad', 'expensive', 'cry', 'losing'], prop='money'), c('lexec', [-3.6, -2.6], 'facepalm', ['shrug', 'slump'], face=-1)],
  cam('mid', ['lboss', 'lexec'], 'in', 15), [['expensive', cam('close', 'lboss', 'push', 10)], ['losing', cam('close', 'lexec', 'in', -10)]],
  card={'big': 'LOSING MONEY', 'at': 'losing', 'color': 'berry'}, level=3)
b('esc3', FACT, "Machines stop. Workers go home. Toy factories in London close, one after another.",
  [c('odell', [-1.2, 0.0], 'sad', ['sleep', 'stop', 'cry', 'another'], prop=OLD), c('smith', [1.0, 0.0], 'sad', ['wave', 'home', 'facepalm', 'another'], face=-1)],
  cam('wide', ['odell', 'smith'], 'rise', 0), [['Workers', cam('mid', ['odell', 'smith'], 'in', 10)], ['another', cam('close', 'odell', 'push', 0)]],
  card={'big': 'CLOSED', 'at': 'close', 'color': 'slate'}, fx='shrug')
b('esc3', LESB3, "In the early nineteen eighties, Lesney runs out of money. The company that once sold toys to the whole world goes bankrupt. That means it can not pay its bills anymore.",
  [c('lboss', [-5.0, -3.4], 'cry', ['facepalm', 'money', 'fall', 'bankrupt'], prop='paper'), c('lexec', [-3.6, -2.6], 'sad', ['cry', 'bankrupt'], face=-1)],
  cam('mid', ['lboss', 'lexec'], 'in', 15), [['money', cam('close', 'lboss', 'push', 10)], ['bankrupt', cam('wide', ['lboss', 'lexec'], 'out', 0)]],
  card={'big': 'BANKRUPT', 'sub': 'EARLY 1980s', 'at': 'bankrupt', 'color': 'berry'}, fx='shrug')
b('esc3', ASIA, "A company from Hong Kong buys the Matchbox name. It moves the toy factories to Asia, where making cars is much cheaper.",
  [c('buyer', [-1.2, 0.0], 'present', ['cheer', 'Hong', 'point', 'Asia'], prop='toycar:old#2a6fd8'), c('engineer', [1.0, 0.0], 'type', ['wave', 'cheaper'], face=-1)],
  cam('wide', ['buyer', 'engineer'], 'truckR', 10), [['name', cam('mid', ['buyer', 'engineer'], 'in', 10)], ['cheaper', cam('close', 'buyer', 'push', 0)]],
  card={'big': 'MADE IN ASIA NOW', 'at': 'Asia', 'color': 'sky'})
b('esc3', WORK, "Jack Odell does not quit. He starts a new little toy company, named Lledo. That is his own last name, written backwards.",
  [c('odell', [-1.0, -0.4], 'proud', ['type', 'Jack', 'wink', 'backwards'], prop='sign:LLEDO', enter=[-6, -0.4])],
  cam('mid', 'odell', 'in', 10), [['Lledo', cam('close', 'odell', 'push', 0)], ['backwards', cam('wide', 'odell', 'out', 10)]],
  card={'big': 'ODELL = LLEDO', 'at': 'Lledo', 'color': 'mint'})

# ================= YOU SEE
b('yousee', PLAY, "You see, Matchbox made the perfect little copy of a real car. But kids did not want a perfect copy.",
  [c('kid', [-1.4, -1.0], 'bored', ['shrug', 'perfect', 'bored', 'kids'], prop=OLD), c('odell', [0.6, -1.0], 'present', ['think', 'perfect'], prop=OLD, face=-1)],
  cam('mid', ['kid', 'odell'], 'in', 10), [['perfect', cam('close', 'kid', 'push', 10)]],
  card={'big': 'PERFECT COPY?', 'at': 'perfect', 'color': 'slate'})
b('yousee', PLAY, "They wanted speed. Jumps. Loops. A car that wins the race. And Hot Wheels gave them exactly that.",
  [c('kid', [-1.4, -1.0], 'cheer', ['cheer', 'speed', 'dance', 'wins'], prop=HOT), c('elliot', [0.6, -1.0], 'wink', ['thumbs', 'exactly'], prop=HOT, face=-1, enter=[6, -1.0])],
  cam('mid', ['kid', 'elliot'], 'in', 10), [['speed', cam('close', 'kid', 'push', 0)], ['wins', cam('wide', ['kid', 'elliot'], 'crane', 0)]],
  card={'big': 'SPEED WINS', 'at': 'speed', 'color': 'lemon'}, fx='flash')

b('yousee', PLAY, "Matchbox cars were made to be looked at. Hot Wheels cars were made to be played with. And kids will always pick the toy that lets them play.",
  [c('kid', [-1.4, -1.0], 'present', ['think', 'looked', 'cheer', 'played', 'dance', 'play'], prop=HOT), c('odell', [0.6, -1.0], 'sad', ['shrug', 'looked', 'sigh' if False else 'facepalm', 'play'], face=-1, prop=OLD)],
  cam('mid', ['kid', 'odell'], 'orbitR', 10), [['looked', cam('close', 'odell', 'push', -10)], ['played', cam('close', 'kid', 'in', 10)]],
  card={'big': 'LOOK VS PLAY', 'at': 'played', 'color': 'mint'})
# ================= PAYOFF
b('yousee', MATHQ, "Mattel made its one billionth Hot Wheels car in nineteen ninety-one. By two thousand eight, the number was four billion. That is more than half of all the people on Earth, back then.",
  [c('elliot', [-1.0, 0.0], 'count', ['cheer', 'billionth', 'dance', 'billion', 'present', 'Earth'], prop='moneyStack' if False else HOT), c('ruth', [0.8, 0.0], 'clap', ['wave', 'billion'], face=-1)],
  cam('mid', ['elliot', 'ruth'], 'in', 10), [['billionth', cam('close', 'elliot', 'push', 10)], ['Earth', cam('wide', ['elliot', 'ruth'], 'crane', 0)]],
  card={'big': '4 BILLION', 'sub': 'HOT WHEELS CARS BY 2008', 'at': 'four', 'color': 'lemon'}, fx='flash')
b('payoff', NEWS, "Then, in nineteen ninety-seven, comes the biggest twist of all. Mattel, the maker of Hot Wheels, buys Matchbox.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'twist', 'shock', 'buys'], prop='mic', face=-1), c('elliot', [-1.6, -0.6], 'cheer', ['proud', 'Mattel', 'dance', 'buys'], prop=HOT, enter=[-6, -0.6])],
  cam('mid', ['anchor', 'elliot'], 'in', 10, focus='anchor'), [['twist', cam('close', 'anchor', 'push', -10)], ['buys', cam('close', 'elliot', 'in', 10)]],
  card={'big': '1997', 'sub': 'MATTEL BUYS MATCHBOX', 'at': 'ninety-seven', 'color': 'lemon'}, fx='flash')
b('payoff', LOT, "The little brand that once ruled the toy car world now belongs to the very company that knocked it down.",
  [c('elliot', [-0.8, 0.0], 'smug', ['wink', 'belongs', 'present', 'knocked'], prop='toycar:old#2a6fd8'), c('odell', [1.4, 0.0], 'sad', ['facepalm', 'ruled'], prop=OLD, face=-1)],
  cam('mid', ['elliot', 'odell'], 'in', 10, focus='elliot'), [['belongs', cam('close', 'elliot', 'push', 10)], ['knocked', cam('close', 'odell', 'in', -10)]],
  card={'big': 'OWNED BY ITS RIVAL', 'at': 'belongs', 'color': 'berry'})
b('payoff', WORK, "Jack Odell passed away in two thousand seven. His obituary says he simply wanted people to remember him as a very good engineer. And he was.",
  [c('odell', [-1.0, -0.4], 'proud', ['wink', 'engineer', 'thumbs', 'was'], prop=OLD)],
  cam('mid', 'odell', 'in', 10), [['engineer', cam('close', 'odell', 'push', 0)], ['was', cam('wide', 'odell', 'out', 10)]],
  card={'big': 'A GOOD ENGINEER', 'at': 'engineer', 'color': 'mint'})
b('payoff', ASIA, "Matchbox did not disappear, by the way. You can still buy those tiny cars today. They are just built far from London now, and they have a new boss.",
  [c('buyer', [-1.2, 0.0], 'present', ['wave', 'buy', 'point', 'London', 'shrug', 'boss'], prop=OLD), c('engineer', [1.0, 0.0], 'cheer', ['type', 'tiny', 'wave', 'boss'], face=-1, prop=OLD)],
  cam('wide', ['buyer', 'engineer'], 'truckL', 10), [['buy', cam('mid', ['buyer', 'engineer'], 'in', 10)], ['boss', cam('close', 'engineer', 'push', 0)]],
  card={'big': 'STILL AROUND', 'at': 'still', 'color': 'sky'})
b('payoff', SHOP, "So today, a Matchbox car and a Hot Wheels car hang on the very same shelf. Made by the very same company. And the one that nearly flew? It won.",
  [c('kid', [-1.2, -0.2], 'cheer', ['present', 'Matchbox', 'present', 'Hot', 'dance', 'won'], prop=HOT), c('buyer', [0.6, -0.4], 'wink', ['thumbs', 'company', 'clap', 'won'], prop=OLD, face=-1)],
  cam('mid', ['kid', 'buyer'], 'in', 10), [['shelf', cam('wide', ['kid', 'buyer'], 'crane', 0)], ['flew', cam('close', 'kid', 'push', 10)]],
  card={'big': 'IT WON', 'sub': 'THE ONE THAT NEARLY FLEW', 'at': 'won', 'color': 'lemon'}, fx='flash')
b('outro', LOT, "Follow for more true stories like this.",
  [c('elliot', [-1.6, 0.0], 'wave', prop=HOT), c('odell', [0.0, 0.1], 'wave', prop=OLD), c('buyer', [1.6, 0.2], 'cheer', prop=HOT, face=-1)],
  cam('wide', ['elliot', 'odell', 'buyer'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'hot_wheels_vs_matchbox', 'long': True,
  'highlight': ['Hot', 'Wheels', 'Matchbox', 'Lesney', 'Mattel', 'Superfast', 'fifty', 'million', 'flew', 'tumbled', 'friction', 'Spectraflame', 'bankrupt', 'buys', 'won', 'fast'],
  'caps': [['nineteen forty-seven', '1947'], ['nineteen fifty-three', '1953'], ['nineteen sixty-eight', '1968'], ['nineteen sixty-nine', '1969'],
           ['nineteen ninety-seven', '1997'], ['two thousand seven', '2007'], ['fifty million', '50 million'], ['five million', '5 million'],
           ['ninety-eight cents', '98 cents'], ['sixteen cars', '16 cars'], ['nineteen eighties', '1980s']],
  'cast': CAST,
  'thumb': {'top': 'ONE CAR NEARLY FLEW', 'big': '50 MILLION', 'pill': 'THEN MATCHBOX WENT BROKE', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'elliot', 'pose': 'cheer', 'prop': 'toycar:#ff8a1c', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
