# Generator for the 2026-12-09 long video (Nintendo dumps Sony -> PlayStation), 3D "cine" style, landscape.
# python3 stories/2026-12-09_playstation_long_build.py <out.json>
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

# ---------------- locations
CES = {'type': 'concert', 'screen': 'PLAY STATION\nSONY + NINTENDO'}
CES2 = {'type': 'concert', 'screen': 'NINTENDO\n+ PHILIPS'}
SONYLAB = {'type': 'lab', 'board': 'SOUND CHIP\n= MUSIC!', 'props': [{'type': 'oldComputer', 'at': [2.4, -1.8]}, {'type': 'gameConsole', 'at': [-2.2, -1.2], 'y': .8}]}
SONYLAB_N = {**SONYLAB, 'night': True}
SONYBOARD = {'type': 'boardroom', 'sign': 'SONY', 'screen': 'GAMES?\nNO THANKS'}
SONYBOARD2 = {'type': 'boardroom', 'sign': 'SONY', 'screen': 'OUR OWN\nCONSOLE'}
NINBOARD = {'type': 'boardroom', 'sign': 'NINTENDO', 'screen': 'SONY DEAL\nSMALL PRINT'}
NINHQ = {'type': 'hq', 'sign': 'NINTENDO'}
SONYHQ = {'type': 'hq', 'sign': 'SONY'}
STORE = {'type': 'supermarket', 'sign': 'GAME SHOP', 'props': [{'type': 'gameBoxStack', 'at': [-0.2, -1.8], 'n': 8, 'text': 'GAMES'}, {'type': 'arcade', 'at': [2.6, -1.6]}]}
TOWN = {'type': 'town', 'sign': 'ELECTRONICS', 'window': 'TV  RADIO  CD'}
AIRPORT = {'type': 'airport', 'dest': 'NETHERLANDS'}
PHILIPS = {'type': 'boardroom', 'sign': 'PHILIPS', 'screen': 'CD-i'}
CASTLE = {'type': 'castle', 'flag': '#2fa050'}
CASTLE_N = {**CASTLE, 'night': True}
FACTORY = {'type': 'factory', 'col': '#5a6270', 'text': 'PLAYSTATION', 'props': [{'type': 'gameConsole', 'at': [2.4, -0.6], 's': 2.2}, {'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'conveyor', 'at': [0, -3.2]}]}
E3 = {'type': 'concert', 'screen': 'E3  1995'}
E3S = {'type': 'concert', 'screen': 'SATURN\n$399'}
E3P = {'type': 'concert', 'screen': '$299'}
NEWS = {'type': 'newsroom', 'screen': 'PLAYSTATION\n100 MILLION', 'sign': 'GAME NEWS'}
SCHOOL = {'type': 'school', 'board': 'CARTRIDGE vs CD'}
GARAGE = {'type': 'garage', 'props': [{'type': 'cardboardBox', 'at': [-2.2, -1.0]}, {'type': 'cardboardBox', 'at': [-2.6, -1.6], 's': 1.2}, {'type': 'toolbox', 'at': [2.4, -1.0]}]}
AUCTION = {'type': 'museum', 'sign': 'AUCTION', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'gameConsole', 'at': [0.0, -1.2], 'y': 0.9, 's': 1.6}, {'type': 'column', 'at': [0.0, -1.2], 's': .45}]}
PARK = {'type': 'park', 'golden': True}
LOT = {'type': 'lot', 'props': [{'type': 'gameBoxStack', 'at': [-2.6, -1.2], 'n': 9, 'text': 'PLAY'}, {'type': 'arcade', 'at': [2.8, -1.4]}]}

CAST = {
 'ken': {'preset': 'scientist1', 'skin': '#f0c8a8', 'hair': '#1d1433', 'hairStyle': 'slick', 'shirt': '#7fd3ff', 'glasses': True},
 'ohga': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#c8c8c8', 'hairStyle': 'swoop', 'beard': False, 'jacket': '#2b3a5a', 'tie': '#ffd23f', 'glasses': True},
 'yama': {'preset': 'ceo1', 'skin': '#f0c8a8', 'hair': '#c8c8c8', 'hairStyle': 'slick', 'beard': False, 'shirt': '#ffffff', 'jacket': '#c8352b', 'tie': '#1d1d24', 'glasses': True, 'build': 'slim'},
 'lincoln': {'preset': 'lawyer1', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'slick', 'beard': False, 'mustache': True, 'jacket': '#3a3356', 'tie': '#ff4f7b', 'build': 'round'},
 'philips': {'preset': 'banker1', 'skin': '#f5d0b0', 'hair': '#d9a040', 'hairStyle': 'spiky', 'vest': '#2f6fd8', 'tie': '#ff8a3d'},
 'exec1': {'preset': 'banker2', 'skin': '#f0c8a8', 'hair': '#2e211b', 'hairStyle': 'bald', 'lashes': False, 'earrings': None, 'freckles': False, 'vest': '#5a6270', 'glasses': True, 'build': 'round'},
 'exec2': {'preset': 'lawyer1', 'skin': '#e9b48c', 'hair': '#2e211b', 'hairStyle': 'swoop', 'beard': False, 'jacket': '#5a6270', 'tie': '#2f6fd8'},
 'race': {'preset': 'host1', 'jacket': '#1d1d24', 'bowtie': None, 'tie': '#2f6fd8', 'hair': '#6b4630', 'hairStyle': 'slick'},
 'kalinske': {'preset': 'founder1', 'outfit': None, 'shirt': '#ffffff', 'jacket': '#2f6fd8', 'tie': '#ffd23f', 'glasses': False, 'freckles': False, 'hair': '#c8c8c8', 'hairStyle': 'swoop', 'build': 'slim'},
 'reporter': {'preset': 'reporter2', 'jacket': '#ff4f7b'},
 'gamer': {'preset': 'gamer1', 'shirt': '#6b4de6'},
 'gamer2': {'preset': 'gamer2', 'shirt': '#ffd23f'},
 'fan': {'preset': 'student1', 'hairStyle': 'spiky', 'hair': '#3b2416', 'shirt': '#ff8a3d'},
 'elf': {'preset': 'explorer1', 'hat': {'type': 'wizard', 'color': '#2fa050'}, 'shirt': '#2fa050', 'vest': '#8a6a40', 'hair': '#e8c050', 'hairStyle': 'spiky'},
 'king': {'preset': 'king1'},
 'finder': {'preset': 'grandpa2', 'shirt': '#c8352b', 'vest': '#3b4f7a'},
 'auctioneer': {'preset': 'host2', 'jacket': '#1d1d24'},
 'worker': {'preset': 'builder1', 'shirt': '#2f6fd8'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', CES2, "Nintendo once dumped Sony in front of the whole world.",
  [c('lincoln', [-1.0, 0.2], 'point', ['laugh', 'dumped'], prop='sign:PHILIPS!'), c('ken', [1.4, 0.4], 'shock', ['cry', 'whole'], prop='console', face=-1)],
  cam('mid', ['lincoln', 'ken'], 'in', 15, focus='ken'), [['dumped', cam('close', 'ken', 'push', -10)]],
  card={'big': 'DUMPED!', 'sub': 'LIVE, IN FRONT OF EVERYONE', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', CES, "Sony had just shown off a brand new game machine. Built together with Nintendo. The very next morning, Nintendo walked on stage and said: actually, we're working with somebody else.",
  [c('ken', [-0.8, 0.2], 'present', ['cheer', 'Nintendo', 'shock', 'actually'], prop='console'), c('lincoln', [1.6, 0.4], 'wave', ['smug', 'actually', 'point', 'somebody'], face=-1, enter=[6, 0.4], enterAt='next')],
  cam('wide', ['ken', 'lincoln'], 'orbitR', -10, focus='ken'), [['next', cam('mid', 'lincoln', 'in', 10)], ['somebody', cam('close', 'ken', 'push', 0)]],
  card={'big': 'THE NEXT MORNING', 'sub': 'A SURPRISE ANNOUNCEMENT', 'at': 'next', 'color': 'lemon'})
b('hook', SONYBOARD, "Sony was embarrassed. And furious. So furious, they decided to build their own console. You might know it. It's called the PlayStation.",
  [c('ohga', [-5.0, -3.4], 'angry', ['slam', 'furious', 'determined', 'build', 'proud', 'PlayStation']), c('ken', [-3.6, -2.6], 'nervous', ['excited', 'build', 'present', 'PlayStation'], prop='gamepad', face=-1)],
  cam('mid', ['ohga', 'ken'], 'in', 20, focus='ohga'), [['furious', cam('close', 'ohga', 'push', 10)], ['PlayStation', cam('mid', ['ohga', 'ken'], 'orbitL', -10)]],
  card={'big': 'PLAYSTATION', 'sub': 'BORN FROM A BREAKUP', 'at': 'PlayStation', 'color': 'mint'}, fx='shake')
b('hook', LOT, "And it became the first game console to sell over one hundred million. This is the true story of the breakup that changed video games forever.",
  [c('gamer', [-1.2, 0.0], 'cheer', ['dance', 'million', 'excited', 'forever'], prop='gamepad'), c('gamer2', [1.2, 0.0], 'excited', ['clap', 'million'], prop='disc', face=-1)],
  cam('wide', ['gamer', 'gamer2'], 'crane', 0), [['million', cam('mid', ['gamer', 'gamer2'], 'in', 10)], ['true', cam('wide', ['gamer', 'gamer2'], 'orbitR', 15)]],
  card={'big': '100 MILLION+', 'sub': 'CONSOLES SOLD', 'at': 'hundred', 'color': 'lemon'})

# ================= SETUP 1: Ken and the chip
b('setup', TOWN, "Let's go back to Japan, in the nineteen-eighties. Meet Ken Kutaragi. He works at Sony as an engineer.",
  [c('ken', [-1.6, -1.2], 'wave', ['proud', 'engineer'], prop='laptop', enter=[-6, -1.2])],
  cam('wide', 'ken', 'truckR', 10), [['Ken', cam('mid', 'ken', 'in', 20)]],
  card={'big': 'KEN KUTARAGI', 'sub': 'SONY ENGINEER', 'at': 'Ken', 'color': 'mint'})
b('setup', TOWN, "An engineer is someone who designs machines. And Sony makes lots of machines. TVs. Radios. Music players. Cameras.",
  [c('ken', [-1.6, -1.2], 'pitch', ['point', 'TVs', 'count', 'Radios', 'present', 'Cameras'], prop='tablet')],
  cam('mid', 'ken', 'orbitL', 15), [['TVs', cam('close', 'ken', 'push', 0)], ['Cameras', cam('wide', 'ken', 'out', -10)]])
b('setup', SONYLAB, "But the coolest machine in Japan right now isn't made by Sony. It's a Nintendo game console. Everybody is playing it.",
  [c('ken', [-1.2, -0.8], 'think', ['suspicious', 'Nintendo', 'shrug', 'Everybody']), c('fan', [1.2, -0.8], 'excited', ['dance', 'Everybody'], prop='gamepad', face=-1, enter=[6, -0.8], enterAt='Nintendo')],
  cam('wide', ['ken', 'fan'], 'in', 10, focus='ken'), [['Nintendo', cam('mid', 'fan', 'in', -10)], ['Everybody', cam('wide', ['ken', 'fan'], 'orbitR', 10)]])
b('setup', SONYLAB, "Ken hears a Nintendo game at home and thinks: wow, the games are great. But the sound? Beep. Boop. Bleep. It sounds like a sick microwave.",
  [c('ken', [-1.2, -0.8], 'talk', ['excited', 'great', 'disgust', 'Beep', 'facepalm', 'microwave']), c('fan', [1.2, -0.8], 'type', ['laugh', 'microwave'], prop='gamepad', face=-1)],
  cam('mid', ['ken', 'fan'], 'in', 15, focus='ken'), [['Beep', cam('close', 'ken', 'push', 10)], ['microwave', cam('close', 'fan', 'in', -15)]],
  card={'big': 'BEEP BOOP', 'sub': 'GAME MUSIC BACK THEN', 'at': 'Beep', 'color': 'slate'}, fx='shake')
b('setup', SONYLAB, "And Sony is famous for great sound. So Ken thinks: what if a Sony chip made Nintendo games sound amazing?",
  [c('ken', [-1.2, -0.8], 'think', ['excited', 'chip', 'cheer', 'amazing'])],
  cam('close', 'ken', 'in', 10), [['amazing', cam('mid', 'ken', 'orbitR', 15)]],
  card={'big': 'A SONY CHIP?', 'at': 'chip', 'color': 'mint'})
b('setup', SONYLAB, "A chip is a tiny piece of electronics, smaller than a cookie, that does one job inside a machine. This chip would have the best job of all: playing the music.",
  [c('ken', [-1.2, -0.8], 'present', ['point', 'tiny', 'dance', 'music'], prop='disc')],
  cam('mid', 'ken', 'truckL', -10), [['tiny', cam('extreme', 'ken', 'push', 0)], ['music', cam('mid', 'ken', 'out', 10)]],
  card={'big': 'CHIP', 'sub': 'TINY, DOES ONE JOB', 'at': 'chip', 'color': 'lemon'})
b('setup', SONYLAB_N, "When Nintendo asks Sony for a sound chip for its next console, Ken says yes. But here's the thing. He does it secretly.",
  [c('ken', [-1.2, -0.8], 'type', ['wink', 'secretly'], prop='laptop')],
  cam('mid', 'ken', 'in', -15), [['secretly', cam('close', 'ken', 'push', 0)]],
  card={'big': 'TOP SECRET', 'sub': 'A CHIP FOR NINTENDO', 'at': 'secretly', 'color': 'berry'})
b('setup', SONYBOARD, "His bosses at Sony have no interest in video games. To them, games are toys. And Sony doesn't do toys.",
  [c('exec1', [-5.0, -3.4], 'cross', ['laugh', 'toys', 'smug', 'doesn']), c('exec2', [-3.6, -2.6], 'bored', ['laugh', 'toys'], face=-1)],
  cam('mid', ['exec1', 'exec2'], 'in', 20), [['toys', cam('close', 'exec1', 'push', 10)]],
  card={'big': '"JUST TOYS"', 'at': 'toys', 'color': 'slate'})
b('setup', SONYLAB_N, "So Ken works on it anyway. Building a chip for a different company. Inside Sony. What could possibly go wrong?",
  [c('ken', [-1.2, -0.8], 'type', ['nervous', 'different', 'wink', 'wrong'], prop='laptop')],
  cam('close', 'ken', 'orbitL', 10), [['wrong', cam('mid', 'ken', 'in', 0)]])
b('setup', SONYBOARD, "Well. His bosses find out. And they are furious.",
  [c('exec1', [-5.0, -3.4], 'angry', ['slam', 'furious']), c('exec2', [-3.6, -2.6], 'angry', ['point', 'furious'], face=-1), c('ken', [-2.4, -1.8], 'scared', face=-1, enter=[2, 0])],
  cam('mid', ['exec1', 'exec2', 'ken'], 'in', 15, focus='exec1'), [['furious', cam('close', 'ken', 'push', -10)]],
  card={'big': 'FURIOUS', 'sub': 'THE BOSSES FOUND OUT', 'at': 'furious', 'color': 'berry'}, fx='shake')
b('setup', SONYBOARD, "Ken could have lost his job right there. But one man protects him. Sony's big boss, Norio Ohga.",
  [c('ken', [-2.4, -1.8], 'nervous', ['scared', 'lost', 'surprised', 'protects'], face=-1), c('ohga', [-5.0, -3.4], 'hips', ['clap', 'protects', 'proud', 'Ohga'], enter=[-8, -3.4], enterAt='protects')],
  cam('mid', ['ken', 'ohga'], 'orbitR', 10, focus='ken'), [['protects', cam('close', 'ohga', 'in', 15)]],
  card={'big': 'NORIO OHGA', 'sub': "SONY'S BIG BOSS", 'at': 'Norio', 'color': 'mint'})
b('setup', SONYBOARD, "Mister Ohga loves music. He's even the man credited with bringing the CD into the world. So a chip that makes better music? He likes that.",
  [c('ohga', [-5.0, -3.4], 'present', ['dance', 'music', 'proud', 'CD', 'clap', 'likes'], prop='disc'), c('ken', [-3.6, -2.6], 'excited', ['clap', 'likes'], face=-1)],
  cam('mid', ['ohga', 'ken'], 'in', 15, focus='ohga'), [['CD', cam('close', 'ohga', 'push', 0)], ['likes', cam('mid', ['ohga', 'ken'], 'orbitL', 10)]])
b('setup', STORE, "So Ken's chip goes into the Super Nintendo, which comes out in Japan in nineteen ninety. And the music sounds fantastic. Close to CD quality.",
  [c('fan', [-1.2, -0.2], 'dance', ['cheer', 'fantastic'], prop='gamepad'), c('ken', [1.2, -0.2], 'proud', ['wink', 'quality'], face=-1)],
  cam('wide', ['fan', 'ken'], 'truckR', 10), [['fantastic', cam('mid', 'fan', 'in', 10)], ['quality', cam('close', 'ken', 'push', 0)]],
  card={'big': 'SUPER NINTENDO', 'sub': 'MUSIC BY A SONY CHIP', 'at': 'Super', 'color': 'lemon'})
b('setup', STORE, "Every bouncy song you hear in a Super Nintendo game? It's played by the chip Ken built. Secretly. Inside Sony.",
  [c('fan', [-1.2, -0.2], 'type', ['dance', 'bouncy', 'laugh', 'Secretly'], prop='gamepad'), c('ken', [1.2, -0.2], 'wink', ['proud', 'Secretly'], face=-1)],
  cam('mid', ['fan', 'ken'], 'orbitL', -10, focus='ken'), [['Secretly', cam('close', 'ken', 'in', 10)]])

# ================= SETUP 2: CDs and the deal
b('setup', SCHOOL, "Now Ken has an even bigger idea. The future of games, he thinks, isn't cartridges. It's CDs.",
  [c('ken', [0.25, -4.5], 'point', ['think', 'cartridges', 'present', 'CDs'], prop='disc')],
  cam('wide', 'board', 'in', 0, h=2.2), [['CDs', cam('mid', 'ken', 'push', 10)]],
  card={'big': 'CARTRIDGE vs CD', 'at': 'cartridges', 'color': 'mint'})
b('setup', SCHOOL, "A cartridge is that plastic block you push into the console. A CD is a shiny disc. And a CD can hold way more stuff. More levels. Real music. Even movie scenes.",
  [c('ken', [0.25, -4.5], 'present', ['point', 'shiny', 'count', 'More', 'cheer', 'movie'], prop='disc')],
  cam('mid', 'ken', 'orbitR', 15), [['shiny', cam('close', 'ken', 'in', 0)], ['movie', cam('wide', 'board', 'out', 0, h=2.2)]])
b('setup', SCHOOL, "And Sony knows CDs very well. Sony and a Dutch company called Philips worked on the CD together. Remember that name. Philips. It's going to matter.",
  [c('ken', [0.25, -4.5], 'proud', ['point', 'Philips', 'wink', 'matter'], prop='disc'), c('philips', [2.2, -3.6], 'wave', ['smug', 'matter'], face=-1, enter=[6, -3.6], enterAt='Dutch')],
  cam('mid', ['ken', 'philips'], 'in', 10, focus='ken'), [['Philips', cam('close', 'philips', 'push', -10)], ['matter', cam('mid', ['ken', 'philips'], 'orbitL', 10)]],
  card={'big': 'PHILIPS', 'sub': 'REMEMBER THIS NAME', 'at': 'Philips', 'color': 'lemon'})
b('setup', NINBOARD, "So in the late nineteen-eighties, Nintendo and Sony make a deal. Sony will build a CD player that plugs into the Super Nintendo.",
  [c('yama', [-5.0, -3.4], 'write', ['clap', 'plugs'], prop='contract'), c('ohga', [-3.6, -2.6], 'write', ['cheer', 'deal'], prop='pen', face=-1)],
  cam('mid', ['yama', 'ohga'], 'in', 20), [['deal', cam('close', 'ohga', 'push', -10)], ['plugs', cam('mid', ['yama', 'ohga'], 'orbitR', 10)]],
  card={'big': 'THE DEAL', 'sub': 'SONY + NINTENDO', 'at': 'deal', 'color': 'mint'})
b('setup', SONYLAB, "And Sony also plans its own machine. A Super Nintendo with a CD drive built right in. Its name? Play Station. Two words.",
  [c('ken', [-1.2, -0.8], 'present', ['proud', 'name', 'cheer', 'Two'], prop='console')],
  cam('mid', 'ken', 'in', 15), [['name', cam('close', 'ken', 'push', 0)], ['Two', cam('wide', 'ken', 'orbitL', -10)]],
  card={'big': 'PLAY STATION', 'sub': 'TWO WORDS', 'at': 'Play', 'color': 'lemon'})
b('setup', SONYLAB, "Ken is thrilled. Nintendo's games plus Sony's discs. The dream team. What could go wrong?",
  [c('ken', [-1.2, -0.8], 'dance', ['cheer', 'dream', 'wink', 'wrong'], prop='console')],
  cam('wide', 'ken', 'crane', 0), [['dream', cam('mid', 'ken', 'in', 10)]])
b('setup', NINBOARD, "Well. Let's read the small print.",
  [c('yama', [-5.0, -3.4], 'think', ['suspicious', 'small'], prop='contract')],
  cam('close', 'yama', 'push', 15),
  card={'big': 'THE SMALL PRINT', 'at': 'small', 'color': 'slate'})
b('setup', NINBOARD, "In the deal, Sony gets a lot of control over the CD games. Every company that makes a game on Sony's disc format would have to pay Sony.",
  [c('yama', [-5.0, -3.4], 'shock', ['angry', 'pay'], prop='contract'), c('lincoln', [-3.6, -2.6], 'count', ['nervous', 'pay'], prop='money', face=-1)],
  cam('mid', ['yama', 'lincoln'], 'in', 15, focus='yama'), [['control', cam('close', 'yama', 'push', 10)], ['pay', cam('close', 'lincoln', 'in', -15)]],
  card={'big': 'PAY SONY', 'sub': 'FOR EVERY CD GAME', 'at': 'pay', 'color': 'berry'})
b('setup', NINHQ, "Nintendo's boss is a man named Hiroshi Yamauchi. And when he reads the deal, he does not like it. Not one bit.",
  [c('yama', [-1.0, 0.0], 'cross', ['suspicious', 'reads', 'angry', 'bit'], prop='contract', enter=[-6, 0])],
  cam('wide', 'yama', 'in', 10), [['Yamauchi', cam('mid', 'yama', 'orbitR', 10)], ['bit', cam('close', 'yama', 'push', 0)]],
  card={'big': 'HIROSHI YAMAUCHI', 'sub': "NINTENDO'S BOSS", 'at': 'Hiroshi', 'color': 'berry'})
b('setup', NINHQ, "He thinks: Sony gets money from our games? Sony builds its own machine? Wait a minute. Is Sony using us to get into video games?",
  [c('yama', [-1.0, 0.0], 'think', ['angry', 'money', 'suspicious', 'Wait', 'point', 'using'])],
  cam('close', 'yama', 'in', -10), [['Wait', cam('extreme', 'yama', 'push', 0)], ['using', cam('mid', 'yama', 'orbitL', 15)]], fx='shake')
b('setup', AIRPORT, "So Nintendo makes a secret plan. They send two of their top people on a plane to the Netherlands. To visit Philips.",
  [c('lincoln', [-1.4, 0.6], 'wink', ['run', 'plane', 'point', 'Philips'], prop='briefcase', move=[['plane', [1.0, 0.4]]])],
  cam('wide', 'lincoln', 'truckR', 10), [['plane', cam('mid', 'lincoln', 'in', 10)], ['Philips', cam('wide', 'lincoln', 'orbitL', 15)]],
  card={'big': 'SECRET TRIP', 'sub': 'TO THE NETHERLANDS', 'at': 'secret', 'color': 'lemon'})
b('setup', PHILIPS, "Yes. Philips. The same company that worked on the CD with Sony.",
  [c('philips', [-5.0, -3.4], 'smug', ['wave', 'same'], prop='disc'), c('lincoln', [-3.6, -2.6], 'pitch', ['wink', 'Sony'], prop='contract', face=-1)],
  cam('mid', ['philips', 'lincoln'], 'in', 20), [['same', cam('close', 'philips', 'push', 10)]],
  card={'big': 'PHILIPS?!', 'sub': "SONY'S OLD CD PARTNER", 'at': 'Philips', 'color': 'berry'})
b('setup', PHILIPS, "And Sony? Sony has no idea.",
  [c('ken', [-3.6, -2.6], 'dance', prop='console', face=-1), c('philips', [-5.0, -3.4], 'laugh')],
  cam('close', 'ken', 'in', -10))

# ================= MOCK: CES
b('mock', CES, "June, nineteen ninety-one. The Consumer Electronics Show. A gigantic fair where companies show off their newest gadgets.",
  [c('reporter', [-1.6, 0.4], 'talk', ['point', 'gigantic'], prop='mic'), c('fan', [1.4, 0.6], 'excited', ['clap', 'gadgets'], face=-1)],
  cam('establish', ['reporter', 'fan'], 'out', 0), [['Consumer', cam('wide', ['reporter', 'fan'], 'orbitR', 10)], ['gadgets', cam('mid', 'fan', 'in', 10)]],
  card={'big': 'JUNE 1991', 'sub': 'ELECTRONICS SHOW, USA', 'at': 'June', 'color': 'lemon'})
b('mock', CES, "Sony steps on stage, proud as can be. Here it is, everybody. The Play Station. Made together with Nintendo.",
  [c('ken', [0.0, 0.2], 'present', ['cheer', 'Here', 'proud', 'Nintendo'], prop='console', enter=[-6, 0.2])],
  cam('wide', 'ken', 'in', 0), [['Here', cam('mid', 'ken', 'orbitL', 10)], ['Nintendo', cam('close', 'ken', 'push', 0)]],
  card={'big': 'PLAY STATION', 'sub': 'SONY x NINTENDO', 'at': 'Play', 'color': 'mint'})
b('mock', CES, "Cameras flash. Fans get excited. Ken is probably smiling from ear to ear.",
  [c('ken', [0.0, 0.2], 'wave', ['proud', 'smiling'], prop='console'), c('reporter', [-2.2, 0.8], 'talk', ['clap', 'Fans'], prop='mic', face=1), c('fan', [2.2, 0.8], 'cheer', ['dance', 'Fans'], face=-1)],
  cam('wide', ['ken', 'reporter', 'fan'], 'orbitR', 10), [['Fans', cam('mid', 'fan', 'in', -10)], ['smiling', cam('close', 'ken', 'push', 0)]], fx='flash')
b('mock', CES2, "The next morning, Nintendo has an announcement of its own.",
  [c('lincoln', [0.0, 0.2], 'smug', ['pitch', 'announcement'], prop='mic', enter=[6, 0.2])],
  cam('mid', 'lincoln', 'in', -15), [['announcement', cam('close', 'lincoln', 'push', 0)]],
  card={'big': 'THE NEXT MORNING', 'at': 'next', 'color': 'slate'})
b('mock', CES2, "A Nintendo boss named Howard Lincoln steps up and tells everyone: Nintendo is going to work with Philips. Not Sony.",
  [c('lincoln', [0.0, 0.2], 'talk', ['point', 'Philips', 'wave', 'Not'], prop='mic'), c('philips', [2.0, 0.4], 'wave', ['dance', 'Not'], face=-1, enter=[6, 0.4], enterAt='Philips')],
  cam('mid', ['lincoln', 'philips'], 'in', 15, focus='lincoln'), [['Philips', cam('close', 'philips', 'push', -10)], ['Not', cam('close', 'lincoln', 'in', 10)]],
  card={'big': 'NOT SONY', 'sub': 'NINTENDO PICKS PHILIPS', 'at': 'Not', 'color': 'berry'}, fx='shake')
b('mock', CES2, "Now imagine being Sony in that moment. One day you're showing off your new machine. The next day, your partner is holding hands with somebody else.",
  [c('ken', [-2.0, 0.6], 'shock', ['cry', 'next'], prop='console', face=1), c('lincoln', [0.0, 0.2], 'laugh', ['wave', 'holding'], face=1), c('philips', [2.0, 0.4], 'dance', ['wink', 'holding'], face=-1)],
  cam('wide', ['ken', 'lincoln', 'philips'], 'in', 10, focus='ken'), [['next', cam('close', 'ken', 'push', 10)], ['holding', cam('mid', ['lincoln', 'philips'], 'orbitL', -10)]])
b('mock', CES2, "It's like telling your whole school about your new best friend, and the next day that best friend announces a new best friend. On the school stage. With a microphone.",
  [c('ken', [-2.0, 0.6], 'facepalm', ['cry', 'stage'], face=1), c('lincoln', [0.0, 0.2], 'smug', ['point', 'microphone'], prop='mic', face=1)],
  cam('mid', ['ken', 'lincoln'], 'orbitR', 15, focus='ken'), [['stage', cam('close', 'lincoln', 'in', 0)], ['microphone', cam('close', 'ken', 'push', -10)]],
  card={'big': 'OUCH', 'sub': 'DUMPED ON STAGE', 'at': 'stage', 'color': 'berry'})
b('mock', NEWS, "Sony looks silly. In public. In front of the whole industry.",
  [c('reporter', [1.6, -0.6], 'laugh', ['talk', 'public'], prop='mic', face=-1), c('ken', [-1.6, -0.6], 'embarrassed', ['cry', 'whole'])],
  cam('mid', ['reporter', 'ken'], 'in', 10), [['public', cam('close', 'ken', 'push', 10)]])

# ================= ESC 1: Sony decides
b('esc1', SONYBOARD, "Back at Sony, some of the bosses say: you see? Games are a mess. Let's just forget the whole thing.",
  [c('exec1', [-5.0, -3.4], 'cross', ['laugh', 'mess', 'shrug', 'forget']), c('exec2', [-3.6, -2.6], 'bored', ['clap', 'forget'], face=-1)],
  cam('mid', ['exec1', 'exec2'], 'in', 20), [['mess', cam('close', 'exec1', 'push', 10)]], level=1,
  card={'big': '"FORGET IT"', 'at': 'forget', 'color': 'slate'})
b('esc1', SONYBOARD2, "But Mister Ohga is angry. Really angry. And Ken has a plan.",
  [c('ohga', [-5.0, -3.4], 'angry', ['slam', 'Really', 'determined', 'plan']), c('ken', [-3.6, -2.6], 'determined', ['point', 'plan'], prop='console', face=-1, enter=[0, 0], enterAt='Ken')],
  cam('mid', ['ohga', 'ken'], 'in', 15, focus='ohga'), [['Really', cam('close', 'ohga', 'push', 0)], ['plan', cam('close', 'ken', 'in', -15)]], level=1, fx='shake')
b('esc1', SONYBOARD2, "Ken says: why do we even need Nintendo? Let's build our own console. From scratch.",
  [c('ken', [-3.6, -2.6], 'pitch', ['point', 'need', 'determined', 'own'], prop='console', face=-1), c('ohga', [-5.0, -3.4], 'think', ['suspicious', 'own'])],
  cam('close', 'ken', 'orbitL', -10), [['own', cam('mid', ['ken', 'ohga'], 'in', 10)]], level=1,
  card={'big': 'OUR OWN CONSOLE', 'at': 'own', 'color': 'mint'})
b('esc1', SONYHQ, "Funny enough, Sony and Nintendo keep talking for a while and even try to fix the deal. But in May nineteen ninety-two, Sony walks away for good.",
  [c('ohga', [-1.0, 0.0], 'talk', ['phone', 'fix', 'angry', 'walks'], prop='phone'), c('ken', [1.0, 0.0], 'nervous', ['wave', 'walks'], face=-1)],
  cam('wide', ['ohga', 'ken'], 'orbitR', 10), [['fix', cam('mid', 'ohga', 'in', 10)], ['walks', cam('wide', ['ohga', 'ken'], 'out', 0)]], level=1,
  card={'big': 'MAY 1992', 'sub': 'SONY WALKS AWAY', 'at': 'May', 'color': 'berry'})
b('esc1', SONYBOARD2, "A month later, there's a big meeting. Ken shows the Sony bosses his idea: a brand new machine that plays CDs and shows games in 3D.",
  [c('ken', [-3.6, -2.6], 'present', ['point', 'CDs', 'excited', '3D'], prop='disc', face=-1), c('ohga', [-5.0, -3.4], 'think', ['surprised', '3D']), c('exec1', [-2.4, -1.8], 'bored', ['surprised', '3D'], face=-1)],
  cam('mid', ['ken', 'ohga', 'exec1'], 'in', 15, focus='ken'), [['CDs', cam('close', 'ken', 'push', 0)], ['3D', cam('mid', ['ohga', 'exec1'], 'orbitR', 10)]], level=1)
b('esc1', SONYLAB, "3D means the game world isn't flat anymore. You can run around inside it, like a real place. In the early nineties, that's a big deal.",
  [c('ken', [-1.2, -0.8], 'run', ['excited', 'real', 'cheer', 'deal'], move=[['run', [1.2, -0.8]]])],
  cam('wide', 'ken', 'truckR', 0), [['real', cam('mid', 'ken', 'orbitL', 10)]], level=1,
  card={'big': '3D', 'sub': 'RUN AROUND INSIDE THE GAME', 'at': '3D', 'color': 'lemon'})
b('esc1', SONYBOARD2, "And Mister Ohga says yes. Ken gets his team. Some people at Sony still think it's a crazy gamble. They get to work anyway.",
  [c('ohga', [-5.0, -3.4], 'clap', ['proud', 'team']), c('ken', [-3.6, -2.6], 'cheer', ['dance', 'team', 'determined', 'work'], prop='console', face=-1)],
  cam('mid', ['ohga', 'ken'], 'in', 20), [['team', cam('close', 'ken', 'push', 0)], ['work', cam('mid', ['ohga', 'ken'], 'orbitL', -10)]], level=1,
  card={'big': 'YES!', 'sub': 'SAYS MISTER OHGA', 'at': 'yes', 'color': 'mint'})
b('esc1', FACTORY, "And the name? Sony keeps it. Just without the space. PlayStation.",
  [c('ken', [-1.2, 0.0], 'present', ['wink', 'space', 'proud', 'PlayStation'], prop='console:#c9c9d2'), c('worker', [1.4, 0.0], 'clap', face=-1)],
  cam('mid', ['ken', 'worker'], 'in', 10, focus='ken'), [['PlayStation', cam('close', 'ken', 'push', 0)]], level=1,
  card={'big': 'PLAYSTATION', 'sub': 'ONE WORD NOW', 'at': 'PlayStation', 'color': 'lemon'})

# ================= ESC 2: Nintendo + Philips
b('esc2', PHILIPS, "Meanwhile, Nintendo and Philips are a team now. So, how's that going? Here's the crazy part.",
  [c('philips', [-5.0, -3.4], 'cheer', ['shrug', 'going', 'nervous', 'crazy']), c('lincoln', [-3.6, -2.6], 'smug', ['confused', 'crazy'], face=-1)],
  cam('mid', ['philips', 'lincoln'], 'in', 15), [['going', cam('close', 'philips', 'push', 10)]], level=2,
  card={'big': 'HOW IS IT GOING?', 'at': 'how', 'color': 'slate'})
b('esc2', PHILIPS, "The CD add-on for the Super Nintendo? It never comes out. Not with Sony. Not with Philips. Never.",
  [c('philips', [-5.0, -3.4], 'shrug', ['facepalm', 'Never']), c('lincoln', [-3.6, -2.6], 'embarrassed', ['sad', 'Never'], prop='contract', face=-1)],
  cam('close', 'philips', 'in', 15), [['Not', cam('mid', ['philips', 'lincoln'], 'orbitR', 10)], ['Never', cam('close', 'lincoln', 'push', -10)]], level=2,
  card={'big': 'NEVER RELEASED', 'sub': 'THE SUPER NINTENDO CD', 'at': 'never', 'color': 'berry'})
b('esc2', STORE, "Philips does have its own CD machine, called the CD-i. When it comes out, it costs around a thousand dollars. Ouch.",
  [c('philips', [-1.2, -0.2], 'present', ['proud', 'CD-i', 'nervous', 'thousand'], prop='console:#2b2b33'), c('fan', [1.2, -0.2], 'shock', ['dizzy', 'Ouch'], prop='money', face=-1)],
  cam('wide', ['philips', 'fan'], 'in', 10), [['CD-i', cam('mid', 'philips', 'in', 10)], ['thousand', cam('close', 'fan', 'push', -10)]], level=2,
  card={'big': '~$1,000', 'sub': 'PHILIPS CD-i', 'at': 'thousand', 'color': 'berry'}, fx='shake')
b('esc2', PHILIPS, "But here's the twist. Because of the deal, Philips is allowed to use some of Nintendo's famous characters in its own games. Link. Princess Zelda. Even Mario.",
  [c('philips', [-5.0, -3.4], 'excited', ['count', 'characters', 'cheer', 'Mario'], prop='paper'), c('lincoln', [-3.6, -2.6], 'nervous', ['facepalm', 'Mario'], face=-1)],
  cam('mid', ['philips', 'lincoln'], 'orbitL', 15, focus='philips'), [['characters', cam('close', 'philips', 'push', 0)], ['Mario', cam('close', 'lincoln', 'in', -10)]], level=2,
  card={'big': 'LINK. ZELDA. MARIO.', 'sub': 'ON A PHILIPS MACHINE', 'at': 'Link', 'color': 'lemon'})
b('esc2', CASTLE, "So in nineteen ninety-three, two Zelda games come out on the Philips machine. And they're not made by Nintendo.",
  [c('elf', [-1.2, 0.4], 'wave', ['proud', 'Zelda', 'confused', 'not']), c('king', [1.4, 0.4], 'talk', ['shrug', 'not'], face=-1)],
  cam('establish', ['elf', 'king'], 'out', 0), [['Zelda', cam('wide', ['elf', 'king'], 'in', 10)], ['not', cam('mid', 'elf', 'orbitR', 10)]], level=2,
  card={'big': '1993', 'sub': 'ZELDA ON THE CD-i', 'at': 'nineteen', 'color': 'mint'})
b('esc2', CASTLE, "And they are... special. The cartoon scenes look wobbly and weird. The characters say strange things. And the controls are really hard to use.",
  [c('elf', [-1.2, 0.4], 'dizzy', ['confused', 'strange', 'fall', 'controls']), c('king', [1.4, 0.4], 'dance', ['laugh', 'strange'], face=-1)],
  cam('mid', ['elf', 'king'], 'in', 15), [['wobbly', cam('close', 'king', 'push', -10)], ['controls', cam('mid', 'elf', 'drop', 10)]], level=2, fx='shake')
b('esc2', CASTLE_N, "Many gamers today call them some of the most hated Zelda games ever. People still make fun of them online, more than thirty years later.",
  [c('gamer', [-1.2, 0.4], 'laugh', ['point', 'hated', 'facepalm', 'online'], prop='gamepad'), c('elf', [1.4, 0.4], 'cry', ['sad', 'online'], face=-1)],
  cam('mid', ['gamer', 'elf'], 'orbitL', 10, focus='gamer'), [['hated', cam('close', 'elf', 'push', -10)], ['online', cam('close', 'gamer', 'in', 10)]], level=2,
  card={'big': 'MOST HATED', 'sub': 'ZELDA GAMES EVER', 'at': 'hated', 'color': 'berry'})
b('esc2', STORE, "And the Philips machine itself? A flop. Not many people buy it. By nineteen ninety-six, Philips has pretty much given up on it.",
  [c('philips', [-1.2, -0.2], 'sad', ['cry', 'flop', 'facepalm', 'given'], prop='console:#2b2b33'), c('fan', [1.2, -0.2], 'bored', ['sleep', 'given'], face=-1)],
  cam('mid', ['philips', 'fan'], 'in', 10), [['flop', cam('close', 'philips', 'push', 10)]], level=2,
  card={'big': 'FLOP', 'sub': 'PHILIPS CD-i', 'at': 'flop', 'color': 'slate'})

# ================= ESC 3: PlayStation wins
b('esc3', FACTORY, "But at Sony, Ken's team is building something special.",
  [c('ken', [-1.2, 0.0], 'write', ['determined', 'special'], prop='tablet'), c('worker', [1.4, 0.0], 'present', ['clap', 'special'], prop='console:#c9c9d2', face=-1)],
  cam('wide', ['ken', 'worker'], 'truckL', -10), [['special', cam('mid', ['ken', 'worker'], 'in', 10)]], level=3)
b('esc3', STORE, "December third, nineteen ninety-four. The PlayStation goes on sale in Japan.",
  [c('fan', [-1.2, -0.2], 'run', ['cheer', 'sale'], prop='money', enter=[-6, -0.2]), c('ken', [1.2, -0.2], 'present', ['proud', 'Japan'], prop='console:#c9c9d2', face=-1)],
  cam('wide', ['fan', 'ken'], 'in', 0), [['sale', cam('mid', 'ken', 'orbitR', 10)]], level=3,
  card={'big': 'DEC 3, 1994', 'sub': 'PLAYSTATION LAUNCHES', 'at': 'December', 'color': 'mint'})
b('esc3', STORE, "It's grey, it plays CDs, and it shows games in 3D. About two million people in Japan buy one in roughly half a year.",
  [c('fan', [-1.2, -0.2], 'excited', ['count', 'two', 'dance', 'half'], prop='disc'), c('gamer2', [0.2, -1.0], 'cheer', ['clap', 'two'], prop='gamepad', enter=[-6, -1.0], enterAt='million'), c('ken', [1.6, -0.2], 'proud', ['cheer', 'half'], face=-1)],
  cam('wide', ['fan', 'gamer2', 'ken'], 'crane', 0), [['two', cam('mid', ['fan', 'gamer2'], 'in', 10)], ['half', cam('close', 'ken', 'push', 0)]], level=3,
  card={'big': '2 MILLION', 'sub': 'IN ABOUT 6 MONTHS', 'at': 'two', 'color': 'lemon'})
b('esc3', E3, "Then Sony takes it to America. And this is where it gets really fun. May nineteen ninety-five. The very first E3, a huge video game show in Los Angeles.",
  [c('reporter', [-1.6, 0.4], 'talk', ['point', 'E3'], prop='mic'), c('fan', [1.4, 0.6], 'excited', ['cheer', 'huge'], face=-1)],
  cam('establish', ['reporter', 'fan'], 'out', 0), [['May', cam('wide', ['reporter', 'fan'], 'orbitL', 10)], ['huge', cam('mid', 'reporter', 'in', 10)]], level=3,
  card={'big': 'E3 1995', 'sub': 'LOS ANGELES', 'at': 'E3', 'color': 'mint'})
b('esc3', E3S, "Sony's big rival here is Sega, the company behind Sonic the Hedgehog. Sega's boss in America, Tom Kalinske, goes on stage with their new console, the Sega Saturn.",
  [c('kalinske', [0.0, 0.2], 'wave', ['present', 'Saturn'], prop='console:#2b2b33', enter=[6, 0.2])],
  cam('wide', 'kalinske', 'in', 10), [['Kalinske', cam('mid', 'kalinske', 'orbitR', 10)], ['Saturn', cam('close', 'kalinske', 'push', 0)]], level=3,
  card={'big': 'SEGA SATURN', 'at': 'Saturn', 'color': 'slate'})
b('esc3', E3S, "The price? Three hundred ninety-nine dollars. And surprise: it's already in some stores. Today.",
  [c('kalinske', [0.0, 0.2], 'proud', ['point', 'surprise', 'smug', 'Today'], prop='sign:$399')],
  cam('close', 'kalinske', 'in', 15), [['surprise', cam('mid', 'kalinske', 'orbitL', -10)]], level=3,
  card={'big': '$399', 'sub': 'IN STORES TODAY', 'at': 'Three', 'color': 'berry'})
b('esc3', E3P, "The crowd is impressed. Then it's Sony's turn. A Sony manager named Steve Race walks up to the microphone.",
  [c('race', [-1.0, 0.2], 'idle', ['wave', 'Race', 'talk', 'microphone'], prop='mic', enter=[-6, 0.2], enterAt='Sony'), c('fan', [2.0, 0.8], 'think', ['suspicious', 'Sony'], face=-1)],
  cam('wide', ['race', 'fan'], 'in', 0, focus='race'), [['Race', cam('mid', 'race', 'in', 10)], ['microphone', cam('close', 'race', 'push', 0)]], level=3,
  card={'big': 'STEVE RACE', 'sub': 'SONY', 'at': 'Steve', 'color': 'mint'})
b('esc3', E3P, "He says just three words. Two. Ninety. Nine.",
  [c('race', [-1.0, 0.2], 'talk', ['point', 'Two', 'smug', 'Nine'], prop='mic')],
  cam('close', 'race', 'in', 10), [['Two', cam('extreme', 'race', 'push', 0)]], level=3,
  card={'big': '$299', 'sub': 'THE WHOLE SPEECH', 'at': 'Two', 'color': 'lemon'})
b('esc3', E3P, "And then he walks off the stage.",
  [c('race', [-1.0, 0.2], 'wave', ['run', 'walks'], move=[['walks', [-6.0, 0.2]]])],
  cam('mid', 'race', 'truckL', -10), level=3)
b('esc3', E3P, "Two ninety-nine. That's one hundred dollars cheaper than the Saturn. And the crowd goes wild.",
  [c('fan', [0.0, 0.6], 'cheer', ['dance', 'wild']), c('reporter', [-2.0, 0.8], 'clap', ['cheer', 'wild'], face=1), c('kalinske', [2.2, 0.4], 'shock', ['facepalm', 'wild'], prop='sign:$399', face=-1)],
  cam('wide', ['fan', 'reporter', 'kalinske'], 'orbitR', 10), [['cheaper', cam('close', 'kalinske', 'push', -10)], ['wild', cam('wide', ['fan', 'reporter'], 'crane', 0)]], level=3,
  card={'big': '$100 CHEAPER', 'at': 'cheaper', 'color': 'mint'}, fx='flash')
b('esc3', E3P, "It might be the shortest speech in video game history. And one of the most famous.",
  [c('race', [0.0, 0.2], 'wink', ['proud', 'famous'], prop='mic', enter=[-6, 0.2])],
  cam('mid', 'race', 'orbitL', 10), [['famous', cam('close', 'race', 'in', 0)]], level=3)
b('esc3', STORE, "On September ninth, nineteen ninety-five, the PlayStation comes out in America, for two hundred ninety-nine dollars.",
  [c('gamer', [-1.2, -0.2], 'run', ['cheer', 'America'], prop='money', enter=[-6, -0.2]), c('race', [1.2, -0.2], 'present', ['proud', 'ninety-nine'], prop='console:#c9c9d2', face=-1)],
  cam('wide', ['gamer', 'race'], 'truckR', 10), [['America', cam('mid', ['gamer', 'race'], 'in', 10)]], level=3,
  card={'big': 'SEPT 9, 1995', 'sub': 'PLAYSTATION IN THE USA', 'at': 'September', 'color': 'lemon'})
b('esc3', SCHOOL, "And because CDs are cheap and quick to make, lots of companies want to make games for it. A CD game can be made in about a week. A cartridge takes months.",
  [c('ken', [0.25, -4.5], 'point', ['count', 'week', 'facepalm', 'months'], prop='disc')],
  cam('wide', 'board', 'in', 0, h=2.2), [['week', cam('mid', 'ken', 'in', 10)], ['months', cam('close', 'ken', 'push', 0)]], level=3,
  card={'big': '1 WEEK vs MONTHS', 'sub': 'CD vs CARTRIDGE', 'at': 'week', 'color': 'mint'})
b('esc3', NINHQ, "And Nintendo? Its next console, the Nintendo sixty-four, comes out in nineteen ninety-six. And it still uses cartridges.",
  [c('yama', [-1.0, 0.0], 'proud', ['present', 'sixty-four', 'nervous', 'cartridges'], prop='gamepad:#e03a3a')],
  cam('mid', 'yama', 'in', 15), [['sixty-four', cam('close', 'yama', 'push', 0)], ['cartridges', cam('wide', 'yama', 'orbitR', -10)]], level=3,
  card={'big': 'STILL CARTRIDGES', 'sub': 'NINTENDO 64, 1996', 'at': 'cartridges', 'color': 'slate'})
b('esc3', NINHQ, "Cartridges cost more and hold less. So some big games end up on PlayStation instead. Like the famous Final Fantasy Seven.",
  [c('yama', [-1.0, 0.0], 'sad', ['facepalm', 'PlayStation']), c('gamer', [1.2, 0.0], 'cheer', ['dance', 'Final'], prop='disc', face=-1, enter=[6, 0], enterAt='PlayStation')],
  cam('mid', ['yama', 'gamer'], 'in', 10, focus='yama'), [['PlayStation', cam('close', 'yama', 'push', 10)], ['Final', cam('close', 'gamer', 'in', -10)]], level=3)
b('esc3', NEWS, "And then comes the big number. The PlayStation becomes the first game console ever to sell over one hundred million.",
  [c('reporter', [1.6, -0.6], 'talk', ['shock', 'big', 'cheer', 'hundred'], prop='mic', face=-1), c('ken', [-1.6, -0.6], 'proud', ['cheer', 'hundred'], prop='console:#c9c9d2')],
  cam('mid', ['reporter', 'ken'], 'in', 10), [['big', cam('close', 'reporter', 'push', -10)], ['hundred', cam('close', 'ken', 'in', 10)]], level=3,
  card={'big': '100 MILLION+', 'sub': 'THE FIRST CONSOLE EVER', 'at': 'hundred', 'color': 'lemon'}, fx='flash')
b('esc3', LOT, "In the end, about one hundred and two million. That's more than one for every person in Germany. With millions left over.",
  [c('gamer', [-1.6, 0.0], 'dance', ['cheer', 'Germany'], prop='gamepad'), c('gamer2', [0.0, 0.1], 'excited', ['clap', 'Germany'], prop='disc'), c('fan', [1.6, 0.2], 'cheer', ['dance', 'millions'], prop='console:#c9c9d2', face=-1)],
  cam('wide', ['gamer', 'gamer2', 'fan'], 'crane', 0), [['Germany', cam('mid', ['gamer', 'gamer2', 'fan'], 'in', 10)], ['millions', cam('wide', ['gamer', 'gamer2', 'fan'], 'orbitR', 10)]], level=3,
  card={'big': '102 MILLION', 'sub': 'PLAYSTATIONS SOLD', 'at': 'hundred', 'color': 'mint'})

# ================= the lost prototype
b('esc3', AUCTION, "And remember the old Play Station with the space? The one Sony showed off before the breakup? Only a small number of test machines were ever made. And they vanished.",
  [c('ken', [-1.6, 0.6], 'think', ['present', 'space', 'shrug', 'vanished'], prop='console')],
  cam('wide', 'ken', 'in', 0), [['space', cam('mid', 'ken', 'orbitL', 10)], ['vanished', cam('close', 'ken', 'push', 0)]], level=3,
  card={'big': 'VANISHED', 'sub': 'THE TEST MACHINES', 'at': 'vanished', 'color': 'slate'})
b('esc3', GARAGE, "Years later, a man in America buys a pile of old stuff at an auction from a company that went bust. He pays seventy-five dollars. He has no idea what's inside.",
  [c('finder', [-1.0, -0.4], 'count', ['shrug', 'seventy-five', 'confused', 'idea'], prop='money', enter=[6, -0.4])],
  cam('wide', 'finder', 'in', 10), [['seventy-five', cam('mid', 'finder', 'orbitR', 10)], ['idea', cam('close', 'finder', 'push', 0)]], level=3,
  card={'big': '$75', 'sub': 'A BOX OF OLD STUFF', 'at': 'seventy-five', 'color': 'lemon'})
b('esc3', GARAGE, "In twenty fifteen, his family looks through the boxes in the attic. And there it is. One of the lost Nintendo Play Stations.",
  [c('finder', [-1.0, -0.4], 'think', ['shock', 'there', 'present', 'Play'], prop='console')],
  cam('mid', 'finder', 'in', -10), [['there', cam('extreme', 'finder', 'push', 0)], ['Play', cam('mid', 'finder', 'orbitL', 15)]], level=3,
  card={'big': 'FOUND IT!', 'sub': 'IN THE ATTIC', 'at': 'there', 'color': 'mint'}, fx='shake')
b('esc3', AUCTION, "In twenty twenty, it's sold at an auction. For three hundred sixty thousand dollars. A record for a piece of video game history.",
  [c('auctioneer', [2.2, 0.4], 'slam', ['point', 'sold', 'cheer', 'record'], prop='sign:SOLD!', face=-1), c('finder', [-1.6, 0.6], 'shock', ['dizzy', 'sixty', 'dance', 'record'])],
  cam('wide', ['auctioneer', 'finder'], 'in', 0), [['sold', cam('close', 'auctioneer', 'push', -10)], ['sixty', cam('close', 'finder', 'in', 10)]], level=3,
  card={'big': '$360,000', 'sub': 'FOR A $75 BOX', 'at': 'three', 'color': 'lemon'}, fx='flash')

# ================= YOU SEE
b('yousee', NINBOARD, "You see, Nintendo dumped Sony because it was scared. Scared that Sony would become too powerful in video games.",
  [c('yama', [-5.0, -3.4], 'scared', ['nervous', 'powerful'], prop='contract')],
  cam('close', 'yama', 'in', 15), [['powerful', cam('mid', 'yama', 'orbitR', 10)]])
b('yousee', SONYBOARD2, "Sony had only wanted to build a CD player for the Super Nintendo. Just an add-on. A little side project.",
  [c('ken', [-3.6, -2.6], 'shrug', ['present', 'add-on', 'idle', 'side'], prop='disc', face=-1), c('ohga', [-5.0, -3.4], 'think', ['shrug', 'side'])],
  cam('mid', ['ken', 'ohga'], 'in', 15), [['add-on', cam('close', 'ken', 'push', 0)]])
b('yousee', SONYBOARD2, "But by dumping Sony in front of everyone, Nintendo pushed Sony to build a whole console of its own. And it turned Sony into its biggest rival.",
  [c('ohga', [-5.0, -3.4], 'determined', ['proud', 'whole', 'smug', 'rival']), c('ken', [-3.6, -2.6], 'determined', ['cheer', 'whole', 'present', 'rival'], prop='console:#c9c9d2', face=-1)],
  cam('mid', ['ohga', 'ken'], 'orbitL', 10), [['whole', cam('close', 'ken', 'push', 0)], ['rival', cam('mid', ['ohga', 'ken'], 'in', 10)]],
  card={'big': 'BIGGEST RIVAL', 'sub': 'MADE BY NINTENDO', 'at': 'rival', 'color': 'berry'})
b('yousee', PARK, "And Ken Kutaragi, the engineer who almost lost his job for secretly making a chip? Today, people call him the Father of the PlayStation.",
  [c('ken', [-1.0, 0.0], 'proud', ['wave', 'almost', 'wink', 'Father'], prop='console:#c9c9d2')],
  cam('wide', 'ken', 'in', 10), [['almost', cam('mid', 'ken', 'orbitR', 10)], ['Father', cam('close', 'ken', 'push', 0)]],
  card={'big': 'FATHER OF THE PLAYSTATION', 'at': 'Father', 'color': 'mint'})

# ================= PAYOFF
b('payoff', NINHQ, "And Nintendo? Nintendo is still doing great. Mario is still everywhere.",
  [c('yama', [-1.0, 0.0], 'proud', ['clap', 'Mario'], prop='gamepad:#e03a3a')],
  cam('mid', 'yama', 'in', 10), [['Mario', cam('close', 'yama', 'push', 0)]])
b('payoff', NINHQ, "But every time someone picks up a PlayStation controller, it's because of one surprise announcement, the morning after Sony's big day.",
  [c('yama', [-1.0, 0.0], 'embarrassed', ['facepalm', 'surprise']), c('gamer', [1.2, 0.0], 'type', ['laugh', 'surprise'], prop='gamepad', face=-1, enter=[6, 0])],
  cam('mid', ['yama', 'gamer'], 'orbitL', 10, focus='gamer'), [['surprise', cam('close', 'yama', 'push', 10)]],
  card={'big': 'ONE SURPRISE', 'sub': 'CHANGED EVERYTHING', 'at': 'surprise', 'color': 'lemon'})
b('payoff', CES2, "Nintendo dumped Sony in front of the whole world. And Sony answered with a machine the whole world bought.",
  [c('lincoln', [0.0, 0.2], 'shock', ['facepalm', 'answered'], prop='sign:PHILIPS!'), c('ken', [2.0, 0.4], 'proud', ['present', 'answered', 'wink', 'bought'], prop='console:#c9c9d2', face=-1, enter=[6, 0.4])],
  cam('mid', ['lincoln', 'ken'], 'in', 15, focus='ken'), [['answered', cam('close', 'ken', 'push', -10)], ['bought', cam('wide', ['lincoln', 'ken'], 'out', 0)]],
  card={'big': 'GAME OVER', 'sub': 'FOR THE BREAKUP', 'at': 'bought', 'color': 'mint'})
b('outro', LOT, "Follow for more true stories like this.",
  [c('ken', [-1.6, 0.0], 'wave', prop='console:#c9c9d2'), c('race', [0.0, 0.1], 'wave', prop='mic'), c('yama', [1.6, 0.2], 'facepalm', face=-1)],
  cam('wide', ['ken', 'race', 'yama'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'nintendo_dumped_sony', 'long': True,
  'highlight': ['Nintendo', 'Sony', 'PlayStation', 'dumped', 'Philips', 'secretly', 'furious', 'CD', 'CDs', 'Ken', 'three', 'Ninety', 'Nine', 'million', 'Zelda', 'cartridges', 'seventy-five', 'record'],
  'caps': [['one hundred million', '100 million'], ['nineteen-eighties', '1980s'], ['nineteen ninety-one', '1991'], ['nineteen ninety-two', '1992'], ['nineteen ninety-three', '1993'],
           ['nineteen ninety-four', '1994'], ['nineteen ninety-five', '1995'], ['nineteen ninety-six', '1996'], ['nineteen ninety', '1990'], ['three hundred ninety-nine dollars', '$399'],
           ['two hundred ninety-nine dollars', '$299'], ['one hundred dollars', '$100'], ['a thousand dollars', '$1,000'], ['seventy-five dollars', '$75'],
           ['three hundred sixty thousand dollars', '$360,000'], ['one hundred and two million', '102 million'], ['two million', '2 million'], ['twenty fifteen', '2015'], ['twenty twenty', '2020'],
           ['sixty-four', '64'], ['thirty years', '30 years'], ['Two ninety-nine', '299'], ['Final Fantasy Seven', 'Final Fantasy VII']],
  'cast': CAST,
  'thumb': {'top': 'NINTENDO DUMPED SONY', 'big': 'ON STAGE', 'pill': 'SO SONY MADE THE PLAYSTATION', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'ken', 'pose': 'shock', 'prop': 'console', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
