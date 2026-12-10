# Generator for the 2026-12-27 long video (Walt Disney loses Oswald -> Mickey; Disney's Folly; Oswald returns 2006), 3D "cine", landscape.
# Cartoon characters of other companies are NEVER drawn: they appear only as plain text on signs/cards.
# python3 stories/2026-12-27_disney_oswald_long_build.py <out.json>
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

KC = {'type': 'town', 'sign': 'LAUGH-O-GRAM', 'window': 'CARTOONS', 'closed': True}
STATION = {'type': 'station', 'trainCol': '#2f6a4a'}
STATION_N = {**STATION, 'night': True}
STUDIO = {'type': 'startup', 'sign': 'DISNEY BROS.', 'board': 'DRAW!\nDRAW!\nDRAW!'}
STUDIO_N = {**STUDIO, 'night': True}
STUDIO2 = {'type': 'startup', 'sign': 'DISNEY BROS.', 'board': 'NEW\nCHARACTER?'}
LAB = {'type': 'lab', 'board': 'SOUND +\nPICTURE'}
UNIVERSAL = {'type': 'hq', 'sign': 'UNIVERSAL'}
UNIBOARD = {'type': 'boardroom', 'sign': 'UNIVERSAL', 'screen': 'OSWALD\n= OURS'}
NYOFFICE = {'type': 'boardroom', 'sign': 'NEW YORK', 'screen': 'NEW DEAL:\nLESS MONEY'}
NYOFFICE2 = {'type': 'boardroom', 'sign': 'NEW YORK', 'screen': 'YOUR\nARTISTS?\nMINE.'}
CINEMA = {'type': 'concert', 'screen': 'TROLLEY\nTROUBLES'}
CINEMA2 = {'type': 'concert', 'screen': 'STEAMBOAT\nWILLIE'}
CINEMA3 = {'type': 'concert', 'screen': 'SNOW WHITE\n1937'}
OSCARS = {'type': 'concert', 'screen': '1 BIG OSCAR\n+ 7 SMALL'}
NEWS = {'type': 'newsroom', 'screen': '"DISNEY\'S\nFOLLY"', 'sign': 'HOLLYWOOD NEWS'}
NEWS06 = {'type': 'newsroom', 'screen': 'THE RABBIT\nIS BACK', 'sign': 'NEWS 2006'}
BANK = {'type': 'boardroom', 'sign': 'BANK', 'screen': 'LOAN?'}
CASTLE = {'type': 'castle', 'flag': '#e03a3a', 'golden': True}
STADIUM = {'type': 'stadium', 'score': 'NFL'}
HOME = {'type': 'living', 'tv': False, 'wall': '#e8dcc0'}
LOT = {'type': 'lot', 'props': [{'type': 'gameBoxStack', 'at': [-2.6, -1.2], 'n': 8, 'text': 'FILM'}]}

CAST = {
 'walt': {'preset': 'artist1', 'skin': '#f2c4a0', 'hair': '#3a2418', 'hairStyle': 'slick', 'mustache': True, 'hat': None, 'outfit': None, 'shirt': '#ffffff', 'vest': '#6b4a32', 'tie': '#c8352b', 'pants': '#4a3a30'},
 'roy': {'preset': 'banker1', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'slick', 'vest': '#3b4f7a', 'tie': '#2f6fd8', 'glasses': True, 'build': 'slim'},
 'ub': {'preset': 'artist2', 'skin': '#f5d0b0', 'hair': '#a0522d', 'hairStyle': 'curly', 'lashes': False, 'earrings': None, 'hat': None, 'glasses': True, 'shirt': '#7fd3ff', 'apron': '#f4f0e6'},
 'mintz': {'preset': 'investor2', 'skin': '#f0c8a8', 'hair': '#2e211b', 'hairStyle': 'bald', 'mustache': True, 'glasses': True, 'build': 'round', 'hat': None, 'jacket': '#1d1d24', 'bowtie': '#ffd23f'},
 'lillian': {'preset': 'popstar2', 'hair': '#3a2418', 'hairStyle': 'bob', 'dress': '#2f6fd8', 'shirt': '#2f6fd8', 'necklace': '#ffffff'},
 'boss': {'preset': 'ceo1', 'skin': '#f0c8a8', 'hair': '#c8c8c8', 'hairStyle': 'swoop', 'beard': False, 'jacket': '#5a6270', 'tie': '#2f6fd8', 'glasses': True},
 'banker': {'preset': 'banker2', 'skin': '#f0c8a8', 'hair': '#2e211b', 'hairStyle': 'slick', 'lashes': False, 'earrings': None, 'freckles': False, 'mustache': True, 'vest': '#2b3a5a', 'build': 'round'},
 'critic': {'preset': 'reporter1', 'jacket': '#5a6270', 'hat': {'type': 'cowboy', 'color': '#5a4a3a'}},
 'anchor': {'preset': 'host2', 'jacket': '#2f6fd8'},
 'fan': {'preset': 'student1', 'hairStyle': 'spiky', 'hair': '#3b2416', 'shirt': '#ff8a3d', 'outfit': None},
 'fan2': {'preset': 'grandma1', 'dress': '#ff4f7b', 'shirt': '#ff4f7b'},
 'iger': {'preset': 'ceo2', 'skin': '#f2c4a0', 'hair': '#c8c8c8', 'hairStyle': 'swoop', 'lashes': False, 'earrings': None, 'jacket': '#1d1d24', 'tie': '#c8352b', 'build': None},
 'michaels': {'preset': 'reporter2', 'skin': '#f2c4a0', 'hair': '#3a2418', 'hairStyle': 'slick', 'lashes': False, 'jacket': '#c8352b', 'hat': {'type': 'headset', 'color': '#1d1d24'}},
 'lantz': {'preset': 'artist1', 'skin': '#f5d0b0', 'hair': '#d9a040', 'hairStyle': 'swoop', 'hat': {'type': 'beret', 'color': '#2f6fd8'}, 'shirt': '#ffd23f'},
 'presenter': {'preset': 'host1', 'jacket': '#1d1d24'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', NYOFFICE2, "Walt Disney once lost his most famous cartoon character. And it wasn't Mickey Mouse.",
  [c('mintz', [-5.0, -3.4], 'smug', ['laugh', 'lost'], prop='sign:OSWALD'), c('walt', [-3.6, -2.6], 'shock', ['cry', 'Mickey'], face=-1)],
  cam('mid', ['mintz', 'walt'], 'in', 20, focus='walt'), [['lost', cam('close', 'walt', 'push', -10)]],
  card={'big': 'LOST HIS STAR', 'sub': 'NOT MICKEY', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', NYOFFICE2, "It was a lucky rabbit. And a businessman took it away from him, together with almost all of his artists. In one single meeting.",
  [c('mintz', [-5.0, -3.4], 'count', ['point', 'artists', 'smug', 'single'], prop='contract'), c('walt', [-3.6, -2.6], 'angry', ['slam', 'artists', 'sad', 'single'], face=-1)],
  cam('mid', ['mintz', 'walt'], 'orbitR', 15, focus='mintz'), [['artists', cam('close', 'mintz', 'push', 10)], ['single', cam('close', 'walt', 'in', -15)]],
  card={'big': 'ONE MEETING', 'at': 'single', 'color': 'slate'})
b('hook', STATION_N, "So Walt sat on a train home, with nothing. And somewhere on that ride, he came up with a little mouse.",
  [c('walt', [-1.0, 0.0], 'sad', ['think', 'somewhere', 'excited', 'mouse'], prop='paper')],
  cam('mid', 'walt', 'in', 10), [['somewhere', cam('close', 'walt', 'push', 0)], ['mouse', cam('mid', 'walt', 'orbitL', 15)]],
  card={'big': 'A LITTLE MOUSE', 'at': 'mouse', 'color': 'mint'})
b('hook', CASTLE, "And years later, the rabbit came back home. In a trade for a football announcer. This is the true story of the rabbit that Disney lost, and the mouse that won.",
  [c('walt', [-1.2, 0.4], 'proud', ['wave', 'home', 'cheer', 'won'], prop='sign:OSWALD'), c('michaels', [1.4, 0.4], 'talk', ['shock', 'football', 'laugh', 'won'], prop='mic', face=-1, enter=[6, 0.4], enterAt='football')],
  cam('wide', ['walt', 'michaels'], 'crane', 0), [['football', cam('mid', 'michaels', 'in', -10)], ['true', cam('wide', ['walt', 'michaels'], 'orbitR', 15)]],
  card={'big': 'TRADED', 'sub': 'FOR A FOOTBALL ANNOUNCER', 'at': 'trade', 'color': 'lemon'})

# ================= SETUP 1: Kansas City -> Hollywood
b('setup', KC, "Let's go back to Kansas City, in the early nineteen-twenties. A young man named Walt Disney runs a small cartoon studio called Laugh-O-Gram.",
  [c('walt', [-1.6, -1.2], 'wave', ['present', 'studio'], prop='paper', enter=[-6, -1.2])],
  cam('wide', 'walt', 'truckR', 10), [['Walt', cam('mid', 'walt', 'in', 20)]],
  card={'big': 'WALT DISNEY', 'sub': 'KANSAS CITY', 'at': 'Walt', 'color': 'mint'})
b('setup', KC, "Walt loves to draw. Animals, funny faces, little stories. And he wants to make them move on the big screen.",
  [c('walt', [-1.6, -1.2], 'write', ['present', 'faces', 'excited', 'move'], prop='pen')],
  cam('mid', 'walt', 'orbitL', 15), [['faces', cam('close', 'walt', 'push', 0)]])
b('setup', KC, "A cartoon back then is made by drawing every tiny movement on a separate sheet of paper. Thousands of drawings for just a few minutes. No computers. Just pencils.",
  [c('walt', [-1.6, -1.2], 'count', ['write', 'Thousands', 'facepalm', 'pencils'], prop='paper')],
  cam('close', 'walt', 'in', 10), [['Thousands', cam('mid', 'walt', 'truckR', 15)]],
  card={'big': 'THOUSANDS OF DRAWINGS', 'at': 'Thousands', 'color': 'lemon'})
b('setup', KC, "But making cartoons costs money. And in nineteen twenty-three, the little studio runs out of it. It has to shut down.",
  [c('walt', [-1.6, -1.2], 'sad', ['shrug', 'money', 'cry', 'shut'], prop='paper')],
  cam('mid', 'walt', 'out', 10), [['shut', cam('wide', 'walt', 'out', 0)]],
  card={'big': 'CLOSED', 'sub': '1923', 'at': 'shut', 'color': 'slate'}, fx='shake')
b('setup', KC, "Imagine your lemonade stand going broke. And instead of giving up, you decide to open a bigger one. In the biggest lemonade city in the world.",
  [c('walt', [-1.6, -1.2], 'shrug', ['determined', 'instead', 'excited', 'biggest'], prop='coffee')],
  cam('mid', 'walt', 'orbitR', 10), [['instead', cam('close', 'walt', 'push', 10)], ['biggest', cam('wide', 'walt', 'crane', 0)]])
b('setup', STATION, "So Walt packs a bag and takes the train to Hollywood. According to Disney's own history, he has about forty dollars in his pocket.",
  [c('walt', [-1.6, 0.2], 'determined', ['wave', 'Hollywood', 'count', 'forty'], prop='bag', move=[['Hollywood', [0.4, 0.2]]])],
  cam('wide', 'walt', 'truckR', 10), [['Hollywood', cam('mid', 'walt', 'in', 10)], ['forty', cam('close', 'walt', 'push', 0)]],
  card={'big': '~$40', 'sub': 'OFF TO HOLLYWOOD', 'at': 'forty', 'color': 'lemon'})
b('setup', STUDIO, "In Hollywood, he starts a new studio with his big brother Roy. Roy is the money guy. Walt is the idea guy.",
  [c('walt', [-1.4, -1.0], 'pitch', ['excited', 'idea'], prop='paper'), c('roy', [1.4, -1.0], 'count', ['nervous', 'money', 'smile', 'idea'], prop='money', face=-1, enter=[6, -1.0])],
  cam('wide', ['walt', 'roy'], 'in', 10), [['Roy', cam('mid', 'roy', 'in', -10)], ['idea', cam('close', 'walt', 'push', 10)]],
  card={'big': 'ROY DISNEY', 'sub': 'THE MONEY GUY', 'at': 'Roy', 'color': 'mint'})
b('setup', STUDIO, "And Walt's best artist joins them. A super fast drawer named Ub Iwerks. People said he could draw like lightning.",
  [c('ub', [0.2, -1.0], 'write', ['proud', 'fast', 'type', 'lightning'], prop='pen', enter=[6, -1.0]), c('walt', [-1.6, -1.0], 'clap', ['point', 'Ub'], prop='paper')],
  cam('mid', ['walt', 'ub'], 'in', 10, focus='ub'), [['Ub', cam('close', 'ub', 'push', -10)]],
  card={'big': 'UB IWERKS', 'sub': 'SUPER FAST ARTIST', 'at': 'Ub', 'color': 'mint'})

# ================= SETUP 2: Oswald
b('setup', STUDIO, "Their first big series mixes a real girl with cartoon animals. It's called the Alice Comedies. It's a start. But Walt wants a cartoon star of his very own.",
  [c('walt', [-1.4, -1.0], 'present', ['proud', 'Alice', 'think', 'star'], prop='clapper'), c('ub', [1.0, -1.0], 'write', ['laugh', 'animals'], prop='pen', face=-1)],
  cam('mid', ['walt', 'ub'], 'in', 10, focus='walt'), [['Alice', cam('close', 'walt', 'push', 10)], ['star', cam('mid', ['walt', 'ub'], 'orbitR', 10)]],
  card={'big': 'ALICE COMEDIES', 'at': 'Alice', 'color': 'lemon'})
b('setup', NYOFFICE, "Now Walt needs someone to sell his cartoons to the movie theaters. That job goes to a businessman in New York called Charles Mintz.",
  [c('mintz', [-5.0, -3.4], 'smug', ['count', 'sell', 'proud', 'Mintz'], prop='money')],
  cam('mid', 'mintz', 'in', 15), [['Mintz', cam('close', 'mintz', 'push', 10)]],
  card={'big': 'CHARLES MINTZ', 'sub': 'THE BUSINESSMAN', 'at': 'Charles', 'color': 'berry'})
b('setup', NYOFFICE, "Mintz has a deal with a big movie company, Universal. And in nineteen twenty-seven, they want a brand new cartoon star.",
  [c('mintz', [-5.0, -3.4], 'phone', ['point', 'Universal', 'excited', 'star'], prop='phone')],
  cam('close', 'mintz', 'orbitR', 10), [['Universal', cam('mid', 'mintz', 'in', 15)]],
  card={'big': 'UNIVERSAL', 'sub': 'WANTS A NEW STAR', 'at': 'Universal', 'color': 'lemon'})
b('setup', STUDIO, "Mintz says there are already too many cartoon cats. So Walt and Ub create a rabbit. A happy, bouncy rabbit with long ears.",
  [c('walt', [-1.4, -1.0], 'think', ['shrug', 'cats', 'present', 'rabbit'], prop='paper'), c('ub', [1.0, -1.0], 'write', ['laugh', 'cats', 'cheer', 'ears'], prop='pen', face=-1)],
  cam('mid', ['walt', 'ub'], 'in', 10), [['cats', cam('close', 'walt', 'push', 10)], ['ears', cam('close', 'ub', 'in', -10)]],
  card={'big': 'NO MORE CATS', 'at': 'cats', 'color': 'slate'})
b('setup', STUDIO, "They call him Oswald the Lucky Rabbit. And Universal promises to take twenty-six Oswald cartoons.",
  [c('walt', [-1.4, -1.0], 'present', ['proud', 'Lucky'], prop='sign:OSWALD'), c('ub', [1.0, -1.0], 'clap', face=-1)],
  cam('close', 'walt', 'in', 10), [['Lucky', cam('mid', ['walt', 'ub'], 'orbitL', 10)]],
  card={'big': 'OSWALD', 'sub': 'THE LUCKY RABBIT', 'at': 'Oswald', 'color': 'mint'})
b('setup', UNIBOARD, "But the first Oswald cartoon? Universal doesn't like it. Rejected.",
  [c('boss', [-5.0, -3.4], 'disgust', ['slam', 'Rejected'], prop='paper'), c('walt', [-3.6, -2.6], 'shock', ['sad', 'Rejected'], face=-1)],
  cam('mid', ['boss', 'walt'], 'in', 20), [['Rejected', cam('close', 'boss', 'push', 10)]],
  card={'big': 'REJECTED', 'at': 'Rejected', 'color': 'berry'}, fx='shake')
b('setup', STUDIO_N, "So Walt and his team try again. They work late into the night, drawing, fixing, redrawing.",
  [c('walt', [-1.4, -1.0], 'write', ['determined', 'night', 'facepalm', 'redrawing'], prop='pen'), c('ub', [1.0, -1.0], 'type', ['sleep', 'night', 'write', 'fixing'], prop='paper', face=-1)],
  cam('mid', ['walt', 'ub'], 'orbitR', 10), [['night', cam('close', 'ub', 'push', -10)], ['redrawing', cam('close', 'walt', 'in', 10)]])
b('setup', CINEMA, "The next one is called Trolley Troubles. Oswald drives a wobbly trolley, a kind of street train, and everything goes wrong. And it's a smash. In fact, it becomes Universal's biggest cartoon success so far.",
  [c('fan', [-1.6, 0.6], 'laugh', ['dance', 'smash', 'cheer', 'success'], prop='popcorn'), c('fan2', [1.6, 0.6], 'laugh', ['clap', 'smash'], prop='popcorn', face=-1)],
  cam('wide', ['fan', 'fan2'], 'in', 0), [['smash', cam('mid', 'fan', 'in', 10)], ['success', cam('wide', ['fan', 'fan2'], 'orbitR', 10)]],
  card={'big': 'A SMASH HIT', 'at': 'smash', 'color': 'lemon'}, fx='flash')
b('setup', CINEMA, "People love Oswald. Soon there are Oswald toys, Oswald candy, even Oswald pins. Walt finally has a star.",
  [c('fan2', [1.6, 0.6], 'present', ['cheer', 'candy'], prop='sign:OSWALD', face=-1), c('walt', [-1.0, 0.2], 'proud', ['dance', 'star'], enter=[-6, 0.2])],
  cam('mid', ['walt', 'fan2'], 'in', 10, focus='fan2'), [['candy', cam('close', 'fan2', 'push', -10)], ['star', cam('close', 'walt', 'in', 10)]],
  card={'big': 'A STAR!', 'at': 'star', 'color': 'mint'})

# ================= MOCK: the New York meeting
b('mock', STATION, "February, nineteen twenty-eight. Walt is just twenty-six years old, proud and full of hope. He takes the train to New York. His plan: ask Mintz for a little more money per cartoon.",
  [c('walt', [-1.6, 0.2], 'excited', ['wave', 'train', 'pitch', 'money'], prop='briefcase', move=[['York', [0.4, 0.2]]])],
  cam('wide', 'walt', 'truckR', 10), [['train', cam('mid', 'walt', 'in', 10)], ['money', cam('close', 'walt', 'push', 0)]],
  card={'big': 'FEBRUARY 1928', 'sub': 'OFF TO NEW YORK', 'at': 'February', 'color': 'lemon'})
b('mock', STATION, "After all, Oswald is a hit. What could possibly go wrong?",
  [c('walt', [0.4, 0.2], 'wink', ['proud', 'wrong'], prop='briefcase')],
  cam('close', 'walt', 'orbitL', 10))
b('mock', NYOFFICE, "Walt walks into the office. And Mintz says: more money? No. You'll get less. About twenty percent less.",
  [c('walt', [-3.6, -2.6], 'pitch', ['shock', 'less'], prop='briefcase', face=-1, enter=[0, -1.0]), c('mintz', [-5.0, -3.4], 'cross', ['laugh', 'No', 'point', 'twenty'], prop='contract')],
  cam('mid', ['mintz', 'walt'], 'in', 20, focus='mintz'), [['No', cam('close', 'mintz', 'push', 10)], ['twenty', cam('close', 'walt', 'in', -15)]],
  card={'big': '20% LESS', 'at': 'twenty', 'color': 'berry'}, fx='shake')
b('mock', NYOFFICE, "Walt says no way. And that's when Mintz shows his secret move.",
  [c('walt', [-3.6, -2.6], 'angry', ['slam', 'way'], face=-1), c('mintz', [-5.0, -3.4], 'smug', ['wink', 'secret'], prop='contract')],
  cam('mid', ['walt', 'mintz'], 'orbitR', 10), [['secret', cam('close', 'mintz', 'push', 0)]])
b('mock', NYOFFICE2, "Behind Walt's back, Mintz's people had been talking to Walt's artists. And most of them have agreed to work for Mintz instead.",
  [c('mintz', [-5.0, -3.4], 'present', ['laugh', 'artists', 'count', 'most'], prop='contract'), c('walt', [-3.6, -2.6], 'shock', ['scared', 'most'], face=-1)],
  cam('mid', ['mintz', 'walt'], 'in', 15, focus='mintz'), [['artists', cam('close', 'walt', 'push', -10)], ['most', cam('close', 'mintz', 'in', 10)]],
  card={'big': 'YOUR ARTISTS?', 'sub': 'NOW MINE', 'at': 'artists', 'color': 'berry'}, fx='shake')
b('mock', NYOFFICE2, "And then the worst part. Oswald doesn't even belong to Walt. In the contract, the rabbit belongs to Universal.",
  [c('mintz', [-5.0, -3.4], 'point', ['smug', 'contract', 'laugh', 'Universal'], prop='contract'), c('walt', [-3.6, -2.6], 'sad', ['cry', 'Universal'], face=-1)],
  cam('close', 'walt', 'in', -10), [['contract', cam('close', 'mintz', 'push', 10)], ['Universal', cam('mid', ['mintz', 'walt'], 'out', 10)]],
  card={'big': 'NOT YOURS', 'sub': 'OSWALD BELONGS TO UNIVERSAL', 'at': 'belong', 'color': 'slate'})
b('mock', NYOFFICE2, "So Mintz basically says: take the deal, or lose your rabbit and your team.",
  [c('mintz', [-5.0, -3.4], 'hips', ['smug', 'lose'], prop='sign:OSWALD'), c('walt', [-3.6, -2.6], 'determined', ['angry', 'team'], face=-1)],
  cam('mid', ['mintz', 'walt'], 'orbitL', 15, focus='mintz'), [['lose', cam('close', 'walt', 'push', -10)]],
  card={'big': 'TAKE IT OR LOSE IT', 'at': 'take', 'color': 'berry'})
b('mock', NYOFFICE2, "Imagine building a sandcastle, and someone tells you: nice castle. It's mine now. Also, I'm taking your shovel.",
  [c('mintz', [-5.0, -3.4], 'laugh', ['wave', 'mine', 'smug', 'shovel']), c('walt', [-3.6, -2.6], 'facepalm', ['cry', 'shovel'], face=-1)],
  cam('mid', ['mintz', 'walt'], 'in', 10), [['mine', cam('close', 'mintz', 'push', 10)], ['shovel', cam('close', 'walt', 'in', -10)]])
b('mock', NYOFFICE2, "Walt says no. He walks away from the deal. And from Oswald.",
  [c('walt', [-3.6, -2.6], 'determined', ['hips', 'no', 'wave', 'Oswald'], face=-1, move=[['walks', [0.0, -1.0]]]), c('mintz', [-5.0, -3.4], 'shock', ['shrug', 'Oswald'], prop='sign:OSWALD')],
  cam('mid', ['walt', 'mintz'], 'truckR', 10, focus='walt'), [['walks', cam('wide', ['walt', 'mintz'], 'out', 0)]],
  card={'big': 'WALKING AWAY', 'at': 'walks', 'color': 'mint'})
b('mock', NYOFFICE2, "Most people would have just signed. A smaller paycheck is still a paycheck. But Walt is stubborn. And he's already thinking about what comes next.",
  [c('walt', [0.0, -1.0], 'determined', ['cross', 'stubborn', 'think', 'next'], face=-1), c('mintz', [-5.0, -3.4], 'confused', ['shrug', 'stubborn'], prop='contract')],
  cam('mid', 'walt', 'orbitR', 10), [['stubborn', cam('close', 'walt', 'push', 0)], ['next', cam('mid', 'walt', 'in', 10)]],
  card={'big': 'STUBBORN', 'at': 'stubborn', 'color': 'lemon'})
b('mock', STUDIO, "Only one of the top artists stays loyal to Walt. Ub Iwerks.",
  [c('ub', [1.0, -1.0], 'proud', ['wave', 'loyal'], prop='pen', face=-1), c('roy', [-1.4, -1.0], 'nervous', ['clap', 'Ub'], prop='money')],
  cam('mid', ['ub', 'roy'], 'in', 10, focus='ub'), [['Ub', cam('close', 'ub', 'push', -10)]],
  card={'big': 'ONLY UB STAYED', 'at': 'Ub', 'color': 'mint'})

# ================= ESC 1: the mouse
b('esc1', STATION_N, "Now Walt has to ride the train home. All the way across America. That takes days. No rabbit. Almost no team. And he has to tell his brother.",
  [c('walt', [-1.0, 0.0], 'sad', ['sit', 'rabbit', 'nervous', 'brother'], prop='briefcase')],
  cam('mid', 'walt', 'in', 15), [['rabbit', cam('close', 'walt', 'push', 0)]], level=1)
b('esc1', STATION_N, "But on that train ride, Walt does what he does best. He draws. He needs a new character. One that nobody can ever take away from him.",
  [c('walt', [-1.0, 0.0], 'write', ['think', 'new', 'determined', 'nobody'], prop='paper')],
  cam('close', 'walt', 'orbitR', 10), [['new', cam('mid', 'walt', 'in', 15)], ['nobody', cam('close', 'walt', 'push', 0)]], level=1,
  card={'big': 'NEVER AGAIN', 'sub': 'THIS ONE STAYS MINE', 'at': 'nobody', 'color': 'mint'})
b('esc1', STATION_N, "On that ride, the idea for a little mouse is born.",
  [c('walt', [-1.0, 0.0], 'excited', ['present', 'mouse'], prop='sign:MOUSE!')],
  cam('mid', 'walt', 'crane', 10), [['mouse', cam('close', 'walt', 'push', 0)]], level=1,
  card={'big': 'A MOUSE!', 'at': 'mouse', 'color': 'lemon'}, fx='flash')
b('esc1', HOME, "According to the story Disney tells, Walt first wanted to call him Mortimer. And his wife Lillian said: no. Too fancy. How about Mickey?",
  [c('walt', [-1.2, -0.8], 'present', ['proud', 'Mortimer'], prop='sign:MORTIMER'), c('lillian', [1.2, -0.8], 'disgust', ['shrug', 'fancy', 'excited', 'Mickey'], face=-1, enter=[6, -0.8])],
  cam('mid', ['walt', 'lillian'], 'in', 10, focus='walt'), [['Lillian', cam('close', 'lillian', 'push', -10)], ['Mickey', cam('mid', ['walt', 'lillian'], 'orbitL', 10)]], level=1,
  card={'big': 'MORTIMER?', 'sub': 'NO. MICKEY.', 'at': 'Mortimer', 'color': 'mint'})
b('esc1', HOME, "Can you imagine? Mortimer Mouse. It just doesn't have the same ring to it.",
  [c('lillian', [1.2, -0.8], 'laugh', ['wink', 'ring'], face=-1), c('walt', [-1.2, -0.8], 'facepalm', ['laugh', 'ring'], prop='sign:MICKEY')],
  cam('mid', ['lillian', 'walt'], 'orbitR', 10), [['Mortimer', cam('close', 'walt', 'push', 10)]], level=1)
b('esc1', STUDIO_N, "Back in Hollywood, Ub starts drawing the mouse in secret. Because some of the artists who are leaving for Mintz are still working in the same studio.",
  [c('ub', [1.0, -1.0], 'write', ['suspicious', 'secret', 'nervous', 'same'], prop='paper', face=-1), c('walt', [-1.4, -1.0], 'wink', ['suspicious', 'same'])],
  cam('mid', ['ub', 'walt'], 'in', 10, focus='ub'), [['secret', cam('close', 'ub', 'push', -10)], ['same', cam('close', 'walt', 'in', 10)]], level=1,
  card={'big': 'TOP SECRET', 'at': 'secret', 'color': 'berry'})
b('esc1', STUDIO_N, "Picture that. Drawing the world's most famous mouse, and hiding the pages every time somebody walks by.",
  [c('ub', [1.0, -1.0], 'scared', ['write', 'hiding', 'wink', 'walks'], prop='paper', face=-1), c('fan', [-2.0, -1.2], 'suspicious', face=1, enter=[-6, -1.2], enterAt='hiding')],
  cam('mid', ['ub', 'fan'], 'orbitL', 10, focus='ub'), [['hiding', cam('close', 'ub', 'push', -10)]], level=1)

# ================= ESC 2: sound
b('esc2', LAB, "The first two Mickey cartoons are silent. And nobody wants to buy them.",
  [c('walt', [-1.2, -0.8], 'present', ['sad', 'nobody'], prop='clapper'), c('roy', [1.2, -0.8], 'count', ['facepalm', 'nobody'], prop='money', face=-1)],
  cam('mid', ['walt', 'roy'], 'in', 10), [['nobody', cam('close', 'roy', 'push', -10)]], level=2,
  card={'big': 'NO BUYERS', 'at': 'nobody', 'color': 'slate'})
b('esc2', LAB, "But Walt has noticed something new. Movies are starting to have sound. Real sound, matched to the picture. So he thinks: what if a cartoon had sound too? Every step, every whistle, perfectly in time.",
  [c('walt', [-1.2, -0.8], 'think', ['excited', 'sound', 'point', 'whistle', 'dance', 'time'], prop='mic'), c('ub', [1.2, -0.8], 'write', ['surprised', 'whistle'], prop='pen', face=-1)],
  cam('mid', ['walt', 'ub'], 'orbitR', 10, focus='walt'), [['sound', cam('close', 'walt', 'push', 10)], ['whistle', cam('close', 'ub', 'in', -10)], ['time', cam('mid', ['walt', 'ub'], 'out', 0)]], level=2,
  card={'big': 'SOUND!', 'at': 'sound', 'color': 'lemon'})
b('esc2', CINEMA2, "November eighteenth, nineteen twenty-eight. New York. A cartoon called Steamboat Willie hits the screen. The mouse whistles. The music matches every move.",
  [c('fan', [-1.6, 0.6], 'surprised', ['laugh', 'whistles', 'dance', 'music'], prop='popcorn'), c('fan2', [1.6, 0.6], 'shock', ['cheer', 'music'], face=-1)],
  cam('wide', ['fan', 'fan2'], 'in', 0), [['Steamboat', cam('mid', 'fan', 'in', 10)], ['music', cam('wide', ['fan', 'fan2'], 'orbitR', 10)]], level=2,
  card={'big': 'NOV 18, 1928', 'sub': 'STEAMBOAT WILLIE', 'at': 'November', 'color': 'lemon'}, fx='flash')
b('esc2', CINEMA2, "And the squeaky voice of the mouse? That's Walt himself. He did Mickey's voice for many years.",
  [c('walt', [0.4, 0.2], 'talk', ['laugh', 'squeaky', 'wink', 'himself'], prop='mic', face=-1, enter=[6, 0.2]), c('fan', [-1.6, 0.6], 'surprised', ['laugh', 'himself'], prop='popcorn')],
  cam('mid', ['walt', 'fan'], 'in', 10, focus='walt'), [['squeaky', cam('close', 'walt', 'push', -10)], ['himself', cam('close', 'fan', 'in', 10)]], level=2,
  card={'big': 'VOICE: WALT', 'at': 'Walt', 'color': 'mint'})
b('esc2', CINEMA2, "It's the first cartoon with fully matched sound. People have never seen anything like it. Mickey Mouse becomes a star overnight. And within a few years, he is famous all over the world.",
  [c('fan', [-1.6, 0.6], 'cheer', ['dance', 'star'], prop='sign:MICKEY'), c('walt', [0.4, 0.2], 'proud', ['wave', 'overnight'], face=-1, enter=[6, 0.2])],
  cam('wide', ['fan', 'walt'], 'crane', 0), [['first', cam('mid', 'fan', 'in', 10)], ['overnight', cam('close', 'walt', 'push', -10)]], level=2,
  card={'big': 'STAR OVERNIGHT', 'at': 'star', 'color': 'mint'})
b('esc2', CINEMA2, "Theaters all over America want the mouse. Soon there are Mickey toys, Mickey watches, and Mickey fan clubs for kids.",
  [c('fan', [-1.6, 0.6], 'present', ['cheer', 'toys', 'dance', 'clubs'], prop='sign:MICKEY'), c('fan2', [1.6, 0.6], 'excited', ['clap', 'watches'], prop='sign:FAN CLUB', face=-1)],
  cam('wide', ['fan', 'fan2'], 'orbitL', 10), [['toys', cam('mid', 'fan', 'in', 10)], ['clubs', cam('close', 'fan2', 'push', -10)]], level=2,
  card={'big': 'MICKEY MANIA', 'at': 'toys', 'color': 'mint'})
b('esc2', NYOFFICE, "And Charles Mintz, the man who took Oswald? Here's the crazy part. He doesn't keep the rabbit for long either.",
  [c('mintz', [-5.0, -3.4], 'smug', ['nervous', 'crazy', 'shock', 'either'], prop='sign:OSWALD')],
  cam('close', 'mintz', 'in', 15), [['crazy', cam('mid', 'mintz', 'orbitR', 10)]], level=2,
  card={'big': 'PLOT TWIST', 'at': 'crazy', 'color': 'berry'})
b('esc2', UNIBOARD, "Universal owns Oswald, remember? And Universal decides it doesn't need Mintz anymore. They end his deal and give Oswald to a different artist, Walter Lantz.",
  [c('boss', [-5.0, -3.4], 'point', ['wave', 'end', 'present', 'Lantz'], prop='sign:OSWALD'), c('mintz', [-3.6, -2.6], 'shock', ['cry', 'end'], face=-1), c('lantz', [-2.2, -1.8], 'excited', ['cheer', 'Lantz'], prop='pen', face=-1, enter=[2, 0], enterAt='different')],
  cam('mid', ['boss', 'mintz', 'lantz'], 'in', 15, focus='mintz'), [['end', cam('close', 'mintz', 'push', -10)], ['Lantz', cam('close', 'lantz', 'in', -10)]], level=2,
  card={'big': 'MINTZ IS OUT', 'at': 'end', 'color': 'berry'}, fx='shake')
b('esc2', UNIBOARD, "So the man who took the rabbit from Walt? Lost the rabbit himself, about a year later.",
  [c('mintz', [-3.6, -2.6], 'cry', ['facepalm', 'himself'], face=-1), c('boss', [-5.0, -3.4], 'smug', ['laugh', 'himself'], prop='sign:OSWALD')],
  cam('close', 'mintz', 'in', -10), [['himself', cam('mid', ['mintz', 'boss'], 'out', 10)]], level=2,
  card={'big': 'KARMA', 'at': 'himself', 'color': 'lemon'})

# ================= ESC 3: Disney's Folly + Oscars + Disneyland
b('esc3', STUDIO2, "Meanwhile, Walt keeps going bigger. In the nineteen-thirties he has a crazy idea. A cartoon, not a few minutes long, but as long as a real movie.",
  [c('walt', [-1.4, -1.0], 'pitch', ['excited', 'bigger', 'present', 'movie'], prop='clapper'), c('roy', [1.4, -1.0], 'shock', ['nervous', 'movie'], prop='money', face=-1)],
  cam('wide', ['walt', 'roy'], 'in', 10, focus='walt'), [['bigger', cam('mid', 'walt', 'in', 15)], ['movie', cam('close', 'roy', 'push', -10)]], level=3,
  card={'big': 'A FULL-LENGTH CARTOON?', 'at': 'long', 'color': 'lemon'})
b('esc3', STUDIO2, "The story? Snow White and the Seven Dwarfs. Nobody has ever made a full-length cartoon movie in color with sound like this.",
  [c('walt', [-1.4, -1.0], 'present', ['proud', 'Snow', 'count', 'Seven'], prop='sign:SNOW WHITE'), c('ub', [1.4, -1.0], 'write', ['surprised', 'Nobody'], prop='pen', face=-1)],
  cam('mid', ['walt', 'ub'], 'orbitR', 10), [['Snow', cam('close', 'walt', 'push', 10)], ['Nobody', cam('mid', 'ub', 'in', -10)]], level=3,
  card={'big': 'SNOW WHITE', 'sub': 'THE FIRST OF ITS KIND', 'at': 'Snow', 'color': 'mint'})
b('esc3', NEWS, "And Hollywood laughs. People call it Disney's Folly. A folly means a silly, crazy mistake. Who would sit for over an hour watching a cartoon?",
  [c('critic', [1.6, -0.6], 'laugh', ['point', 'Folly', 'smug', 'hour'], prop='paper', face=-1), c('anchor', [-1.6, -0.6], 'talk', ['laugh', 'mistake'], prop='mic')],
  cam('mid', ['critic', 'anchor'], 'in', 10, focus='critic'), [['Folly', cam('close', 'critic', 'push', -10)], ['hour', cam('mid', ['critic', 'anchor'], 'orbitL', 10)]], level=3,
  card={'big': '"DISNEY\'S FOLLY"', 'sub': 'A CRAZY MISTAKE', 'at': 'Folly', 'color': 'slate'}, fx='shake')
b('esc3', STUDIO2, "The movie takes about three years. About seven hundred fifty artists. Nearly two million separate paintings. And it costs about one and a half million dollars. In the middle of the Great Depression, a time when lots of people had no money at all.",
  [c('walt', [-1.4, -1.0], 'count', ['write', 'artists', 'nervous', 'million', 'determined', 'Depression'], prop='paper'), c('roy', [1.4, -1.0], 'count', ['dizzy', 'half', 'cry', 'money'], prop='money', face=-1)],
  cam('mid', ['walt', 'roy'], 'in', 10), [['artists', cam('close', 'walt', 'push', 10)], ['half', cam('close', 'roy', 'in', -10)], ['Depression', cam('wide', ['walt', 'roy'], 'out', 0)]], level=3,
  card={'big': '~$1.5 MILLION', 'sub': '750 ARTISTS, 3 YEARS', 'at': 'half', 'color': 'berry'})
b('esc3', BANK, "The money runs out before the movie is done. So the Disney brothers have to go to the bank and borrow even more. Roy is sweating. If this movie flops, the studio is finished.",
  [c('roy', [-3.6, -2.6], 'nervous', ['pitch', 'borrow', 'scared', 'flops'], prop='contract', face=-1), c('banker', [-5.0, -3.4], 'suspicious', ['count', 'more', 'cross', 'finished'], prop='money')],
  cam('mid', ['roy', 'banker'], 'in', 20, focus='roy'), [['borrow', cam('close', 'banker', 'push', 10)], ['flops', cam('close', 'roy', 'in', -10)]], level=3,
  card={'big': 'ALL OR NOTHING', 'at': 'flops', 'color': 'berry'}, fx='shake')
b('esc3', CINEMA3, "December twenty-first, nineteen thirty-seven. The premiere in Los Angeles. The theater is full of movie stars. There are songs like Heigh-Ho and Whistle While You Work. And at the end, the audience stands up and cheers.",
  [c('fan2', [1.6, 0.6], 'cry', ['cheer', 'stands', 'clap', 'cheers'], prop='popcorn', face=-1), c('walt', [-1.2, 0.2], 'nervous', ['surprised', 'end', 'proud', 'cheers'])],
  cam('wide', ['walt', 'fan2'], 'in', 0, focus='walt'), [['premiere', cam('mid', 'walt', 'in', 10)], ['cheers', cam('wide', ['walt', 'fan2'], 'crane', 0)]], level=3,
  card={'big': 'DEC 21, 1937', 'sub': 'THE PREMIERE', 'at': 'December', 'color': 'lemon'}, fx='flash')
b('esc3', NEWS, "Disney's Folly makes about eight million dollars. It becomes one of the biggest movies of its time.",
  [c('anchor', [-1.6, -0.6], 'talk', ['shock', 'eight', 'cheer', 'biggest'], prop='mic'), c('critic', [1.6, -0.6], 'embarrassed', ['facepalm', 'biggest'], prop='paper', face=-1)],
  cam('mid', ['anchor', 'critic'], 'orbitR', 10, focus='critic'), [['eight', cam('close', 'anchor', 'push', 10)], ['biggest', cam('close', 'critic', 'in', -10)]], level=3,
  card={'big': '~$8 MILLION', 'at': 'eight', 'color': 'lemon'})
b('esc3', OSCARS, "And at the Oscars in nineteen thirty-nine, Walt gets a very special award, handed over by the child movie star Shirley Temple. One normal Oscar statue. And seven tiny ones next to it. One for each dwarf.",
  [c('presenter', [-1.6, 0.4], 'present', ['clap', 'special'], prop='trophy', face=1), c('walt', [0.6, 0.2], 'surprised', ['cheer', 'seven', 'laugh', 'dwarf'], prop='trophy', face=-1, enter=[6, 0.2])],
  cam('wide', ['presenter', 'walt'], 'in', 0, focus='walt'), [['special', cam('mid', 'presenter', 'in', 10)], ['seven', cam('close', 'walt', 'push', -10)]], level=3,
  card={'big': '1 + 7 OSCARS', 'sub': 'ONE FOR EACH DWARF', 'at': 'seven', 'color': 'lemon'}, fx='flash')
b('esc3', CASTLE, "Then in nineteen fifty-five, Walt opens Disneyland in California. A park that cost about seventeen million dollars. Built on the success of a little mouse.",
  [c('walt', [-1.2, 0.4], 'wave', ['present', 'Disneyland', 'proud', 'mouse'], prop='sign:MICKEY', enter=[-6, 0.4]), c('fan', [1.4, 0.4], 'dance', ['cheer', 'seventeen'], face=-1)],
  cam('wide', ['walt', 'fan'], 'crane', 0), [['Disneyland', cam('mid', 'walt', 'in', 10)], ['mouse', cam('close', 'walt', 'push', 0)]], level=3,
  card={'big': 'DISNEYLAND', 'sub': '1955, ~$17 MILLION', 'at': 'Disneyland', 'color': 'mint'})

# ================= ESC 3b: the rabbit comes home
b('esc3', CASTLE, "And Walt never forgot where it all began. He once said: I only hope that we never lose sight of one thing. That it was all started by a mouse.",
  [c('walt', [-1.2, 0.4], 'think', ['proud', 'hope', 'present', 'mouse'], prop='sign:MICKEY')],
  cam('mid', 'walt', 'in', 10), [['hope', cam('close', 'walt', 'push', 0)], ['mouse', cam('wide', 'walt', 'crane', 0)]], level=3,
  card={'big': '"STARTED BY A MOUSE"', 'at': 'started', 'color': 'mint'})
b('esc3', NEWS06, "But the story isn't over. Walt dies in nineteen sixty-six. And for decades, the rabbit he created still belongs to Universal.",
  [c('anchor', [-1.6, -0.6], 'talk', ['sad', 'decades', 'point', 'Universal'], prop='mic'), c('boss', [1.6, -0.6], 'smug', ['wink', 'Universal'], prop='sign:OSWALD', face=-1)],
  cam('mid', ['anchor', 'boss'], 'in', 10), [['decades', cam('close', 'anchor', 'push', 10)], ['Universal', cam('close', 'boss', 'in', -10)]], level=3,
  card={'big': 'STILL NOT HOME', 'at': 'decades', 'color': 'slate'})
b('esc3', STADIUM, "Now jump to twenty oh six. Meet Al Michaels. He's a famous sports announcer. For about twenty years, he was the voice of Monday Night Football on the Disney-owned channel ABC.",
  [c('michaels', [-0.8, 0.2], 'talk', ['cheer', 'famous', 'excited', 'Football'], prop='mic', enter=[-6, 0.2])],
  cam('wide', 'michaels', 'truckR', 10), [['Michaels', cam('mid', 'michaels', 'in', 10)], ['Football', cam('close', 'michaels', 'push', 0)]], level=3,
  card={'big': 'AL MICHAELS', 'sub': 'SPORTS ANNOUNCER', 'at': 'Al', 'color': 'mint'})
b('esc3', STADIUM, "But now Al wants to move to a different network, NBC, which belongs to the same company as Universal. And he still has a contract with Disney.",
  [c('michaels', [-0.8, 0.2], 'pitch', ['nervous', 'contract'], prop='contract'), c('iger', [1.4, 0.2], 'think', ['suspicious', 'Disney'], face=-1, enter=[6, 0.2])],
  cam('mid', ['michaels', 'iger'], 'in', 10, focus='michaels'), [['NBC', cam('close', 'michaels', 'push', 10)], ['Disney', cam('close', 'iger', 'in', -10)]], level=3,
  card={'big': 'NBC = UNIVERSAL', 'sub': 'SAME COMPANY', 'at': 'NBC', 'color': 'lemon'})
b('esc3', STADIUM, "So Disney's boss, Bob Iger, says: fine, you can have Al. But we want something in return. A few golf rights, some Olympic highlights. And one more thing. A rabbit.",
  [c('iger', [1.4, 0.2], 'smug', ['count', 'golf', 'wink', 'rabbit'], prop='contract', face=-1), c('michaels', [-0.8, 0.2], 'surprised', ['laugh', 'rabbit'], prop='mic')],
  cam('mid', ['iger', 'michaels'], 'orbitR', 10, focus='iger'), [['golf', cam('close', 'iger', 'push', -10)], ['rabbit', cam('close', 'michaels', 'in', 10)]], level=3,
  card={'big': '...AND A RABBIT', 'at': 'rabbit', 'color': 'berry'}, fx='shake')
b('esc3', NEWS06, "In February twenty oh six, the deal is done. Al Michaels goes to NBC. And Oswald the Lucky Rabbit goes back to Disney, together with the old cartoons Walt had made. After seventy-eight years.",
  [c('anchor', [-1.6, -0.6], 'present', ['cheer', 'done', 'dance', 'seventy-eight'], prop='sign:OSWALD'), c('iger', [1.6, -0.6], 'proud', ['clap', 'Disney'], face=-1)],
  cam('mid', ['anchor', 'iger'], 'in', 10, focus='anchor'), [['done', cam('close', 'anchor', 'push', 10)], ['seventy-eight', cam('wide', ['anchor', 'iger'], 'crane', 0)]], level=3,
  card={'big': '78 YEARS LATER', 'sub': 'THE RABBIT IS HOME', 'at': 'seventy-eight', 'color': 'lemon'}, fx='flash')
b('esc3', NEWS06, "One reporter put it perfectly: the prodigal rabbit has come home. Prodigal means someone who went away and finally returned.",
  [c('anchor', [-1.6, -0.6], 'talk', ['laugh', 'prodigal', 'wink', 'returned'], prop='mic')],
  cam('close', 'anchor', 'orbitL', 10), [['prodigal', cam('mid', 'anchor', 'in', 10)]], level=3,
  card={'big': '"THE PRODIGAL RABBIT"', 'at': 'prodigal', 'color': 'mint'})
b('esc3', CINEMA, "And in twenty twenty-three, for Disney's one hundredth birthday, Oswald even starred in a brand new short cartoon. His first new Disney cartoon in about ninety-five years.",
  [c('fan2', [1.6, 0.6], 'cheer', ['clap', 'hundredth', 'dance', 'ninety-five'], prop='sign:OSWALD', face=-1), c('fan', [-1.6, 0.6], 'excited', ['laugh', 'ninety-five'], prop='popcorn')],
  cam('wide', ['fan', 'fan2'], 'in', 0), [['hundredth', cam('mid', 'fan2', 'in', -10)], ['ninety-five', cam('wide', ['fan', 'fan2'], 'orbitR', 10)]], level=3,
  card={'big': '95 YEARS', 'sub': 'A NEW CARTOON', 'at': 'ninety-five', 'color': 'lemon'})
b('esc3', LOT, "In twenty ten, Oswald even shows up in a big video game, right next to Mickey. The two old rivals, finally on the same team.",
  [c('fan', [-1.2, 0.0], 'type', ['excited', 'game', 'cheer', 'team'], prop='gamepad'), c('fan2', [1.2, 0.0], 'present', ['dance', 'team'], prop='sign:OSWALD', face=-1)],
  cam('mid', ['fan', 'fan2'], 'in', 10, focus='fan'), [['game', cam('close', 'fan', 'push', 10)], ['team', cam('wide', ['fan', 'fan2'], 'crane', 0)]], level=3,
  card={'big': 'SAME TEAM', 'at': 'team', 'color': 'mint'})
b('esc3', STADIUM, "So yes. A real, famous sportscaster was traded for a cartoon rabbit. That really happened.",
  [c('michaels', [-0.8, 0.2], 'shrug', ['laugh', 'traded', 'facepalm', 'happened'], prop='mic'), c('iger', [1.4, 0.2], 'present', ['wink', 'rabbit'], prop='sign:OSWALD', face=-1)],
  cam('wide', ['michaels', 'iger'], 'orbitR', 10), [['traded', cam('close', 'michaels', 'push', 10)], ['rabbit', cam('close', 'iger', 'in', -10)]],
  card={'big': 'WAIT, THAT HAPPENED?', 'at': 'really', 'color': 'berry'})

# ================= YOU SEE
b('yousee', STATION_N, "You see, losing Oswald was the worst day of Walt's career. But sometimes the worst day turns out to be the luckiest. It taught him one big lesson. Always own what you create.",
  [c('walt', [-1.0, 0.0], 'sad', ['determined', 'lesson', 'point', 'own'], prop='sign:MICKEY')],
  cam('mid', 'walt', 'in', 10), [['lesson', cam('close', 'walt', 'push', 0)]],
  card={'big': 'OWN WHAT YOU CREATE', 'at': 'own', 'color': 'mint'})
b('yousee', CASTLE, "Today, Mickey Mouse is one of the most famous cartoon characters on Earth. And Walt made sure of one thing from day one. That mouse belonged to Disney.",
  [c('walt', [-1.2, 0.4], 'proud', ['present', 'famous', 'point', 'belonged'], prop='sign:MICKEY'), c('fan', [1.4, 0.4], 'dance', ['cheer', 'Earth'], face=-1)],
  cam('wide', ['walt', 'fan'], 'in', 10, focus='walt'), [['famous', cam('mid', 'walt', 'in', 10)], ['belonged', cam('close', 'walt', 'push', 0)]],
  card={'big': 'HIS. FOREVER.', 'at': 'belonged', 'color': 'mint'})
b('yousee', STUDIO2, "If Mintz had just paid Walt a little more money, maybe there would never have been a Mickey Mouse. Walt might have spent years drawing a rabbit for someone else.",
  [c('walt', [-1.4, -1.0], 'think', ['shrug', 'never', 'write', 'rabbit'], prop='paper'), c('ub', [1.4, -1.0], 'surprised', ['laugh', 'rabbit'], prop='pen', face=-1)],
  cam('mid', ['walt', 'ub'], 'orbitL', 10, focus='walt'), [['never', cam('close', 'walt', 'push', 10)], ['rabbit', cam('close', 'ub', 'in', -10)]])

# ================= PAYOFF
b('payoff', NYOFFICE2, "Charles Mintz took Walt's rabbit and his artists, and lost the rabbit a year later.",
  [c('mintz', [-5.0, -3.4], 'smug', ['shock', 'lost', 'cry', 'later'], prop='sign:OSWALD')],
  cam('mid', 'mintz', 'in', 15), [['lost', cam('close', 'mintz', 'push', 10)]],
  card={'big': 'LOST IT TOO', 'at': 'lost', 'color': 'berry'}, fx='shake')
b('payoff', CASTLE, "Walt Disney lost his lucky rabbit. Then he built a whole kingdom on a mouse. And in the end, he got the rabbit back too.",
  [c('walt', [-1.2, 0.4], 'proud', ['present', 'mouse', 'cheer', 'back'], prop='sign:MICKEY'), c('iger', [1.4, 0.4], 'wave', ['present', 'back'], prop='sign:OSWALD', face=-1, enter=[6, 0.4], enterAt='end')],
  cam('wide', ['walt', 'iger'], 'crane', 0), [['mouse', cam('mid', 'walt', 'in', 10)], ['back', cam('wide', ['walt', 'iger'], 'out', 0)]],
  card={'big': 'LUCKY AFTER ALL', 'at': 'back', 'color': 'lemon'}, fx='flash')
b('outro', LOT, "Follow for more true stories like this.",
  [c('walt', [-1.6, 0.0], 'wave', prop='sign:MICKEY'), c('michaels', [0.0, 0.1], 'wave', prop='mic'), c('mintz', [1.6, 0.2], 'facepalm', face=-1)],
  cam('wide', ['walt', 'michaels', 'mintz'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'disney_lost_oswald', 'long': True,
  'highlight': ['Oswald', 'rabbit', 'Mickey', 'Mintz', 'Walt', 'mouse', 'Universal', 'Folly', 'secret', 'sound', 'traded', 'lost', 'home', 'Mortimer', 'Al'],
  'caps': [['nineteen-twenties', '1920s'], ['nineteen twenty-three', '1923'], ['nineteen twenty-seven', '1927'], ['nineteen twenty-eight', '1928'],
           ['nineteen-thirties', '1930s'], ['nineteen thirty-seven', '1937'], ['nineteen thirty-nine', '1939'], ['nineteen fifty-five', '1955'], ['nineteen sixty-six', '1966'],
           ['twenty oh six', '2006'], ['forty dollars', '$40'], ['twenty percent', '20%'], ['seven hundred fifty', '750'], ['two million', '2 million'],
           ['one and a half million dollars', '$1.5 million'], ['eight million dollars', '$8 million'], ['seventeen million dollars', '$17 million'],
           ['seventy-eight years', '78 years'], ['twenty years', '20 years'], ['November eighteenth', 'November 18'], ['December twenty-first', 'December 21'], ['twenty-six', '26'], ['twenty twenty-three', '2023'], ['ninety-five years', '95 years'], ['one hundredth', '100th'], ['twenty ten', '2010'], ['twenty-six years', '26 years']],
  'cast': CAST,
  'thumb': {'top': 'WALT DISNEY LOST', 'big': 'HIS RABBIT', 'pill': 'SO HE CREATED A MOUSE', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'walt', 'pose': 'shock', 'prop': 'sign:OSWALD', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
