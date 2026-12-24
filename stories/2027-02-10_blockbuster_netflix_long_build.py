# Generator for the 2027-02-10 long video (Blockbuster laughed at Netflix for $50 million), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread 4.
# python3 stories/2027-02-10_blockbuster_netflix_long_build.py <out.json>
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
def veh(id, frm, to, dur=6, typ='van', col='#2f6fd8', **kw):
    d = {'id': id, 'type': typ, 'col': col, 'from': frm, 'to': to, 'dur': dur}; d.update(kw); return d

# ---------------- locations
STORE = {'type': 'videostore', 'sign': 'BLOCKBUSTER', 'poster': ['NEW', 'RELEASES'], 'poster2': ['LATE', 'FEES'], 'props': [{'type': 'popcornBucket', 'at': [2.4, -0.4], 's': 1.6}, {'type': 'cardboardBox', 'at': [-3.4, -0.8]}]}
STORE2 = {'type': 'videostore', 'sign': 'BLOCKBUSTER', 'poster': ['RETURN', 'BY 6 PM'], 'poster2': ['$1 PER', 'DAY LATE'], 'props': [{'type': 'popcornBucket', 'at': [2.4, -0.4], 's': 1.6}]}
STORE3 = {'type': 'videostore', 'sign': 'BLOCKBUSTER', 'poster': ['MOVIE', 'NIGHT!'], 'poster2': ['NEW', 'RELEASES'], 'props': [{'type': 'popcornBucket', 'at': [2.4, -0.4], 's': 1.6}]}
START = {'type': 'startup', 'sign': 'NETFLIX', 'board': 'IDEAS: ???', 'props': [{'type': 'laptop3d', 'at': [-3.2, -1.6]}, {'type': 'cardboardBox', 'at': [3.2, -1.4]}]}
START2 = {'type': 'startup', 'sign': 'NETFLIX', 'board': 'DVD BY MAIL', 'props': [{'type': 'cardboardBox', 'at': [3.2, -1.4]}, {'type': 'cardboardBox', 'at': [3.6, -1.9], 's': 1.2}, {'type': 'laptop3d', 'at': [-3.2, -1.6]}]}
START3 = {'type': 'startup', 'sign': 'NETFLIX', 'board': '1 MILLION!', 'props': [{'type': 'balloons', 'at': [-3.4, -1.6]}, {'type': 'giftBox', 'at': [3.2, -1.6]}]}
START4 = {'type': 'startup', 'sign': 'NETFLIX', 'board': 'STREAMING!', 'props': [{'type': 'laptop3d', 'at': [-3.2, -1.6]}, {'type': 'serverRack', 'at': [3.4, -3.0]}]}
HOME = {'type': 'living', 'tv': False, 'wall': '#e8dcc0', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'grandClock', 'at': [3.4, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}, {'type': 'armchair', 'at': [-5.6, -5.4]}]}
HOME2 = {'type': 'living', 'screen': 'NOW PLAYING'}
STREET = {'type': 'town', 'sign': 'POST OFFICE', 'props': [{'type': 'mailbox', 'at': [3.2, -1.0]}, {'type': 'mailbox', 'at': [-3.6, -1.2]}]}
STREET2 = {'type': 'town', 'sign': 'BLOCKBUSTER', 'closed': True, 'golden': True}
TOWNOR = {'type': 'town', 'sign': 'BLOCKBUSTER', 'golden': True, 'props': [{'type': 'streetSign', 'at': [3.4, -1.0]}, {'type': 'busStop', 'at': [-3.6, -1.2]}]}
AIR = {'type': 'airport', 'dest': 'DALLAS'}
BOARD = {'type': 'boardroom', 'sign': 'BLOCKBUSTER', 'screen': '9,000 STORES'}
BOARD2 = {'type': 'boardroom', 'sign': 'BLOCKBUSTER', 'screen': 'ONLINE?\nNO, THANKS'}
BOARD3 = {'type': 'boardroom', 'sign': 'BLOCKBUSTER', 'screen': 'NO MORE\nLATE FEES'}
BOARD4 = {'type': 'boardroom', 'sign': 'BLOCKBUSTER', 'screen': 'DEBT:\n$1 BILLION'}
NEWS = {'type': 'newsroom', 'screen': 'NETFLIX\nGOES PUBLIC', 'sign': 'MONEY NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'BLOCKBUSTER\nFILES FOR\nBANKRUPTCY', 'sign': 'MONEY NEWS'}
HQ = {'type': 'hq', 'sign': 'NETFLIX'}
HQ2 = {'type': 'hq', 'sign': 'DISH'}
LOT = {'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'popcornBucket', 'at': [2.8, -1.4], 's': 1.6}]}

CAST = {
 'reed': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#5a4030', 'hairStyle': 'swoop', 'shirt': '#e50914', 'glasses': True, 'beard': False, 'mustache': False, 'tie': None, 'earrings': False, 'lashes': False},
 'marc': {'preset': 'coder1', 'skin': '#e8b894', 'hair': '#3a2a1c', 'hairStyle': 'curly', 'shirt': '#3a3356', 'glasses': False, 'beard': True, 'earrings': False, 'lashes': False},
 'antioco': {'preset': 'ceo1', 'skin': '#d9a37e', 'hair': '#2a1d12', 'hairStyle': 'slick', 'jacket': '#1f4fb8', 'tie': '#ffd23f', 'mustache': True, 'beard': False, 'build': 'round', 'earrings': False, 'lashes': False},
 'stead': {'preset': 'lawyer1', 'skin': '#f0c8a8', 'hair': '#9a9aa6', 'hairStyle': 'bald', 'jacket': '#4a4a58', 'tie': '#1d1d24', 'glasses': True},
 'clerk': {'preset': 'clerk1', 'skin': '#f5d0b0', 'hair': '#6b4630', 'hairStyle': 'ponytail', 'shirt': '#1f4fb8', 'vest': '#ffd23f', 'earrings': False},
 'dad': {'preset': 'teacher1', 'skin': '#e8b894', 'hair': '#4a3320', 'hairStyle': 'swoop', 'shirt': '#2fd6a3', 'beard': False, 'glasses': False},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#6b4de6'},
 'icahn': {'preset': 'banker2', 'skin': '#f2c4a0', 'hair': '#c8c8d2', 'hairStyle': 'slick', 'jacket': '#2a2a34', 'tie': '#c8352b', 'beard': False, 'mustache': False, 'earrings': False, 'lashes': False},
 'keyes': {'preset': 'ceo2', 'skin': '#d9a37e', 'hair': '#3a2a1c', 'hairStyle': 'spiky', 'jacket': '#3a3356', 'tie': '#2fd6a3', 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'carrier': {'preset': 'mail1', 'skin': '#8a5a3a', 'shirt': '#3b8de6'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'manager': {'preset': 'clerk2', 'skin': '#f5d0b0', 'shirt': '#1f4fb8', 'vest': '#ffd23f'},
 'tourist': {'preset': 'tourist1', 'skin': '#d9a37e'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}
TAPE, DISC, ENV = 'tape', 'disc', 'envelope:#e50914'

# ================= HOOK
b('hook', START, "Netflix was once for sale. Price: fifty million dollars.",
  [c('reed', [-1.0, -0.4], 'present', ['pitch', 'sale', 'cheer', 'Price'], prop=DISC), c('marc', [1.4, -0.4], 'excited', ['point', 'Price'], prop=ENV, face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10), [['Price', cam('close', 'reed', 'push', 0)]],
  card={'big': '$50 MILLION', 'sub': 'NETFLIX FOR SALE', 'at': 0, 'color': 'lemon'}, fx='shake')
b('hook', BOARD, "The biggest video store on Earth heard the offer. And its boss almost laughed out loud.",
  [c('antioco', [-5.0, -3.4], 'cross', ['laugh', 'almost', 'smug', 'loud'], prop='money'), c('reed', [-3.4, -2.6], 'nervous', ['sad', 'laugh'], prop=DISC, face=-1, enter=[0, -0.8])],
  cam('mid', ['antioco', 'reed'], 'orbitR', 15, focus='antioco'), [['laugh', cam('close', 'antioco', 'push', 10)], ['loud', cam('close', 'reed', 'in', -10)]],
  card={'big': 'NO. HA HA.', 'sub': 'BLOCKBUSTER SAID', 'at': 'laughed', 'color': 'berry'})
b('hook', STREET2, "Today, that video store has one shop left. And Netflix is worth hundreds of billions. Let's see how this happened.",
  [c('manager', [-1.2, 0.2], 'sad', ['shrug', 'one', 'point', 'billions', 'think', 'happened'], prop='sign:CLOSED'), c('reed', [1.4, 0.2], 'proud', ['cheer', 'billions'], prop=DISC, face=-1, enter=[6, 0.2])],
  cam('wide', ['manager', 'reed'], 'crane', 10), [['billions', cam('mid', ['manager', 'reed'], 'in', 10)], ['happened', cam('close', 'manager', 'push', 0)]],
  card={'big': '1 STORE LEFT', 'sub': 'VS HUNDREDS OF BILLIONS', 'at': 'one', 'color': 'sky'})

# ================= SETUP: Blockbuster, king of movie night
b('setup', STORE, "Let's go back to the nineteen nineties. Back then, a movie night didn't start with a click. It started with a walk to the video store.",
  [c('dad', [-1.2, -0.4], 'wave', ['point', 'click', 'present', 'walk', 'idle', 'store'], prop=TAPE, enter=[-6, -0.4]), c('kid', [0.8, -0.4], 'excited', ['cheer', 'store'], face=-1, enter=[6, -0.4]), c('kid2', [2.0, 0.0], 'excited', ['dance', 'store'], face=-1, enter=[6, 0.0])],
  cam('wide', ['dad', 'kid', 'kid2'], 'in', 10), [['click', cam('mid', ['dad', 'kid'], 'in', 10)], ['walk', cam('wide', ['dad', 'kid', 'kid2'], 'truckL', 10)]],
  card={'big': 'THE 1990s', 'sub': 'MOVIE NIGHT = A WALK', 'at': 'nineteen', 'color': 'lemon'})
b('setup', STORE, "The biggest one was called Blockbuster. Yellow and blue sign. Shelves full of movies. And a smell of fresh popcorn everywhere.",
  [c('clerk', [-1.2, -0.4], 'present', ['wave', 'Blockbuster', 'point', 'shelves', 'cheer', 'popcorn'], prop='popcorn'), c('kid', [0.8, -0.4], 'cheer', ['dance', 'popcorn'], prop=TAPE, face=-1)],
  cam('mid', ['clerk', 'kid'], 'orbitR', 10, focus='clerk'), [['shelves', cam('wide', ['clerk', 'kid'], 'out', 10)], ['popcorn', cam('close', 'clerk', 'push', 0)]],
  card={'big': 'BLOCKBUSTER', 'sub': 'KING OF MOVIE NIGHT', 'at': 'Blockbuster', 'color': 'sky'})
b('setup', STORE, "Back then, movies came on big plastic tapes. You took one home, put it in a machine, and pressed play. And then you had to bring it back.",
  [c('dad', [-1.2, -0.4], 'present', ['point', 'tapes', 'think', 'machine', 'cheer', 'play'], prop=TAPE), c('kid2', [1.0, -0.4], 'excited', ['clap', 'play'], prop=TAPE, face=-1)],
  cam('mid', ['dad', 'kid2'], 'in', 10, focus='dad'), [['tapes', cam('close', 'dad', 'push', 10)], ['back', cam('mid', ['dad', 'kid2'], 'out', 0)]],
  card={'big': 'BIG TAPES', 'sub': 'PRESS PLAY, THEN RETURN', 'at': 'tapes', 'color': 'mint'})
b('setup', STORE3, "And here's the part kids today find hilarious. Before you returned the tape, you had to rewind it. By hand. With a machine that whirred like a tiny jet.",
  [c('clerk', [-1.2, -0.4], 'point', ['present', 'rewind', 'laugh', 'machine', 'cheer', 'jet'], prop=TAPE), c('kid2', [1.0, -0.4], 'confused', ['think', 'hilarious', 'laugh', 'jet'], prop=TAPE, face=-1)],
  cam('mid', ['clerk', 'kid2'], 'orbitR', 10, focus='clerk'), [['rewind', cam('close', 'clerk', 'push', 10)], ['jet', cam('close', 'kid2', 'in', -10)]],
  card={'big': 'BE KIND, REWIND', 'at': 'rewind', 'color': 'lemon'})
b('setup', STORE3, "On Friday night, the store was packed. Everybody wanted the same new movie. And the clerk kept saying the same sentence: sorry, every copy is rented out.",
  [c('clerk', [-1.2, -0.4], 'shrug', ['point', 'packed', 'wave', 'sentence', 'sad', 'rented'], prop='sign:ALL RENTED'), c('dad', [1.0, -0.4], 'angry', ['shock', 'sentence', 'facepalm', 'rented'], prop=TAPE, face=-1), c('kid', [2.2, 0.0], 'sad', ['cry', 'rented'], face=-1)],
  cam('wide', ['clerk', 'dad', 'kid'], 'in', 10), [['packed', cam('mid', ['clerk', 'dad'], 'in', 10)], ['rented', cam('close', 'dad', 'push', -10)]],
  card={'big': 'SOLD OUT!', 'sub': 'ALL COPIES RENTED', 'at': 'rented', 'color': 'berry'})
b('setup', BOARD, "Blockbuster opened its first store in nineteen eighty-five. By two thousand four, it had about nine thousand stores. Nine thousand! That's a Blockbuster almost everywhere you looked.",
  [c('antioco', [-5.0, -3.4], 'proud', ['cheer', 'nine', 'point', 'everywhere'], prop='money'), c('stead', [-3.6, -2.6], 'clap', ['cheer', 'everywhere'], face=-1, enter=[0, -0.8])],
  cam('mid', ['antioco', 'stead'], 'in', 15, focus='antioco'), [['nine', cam('close', 'antioco', 'push', 10)], ['everywhere', cam('wide', ['antioco', 'stead'], 'out', 10)]],
  card={'big': '9,000 STORES', 'at': 'nine', 'color': 'sky'})
b('setup', STORE2, "But there was a catch. Bring the movie back late, and you paid a late fee. One dollar for every day. Nobody liked that part.",
  [c('clerk', [-1.2, -0.4], 'point', ['cross', 'catch', 'angry', 'late', 'present', 'dollar'], prop='sign:LATE FEE'), c('dad', [1.0, -0.4], 'shock', ['sad', 'dollar', 'facepalm', 'liked'], prop=TAPE, face=-1)],
  cam('mid', ['clerk', 'dad'], 'in', 10, focus='dad'), [['late', cam('close', 'clerk', 'push', 10)], ['dollar', cam('close', 'dad', 'in', -10)]],
  card={'big': '$1 A DAY', 'sub': 'LATE FEE', 'at': 'dollar', 'color': 'berry'})
b('setup', HOME, "Every parent knew the panic. It's Sunday night. The movie is still lost under the couch. And the fee keeps growing.",
  [c('dad', [-1.2, -2.6], 'scared', ['nervous', 'panic', 'shock', 'couch', 'facepalm', 'growing'], prop=TAPE), c('kid', [1.0, -2.8], 'confused', ['think', 'lost', 'shrug', 'growing'], face=-1)],
  cam('mid', ['dad', 'kid'], 'in', -25, focus='dad'), [['panic', cam('close', 'dad', 'push', -25)], ['growing', cam('mid', ['dad', 'kid'], 'out', -25)]],
  card={'big': 'LOST TAPE!', 'sub': 'FEE KEEPS GROWING', 'at': 'lost', 'color': 'berry'})
b('setup', STORE2, "Those dollars piled up. In the year two thousand, Blockbuster collected about eight hundred million dollars in late fees. Just for being late.",
  [c('clerk', [-1.2, -0.4], 'count', ['laugh', 'piled', 'cheer', 'eight', 'smug', 'late'], prop='money'), c('kid', [1.0, -0.4], 'scared', ['shock', 'eight'], prop=TAPE, face=-1)],
  cam('mid', ['clerk', 'kid'], 'orbitL', 10, focus='clerk'), [['eight', cam('close', 'clerk', 'push', 0)], ['late', cam('mid', ['clerk', 'kid'], 'out', 0)]],
  card={'big': '$800 MILLION', 'sub': 'IN LATE FEES (2000)', 'at': 'eight', 'color': 'lemon'}, fx='shake')

# ================= SETUP: Netflix is born
b('setup', START, "Meanwhile, in California, two friends were starting a company. Reed Hastings and Marc Randolph. It was nineteen ninety-seven.",
  [c('reed', [-1.0, -0.4], 'wave', ['point', 'Reed', 'idle', 'Marc'], prop='laptop', enter=[-6, -0.4]), c('marc', [1.4, -0.4], 'wave', ['cheer', 'Marc'], face=-1, enter=[6, -0.4])],
  cam('wide', ['reed', 'marc'], 'in', 10), [['Reed', cam('close', 'reed', 'push', 10)], ['Marc', cam('close', 'marc', 'in', -10)]],
  card={'big': '1997', 'sub': 'TWO FRIENDS, ONE IDEA', 'at': 'nineteen', 'color': 'mint'})
b('setup', HOME, "You may have heard the famous story. Reed rented the movie Apollo thirteen, forgot to return it, and got a forty dollar late fee. And that's why he started Netflix.",
  [c('reed', [-1.2, -2.6], 'angry', ['facepalm', 'forgot', 'shock', 'forty', 'pitch', 'Netflix'], prop=TAPE, enter=[-6, -2.6]), c('dad', [1.0, -2.8], 'laugh', ['dance', 'forty'], face=-1)],
  cam('mid', ['reed', 'dad'], 'in', -25, focus='reed'), [['forgot', cam('close', 'reed', 'push', -25)], ['forty', cam('mid', ['reed', 'dad'], 'out', -25)]],
  card={'big': '$40 LATE FEE?', 'sub': 'APOLLO 13', 'at': 'forty', 'color': 'berry'})
b('setup', START, "Great story. There's just one problem. Marc says it isn't the whole truth. He calls it a convenient fiction.",
  [c('marc', [-1.0, -0.4], 'cross', ['shake', 'isn', 'smug', 'convenient'], prop=ENV), c('reed', [1.4, -0.4], 'confused', ['think', 'convenient'], face=-1)],
  cam('mid', ['marc', 'reed'], 'orbitR', 10, focus='marc'), [['convenient', cam('close', 'marc', 'push', 10)], ['fiction', cam('close', 'reed', 'in', -10)]],
  card={'big': 'JUST A STORY?', 'sub': '"A CONVENIENT FICTION"', 'at': 'convenient', 'color': 'lemon'})
b('setup', START, "Reed says he really did get a fee once, and he remembers being embarrassed about it. But he also says there was no single big aha moment.",
  [c('reed', [-1.0, -0.4], 'embarrassed', ['facepalm', 'fee', 'shrug', 'single', 'wink', 'aha'], prop=TAPE), c('marc', [1.4, -0.4], 'laugh', ['dance', 'embarrassed', 'clap', 'aha'], face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10, focus='reed'), [['embarrassed', cam('close', 'reed', 'push', 10)], ['aha', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': 'NO AHA MOMENT', 'at': 'aha', 'color': 'sky'})
b('setup', START, "The truth is simpler. They wanted to build the Amazon of something. They just didn't know what yet. Books? Shoes? Dog food?",
  [c('reed', [-1.0, -0.4], 'think', ['point', 'Amazon', 'shrug', 'yet', 'excited', 'Dog'], prop='laptop'), c('marc', [1.4, -0.4], 'excited', ['wave', 'Books', 'laugh', 'Dog'], face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10), [['Amazon', cam('close', 'reed', 'push', 10)], ['Dog', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': 'AMAZON OF...?', 'sub': 'OF WHAT?', 'at': 'Amazon', 'color': 'sky'})
b('setup', START, "On long drives to work, the two friends tossed ideas back and forth. Books? Shoes? Dog food? Pretty soon, the car was full of ideas and the tank was full of coffee.",
  [c('reed', [-1.0, -0.4], 'think', ['point', 'drives', 'excited', 'Books', 'laugh', 'coffee'], prop='coffee'), c('marc', [1.4, -0.4], 'excited', ['wave', 'Dog', 'cheer', 'coffee'], face=-1, prop='coffee')],
  cam('mid', ['reed', 'marc'], 'orbitL', 10), [['drives', cam('close', 'reed', 'push', 10)], ['coffee', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': 'IDEA STORM', 'sub': 'ON LONG DRIVES', 'at': 'drives', 'color': 'mint'})
b('setup', START2, "They picked movies on DVD. A DVD is a shiny disc, small and tough enough to mail. But there was one more problem. Nobody had a DVD to test with yet.",
  [c('reed', [-1.0, -0.4], 'present', ['cheer', 'shiny', 'point', 'mail', 'shrug', 'test'], prop=DISC), c('marc', [1.4, -0.4], 'confused', ['think', 'Nobody', 'shrug', 'test'], face=-1)],
  cam('mid', ['reed', 'marc'], 'orbitL', 10, focus='reed'), [['shiny', cam('close', 'reed', 'push', 10)], ['test', cam('close', 'marc', 'in', -10)]],
  card={'big': 'A SHINY DISC', 'sub': 'TOUGH ENOUGH TO MAIL?', 'at': 'shiny', 'color': 'mint'})
b('setup', STREET, "So Marc says they mailed a music CD instead. Just a few blocks. If the CD survived the trip, the idea could work.",
  [c('marc', [-1.4, 0.2], 'present', ['wave', 'mailed', 'point', 'blocks', 'think', 'survived'], prop='disc', enter=[-6, 0.2]), c('carrier', [1.2, 0.2], 'wave', ['present', 'blocks', 'point', 'survived'], prop=ENV, face=-1, enter=[6, 0.2])],
  cam('wide', ['marc', 'carrier'], 'truckR', 10), [['mailed', cam('mid', ['marc', 'carrier'], 'in', 10)], ['survived', cam('close', 'marc', 'push', 0)]],
  card={'big': 'THE CD TEST', 'sub': 'MAILED A FEW BLOCKS', 'at': 'music', 'color': 'lemon'})
b('setup', STREET, "A day later, the CD arrived in one piece. The post office had passed the test. Netflix could go ahead.",
  [c('reed', [-1.0, 0.2], 'cheer', ['present', 'arrived', 'dance', 'passed', 'clap', 'ahead'], prop='disc'), c('marc', [1.4, 0.2], 'excited', ['clap', 'piece', 'cheer', 'ahead'], prop=ENV, face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10), [['arrived', cam('close', 'reed', 'push', 10)], ['ahead', cam('wide', ['reed', 'marc'], 'crane', 10)]],
  card={'big': 'IT SURVIVED!', 'at': 'piece', 'color': 'mint'})
b('setup', START2, "In April nineteen ninety-eight, the Netflix website opened. You picked a movie online. A disc came to your mailbox in a red envelope. You watched it, and mailed it back.",
  [c('marc', [-1.0, -0.4], 'type', ['present', 'April', 'point', 'online', 'present', 'envelope', 'wave', 'back'], prop='laptop'), c('carrier', [1.4, -0.4], 'wave', ['present', 'envelope', 'cheer', 'back'], prop=ENV, face=-1, enter=[6, -0.4])],
  cam('mid', ['marc', 'carrier'], 'in', 10, focus='marc'), [['online', cam('close', 'marc', 'push', 10)], ['envelope', cam('close', 'carrier', 'in', -10)], ['back', cam('wide', ['marc', 'carrier'], 'out', 10)]],
  card={'big': 'APRIL 1998', 'sub': 'NETFLIX.COM OPENS', 'at': 'April', 'color': 'berry'})
b('setup', START2, "A disc is lighter than a tape, so mailing it costs less. And the flat little envelope fits in any mailbox. It was a simple, smart match.",
  [c('marc', [-1.0, -0.4], 'present', ['point', 'lighter', 'wave', 'envelope', 'clap', 'smart'], prop=DISC), c('reed', [1.4, -0.4], 'proud', ['cheer', 'smart'], prop=ENV, face=-1)],
  cam('mid', ['marc', 'reed'], 'in', 10, focus='marc'), [['lighter', cam('close', 'marc', 'push', 10)], ['smart', cam('wide', ['marc', 'reed'], 'crane', 10)]],
  card={'big': 'LIGHT + FLAT', 'sub': 'EASY TO MAIL', 'at': 'lighter', 'color': 'lemon'})
b('setup', HOME, "And here's the clever part. No due date. No late fees. Ever. In nineteen ninety-nine, Netflix added a monthly plan, so you could keep your movies as long as you liked.",
  [c('dad', [-1.0, -2.6], 'cheer', ['present', 'clever', 'dance', 'monthly', 'proud', 'liked'], prop=ENV), c('kid', [1.0, -2.8], 'excited', ['clap', 'late', 'cheer', 'liked'], prop=DISC, face=-1)],
  cam('mid', ['dad', 'kid'], 'in', -25, focus='dad'), [['late', cam('close', 'dad', 'push', -25)], ['monthly', cam('mid', ['dad', 'kid'], 'out', -25)]],
  card={'big': 'NO LATE FEES', 'sub': 'NO DUE DATES', 'at': 'late', 'color': 'mint'})

b('setup', HOME, "You made a list of movies you wanted. When you mailed one back, the next movie on your list came to your door. There was always another one on the way.",
  [c('kid', [-1.0, -2.8], 'excited', ['present', 'list', 'point', 'back', 'cheer', 'way'], prop='paper'), c('dad', [1.0, -2.6], 'wave', ['clap', 'door', 'dance', 'way'], prop=ENV, face=-1, enter=[5, -2.6])],
  cam('mid', ['kid', 'dad'], 'in', -25, focus='kid'), [['list', cam('close', 'kid', 'push', -25)], ['way', cam('wide', ['kid', 'dad'], 'out', -25)]],
  card={'big': 'YOUR LIST', 'sub': 'NEXT MOVIE ON ITS WAY', 'at': 'list', 'color': 'mint'})

# ================= MOCK: Dallas
b('mock', START, "But in two thousand, Netflix was running out of money. The dot-com bubble had burst. That means lots of internet companies suddenly failed.",
  [c('reed', [-1.0, -0.4], 'nervous', ['sad', 'money', 'shrug', 'failed'], prop='money'), c('marc', [1.4, -0.4], 'sad', ['facepalm', 'burst', 'shock', 'failed'], face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10, focus='reed'), [['money', cam('close', 'reed', 'push', 10)], ['burst', cam('close', 'marc', 'in', -10)]],
  card={'big': 'RUNNING OUT', 'sub': 'OF MONEY', 'at': 'money', 'color': 'berry'})
b('mock', START, "So Reed and Marc had a wild idea. Sell Netflix to Blockbuster. Let Blockbuster run the stores, and Netflix would run the online part.",
  [c('reed', [-1.0, -0.4], 'pitch', ['point', 'wild', 'present', 'stores', 'type', 'online'], prop=DISC), c('marc', [1.4, -0.4], 'excited', ['cheer', 'Sell', 'think', 'online'], face=-1)],
  cam('mid', ['reed', 'marc'], 'orbitR', 10, focus='reed'), [['wild', cam('close', 'reed', 'push', 10)], ['online', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': 'THE PLAN', 'sub': 'SELL TO BLOCKBUSTER', 'at': 'Sell', 'color': 'sky'})
b('mock', START, "Think about how lopsided this was. On one side: a mighty company with thousands of stores. On the other: two friends, one website, and a stack of red envelopes. Still, they packed their bags.",
  [c('reed', [-1.0, -0.4], 'present', ['point', 'lopsided', 'pitch', 'friends', 'cheer', 'bags'], prop='briefcase'), c('marc', [1.4, -0.4], 'nervous', ['think', 'website', 'wave', 'bags'], prop=ENV, face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10, focus='reed'), [['lopsided', cam('close', 'reed', 'push', 10)], ['bags', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': 'STORES vs ENVELOPES', 'at': 'lopsided', 'color': 'slate'})
b('mock', AIR, "They flew to Dallas, Texas, where Blockbuster has its headquarters. Marc says it was a very early flight, on a private plane. Which cost money they couldn't really spare.",
  [c('reed', [-1.4, -0.2], 'run', ['wave', 'flew', 'present', 'early', 'shrug', 'spare'], prop='briefcase', enter=[-7, -0.2]), c('marc', [1.0, -0.2], 'run', ['wave', 'Dallas', 'nervous', 'spare'], prop=DISC, face=-1, enter=[-8, -0.2])],
  cam('wide', ['reed', 'marc'], 'truckR', 10), [['Dallas', cam('mid', ['reed', 'marc'], 'in', 10)], ['spare', cam('close', 'marc', 'push', -10)]],
  card={'big': 'DALLAS, TEXAS', 'sub': 'EARLY MORNING FLIGHT', 'at': 'Dallas', 'color': 'sky'})
b('mock', BOARD, "In the meeting room waited Blockbuster's boss, John Antioco, and his adviser. Reed made his pitch. Netflix online. Blockbuster stores. One big happy team.",
  [c('antioco', [-5.0, -3.4], 'cross', ['talk', 'boss', 'smug', 'happy'], prop='money'), c('stead', [-3.6, -2.6], 'think', ['cross', 'adviser', 'smug', 'happy'], face=-1), c('reed', [-1.8, -2.0], 'pitch', ['present', 'pitch', 'point', 'online', 'cheer', 'team'], prop=DISC, face=-1, enter=[4, -2.0])],
  cam('mid', ['antioco', 'stead', 'reed'], 'in', 15, focus='reed'), [['pitch', cam('close', 'reed', 'push', -10)], ['team', cam('wide', ['antioco', 'stead', 'reed'], 'out', 10)]],
  card={'big': 'THE PITCH', 'sub': 'NETFLIX + BLOCKBUSTER', 'at': 'pitch', 'color': 'lemon'})
b('mock', BOARD, "Then the adviser asked the big question. How much would this cost? And Reed answered: fifty million dollars.",
  [c('stead', [-3.6, -2.6], 'point', ['cross', 'question', 'shrug', 'cost'], face=-1), c('reed', [-1.8, -2.0], 'present', ['pitch', 'answered', 'cheer', 'fifty'], prop=DISC, face=-1), c('antioco', [-5.0, -3.4], 'cross', ['think', 'fifty'], prop='money')],
  cam('mid', ['stead', 'reed'], 'in', 10, focus='reed'), [['answered', cam('close', 'reed', 'push', -10)], ['fifty', cam('close', 'antioco', 'in', 10)]],
  card={'big': '$50 MILLION', 'sub': 'THE PRICE OF NETFLIX', 'at': 'fifty', 'color': 'lemon'}, fx='shake')
b('mock', BOARD2, "Blockbuster's adviser, Ed Stead, had his own view. Marc remembers him saying that online businesses just weren't sustainable. In other words: they won't last.",
  [c('stead', [-3.6, -2.6], 'cross', ['point', 'adviser', 'smug', 'sustainable', 'shrug', 'last'], face=-1), c('antioco', [-5.0, -3.4], 'smug', ['laugh', 'last'], prop='money'), c('reed', [-1.8, -2.0], 'nervous', ['sad', 'last'], prop=DISC, face=-1)],
  cam('mid', ['stead', 'antioco', 'reed'], 'in', 15, focus='stead'), [['sustainable', cam('close', 'stead', 'push', 10)], ['last', cam('close', 'reed', 'in', -10)]],
  card={'big': '"WON\'T LAST"', 'sub': 'ONLINE BUSINESSES', 'at': 'sustainable', 'color': 'slate'})
b('mock', BOARD2, "Antioco wasn't impressed. He thought the dot-com craze was overblown. He saw Netflix as a small niche business. And Marc says he saw the boss trying very hard not to laugh.",
  [c('antioco', [-5.0, -3.4], 'laugh', ['cross', 'impressed', 'smug', 'niche', 'laugh', 'laugh'], prop='money'), c('stead', [-3.6, -2.6], 'laugh', ['cross', 'niche', 'clap', 'laugh'], face=-1), c('reed', [-1.8, -2.0], 'sad', ['shock', 'laugh'], prop=DISC, face=-1)],
  cam('mid', ['antioco', 'stead'], 'orbitR', 15, focus='antioco'), [['niche', cam('close', 'antioco', 'push', 10)], ['laugh', cam('close', 'reed', 'in', -10)]],
  card={'big': 'A SMALL NICHE', 'sub': '"JUST A DOT-COM"', 'at': 'niche', 'color': 'berry'})
b('mock', BOARD2, "Years later, Marc put it even more simply. They were laughed out of the room. Fifty million dollars. For a company that is worth far, far more today.",
  [c('antioco', [-5.0, -3.4], 'laugh', ['smug', 'laughed', 'cross', 'far'], prop='money'), c('reed', [-1.8, -2.0], 'facepalm', ['sad', 'far'], prop=DISC, face=-1), c('marc', [-0.4, -1.4], 'shrug', ['cross', 'far'], face=-1, enter=[4, -1.4])],
  cam('mid', ['antioco', 'reed', 'marc'], 'in', 20, focus='antioco'), [['laughed', cam('close', 'antioco', 'push', 10)], ['far', cam('wide', ['antioco', 'reed', 'marc'], 'out', 10)]],
  card={'big': 'LAUGHED OUT', 'sub': 'OF THE ROOM', 'at': 'laughed', 'color': 'berry'}, fx='shake')
b('mock', AIR, "On the flight home, Marc said it out loud. Blockbuster doesn't want us. So we'll have to beat them ourselves.",
  [c('marc', [-1.4, -0.2], 'determined', ['point', 'loud', 'cross', 'beat'], prop=DISC), c('reed', [1.0, -0.2], 'proud', ['think', 'Blockbuster', 'cheer', 'beat'], prop=ENV, face=-1)],
  cam('mid', ['marc', 'reed'], 'in', 10, focus='marc'), [['loud', cam('close', 'marc', 'push', 10)], ['beat', cam('close', 'reed', 'in', -10)]],
  card={'big': 'WE\'LL BEAT THEM', 'at': 'beat', 'color': 'mint'})
b('mock', START, "Back at the office, nobody felt like a winner. Reed and Marc had spent their last money on a flight to be laughed at. Now they had to get back to work.",
  [c('reed', [-1.0, -0.4], 'sad', ['shrug', 'winner', 'facepalm', 'laughed', 'determined', 'work'], prop=DISC, enter=[-6, -0.4]), c('marc', [1.4, -0.4], 'nervous', ['think', 'flight', 'type', 'work'], prop='laptop', face=-1, enter=[6, -0.4])],
  cam('mid', ['reed', 'marc'], 'in', 10), [['winner', cam('close', 'reed', 'push', 10)], ['work', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': 'BACK TO WORK', 'at': 'work', 'color': 'slate'})
b('mock', START, "And honestly, it looked like a mismatch. Reed said that Blockbuster was about a hundred times bigger than Netflix. He called it a big gorilla. A giant against an ant.",
  [c('reed', [-1.0, -0.4], 'present', ['shrug', 'mismatch', 'point', 'hundred', 'wink', 'ant'], prop=DISC), c('marc', [1.4, -0.4], 'laugh', ['dance', 'ant'], face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10), [['hundred', cam('close', 'reed', 'push', 10)], ['ant', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': '100x BIGGER', 'sub': 'GIANT VS ANT', 'at': 'hundred', 'color': 'slate'})

# ================= ESC 1: Netflix keeps going
b('esc1', START3, "But Netflix kept going. Disc after disc. Envelope after envelope. Within three years of that meeting, it had one million subscribers.",
  [c('marc', [-1.0, -0.4], 'present', ['cheer', 'Disc', 'clap', 'Envelope', 'dance', 'million'], prop=ENV), c('reed', [1.4, -0.4], 'excited', ['dance', 'million'], prop=DISC, face=-1)],
  cam('mid', ['marc', 'reed'], 'in', 10), [['Envelope', cam('close', 'marc', 'push', 10)], ['million', cam('wide', ['marc', 'reed'], 'crane', 10)]],
  card={'big': '1 MILLION', 'sub': 'SUBSCRIBERS', 'at': 'million', 'color': 'mint'}, level=1)
b('esc1', STREET, "Mail carriers across the country carried red envelopes. Thousands of movies, riding along in the mailbag, every single day.",
  [c('carrier', [-1.4, 0.2], 'wave', ['present', 'carried', 'point', 'riding', 'cheer', 'day'], prop=ENV, enter=[-6, 0.2]), c('kid', [1.0, 0.2], 'excited', ['clap', 'day'], prop=ENV, face=-1, enter=[6, 0.2])],
  cam('wide', ['carrier', 'kid'], 'truckL', 10), [['carried', cam('mid', ['carrier', 'kid'], 'in', 10)], ['riding', cam('close', 'carrier', 'push', 0)]],
  vehicles=[veh('mailvan', [-30, 4.0], [30, 4.0], 7, 'van', '#3b8de6', cruise=True)], card={'big': 'RED ENVELOPES', 'at': 'red', 'color': 'berry'}, level=1)
b('esc1', STORE3, "Meanwhile, Blockbuster's stores were still full on Friday nights. So its bosses felt safe. Why change something that works? That's what they thought.",
  [c('clerk', [-1.2, -0.4], 'proud', ['wave', 'full', 'cross', 'safe', 'smug', 'works'], prop='popcorn'), c('dad', [1.0, -0.4], 'wave', ['cheer', 'works'], prop=TAPE, face=-1)],
  cam('mid', ['clerk', 'dad'], 'orbitR', 10, focus='clerk'), [['safe', cam('close', 'clerk', 'push', 10)], ['works', cam('wide', ['clerk', 'dad'], 'out', 10)]],
  card={'big': 'FEELING SAFE', 'at': 'safe', 'color': 'lemon'}, level=1)
b('esc1', HOME2, "Every month, more families signed up for Netflix. And every month, a few less families walked into a video store. Hardly anyone at Blockbuster noticed.",
  [c('dad', [-0.6, -2.8], 'cheer', ['dance', 'signed', 'wave', 'walked', 'shrug', 'noticed'], prop=ENV), c('kid', [0.7, -3.6], 'excited', ['clap', 'noticed'], prop='popcorn', face=-1)],
  cam('mid', ['dad', 'kid'], 'in', -30, focus='dad'), [['signed', cam('close', 'dad', 'push', -30)], ['noticed', cam('mid', ['dad', 'kid'], 'out', -30)]],
  card={'big': '+ MORE EVERY MONTH', 'at': 'signed', 'color': 'mint'}, level=1)
b('esc1', NEWS, "In two thousand two, Netflix went public. That means anyone could now buy a tiny piece of the company. Blockbuster's boss still called it a tiny dot-com that would fade away.",
  [c('anchor', [-1.6, -0.6], 'talk', ['present', 'public', 'point', 'piece', 'laugh', 'fade'], prop='mic'), c('antioco', [1.6, -0.6], 'cross', ['laugh', 'tiny', 'smug', 'fade'], prop='money', face=-1)],
  cam('mid', ['anchor', 'antioco'], 'in', 10, focus='anchor'), [['piece', cam('close', 'anchor', 'push', 10)], ['tiny', cam('close', 'antioco', 'in', -10)]],
  card={'big': '2002: IPO', 'sub': 'NETFLIX GOES PUBLIC', 'at': 'public', 'color': 'lemon'}, level=1)

b('esc1', START3, "At that time, Netflix made about fifty million dollars a year. Blockbuster made about five billion. Still a hundred times bigger. But the small one was moving fast, and the big one wasn't.",
  [c('reed', [-1.0, -0.4], 'present', ['point', 'fifty', 'shrug', 'five', 'cheer', 'moving'], prop=DISC), c('marc', [1.4, -0.4], 'laugh', ['dance', 'moving'], prop=ENV, face=-1)],
  cam('mid', ['reed', 'marc'], 'orbitR', 10, focus='reed'), [['fifty', cam('close', 'reed', 'push', 10)], ['moving', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': '$50M vs $5B', 'sub': 'STILL 100x BIGGER', 'at': 'five', 'color': 'sky'}, level=1)

# ================= ESC 2: Blockbuster wakes up
b('esc2', BOARD, "But then the giant finally woke up. In two thousand four, it launched its own DVD-by-mail service, called Blockbuster Online.",
  [c('antioco', [-5.0, -3.4], 'present', ['think', 'woke', 'point', 'launched', 'cheer', 'Online'], prop=DISC), c('stead', [-3.6, -2.6], 'wave', ['clap', 'Online'], face=-1)],
  cam('mid', ['antioco', 'stead'], 'in', 15, focus='antioco'), [['launched', cam('close', 'antioco', 'push', 10)], ['Online', cam('wide', ['antioco', 'stead'], 'out', 10)]],
  card={'big': '2004', 'sub': 'BLOCKBUSTER ONLINE', 'at': 'two', 'color': 'sky'}, level=2)
b('esc2', BOARD3, "And Antioco had a bold plan. Get rid of late fees. The thing customers hated most. He wanted to try it.",
  [c('antioco', [-5.0, -3.4], 'determined', ['point', 'bold', 'slam', 'hated', 'proud', 'try'], prop='sign:NO LATE FEES'), c('stead', [-3.6, -2.6], 'confused', ['shock', 'fees', 'think', 'try'], face=-1)],
  cam('mid', ['antioco', 'stead'], 'orbitR', 15, focus='antioco'), [['bold', cam('close', 'antioco', 'push', 10)], ['try', cam('close', 'stead', 'in', -10)]],
  card={'big': 'NO LATE FEES?', 'at': 'bold', 'color': 'mint'}, level=2)
b('esc2', BOARD3, "Late fees were a giant pile of money. Without them, millions of dollars would simply vanish. So the board got very nervous.",
  [c('stead', [-3.6, -2.6], 'count', ['shock', 'pile', 'facepalm', 'vanish', 'scared', 'nervous'], prop='money', face=-1), c('antioco', [-5.0, -3.4], 'cross', ['think', 'nervous'], prop='money')],
  cam('mid', ['stead', 'antioco'], 'in', 15, focus='stead'), [['pile', cam('close', 'stead', 'push', -10)], ['vanish', cam('mid', ['stead', 'antioco'], 'out', 10)]],
  card={'big': 'MONEY GONE?', 'sub': 'WITHOUT LATE FEES', 'at': 'vanish', 'color': 'berry'}, level=2)
b('esc2', BOARD3, "But a powerful investor named Carl Icahn disagreed. He owned almost ten percent of Blockbuster and had three seats on the board. He didn't like the online plan or the late fee plan.",
  [c('icahn', [-1.6, -2.0], 'cross', ['angry', 'Icahn', 'smug', 'ten', 'slam', 'plan'], prop='money', face=-1, enter=[4, -2.0]), c('antioco', [-5.0, -3.4], 'sad', ['facepalm', 'plan'])],
  cam('mid', ['icahn', 'antioco'], 'in', 15, focus='icahn'), [['ten', cam('close', 'icahn', 'push', -10)], ['plan', cam('close', 'antioco', 'in', 10)]],
  card={'big': 'CARL ICAHN', 'sub': '10% + 3 BOARD SEATS', 'at': 'Icahn', 'color': 'slate'}, fx='shake', level=2)
b('esc2', BOARD2, "Blockbuster kept trying new things, like mail plans and store swaps. But every time, it was a little too late. About three steps behind a company that never needed a store.",
  [c('keyes', [-5.0, -3.4], 'think', ['shrug', 'trying', 'point', 'late', 'cross', 'store'], prop=DISC), c('stead', [-3.6, -2.6], 'sad', ['facepalm', 'store'], face=-1)],
  cam('mid', ['keyes', 'stead'], 'orbitR', 15, focus='keyes'), [['trying', cam('close', 'keyes', 'push', 10)], ['late', cam('close', 'stead', 'in', -10)]],
  card={'big': 'TOO LATE', 'at': 'late', 'color': 'slate'}, level=2)
b('esc2', BOARD2, "In two thousand seven, Antioco left. Later he wrote that if the online plan hadn't been dropped, Blockbuster Online could have had ten million subscribers.",
  [c('antioco', [-5.0, -3.4], 'sad', ['shrug', 'left', 'write', 'dropped', 'think', 'ten'], prop='paper'), c('keyes', [-3.4, -2.4], 'cross', ['smug', 'ten'], face=-1, enter=[0, -0.8])],
  cam('mid', ['antioco', 'keyes'], 'orbitL', 15, focus='antioco'), [['dropped', cam('close', 'antioco', 'push', 10)], ['ten', cam('close', 'keyes', 'in', -10)]],
  card={'big': '2007', 'sub': 'ANTIOCO LEAVES', 'at': 'seven', 'color': 'slate'}, level=2)

# ================= ESC 3: crash
b('esc3', START4, "And then the story flipped. Netflix kept growing. Six million subscribers by two thousand six. And then a new trick: streaming. No disc. No envelope. Just a click.",
  [c('reed', [-1.0, -0.4], 'type', ['cheer', 'Six', 'present', 'streaming', 'point', 'click'], prop='laptop'), c('marc', [1.4, -0.4], 'excited', ['dance', 'click'], prop=DISC, face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10, focus='reed'), [['streaming', cam('close', 'reed', 'push', 10)], ['click', cam('wide', ['reed', 'marc'], 'crane', 10)]],
  card={'big': 'STREAMING', 'sub': 'JUST A CLICK', 'at': 'streaming', 'color': 'mint'}, level=3)
b('esc3', HOME2, "Families moved their movie night to the couch. By two thousand ten, Netflix had more than twenty million subscribers.",
  [c('dad', [-0.6, -2.8], 'cheer', ['dance', 'couch', 'clap', 'twenty'], prop='popcorn'), c('kid', [0.7, -3.6], 'excited', ['cheer', 'twenty'], prop='popcorn', face=-1)],
  cam('mid', ['dad', 'kid'], 'in', -30, focus='dad'), [['couch', cam('close', 'dad', 'push', -30)], ['twenty', cam('mid', ['dad', 'kid'], 'out', -30)]],
  card={'big': '20 MILLION', 'sub': 'SUBSCRIBERS IN 2010', 'at': 'twenty', 'color': 'lemon'}, level=3)
b('esc3', STREET, "And rental machines were popping up in supermarkets. Tens of thousands of them. Customers grabbed a movie with their groceries and never entered a Blockbuster.",
  [c('kid', [-1.4, 0.2], 'excited', ['present', 'machines', 'point', 'thousands', 'cheer', 'Blockbuster'], prop=DISC), c('dad', [1.2, 0.2], 'wave', ['present', 'groceries', 'cross', 'Blockbuster'], prop='bag', face=-1)],
  cam('wide', ['kid', 'dad'], 'in', 10), [['machines', cam('mid', ['kid', 'dad'], 'in', 10)], ['groceries', cam('close', 'dad', 'push', -10)]],
  card={'big': 'RENTAL MACHINES', 'sub': 'IN THE SUPERMARKET', 'at': 'machines', 'color': 'sky'}, level=3)
b('esc3', BOARD4, "Blockbuster, meanwhile, owed about one billion dollars. Customers were switching to Netflix, and to little rental machines in supermarkets.",
  [c('keyes', [-5.0, -3.4], 'sad', ['facepalm', 'owed', 'shrug', 'machines'], prop='paper'), c('stead', [-3.6, -2.6], 'scared', ['shock', 'machines'], face=-1)],
  cam('mid', ['keyes', 'stead'], 'orbitR', 15, focus='keyes'), [['owed', cam('close', 'keyes', 'push', 10)], ['machines', cam('close', 'stead', 'in', -10)]],
  card={'big': '$1 BILLION', 'sub': 'DEBT', 'at': 'billion', 'color': 'berry'}, level=3)
b('esc3', NEWS2, "In September two thousand ten, Blockbuster filed for bankruptcy. That's what a company does when it can't pay its bills. It happened just weeks before Blockbuster's twenty-fifth birthday. More than three thousand stores were still open. Most of them would close.",
  [c('anchor', [-1.6, -0.6], 'talk', ['point', 'September', 'present', 'bankruptcy', 'sad', 'close'], prop='mic'), c('keyes', [1.6, -0.6], 'sad', ['facepalm', 'bills', 'cry', 'close'], face=-1)],
  cam('mid', ['anchor', 'keyes'], 'in', 10, focus='anchor'), [['bankruptcy', cam('close', 'anchor', 'push', 10)], ['close', cam('close', 'keyes', 'in', -10)]],
  card={'big': 'BANKRUPT', 'sub': 'SEPTEMBER 2010', 'at': 'bankruptcy', 'color': 'berry'}, fx='shake', level=3)
b('esc3', HQ2, "A satellite TV company called Dish bought what was left of Blockbuster in two thousand eleven. It tried to make a streaming service. But that didn't work either.",
  [c('keyes', [-1.4, 0.0], 'present', ['wave', 'Dish', 'point', 'streaming', 'sad', 'either'], prop=DISC, enter=[-6, 0.0]), c('stead', [1.2, 0.0], 'shrug', ['sad', 'either'], face=-1, enter=[6, 0.0])],
  cam('mid', ['keyes', 'stead'], 'in', 10), [['bought', cam('wide', ['keyes', 'stead'], 'out', 10)], ['either', cam('close', 'keyes', 'push', 0)]],
  card={'big': 'DISH BUYS', 'sub': 'WHAT WAS LEFT', 'at': 'Dish', 'color': 'slate'}, level=3)

# ================= YOU SEE
b('yousee', STORE3, "You see, Blockbuster didn't lose because people stopped loving movies. People loved movies more than ever. They just wanted them in a new way.",
  [c('clerk', [-1.2, -0.4], 'think', ['shrug', 'stopped', 'cheer', 'ever', 'point', 'new'], prop=TAPE), c('kid', [1.0, -0.4], 'excited', ['dance', 'new'], prop=DISC, face=-1)],
  cam('mid', ['clerk', 'kid'], 'in', 10, focus='clerk'), [['stopped', cam('close', 'clerk', 'push', 10)], ['new', cam('close', 'kid', 'in', -10)]],
  card={'big': 'SAME MOVIES', 'sub': 'NEW WAY TO WATCH', 'at': 'new', 'color': 'mint'})
b('yousee', START2, "The Blockbuster boss looked at a small company mailing discs and saw a niche. Netflix looked at the same business and saw a way to skip the stores and the late fees.",
  [c('reed', [-1.0, -0.4], 'present', ['point', 'looked', 'wink', 'skip', 'proud', 'fees'], prop=ENV), c('marc', [1.4, -0.4], 'wave', ['clap', 'fees'], face=-1, prop=DISC)],
  cam('mid', ['reed', 'marc'], 'orbitR', 10, focus='reed'), [['looked', cam('close', 'reed', 'push', 10)], ['fees', cam('wide', ['reed', 'marc'], 'out', 10)]],
  card={'big': 'SAME BUSINESS', 'sub': 'DIFFERENT EYES', 'at': 'same', 'color': 'sky'})
b('yousee', STORE2, "And here's the cruel joke. The thing that made Blockbuster rich was the thing customers hated most. Late fees filled the cash register, and they also pushed people straight out the door.",
  [c('clerk', [-1.2, -0.4], 'count', ['laugh', 'cruel', 'point', 'hated', 'cry', 'door'], prop='money'), c('dad', [1.0, -0.4], 'angry', ['cross', 'hated', 'run', 'door'], prop=TAPE, face=-1)],
  cam('mid', ['clerk', 'dad'], 'in', 10, focus='clerk'), [['hated', cam('close', 'dad', 'push', -10)], ['door', cam('wide', ['clerk', 'dad'], 'out', 10)]],
  card={'big': 'RICH + HATED', 'sub': 'LATE FEES', 'at': 'cruel', 'color': 'berry'})
b('yousee', BOARD2, "Nobody at the top was silly. They were just busy protecting a big, successful business. And when you're busy protecting what you have, you don't see what's coming.",
  [c('antioco', [-5.0, -3.4], 'think', ['cross', 'silly', 'point', 'protecting', 'shock', 'coming'], prop='money'), c('stead', [-3.6, -2.6], 'nervous', ['think', 'coming'], face=-1)],
  cam('mid', ['antioco', 'stead'], 'orbitL', 15, focus='antioco'), [['protecting', cam('close', 'antioco', 'push', 10)], ['coming', cam('wide', ['antioco', 'stead'], 'out', 10)]],
  card={'big': 'BUSY PROTECTING', 'at': 'protecting', 'color': 'slate'})
b('yousee', START3, "Blockbuster had everything: money, a famous name, and a store on every corner. Netflix had a website and some envelopes. And still, Netflix won. Because it paid attention to what customers really wanted.",
  [c('marc', [-1.0, -0.4], 'present', ['point', 'everything', 'cheer', 'envelopes', 'wink', 'wanted'], prop=ENV), c('reed', [1.4, -0.4], 'proud', ['clap', 'won', 'cheer', 'wanted'], prop=DISC, face=-1)],
  cam('mid', ['marc', 'reed'], 'orbitL', 10), [['everything', cam('close', 'marc', 'push', 10)], ['wanted', cam('wide', ['marc', 'reed'], 'crane', 10)]],
  card={'big': 'LISTENED TO CUSTOMERS', 'at': 'wanted', 'color': 'mint'})
b('yousee', HQ, "And years later, Reed Hastings said something funny. He said: thank God that Blockbuster didn't want to go ahead with the deal.",
  [c('reed', [-1.0, 0.0], 'smug', ['wink', 'funny', 'point', 'thank', 'cheer', 'deal'], prop=DISC), c('marc', [1.4, 0.0], 'laugh', ['dance', 'deal'], prop=ENV, face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10, focus='reed'), [['thank', cam('close', 'reed', 'push', 0)], ['deal', cam('wide', ['reed', 'marc'], 'crane', 10)]],
  card={'big': '"THANK GOD"', 'sub': 'THEY SAID NO', 'at': 'thank', 'color': 'lemon'})

# ================= PAYOFF
b('payoff', STREET2, "One by one, the stores turned off their lights. Early in two thousand eighteen, only three were left. Two in Alaska, and one in Oregon. Then the stores in Alaska closed too.",
  [c('manager', [-1.2, 0.2], 'sad', ['shrug', 'lights', 'point', 'three', 'sad', 'closed'], prop='sign:CLOSED'), c('tourist', [1.2, 0.2], 'surprised', ['shock', 'closed'], face=-1)],
  cam('wide', ['manager', 'tourist'], 'drop', 10), [['lights', cam('mid', ['manager', 'tourist'], 'in', 10)], ['closed', cam('close', 'manager', 'push', 0)]],
  card={'big': '3 LEFT', 'sub': '2 ALASKA, 1 OREGON', 'at': 'three', 'color': 'slate'})
b('payoff', STREET2, "That left just one Blockbuster in all of America. It was in a town called Bend, in Oregon.",
  [c('manager', [-1.2, 0.2], 'proud', ['wave', 'just', 'point', 'Bend'], prop=TAPE, enter=[-6, 0.2]), c('tourist', [1.2, 0.2], 'excited', ['clap', 'Bend'], face=-1, enter=[6, 0.2])],
  cam('wide', ['manager', 'tourist'], 'crane', 10), [['just', cam('mid', ['manager', 'tourist'], 'in', 10)], ['Bend', cam('close', 'manager', 'push', 0)]],
  card={'big': '1 STORE LEFT', 'sub': 'BEND, OREGON', 'at': 'just', 'color': 'slate'})
b('payoff', TOWNOR, "Tourists come from far away just to take photos of it. Inside, you can still rent a movie. And buy some candy.",
  [c('tourist', [-1.2, 0.2], 'excited', ['cheer', 'photos', 'present', 'rent', 'wave', 'candy'], prop='phone'), c('manager', [1.4, 0.2], 'wave', ['present', 'rent', 'cheer', 'candy'], prop=TAPE, face=-1)],
  cam('mid', ['tourist', 'manager'], 'in', 10, focus='tourist'), [['photos', cam('close', 'tourist', 'push', 10)], ['candy', cam('wide', ['tourist', 'manager'], 'out', 10)]],
  card={'big': 'PHOTO SPOT', 'sub': 'THE LAST BLOCKBUSTER', 'at': 'photos', 'color': 'lemon'})
b('payoff', STREET, "And the red envelope? In two thousand twenty-three, Netflix mailed out its final discs and closed the DVD business. The company that started with a mailbox had grown far beyond it.",
  [c('carrier', [-1.4, 0.2], 'wave', ['present', 'envelope', 'point', 'final', 'cheer', 'beyond'], prop=ENV), c('reed', [1.2, 0.2], 'proud', ['wave', 'mailbox', 'cheer', 'beyond'], prop=DISC, face=-1, enter=[6, 0.2])],
  cam('mid', ['carrier', 'reed'], 'in', 10, focus='carrier'), [['final', cam('close', 'carrier', 'push', 10)], ['beyond', cam('wide', ['carrier', 'reed'], 'crane', 10)]],
  card={'big': '2023', 'sub': 'THE LAST RED ENVELOPE', 'at': 'twenty', 'color': 'lemon'})
b('payoff', HQ, "And Netflix? Today it's worth more than two hundred billion dollars. That's four thousand times the price it asked for in Dallas.",
  [c('reed', [-1.0, 0.0], 'proud', ['cheer', 'worth', 'point', 'billion', 'dance', 'Dallas'], prop=DISC), c('marc', [1.4, 0.0], 'excited', ['clap', 'Dallas'], prop=ENV, face=-1)],
  cam('mid', ['reed', 'marc'], 'in', 10, focus='reed'), [['billion', cam('close', 'reed', 'push', 10)], ['Dallas', cam('wide', ['reed', 'marc'], 'crane', 10)]],
  card={'big': '$200 BILLION+', 'sub': '4,000x THE PRICE', 'at': 'billion', 'color': 'mint'}, fx='shake')
b('payoff', BOARD2, "Fifty million dollars. The boss who almost laughed could have owned Netflix. Instead, he got a very famous story. And the last laugh went to the red envelope.",
  [c('antioco', [-5.0, -3.4], 'facepalm', ['sad', 'laughed', 'shrug', 'story', 'cry', 'envelope'], prop='money'), c('reed', [-1.8, -2.0], 'laugh', ['wink', 'laugh', 'present', 'envelope'], prop=ENV, face=-1, enter=[4, -2.0])],
  cam('mid', ['antioco', 'reed'], 'in', 15, focus='antioco'), [['laughed', cam('close', 'antioco', 'push', 10)], ['envelope', cam('close', 'reed', 'in', -10)]],
  card={'big': '$50 MILLION', 'sub': 'THE LAST LAUGH', 'at': 'Fifty', 'color': 'lemon'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('reed', [-1.6, 0.0], 'wave', prop=ENV), c('marc', [0.0, 0.1], 'wave', prop=DISC), c('antioco', [1.6, 0.2], 'facepalm', prop=TAPE, face=-1)],
  cam('wide', ['reed', 'marc', 'antioco'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'blockbuster_laughed_netflix', 'long': True,
  'highlight': ['Netflix', 'Blockbuster', 'Reed', 'Marc', 'Antioco', 'Icahn', 'Dallas', 'fifty', 'million', 'billion', 'fees', 'late', 'envelope', 'Oregon', 'bankruptcy', 'laugh', 'laughed'],
  'caps': [['fifty million dollars', '$50 MILLION'], ['two thousand twenty-three', '2023'], ['eight hundred million dollars', '$800 MILLION'], ['one billion dollars', '$1 BILLION'], ['nineteen ninety-seven', '1997'], ['nineteen ninety-eight', '1998'],
           ['nineteen ninety-nine', '1999'], ['nineteen nineties', '1990s'], ['two thousand eighteen', '2018'], ['two thousand eleven', '2011'], ['two thousand ten', '2010'], ['two thousand seven', '2007'],
           ['two thousand six', '2006'], ['two thousand four', '2004'], ['two thousand two', '2002'], ['two thousand', '2000'], ['nine thousand', '9,000'], ['forty dollar', '$40'], ['two hundred billion dollars', '$200 BILLION'],
           ['four thousand', '4,000'], ['twenty million', '20 million'], ['three thousand', '3,000'], ['one million', '1 million'], ['six million', '6 million'], ['ten million', '10 million']],
  'cast': CAST,
  'thumb': {'top': 'NETFLIX WAS FOR SALE:', 'big': '$50 MILLION', 'pill': 'BLOCKBUSTER LAUGHED', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'antioco', 'pose': 'laugh', 'prop': 'money', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
# map poses the renderer does not know to ones it does
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle', 'write': 'write', 'pitch': 'pitch'}
for x in B:
    for ce in x['cast']:
        ce['pose'] = FIX.get(ce['pose'], ce['pose'])
        if ce.get('then'):
            ce['then'] = [FIX.get(w, w) if i % 2 == 0 else w for i, w in enumerate(ce['then'])]
# sanity: every trigger word must occur in the beat's sentence
bad = 0
for i, x in enumerate(B):
    say = x['say'].lower()
    for ce in x['cast']:
        for w in (ce.get('then') or [])[1::2]:
            if w.lower() not in say: print('beat', i, ce['id'], 'then word not in say:', w); bad += 1
    for w, _ in (x.get('cams') or []):
        if w.lower() not in say: print('beat', i, 'cams word not in say:', w); bad += 1
    cd = x.get('card')
    if cd and isinstance(cd.get('at'), str) and cd['at'].lower() not in say: print('beat', i, 'card at not in say:', cd['at']); bad += 1
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
