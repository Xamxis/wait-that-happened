# Generator for the 2027-01-17 long video (Shrek vs Disney: Katzenberg leaves Disney, DreamWorks, Antz vs A Bug's Life, Shrek, first Animated-Feature Oscar), cine, landscape.
# No real logos: company names appear only as plain text on signs/cards. Only existing props/objects.
# python3 stories/2027-01-17_shrek_disney_long_build.py <out.json>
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

CASTLE = {'type': 'castle', 'flag': 'DISNEY'}
DIS_B = {'type': 'boardroom', 'sign': 'DISNEY', 'screen': 'MOVIE\nBOSS'}
DIS_B2 = {'type': 'boardroom', 'sign': 'DISNEY', 'screen': 'TOP JOB:\nEISNER'}
DIS_HQ = {'type': 'town', 'sign': 'DISNEY', 'window': 'STUDIO'}
COURT = {'type': 'courtroom', 'props': [{'type': 'moneyStack', 'at': [2.6, -1.6]}]}
DW_HQ = {'type': 'town', 'sign': 'DREAMWORKS', 'window': 'STUDIO', 'golden': True}
DW_BOARD = {'type': 'boardroom', 'sign': 'DREAMWORKS', 'screen': 'DREAM + S + K + G', 'props': [{'type': 'moneyStack', 'at': [2.6, -1.4]}]}
DW_DIN = {'type': 'diner', 'sign': 'DREAMWORKS'}
SCHOOL = {'type': 'school', 'board': 'DRAWN BY HAND\nvs\nMADE IN A\nCOMPUTER'}
SCHOOL2 = {'type': 'school', 'board': 'OCT 2\nvs\nNOV 25'}
PIXAR = {'type': 'lab', 'board': 'BUGS?', 'robot': True}
PIXAR_N = {'type': 'lab', 'board': 'ANTS + BUGS', 'props': [{'type': 'whiteboard', 'at': [2.6, -1.2]}]}
ANTS = {'type': 'park', 'props': [{'type': 'mushroom', 'at': [-3.2, -2.2], 's': 2}, {'type': 'flowerBed', 'at': [3.2, -2.4]}, {'type': 'hayBale', 'at': [0.4, -4.0]}]}
ANTS_G = {**ANTS, 'golden': True}
NEWS = {'type': 'newsroom', 'screen': 'ANT\nWAR!', 'sign': 'NEWS 1998'}
NEWS_OSC = {'type': 'newsroom', 'screen': 'FIRST ANIMATED\nOSCAR', 'sign': 'NEWS 2002'}
GARAGE = {'type': 'garage', 'props': [{'type': 'bookStack', 'at': [2.4, -1.2]}, {'type': 'whiteboard', 'at': [-2.8, -1.4]}]}
SWAMP = {'type': 'park', 'golden': True, 'props': [{'type': 'pond', 'at': [-2.0, -4.0], 's': 2}, {'type': 'mushroom', 'at': [3.0, -2.0], 's': 2}, {'type': 'log', 'at': [-3.4, -1.0]}]}
SWAMP_N = {**SWAMP, 'night': True, 'golden': False}
STUDIO = {'type': 'concert', 'screen': 'RECORDING', 'props': [{'type': 'micStand', 'at': [-2.2, -1.2]}, {'type': 'studioLight', 'at': [3.0, -2.0]}]}
BOOKSHOP = {'type': 'museum', 'paintings': 3}
CANNES = {'type': 'concert', 'screen': 'CANNES\nFILM FESTIVAL'}
CINEMA = {'type': 'concert', 'screen': 'SHREK'}
STADIUM = {'type': 'stadium', 'score': 'SHREK 484 | COST 60'}
STADIUM2 = {'type': 'stadium', 'score': 'SHREK 2 929'}
OSCARS = {'type': 'concert', 'screen': 'FIRST EVER\nANIMATED OSCAR', 'props': [{'type': 'podium', 'at': [0, -1.6]}, {'type': 'trophy3d', 'at': [2.8, -1.4]}]}
LOT = {'type': 'lot', 'props': [{'type': 'trophy3d', 'at': [0, -3.0], 's': 1.5}]}
SKY = {'type': 'airport', 'dest': 'HOLLYWOOD'}
TV_HOME = {'type': 'living', 'tv': False, 'night': True, 'wall': '#d8c8a8'}
KIDS_CINEMA = {'type': 'living', 'screen': 'ANTZ', 'night': True}

CAST = {
 'katz': {'preset': 'teacher1', 'skin': '#f2c4a0', 'hair': '#2a2018', 'hairStyle': 'slick', 'glasses': True, 'beard': False, 'jacket': '#2b3a5a', 'tie': '#8a4fd8', 'shirt': '#ffffff'},
 'eis': {'preset': 'lawyer1', 'skin': '#f2c4a0', 'hair': '#b8b8b8', 'hairStyle': 'slick', 'beard': False, 'jacket': '#3a3f4a', 'tie': '#e03a3a', 'shirt': '#ffffff', 'glasses': False},
 'spiel': {'preset': 'cameraman1', 'skin': '#f2c4a0', 'hair': '#3a2a20', 'beard': True, 'hat': {'type': 'cap', 'color': '#2a6fd8'}, 'shirt': '#4a7a4a'},
 'geff': {'preset': 'banker1', 'skin': '#f2c4a0', 'hair': '#3a2a20', 'hairStyle': 'swoop', 'jacket': '#1d1d24', 'tie': None, 'shirt': '#e8e8f0', 'glasses': True},
 'lass': {'preset': 'artist1', 'skin': '#f2c4a0', 'hair': '#8a8a8a', 'hairStyle': 'swoop', 'shirt': '#ff7a3a', 'beard': True, 'glasses': True},
 'jobs': {'preset': 'coder1', 'skin': '#f2c4a0', 'hair': '#3a2a20', 'hairStyle': 'bald', 'shirt': '#1d1d24', 'jacket': None, 'pants': '#3a5a8a', 'glasses': True, 'beard': True},
 'myers': {'preset': 'host1', 'hairStyle': 'curly', 'skin': '#f2c4a0', 'hair': '#3a2a20', 'hairStyle': 'swoop', 'jacket': '#6a3a8a', 'shirt': '#ffffff', 'tie': None},
 'warner': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#3a2418', 'hairStyle': 'swoop', 'jacket': '#1d1d24', 'tie': '#e03a3a', 'build': 'slim'},
 'ogre': {'preset': 'host1', 'skin': '#7fc24a', 'hair': '#3a5a20', 'hairStyle': 'bald', 'shirt': '#e8d8a8', 'outfit': 'overalls', 'overalls': '#8a6a40', 'build': 'round', 'earrings': False, 'lashes': False, 'jacket': '#8a6a40', 'bowtie': False, 'tie': False},
 'anim': {'preset': 'artist2', 'hair': '#d9a040', 'shirt': '#2fa050'},
 'kid': {'preset': 'student1', 'hairStyle': 'spiky', 'hair': '#3b2416', 'shirt': '#ffd23f', 'outfit': None},
 'kid2': {'preset': 'student2', 'shirt': '#2a6fd8'},
 'rep': {'preset': 'reporter1', 'jacket': '#4a7ac0', 'tie': '#ffffff'},
 'anchor': {'preset': 'host2', 'jacket': '#e03a3a'},
 'judge': {'preset': 'judge1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', CINEMA, "A grumpy green ogre once beat Disney at its own game.",
  [c('ogre', [-1.4, -0.4], 'cheer', ['dance', 'ogre', 'point', 'Disney'], prop='trophy'), c('eis', [1.6, -0.4], 'shock', ['facepalm', 'Disney'], face=-1)],
  cam('wide', ['ogre', 'eis'], 'in', 10, focus='ogre'), [['beat', cam('mid', ['ogre', 'eis'], 'in', -10)], ['Disney', cam('close', 'eis', 'push', -10)]],
  card={'big': 'OGRE vs DISNEY', 'at': 0, 'color': 'mint'}, fx='shake')
b('hook', DIS_B, "The boss of the biggest cartoon company on Earth made one mistake. He let his best movie man walk out the door.",
  [c('eis', [1.4, -0.8], 'smug', ['cross', 'mistake', 'shrug', 'door'], face=-1), c('katz', [-1.4, -0.8], 'angry', ['slam', 'mistake', 'run', 'door'], prop='briefcase', move=[['walk', [-6, -0.8]]])],
  cam('mid', ['eis', 'katz'], 'orbitR', 10, focus='katz'), [['door', cam('wide', ['eis', 'katz'], 'out', 0)]],
  card={'big': 'WALKED OUT', 'at': 'walk', 'color': 'berry'})
b('hook', DW_HQ, "That man started a rival studio. And the ogre was his secret weapon.",
  [c('katz', [-1.2, 0.0], 'proud', ['point', 'rival', 'smug', 'secret'], prop='contract'), c('ogre', [1.4, 0.0], 'cross', ['wink', 'weapon'], face=-1, enter=[6, 0.0], enterAt='ogre')],
  cam('wide', ['katz', 'ogre'], 'crane', 0), [['secret', cam('mid', ['katz', 'ogre'], 'in', 10)]],
  card={'big': 'THE SECRET WEAPON', 'at': 'secret', 'color': 'lemon'})
b('hook', CASTLE, "This is the true story of how a new studio took on Disney, and won a trophy nobody had ever won before.",
  [c('katz', [-1.6, 0.0], 'determined', ['present', 'story', 'cheer', 'before'], prop='trophy'), c('kid', [0.4, 0.2], 'excited', ['dance', 'trophy'], prop='popcorn'), c('kid2', [1.8, 0.2], 'cheer', ['clap', 'trophy'], face=-1)],
  cam('wide', ['katz', 'kid', 'kid2'], 'orbitL', 10), [['trophy', cam('mid', ['katz', 'kid'], 'in', 0)]],
  card={'big': 'THE TRUE STORY', 'sub': 'DREAMWORKS vs DISNEY', 'at': 'story', 'color': 'mint'})

# ================= SETUP 1: Disney + Katzenberg
b('setup', CASTLE, "First, what is a movie studio? It's a company that makes movies. And the most famous cartoon studio in the world is Disney. Mickey Mouse, singing mermaids, talking lions: all Disney.",
  [c('kid', [-1.4, 0.0], 'excited', ['point', 'Disney', 'dance', 'mermaids', 'cheer', 'lions'], prop='popcorn'), c('kid2', [1.4, 0.0], 'cheer', ['wave', 'Mickey', 'clap', 'lions'], face=-1)],
  cam('wide', ['kid', 'kid2'], 'crane', 10), [['Disney', cam('mid', ['kid', 'kid2'], 'in', 10)], ['lions', cam('close', 'kid', 'push', -10)]],
  card={'big': 'DISNEY', 'sub': 'MICKEY, MERMAIDS, LIONS', 'at': 'Disney', 'color': 'lemon'})
b('setup', DIS_B, "Our hero is Jeffrey Katzenberg. From nineteen eighty-four to nineteen ninety-four, he ran the movie studio at Disney. During those years, hits like Aladdin and The Lion King came out.",
  [c('katz', [-1.2, -0.8], 'proud', ['present', 'hero', 'cheer', 'Aladdin', 'point', 'Lion'], prop='clapper', enter=[-6, -0.8])],
  cam('mid', 'katz', 'in', 15), [['Katzenberg', cam('close', 'katz', 'push', 10)], ['Aladdin', cam('mid', 'katz', 'orbitR', 10)]],
  card={'big': 'JEFFREY KATZENBERG', 'sub': 'DISNEY MOVIE BOSS 1984-1994', 'at': 'Katzenberg', 'color': 'mint'})
b('setup', DIS_B, "His boss was Michael Eisner, the head of the whole company. Katzenberg was great at his job, and he wanted a bigger one.",
  [c('eis', [1.6, -0.8], 'smug', ['cross', 'boss', 'point', 'whole'], face=-1), c('katz', [-1.4, -0.8], 'think', ['excited', 'great', 'point', 'bigger'])],
  cam('mid', ['eis', 'katz'], 'orbitL', 10, focus='eis'), [['Katzenberg', cam('close', 'katz', 'push', 10)]],
  card={'big': 'MICHAEL EISNER', 'sub': 'HEAD OF DISNEY', 'at': 'Michael', 'color': 'slate'})
b('setup', DIS_B2, "In nineteen ninety-four, a top job opened up. Katzenberg expected to get it. But Eisner kept it for himself.",
  [c('katz', [-1.4, -0.8], 'excited', ['shock', 'expected', 'sad', 'himself'], prop='contract'), c('eis', [1.6, -0.8], 'proud', ['cheer', 'kept', 'smug', 'himself'], prop='trophy', face=-1)],
  cam('mid', ['katz', 'eis'], 'in', 10, focus='katz'), [['But', cam('close', 'eis', 'push', -10)], ['himself', cam('close', 'katz', 'in', 10)]],
  card={'big': 'PASSED OVER', 'at': 'But', 'color': 'berry'}, fx='shake')
b('setup', DIS_B, "Katzenberg left. Then he took Disney to court, and Disney reportedly paid about two hundred seventy million dollars to settle. That's a lot of popcorn.",
  [c('katz', [-1.4, -0.8], 'angry', ['slam', 'court', 'count', 'million', 'laugh', 'popcorn'], prop='cheque:$270 MILLION'), c('eis', [1.6, -0.8], 'sad', ['facepalm', 'paid', 'cry', 'popcorn'], face=-1)],
  cam('mid', ['katz', 'eis'], 'orbitR', 10), [['court', cam('close', 'katz', 'push', 10)], ['million', cam('close', 'eis', 'in', -10)]],
  card={'big': '$270 MILLION', 'sub': 'THE SETTLEMENT', 'at': 'million', 'color': 'lemon'})
b('setup', COURT, "Quick word for kids: suing means asking a judge to decide who is right. In the end, Disney chose to pay a lot of money to end the fight, and the judge never had to decide.",
  [c('judge', [0.0, -2.4], 'think', ['talk', 'judge', 'cross', 'decide'], prop='paper'), c('katz', [-2.0, -0.8], 'point', ['present', 'suing', 'cheer', 'end'], prop='contract'), c('eis', [2.0, -0.8], 'sad', ['shrug', 'pay', 'facepalm', 'fight'], face=-1)],
  cam('wide', ['katz', 'judge', 'eis'], 'in', 0, focus='judge'), [['pay', cam('close', 'eis', 'push', -10)]],
  card={'big': 'SUING = ASKING A JUDGE', 'at': 'suing', 'color': 'slate'})
b('setup', DW_HQ, "Spielberg was the famous director of E.T. and Jurassic Park. Geffen was a star of the music business. Add Katzenberg, the cartoon wizard, and you get a dream team. That's what Katzenberg called them.",
  [c('spiel', [-2.2, 0.0], 'point', ['wave', 'director', 'cheer', 'Jurassic'], prop='clapper'), c('geff', [2.2, 0.0], 'wave', ['dance', 'music'], face=-1, prop='guitar'), c('katz', [0.0, 0.1], 'proud', ['wink', 'wizard', 'present', 'dream'])],
  cam('wide', ['spiel', 'katz', 'geff'], 'orbitL', 0), [['wizard', cam('close', 'katz', 'push', 10)], ['dream', cam('wide', ['spiel', 'katz', 'geff'], 'out', 0)]],
  card={'big': 'THE DREAM TEAM', 'at': 'dream', 'color': 'lemon'})
b('setup', DW_BOARD, "Now Katzenberg had money and a big plan. He teamed up with movie director Steven Spielberg and music boss David Geffen. On October twelfth, nineteen ninety-four, they started a brand new studio.",
  [c('katz', [-0.2, -0.8], 'pitch', ['present', 'plan', 'point', 'brand'], prop='contract'), c('spiel', [-2.4, -0.8], 'wave', ['cheer', 'Spielberg'], enter=[-7, -0.8]), c('geff', [2.2, -0.8], 'wave', ['cheer', 'Geffen'], face=-1, enter=[7, -0.8])],
  cam('wide', ['spiel', 'katz', 'geff'], 'in', 0, focus='katz'), [['Steven', cam('mid', 'spiel', 'in', 10)], ['David', cam('mid', 'geff', 'in', -10)], ['October', cam('wide', ['spiel', 'katz', 'geff'], 'crane', 0)]],
  card={'big': 'OCT 12, 1994', 'sub': 'A NEW STUDIO IS BORN', 'at': 'October', 'color': 'mint'})
b('setup', DW_BOARD, "The name is a little puzzle. Dream, plus the first letters of Spielberg, Katzenberg and Geffen: S, K, G. DreamWorks SKG.",
  [c('spiel', [-2.2, -0.8], 'point', ['think', 'puzzle', 'present', 'S'], prop='sign:S'), c('katz', [0.0, -0.8], 'present', ['wink', 'K'], prop='sign:K'), c('geff', [2.2, -0.8], 'present', ['cheer', 'G'], prop='sign:G', face=-1)],
  cam('wide', ['spiel', 'katz', 'geff'], 'truckL', 0), [['puzzle', cam('mid', ['spiel', 'katz'], 'in', 10)], ['DreamWorks', cam('wide', ['spiel', 'katz', 'geff'], 'out', 0)]],
  card={'big': 'DREAM + S K G', 'at': 'Dream', 'color': 'lemon'})
b('setup', DW_HQ, "People asked: can a brand new studio beat a giant that has been making cartoon movies since Snow White? Katzenberg just grinned. He had a plan, and it started with computers.",
  [c('katz', [-1.2, 0.0], 'smug', ['wink', 'grinned', 'point', 'computers'], prop='tablet'), c('kid', [1.4, 0.0], 'confused', ['think', 'giant'], face=-1, enter=[6, 0.0])],
  cam('mid', ['katz', 'kid'], 'orbitR', 10, focus='katz'), [['computers', cam('close', 'katz', 'push', 10)]],
  card={'big': 'NEW vs GIANT', 'at': 'giant', 'color': 'berry'})
b('setup', DW_BOARD, "Each of the three put in thirty-three million dollars. And a computer billionaire named Paul Allen added five hundred million more. That's a mountain of money.",
  [c('geff', [-2.2, -0.8], 'count', ['cheer', 'million', 'dance', 'mountain'], prop='money'), c('katz', [0.0, -0.8], 'present', ['proud', 'Allen'], prop='money'), c('spiel', [2.2, -0.8], 'clap', ['cheer', 'mountain'], face=-1)],
  cam('wide', ['geff', 'katz', 'spiel'], 'in', 0), [['five', cam('close', 'katz', 'push', 10)], ['mountain', cam('wide', ['geff', 'katz', 'spiel'], 'crane', 0)]],
  card={'big': '$500 MILLION', 'sub': 'FROM PAUL ALLEN', 'at': 'five', 'color': 'mint'})

# ================= SETUP 2: cartoons, computers, Pixar
b('setup', SCHOOL, "Katzenberg knew cartoons. And he knew a new kind was coming. Old cartoons are drawn by hand, picture after picture. New ones are built inside a computer.",
  [c('anim', [-1.6, -4.4], 'write', ['present', 'drawn', 'type', 'computer'], prop='pen'), c('katz', [1.2, -4.4], 'think', ['point', 'new', 'present', 'computer'], face=-1, prop='tablet')],
  cam('wide', 'anim', 'in', 0, h=2.2), [['computer', cam('mid', ['anim', 'katz'], 'in', 10)]],
  card={'big': 'HAND-DRAWN vs COMPUTER', 'at': 'Old', 'color': 'slate'})
b('setup', PIXAR, "How does a computer cartoon work? An animator builds a character inside the computer, like a digital puppet. Then she moves it a tiny bit, takes a picture, moves it again. One second of movie needs twenty-four of those pictures!",
  [c('anim', [-1.4, -0.6], 'type', ['present', 'puppet', 'point', 'tiny', 'excited', 'twenty-four'], prop='laptop'), c('lass', [1.6, -0.6], 'surprised', ['clap', 'pictures'], face=-1)],
  cam('mid', ['anim', 'lass'], 'in', 10, focus='anim'), [['twenty-four', cam('close', 'anim', 'push', 10)]],
  card={'big': '24 PICTURES = 1 SECOND', 'at': 'twenty-four', 'color': 'mint'})
b('setup', PIXAR, "The star of computer cartoons was a studio called Pixar. In nineteen ninety-five, its movie Toy Story became the first full-length movie made entirely on computers. Disney sent it to the cinemas.",
  [c('lass', [-1.4, -0.6], 'cheer', ['dance', 'Pixar', 'present', 'Toy', 'proud', 'cinemas'], prop='laptop'), c('anim', [1.6, -0.6], 'type', ['clap', 'Toy'], prop='tablet', face=-1)],
  cam('mid', ['lass', 'anim'], 'in', 10, focus='lass'), [['Toy', cam('close', 'lass', 'push', 10)], ['cinemas', cam('wide', ['lass', 'anim'], 'crane', 0)]],
  card={'big': 'TOY STORY 1995', 'sub': 'FIRST FULL-LENGTH COMPUTER MOVIE', 'at': 'Toy', 'color': 'mint'})
b('setup', PIXAR_N, "Imagine you and a friend both secretly draw a dragon for the school art show. Then you find out your friend drew a dragon too, and shows it first. That's the kind of mess this was about to become.",
  [c('lass', [-1.4, -0.6], 'think', ['nervous', 'dragon', 'shock', 'first'], prop='paper'), c('anim', [1.6, -0.6], 'smug', ['present', 'friend', 'laugh', 'mess'], prop='paper', face=-1)],
  cam('mid', ['lass', 'anim'], 'in', 10, focus='lass'), [['friend', cam('close', 'anim', 'push', -10)]],
  card={'big': 'TWO DRAGONS?!', 'at': 'dragon', 'color': 'mint'})
b('setup', PIXAR_N, "Pixar's boss artist was John Lasseter. His next movie was about bugs, and he and his friend Andrew Stanton showed their plans to Katzenberg. Katzenberg says it never influenced him.",
  [c('lass', [-1.4, -0.6], 'pitch', ['present', 'plans', 'point', 'Katzenberg'], prop='paper'), c('katz', [1.6, -0.6], 'cross', ['nod', 'plans', 'shrug', 'influenced'], face=-1)],
  cam('mid', ['lass', 'katz'], 'orbitR', 10, focus='lass'), [['Katzenberg', cam('close', 'katz', 'push', -10)]],
  card={'big': 'JOHN LASSETER', 'sub': 'PIXAR\'S NEXT MOVIE: BUGS', 'at': 'Pixar', 'color': 'lemon'})

# ================= MOCK
b('mock', DW_HQ, "Then DreamWorks announced its very first computer movie. It was called Antz, a story about ants.",
  [c('katz', [-1.2, 0.0], 'proud', ['present', 'Antz', 'cheer', 'ants'], prop='clapper'), c('spiel', [1.4, 0.0], 'clap', ['cheer', 'Antz'], face=-1)],
  cam('wide', ['katz', 'spiel'], 'crane', 10), [['Antz', cam('mid', ['katz', 'spiel'], 'in', 10)]],
  card={'big': 'ANTZ', 'sub': 'DREAMWORKS\' FIRST COMPUTER MOVIE', 'at': 'Antz', 'color': 'lemon'}, fx='flash')
b('mock', PIXAR_N, "Lasseter read it in the news and went through the roof. Pixar was making a movie about ants too. He called Katzenberg and yelled at him.",
  [c('lass', [-1.4, -0.6], 'angry', ['slam', 'roof', 'phone', 'yelled'], prop='phone'), c('anim', [1.6, -0.6], 'shock', ['scared', 'yelled'], face=-1)],
  cam('mid', ['lass', 'anim'], 'in', 10, focus='lass'), [['roof', cam('close', 'lass', 'push', 10)]],
  card={'big': 'SAME IDEA?!', 'at': 'ants', 'color': 'berry'}, fx='shake')
b('mock', DW_HQ, "Katzenberg said his ant idea was already years old. It came from a pitch in nineteen ninety-one by a man named Tim Johnson.",
  [c('katz', [-1.2, 0.0], 'cross', ['shrug', 'years', 'point', 'pitch'], prop='phone'), c('anim', [1.4, 0.0], 'present', ['wave', 'Johnson'], prop='paper', face=-1, enter=[6, 0.0])],
  cam('mid', ['katz', 'anim'], 'orbitL', 10, focus='katz'), [['ninety-one', cam('close', 'anim', 'push', -10)]],
  card={'big': '1991 PITCH', 'sub': 'TIM JOHNSON', 'at': 'ninety-one', 'color': 'slate'})
b('mock', PIXAR, "Pixar's boss Steve Jobs said Katzenberg knew about the bug movie the day he left Disney. Lasseter later called Antz a cheap copy, a schlock version. Though he admitted he never watched it.",
  [c('jobs', [-1.6, -0.6], 'angry', ['point', 'Jobs', 'cross', 'left'], enter=[-6, -0.6]), c('lass', [1.4, -0.6], 'smug', ['laugh', 'cheap', 'shrug', 'watched'], face=-1)],
  cam('mid', ['jobs', 'lass'], 'in', 10, focus='jobs'), [['Lasseter', cam('close', 'lass', 'push', -10)], ['never', cam('close', 'lass', 'orbitL', 10)]],
  card={'big': '"SCHLOCK VERSION"', 'sub': '= A CHEAP COPY', 'at': 'schlock', 'color': 'berry'})

# ================= ESC1: the ant war
b('esc1', DW_HQ, "That same year, DreamWorks made a second cartoon, The Prince of Egypt. That one was drawn by hand, the old way. So in nineteen ninety-eight, the new studio had two big cartoon movies coming out.",
  [c('katz', [-1.2, 0.0], 'proud', ['count', 'second', 'present', 'hand', 'cheer', 'two'], prop='paper'), c('anim', [1.4, 0.0], 'write', ['present', 'drawn'], prop='pen', face=-1)],
  cam('mid', ['katz', 'anim'], 'in', 10), [['hand', cam('close', 'anim', 'push', -10)]],
  card={'big': 'TWO CARTOONS, 1998', 'at': 'two', 'color': 'lemon'}, level=1)
b('esc1', SCHOOL2, "So the ant war began. A Bug's Life was set for November twenty-fifth. Antz was planned for March of the next year. But Katzenberg moved his movie up by five months, to October second.",
  [c('katz', [-1.4, -4.4], 'excited', ['point', 'war', 'cheer', 'moved', 'shout', 'second'], prop='clapper'), c('lass', [1.4, -4.4], 'shock', ['scared', 'moved'], face=-1)],
  cam('wide', 'katz', 'in', 0, h=2.2), [['moved', cam('mid', ['katz', 'lass'], 'in', 10)]],
  card={'big': 'OCT 2 vs NOV 25', 'sub': '1998', 'at': 'moved', 'color': 'lemon'}, level=1)
b('esc1', ANTS, "That way, Antz would reach the cinemas first. It was like running a race and secretly starting early.",
  [c('kid', [-1.8, -0.4], 'run', ['wink', 'early'], enter=[-7, -0.4], run=True), c('kid2', [1.4, -0.4], 'angry', ['point', 'secretly'], face=-1)],
  cam('wide', ['kid', 'kid2'], 'truckR', 10), [['race', cam('mid', 'kid', 'in', 10)]],
  card={'big': 'EARLY START!', 'at': 'first', 'color': 'mint'}, level=1)
b('esc1', NEWS, "The whole city talked about the Ant War. Two studios, two ant movies, and two angry bosses.",
  [c('rep', [1.6, -0.6], 'excited', ['point', 'War', 'present', 'bosses'], prop='mic', face=-1), c('anchor', [-1.4, -0.6], 'shock', ['surprised', 'ants'])],
  cam('mid', ['anchor', 'rep'], 'in', 10), [['Ant', cam('close', 'rep', 'push', -10)]],
  card={'big': 'THE ANT WAR', 'at': 'Ant', 'color': 'berry'}, fx='shake', level=1)
b('esc1', KIDS_CINEMA, "By the way, critics really liked Antz. About ninety-two out of every one hundred reviews were good. It was not a bad movie at all. It just did not make as much money.",
  [c('kid', [-0.8, -3.0], 'think', ['nod', 'critics', 'shrug', 'money'], prop='popcorn'), c('kid2', [0.8, -3.2], 'cheer', ['thumbs', 'reviews'])],
  cam('mid', ['kid', 'kid2'], 'in', -30), [['ninety-two', cam('close', 'kid2', 'push', -25)]],
  card={'big': '92% GOOD REVIEWS', 'at': 'ninety-two', 'color': 'mint'}, level=1)
b('esc1', KIDS_CINEMA, "Antz came out first, and it was a hit with critics. It opened at number one in America. But then A Bug's Life arrived.",
  [c('kid', [-0.8, -3.0], 'cheer', ['dance', 'hit', 'excited', 'arrived'], prop='popcorn'), c('kid2', [0.8, -3.2], 'laugh', ['clap', 'critics'])],
  cam('mid', ['kid', 'kid2'], 'in', -30), [['number', cam('close', 'kid', 'push', -25)]],
  card={'big': '#1 OPENING', 'sub': 'ANTZ', 'at': 'number', 'color': 'mint'}, level=1)
b('esc2', STADIUM, "By the way, the box office is how much money a movie earns from ticket sales. It's the scoreboard of the movie world.",
  [c('rep', [-1.4, -0.6], 'present', ['point', 'office', 'shrug', 'scoreboard'], prop='mic'), c('kid', [1.6, -0.6], 'think', ['nod', 'ticket'], face=-1, prop='popcorn')],
  cam('wide', ['rep', 'kid'], 'in', 10), [['scoreboard', cam('mid', 'rep', 'in', 10)]],
  card={'big': 'BOX OFFICE = MOVIE SCOREBOARD', 'at': 'office', 'color': 'slate'}, level=2)
b('esc2', STADIUM, "A Bug's Life made about three hundred sixty-three million dollars. Antz made about one hundred seventy-one million. Round one went to Pixar and Disney.",
  [c('lass', [-1.4, -0.6], 'cheer', ['dance', 'three', 'proud', 'Pixar'], prop='trophy'), c('katz', [1.6, -0.6], 'sad', ['facepalm', 'Antz', 'sad', 'one'], face=-1)],
  cam('wide', ['lass', 'katz'], 'in', 10, focus='lass'), [['Antz', cam('close', 'katz', 'push', -10)]],
  card={'big': '$363M vs $171M', 'sub': 'ROUND ONE: PIXAR', 'at': 'three', 'color': 'slate'}, level=2)
b('esc2', DW_BOARD, "Let's keep score. Round one, the ants: Disney and Pixar win. Katzenberg is behind. But the match is not over. Round two is about to start, and it has an ogre in it.",
  [c('katz', [-1.4, -0.8], 'think', ['count', 'score', 'sad', 'behind', 'excited', 'ogre'], prop='sign:ROUND 2'), c('eis', [1.6, -0.8], 'smug', ['cross', 'win'], face=-1)],
  cam('mid', ['katz', 'eis'], 'in', 10, focus='katz'), [['ogre', cam('close', 'katz', 'push', 10)]],
  card={'big': 'ROUND ONE: DISNEY', 'at': 'Round', 'color': 'slate'}, level=2)
b('esc2', DW_BOARD, "Katzenberg could have given up. But he was only getting started. He needed one big idea that Disney could not copy. And it came from a children's book.",
  [c('katz', [-0.6, -0.8], 'determined', ['think', 'giving', 'point', 'idea', 'excited', 'book'], prop='book')],
  cam('mid', 'katz', 'orbitR', 10), [['idea', cam('close', 'katz', 'push', 10)], ['book', cam('mid', 'katz', 'out', 0)]],
  card={'big': 'ONE BIG IDEA', 'at': 'idea', 'color': 'lemon'}, level=2)

# ================= ESC2: Shrek
b('esc2', BOOKSHOP, "The book was about a grumpy ogre named Shrek, written by William Steig. Katzenberg noticed it, loved it, and pitched it to the comedian Mike Myers.",
  [c('katz', [-1.4, -1.0], 'present', ['pitch', 'ogre', 'point', 'Myers'], prop='book'), c('myers', [1.6, -1.0], 'excited', ['laugh', 'ogre', 'nod', 'Myers'], face=-1, enter=[6, -1.0])],
  cam('mid', ['katz', 'myers'], 'in', 10, focus='katz'), [['Myers', cam('close', 'myers', 'push', -10)]],
  card={'big': 'SHREK', 'sub': 'A BOOK BY WILLIAM STEIG', 'at': 'ogre', 'color': 'mint'}, level=2)
b('esc2', DW_BOARD, "But it gets stranger. The more Katzenberg thought about it, the more the ogre idea was a jab at his old company. A movie that would laugh at every Disney fairy tale.",
  [c('katz', [-0.6, -0.8], 'smug', ['laugh', 'stranger', 'wink', 'jab', 'point', 'fairy'], prop='book')],
  cam('mid', 'katz', 'orbitL', 10), [['jab', cam('close', 'katz', 'push', 10)]],
  card={'big': 'A JAB AT DISNEY?', 'at': 'jab', 'color': 'berry'}, level=2)
b('esc2', SWAMP, "What is an ogre? In old fairy tales, it's a huge, scary monster that is nearly always the bad guy. In this movie, the ogre is the hero, and the people in shiny armor are the ones acting silly.",
  [c('ogre', [-1.2, -0.4], 'angry', ['shock', 'scary', 'proud', 'hero'], prop='mushroom'), c('kid', [1.6, -0.4], 'scared', ['laugh', 'huge', 'clap', 'silly'], face=-1)],
  cam('wide', ['ogre', 'kid'], 'in', 10, focus='ogre'), [['hero', cam('close', 'ogre', 'push', 10)]],
  card={'big': 'THE OGRE = THE HERO', 'at': 'hero', 'color': 'mint'}, level=2)
b('esc2', SWAMP, "Here's what made it special. Disney movies are full of perfect princes, princesses and castles. This one had a smelly swamp, a green hero, and a talking donkey.",
  [c('ogre', [-1.2, -0.4], 'proud', ['present', 'swamp', 'cheer', 'hero', 'wave', 'donkey'], prop='mushroom'), c('kid', [1.6, -0.4], 'laugh', ['point', 'smelly', 'clap', 'donkey'], face=-1)],
  cam('wide', ['ogre', 'kid'], 'orbitL', 10), [['swamp', cam('mid', 'ogre', 'in', 10)], ['donkey', cam('mid', ['ogre', 'kid'], 'in', -10)]],
  card={'big': 'SWAMP, NOT CASTLE', 'at': 'swamp', 'color': 'mint'}, level=2)
b('esc2', STUDIO, "Myers recorded his lines with a big Canadian-sounding accent. Then he watched an early version of the movie and decided the ogre sounded wrong. So he did it all again, in a Scottish accent.",
  [c('myers', [-1.0, -0.8], 'talk', ['laugh', 'Canadian', 'think', 'wrong', 'excited', 'Scottish'], prop='mic'), c('anim', [2.0, -0.8], 'surprised', ['shock', 'wrong'], face=-1)],
  cam('mid', ['myers', 'anim'], 'in', 10, focus='myers'), [['wrong', cam('close', 'myers', 'push', 10)], ['Scottish', cam('mid', 'myers', 'orbitR', 10)]],
  card={'big': 'RECORD IT ALL AGAIN', 'sub': 'IN A SCOTTISH ACCENT', 'at': 'again', 'color': 'lemon'}, level=2)
b('esc2', DW_BOARD, "Katzenberg guessed that fixing it would cost about four to five million dollars. But in the end, he said yes. Later he said the change turned the movie from junk into gold.",
  [c('katz', [-0.6, -0.8], 'think', ['count', 'million', 'cheer', 'yes', 'present', 'gold'], prop='money')],
  cam('close', 'katz', 'in', 10), [['yes', cam('mid', 'katz', 'orbitL', 10)]],
  card={'big': '$4-5 MILLION', 'sub': 'FOR A NEW ACCENT', 'at': 'million', 'color': 'lemon'}, level=2)
b('esc2', SWAMP_N, "And now the best part. The movie poked fun at Disney, all the way through. In the very first scene, the ogre rips a page out of a fairy-tale book and, well, you can guess what he does with it.",
  [c('ogre', [-0.6, -0.4], 'smug', ['laugh', 'poked', 'point', 'rips', 'shrug', 'guess'], prop='book')],
  cam('mid', 'ogre', 'in', 10), [['rips', cam('close', 'ogre', 'push', -10)]],
  card={'big': 'FAIRY TALES: NO THANKS', 'at': 'fairy', 'color': 'mint'}, fx='shake', level=2)
b('esc3', DIS_HQ, "Critics noticed too. One called it a fractured spoof of everything Disney. Radio Disney was even told not to run ads for it.",
  [c('eis', [1.4, 0.0], 'angry', ['cross', 'noticed', 'slam', 'ads'], face=-1), c('rep', [-1.4, 0.0], 'excited', ['point', 'spoof', 'present', 'ads'], prop='paper')],
  cam('mid', ['rep', 'eis'], 'in', 10, focus='rep'), [['Radio', cam('close', 'eis', 'push', -10)]],
  card={'big': '"A SPOOF OF EVERYTHING DISNEY"', 'at': 'spoof', 'color': 'berry'}, level=3)
b('esc3', CINEMA, "On April twenty-second, two thousand one, Shrek had its big premiere in Los Angeles, with red carpet and flashing cameras.",
  [c('katz', [-1.4, -0.6], 'wave', ['cheer', 'premiere', 'present', 'cameras'], prop='clapper', enter=[-6, -0.6]), c('ogre', [1.6, -0.6], 'wave', ['dance', 'carpet'], face=-1, enter=[6, -0.6])],
  cam('wide', ['katz', 'ogre'], 'crane', 0), [['cameras', cam('mid', ['katz', 'ogre'], 'in', 10)]],
  card={'big': 'PREMIERE: APR 22, 2001', 'at': 'premiere', 'color': 'lemon'}, fx='flash', level=3)
b('esc3', CANNES, "Shrek was so good that it was invited to compete for the top prize at the Cannes film festival in France. That was the first cartoon in the main competition in over twenty years.",
  [c('katz', [-1.0, -0.8], 'cheer', ['dance', 'invited', 'wave', 'France'], prop='trophy'), c('ogre', [1.6, -0.8], 'proud', ['wave', 'Cannes'], face=-1, enter=[6, -0.8])],
  cam('wide', ['katz', 'ogre'], 'crane', 0), [['Cannes', cam('mid', ['katz', 'ogre'], 'in', 10)]],
  card={'big': 'CANNES 2001', 'sub': 'FIRST CARTOON SINCE 1980', 'at': 'Cannes', 'color': 'lemon'}, fx='flash', level=3)
b('esc3', CINEMA, "In May two thousand one, Shrek hit the cinemas. It cost about sixty million dollars to make. The audience went wild.",
  [c('kid', [-1.4, -0.6], 'cheer', ['dance', 'hit', 'laugh', 'wild'], prop='popcorn'), c('kid2', [0.2, -0.6], 'laugh', ['clap', 'sixty'], prop='popcorn'), c('ogre', [1.9, -0.6], 'wave', ['dance', 'wild'], face=-1)],
  cam('wide', ['kid', 'kid2', 'ogre'], 'in', 0), [['sixty', cam('close', 'kid2', 'push', -10)]],
  card={'big': '$60 MILLION', 'sub': 'WHAT IT COST', 'at': 'sixty', 'color': 'mint'}, level=3)
b('esc3', STADIUM, "Shrek made nearly half a billion dollars around the world. That is about eight times what it cost. In America alone, it made almost two hundred sixty-eight million.",
  [c('katz', [-1.4, -0.6], 'cheer', ['dance', 'half', 'count', 'eight', 'clap', 'America'], prop='money'), c('spiel', [1.8, -0.6], 'excited', ['cheer', 'billion'], face=-1)],
  cam('wide', ['katz', 'spiel'], 'in', 10, focus='katz'), [['eight', cam('close', 'katz', 'push', 10)]],
  card={'big': '$484 MILLION', 'sub': 'WORLDWIDE', 'at': 'half', 'color': 'lemon'}, fx='flash', level=3)

# ================= YOU SEE
b('yousee', DW_HQ, "You see, Disney knew how to make a perfect fairy tale. DreamWorks made a funny one that laughed at itself. Kids loved the jokes, and grown-ups loved the hidden jokes.",
  [c('katz', [-1.2, 0.0], 'present', ['think', 'perfect', 'laugh', 'funny', 'wink', 'hidden'], prop='paper'), c('ogre', [1.4, 0.0], 'smug', ['laugh', 'jokes'], face=-1)],
  cam('mid', ['katz', 'ogre'], 'orbitL', 10, focus='katz'), [['funny', cam('close', 'ogre', 'push', -10)]],
  card={'big': 'JOKES FOR EVERYONE', 'at': 'jokes', 'color': 'mint'})

# ================= ESC3b: Oscars + Shrek 2
b('esc3', NEWS_OSC, "What is an Oscar? It's a golden statue, the most famous award in movies. And before two thousand two, cartoons had no Oscar of their own.",
  [c('anchor', [-1.2, -0.6], 'present', ['point', 'Oscar', 'shrug', 'own'], prop='trophy'), c('rep', [1.6, -0.6], 'think', ['nod', 'golden'], face=-1)],
  cam('mid', ['anchor', 'rep'], 'in', 10), [['golden', cam('close', 'anchor', 'push', 10)]],
  card={'big': 'OSCAR = GOLDEN STATUE', 'at': 'Oscar', 'color': 'lemon'}, level=3)
b('esc3', NEWS_OSC, "Then came a brand new prize. In two thousand two, the Oscars, the biggest movie awards, created a trophy just for animated movies.",
  [c('anchor', [-1.2, -0.6], 'present', ['wave', 'prize', 'excited', 'animated'], prop='trophy'), c('rep', [1.6, -0.6], 'cheer', ['clap', 'Oscars'], face=-1, prop='mic')],
  cam('mid', ['anchor', 'rep'], 'in', 10), [['Oscars', cam('close', 'anchor', 'push', 10)]],
  card={'big': 'NEW OSCAR PRIZE', 'sub': 'BEST ANIMATED MOVIE', 'at': 'brand', 'color': 'lemon'}, level=3)
b('esc3', NEWS_OSC, "Cartoons only got special awards, like the ones for Snow White and Toy Story. And only one cartoon had ever been nominated for Best Picture, Disney's Beauty and the Beast.",
  [c('anchor', [-1.2, -0.6], 'point', ['present', 'special', 'think', 'Beauty'], prop='trophy'), c('rep', [1.6, -0.6], 'surprised', ['shock', 'only'], face=-1)],
  cam('mid', ['anchor', 'rep'], 'orbitR', 10), [['Beauty', cam('close', 'rep', 'push', -10)]],
  card={'big': 'ONLY ONE CARTOON NOMINATED FOR BEST PICTURE', 'at': 'only', 'color': 'slate'}, level=3)
b('esc3', CINEMA, "Quick vote, kids. Who do you think won the first animated Oscar, the ogre or the monsters? In our cartoon, Katzenberg is covering his eyes.",
  [c('kid', [-1.4, -0.6], 'excited', ['point', 'ogre', 'cheer', 'monsters'], prop='popcorn'), c('kid2', [0.2, -0.6], 'nervous', ['think', 'vote'], prop='popcorn'), c('katz', [1.9, -0.6], 'scared', ['facepalm', 'covering'], face=-1)],
  cam('wide', ['kid', 'kid2', 'katz'], 'in', 0), [['covering', cam('close', 'katz', 'push', -10)]],
  card={'big': 'WHO WINS?', 'at': 'vote', 'color': 'lemon'}, level=3)
b('esc3', OSCARS, "Shrek was nominated. And one of the other nominees was Monsters, Inc., from Pixar. The same Pixar that beat Antz at the box office.",
  [c('lass', [-1.4, -0.8], 'nervous', ['think', 'Monsters', 'cross', 'Pixar'], prop='sign:MONSTERS'), c('katz', [1.6, -0.8], 'nervous', ['surprised', 'nominated', 'point', 'Antz'], prop='sign:SHREK', face=-1)],
  cam('mid', ['lass', 'katz'], 'in', 10, focus='lass'), [['Pixar', cam('close', 'katz', 'push', -10)]],
  card={'big': 'SHREK vs MONSTERS, INC.', 'at': 'Monsters', 'color': 'slate'}, level=3)
b('esc3', OSCARS, "The envelope opened. And the winner of the very first Oscar for animated movies was Shrek.",
  [c('warner', [0.0, -0.8], 'shock', ['cheer', 'Shrek', 'jump', 'winner'], prop='trophy'), c('katz', [-2.0, -0.8], 'cheer', ['dance', 'Shrek'], enter=[-6, -0.8])],
  cam('mid', ['warner', 'katz'], 'push', 0), [['Shrek', cam('close', 'warner', 'push', 10)]],
  card={'big': 'THE WINNER: SHREK', 'at': 'winner', 'color': 'lemon'}, fx='flash', level=3)
b('esc3', OSCARS, "The producer, Aron Warner, said: thank you for inviting us to the party. Then he thanked Katzenberg, the real reason they were all there that night.",
  [c('warner', [0.0, -1.0], 'cheer', ['present', 'party', 'point', 'Katzenberg'], prop='trophy'), c('katz', [-2.2, -0.8], 'proud', ['cry', 'Katzenberg'], face=1)],
  cam('close', 'warner', 'in', 0), [['Then', cam('mid', ['warner', 'katz'], 'out', 10)]],
  card={'big': '"THE REAL REASON WE\'RE HERE"', 'at': 'real', 'color': 'mint'}, level=3)
b('esc3', STADIUM2, "And the ogre was not done. In two thousand four, Shrek 2 opened with one hundred eight million dollars in just one weekend. It was the first movie ever to play on more than four thousand screens in America.",
  [c('ogre', [-1.4, -0.4], 'dance', ['cheer', 'Shrek', 'jump', 'weekend', 'point', 'screens'], prop='money'), c('kid', [1.8, -0.4], 'excited', ['clap', 'hundred'], face=-1, prop='popcorn')],
  cam('wide', ['ogre', 'kid'], 'orbitR', 10), [['weekend', cam('mid', 'ogre', 'in', 10)]],
  card={'big': '$108 MILLION', 'sub': 'IN ONE WEEKEND', 'at': 'hundred', 'color': 'lemon'}, fx='flash', level=3)
b('esc3', STADIUM2, "In the end, Shrek 2 made about nine hundred twenty-nine million dollars. At that time, it was the biggest animated movie ever made.",
  [c('katz', [-1.4, -0.6], 'cheer', ['dance', 'nine', 'clap', 'biggest'], prop='trophy'), c('spiel', [0.2, -0.6], 'cheer', ['jump', 'million'], face=-1), c('geff', [1.8, -0.6], 'excited', ['cheer', 'ever'], face=-1)],
  cam('wide', ['katz', 'spiel', 'geff'], 'crane', 0), [['biggest', cam('mid', 'katz', 'in', 10)]],
  card={'big': '$929 MILLION', 'sub': 'BIGGEST CARTOON EVER (AT THE TIME)', 'at': 'nine', 'color': 'mint'}, fx='flash', level=3)

# ================= PAYOFF
b('esc3', DW_HQ, "Since Antz, DreamWorks has made thirty-four animated movies. And the old rivals from the ant war? Years later, Pixar and Disney became one company, and Lasseter went to work for Disney.",
  [c('katz', [-1.2, 0.0], 'proud', ['present', 'thirty-four', 'laugh', 'rivals'], prop='trophy'), c('lass', [1.4, 0.0], 'shrug', ['wave', 'Disney'], face=-1, enter=[6, 0.0])],
  cam('wide', ['katz', 'lass'], 'in', 10), [['Pixar', cam('mid', 'lass', 'in', -10)]],
  card={'big': '34 MOVIES SINCE ANTZ', 'at': 'thirty-four', 'color': 'mint'}, level=3)
b('payoff', DIS_B, "So the boss who let Katzenberg walk out of the door? He watched that man build a studio, make an ogre a movie star, and win the first animated Oscar.",
  [c('eis', [1.4, -0.8], 'sad', ['facepalm', 'watched', 'cry', 'Oscar'], face=-1), c('katz', [-1.6, -0.8], 'smug', ['proud', 'walk', 'present', 'Oscar'], prop='trophy')],
  cam('mid', ['eis', 'katz'], 'in', 10, focus='katz'), [['door', cam('close', 'eis', 'push', -10)], ['Oscar', cam('mid', 'katz', 'in', 10)]],
  card={'big': 'FIRST ANIMATED OSCAR', 'at': 'Oscar', 'color': 'lemon'}, fx='flash')
b('payoff', DW_HQ, "Not bad for a grumpy green ogre.",
  [c('ogre', [-1.2, 0.0], 'proud', ['cheer', 'ogre'], prop='trophy'), c('katz', [1.2, 0.0], 'laugh', ['dance', 'ogre'], face=-1)],
  cam('wide', ['ogre', 'katz'], 'crane', 0), [['grumpy', cam('mid', 'ogre', 'in', 10)]],
  card={'big': 'NOT BAD, OGRE', 'at': 'Not', 'color': 'mint'}, fx='flash')
b('outro', LOT, "Follow for more true stories like this.",
  [c('ogre', [-1.6, 0.0], 'wave', prop='trophy'), c('katz', [0.0, 0.1], 'wave'), c('eis', [1.6, 0.2], 'facepalm', face=-1)],
  cam('wide', ['ogre', 'katz', 'eis'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'shrek_disney_ogre', 'long': True,
  'highlight': ['Disney', 'DreamWorks', 'Shrek', 'ogre', 'Antz', 'Oscar', 'Katzenberg', 'million', 'ants', 'Pixar', 'copy', 'first', 'biggest', 'Scottish', 'Cannes'],
  'caps': [['nineteen eighty-four', '1984'], ['nineteen ninety-four', '1994'], ['nineteen ninety-five', '1995'], ['nineteen ninety-one', '1991'], ['nineteen ninety-eight', '1998'],
           ['two thousand one', '2001'], ['two thousand two', '2002'], ['two thousand four', '2004'], ['two hundred seventy million dollars', '$270 million'],
           ['thirty-three million dollars', '$33 million'], ['five hundred million', '$500 million'], ['three hundred sixty-three million dollars', '$363 million'],
           ['one hundred seventy-one million dollars', '$171 million'], ['sixty million dollars', '$60 million'], ['two hundred sixty-eight million', '$268 million'],
           ['one hundred eight million dollars', '$108 million'], ['nine hundred twenty-nine million dollars', '$929 million'], ['four thousand', '4,000'],
           ['four to five million dollars', '$4-5 million'], ['October twelfth', 'October 12'], ['November twenty-fifth', 'November 25'], ['October second', 'October 2']],
  'cast': CAST,
  'thumb': {'top': 'DISNEY LET HIM GO.', 'big': 'THEN SHREK', 'pill': 'WON THE FIRST ANIMATED OSCAR', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'eis', 'pose': 'facepalm', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
