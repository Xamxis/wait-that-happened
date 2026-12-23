# Generator for the 2027-01-27 long video (Sony Walkman: a player that can't record, everybody doubted it), 3D "cine" style, landscape.
# python3 stories/2027-01-27_walkman_long_build.py <out.json>
import json, sys, re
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
AIR = {'type': 'airport', 'dest': 'NEW YORK'}
HOME = {'type': 'living', 'tv': False, 'wall': '#c9b8a0'}
HOME_N = {'type': 'living', 'tv': False, 'night': True, 'wall': '#c9b8a0'}
SONYHQ = {'type': 'hq', 'sign': 'SONY'}
TOWN = {'type': 'town', 'sign': 'RECORD SHOP', 'window': 'TAPES  RADIOS'}
LAB = {'type': 'lab', 'board': 'SMALLER!\nPLAY ONLY', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.2]}]}
LAB_N = {**LAB, 'night': True}
BOARD = {'type': 'boardroom', 'sign': 'SONY', 'screen': 'NO RECORD\nBUTTON?'}
BOARD2 = {'type': 'boardroom', 'sign': 'SONY', 'screen': 'WHO WILL\nBUY IT?'}
BOARD3 = {'type': 'boardroom', 'sign': 'SONY', 'screen': 'WALKMAN'}
BOARD4 = {'type': 'boardroom', 'sign': 'SONY', 'screen': 'SOUNDABOUT?\nSTOWAWAY?'}
FACTORY = {'type': 'factory', 'col': '#2f6fd8', 'text': 'WALKMAN', 'props': [{'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'cardboardBox', 'at': [-3.4, -1.4], 's': 1.2}, {'type': 'conveyor', 'at': [0, -3.2]}]}
SHOP = {'type': 'supermarket', 'sign': 'HI-FI SHOP', 'props': [{'type': 'gameBoxStack', 'at': [-0.2, -1.8], 'n': 8, 'text': 'TAPES'}]}
SHOP2 = {'type': 'supermarket', 'sign': 'SOLD OUT', 'props': [{'type': 'gameBoxStack', 'at': [-0.2, -1.8], 'n': 3, 'text': 'WALKMAN'}]}
NEWS = {'type': 'newsroom', 'screen': 'NEW GADGET?\nNO RECORDING', 'sign': 'EVENING NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': '30,000\nIN 2 MONTHS', 'sign': 'EVENING NEWS'}
NEWS3 = {'type': 'newsroom', 'screen': '200 MILLION', 'sign': 'EVENING NEWS'}
PARK = {'type': 'park', 'golden': True}
STATION = {'type': 'station', 'trainCol': '#2f6fd8'}
BEACH = {'type': 'beach'}
STREET_N = {'type': 'town', 'sign': 'TOKYO', 'window': 'MUSIC', 'night': True}
MUSEUM = {'type': 'museum', 'sign': 'MUSEUM', 'paintings': True}
HARBOUR = {'type': 'harbour', 'shipCol': '#2f6fd8'}
CONCERT = {'type': 'concert', 'screen': 'OPERA'}
SCHOOL = {'type': 'school', 'board': 'CASSETTE\n= TAPE IN A BOX'}

HP = {'type': 'headset', 'color': '#1d1d24'}
CAST = {
 'ibuka': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#e8e8e8', 'hairStyle': 'bald', 'beard': False, 'jacket': '#6b4de6', 'tie': '#ffd23f', 'glasses': True, 'build': 'slim'},
 'morita': {'preset': 'ceo1', 'skin': '#f0c8a8', 'hair': '#2e211b', 'hairStyle': 'slick', 'beard': False, 'jacket': '#2b3a5a', 'tie': '#c8352b', 'glasses': False},
 'ohsone': {'preset': 'scientist1', 'skin': '#f0c8a8', 'hair': '#1d1433', 'hairStyle': 'swoop', 'glasses': True},
 'tech2': {'preset': 'inventor1', 'skin': '#e9b48c', 'hair': '#2e211b', 'hairStyle': 'spiky'},
 'doubt': {'preset': 'lawyer1', 'skin': '#f0c8a8', 'hair': '#2e211b', 'hairStyle': 'bald', 'beard': False, 'mustache': False, 'jacket': '#5a6270', 'tie': '#c8352b', 'glasses': True, 'build': 'round'},
 'doubt2': {'preset': 'lawyer1', 'skin': '#e9b48c', 'hair': '#6b4630', 'hairStyle': 'slick', 'beard': False, 'mustache': True, 'jacket': '#3a3356', 'tie': '#2f6fd8'},
 'press': {'preset': 'reporter1', 'jacket': '#5a6270', 'tie': '#1d1d24', 'glasses': True},
 'anchor': {'preset': 'host2', 'jacket': '#2f6fd8'},
 'clerk': {'preset': 'clerk2'},
 'fan': {'preset': 'student1', 'hairStyle': 'curly', 'hair': '#8a3a1a', 'shirt': '#2fd6a3', 'hat': HP},
 'fan2': {'preset': 'gamer2', 'shirt': '#e03a3a', 'hat': HP},
 'jog': {'preset': 'soccer1', 'hat': HP},
 'gran': {'preset': 'grandma1', 'hat': HP},
 'staff': {'preset': 'builder1', 'shirt': '#2a6fd8', 'hat': HP},
 'comm': {'preset': 'tourist1', 'hat': HP},
 'opera': {'preset': 'rockstar2'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', BOARD2, "Everybody at Sony said this gadget would flop. They were wrong, and it changed how the whole world listens to music.",
  [c('doubt', [-5.0, -3.4], 'cross', ['laugh', 'flop', 'facepalm', 'wrong'], prop='paper'), c('morita', [-3.4, -2.4], 'present', ['proud', 'wrong'], prop='walkman', face=-1)],
  cam('mid', ['doubt', 'morita'], 'in', 15, focus='doubt'), [['flop', cam('close', 'doubt', 'push', 10)], ['wrong', cam('close', 'morita', 'in', -10)]],
  card={'big': '"IT WILL FLOP"', 'sub': 'SAID EVERYBODY', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', SHOP, "It had no speaker. It couldn't record a single sound. And people wanted it so badly that the shelves ran empty.",
  [c('clerk', [-1.2, -0.2], 'shock', ['shrug', 'speaker', 'cross', 'record', 'cheer', 'shelves'], prop='walkman'), c('fan', [1.4, -0.2], 'excited', ['dance', 'badly'], face=-1, enter=[6, -0.2], enterAt='people')],
  cam('wide', ['clerk', 'fan'], 'truckR', 10, focus='clerk'), [['record', cam('mid', 'clerk', 'in', 10)], ['shelves', cam('wide', ['clerk', 'fan'], 'orbitR', 10)]],
  card={'big': 'NO SPEAKER', 'sub': 'NO RECORDING', 'at': 'speaker', 'color': 'slate'})
b('hook', PARK, "Sony thought it would sell about five thousand a month. In two months, it sold about thirty thousand.",
  [c('jog', [-1.2, 0.2], 'dance', ['run', 'five', 'cheer', 'thirty'], prop='walkman', enter=[-6, 0.2]), c('comm', [1.4, 0.2], 'cheer', ['dance', 'thirty'], face=-1, prop='walkman')],
  cam('wide', ['jog', 'comm'], 'truckL', 10), [['thirty', cam('close', 'jog', 'push', 10)]],
  card={'big': '5,000 → 30,000', 'sub': 'EXPECTED vs REAL', 'at': 'five', 'color': 'mint'}, fx='flash')
b('hook', AIR, "This is the true story of the Walkman, and the stubborn boss who said: just build it.",
  [c('morita', [-1.4, 0.6], 'wink', ['point', 'story', 'proud', 'build'], prop='walkman'), c('ibuka', [1.4, 0.6], 'cheer', ['clap', 'build'], face=-1, enter=[6, 0.6])],
  cam('wide', ['morita', 'ibuka'], 'in', 0), [['stubborn', cam('mid', ['morita', 'ibuka'], 'orbitR', 10)], ['build', cam('close', 'morita', 'push', 0)]],
  card={'big': 'THE WALKMAN', 'sub': 'A TRUE STORY', 'at': 'Walkman', 'color': 'lemon'})

# ================= SETUP 1: music in 1970s
b('setup', HOME, "Picture Japan in nineteen seventy-nine. You love music. How do you listen to it? Well, you sit at home next to a big stereo. Or you carry a boombox that weighs as much as a bowling ball.",
  [c('fan', [-3.4, -3.9], 'dance', ['laugh', 'music', 'present', 'stereo', 'shrug', 'boombox'])],
  cam('mid', 'fan', 'in', 15), [['stereo', cam('close', 'fan', 'push', 10)], ['boombox', cam('mid', 'fan', 'out', 15)]],
  card={'big': '1979', 'sub': 'TOKYO, JAPAN', 'at': 'nineteen', 'color': 'mint'})
b('setup', PARK, "Walking around with your music? Not really possible. If you wanted a soundtrack for your day, you had to carry the whole concert with you. And everybody around you had to listen too.",
  [c('jog', [-1.2, 0.2], 'angry', ['sad', 'Walking', 'shrug', 'concert'], prop='guitar'), c('gran', [1.6, 0.2], 'angry', ['shock', 'listen'], face=-1, enter=[6, 0.2], enterAt='everybody')],
  cam('wide', ['jog', 'gran'], 'in', 10, focus='jog'), [['concert', cam('mid', 'gran', 'in', -10)], ['listen', cam('close', 'gran', 'push', 0)]])
b('setup', TOWN, "That's where our story begins, in the big city of Tokyo, with a company called Sony. Sony makes televisions, radios and tape recorders.",
  [c('ohsone', [-1.6, -1.2], 'wave', ['proud', 'Sony', 'point', 'televisions', 'count', 'radios'], prop='tablet', enter=[-6, -1.2])],
  cam('wide', 'ohsone', 'truckR', 10), [['Tokyo', cam('mid', 'ohsone', 'in', 20)]],
  card={'big': 'SONY', 'sub': 'TOKYO, JAPAN', 'at': 'Sony', 'color': 'sky'})
b('setup', SCHOOL, "A tape recorder plays music from a cassette. A cassette is a small plastic box with a long, thin tape inside. The tape has the music stored on it. You push it in, press play, and out comes the song.",
  [c('tech2', [0.25, -4.5], 'point', ['present', 'cassette', 'shrug', 'tape', 'proud', 'play'], prop='book')],
  cam('wide', 'board', 'in', 0, h=2.2), [['cassette', cam('mid', 'tech2', 'push', 10)], ['play', cam('close', 'tech2', 'orbitL', 0)]])
b('setup', SONYHQ, "Sony was started by two friends, Masaru Ibuka and Akio Morita. Ibuka is the inventor with big ideas. Morita is the businessman who makes the big ideas sell.",
  [c('ibuka', [-1.6, 0.0], 'think', ['excited', 'Ibuka', 'present', 'ideas'], prop='pen'), c('morita', [1.6, 0.0], 'hips', ['proud', 'Morita', 'wink', 'sell'], face=-1, enter=[6, 0.0])],
  cam('wide', ['ibuka', 'morita'], 'in', 10), [['Morita', cam('mid', 'morita', 'in', -10)], ['sell', cam('mid', ['ibuka', 'morita'], 'orbitR', 10)]],
  card={'big': 'IBUKA + MORITA', 'sub': 'THE TWO SONY FOUNDERS', 'at': 'Ibuka', 'color': 'mint'})

# ================= SETUP 2: Ibuka on the plane
b('setup', AIR, "Ibuka travels a lot. Long flights, many hours in the air. And he loves music, especially opera. Those big, dramatic songs where people sing very loudly.",
  [c('ibuka', [-1.4, 0.6], 'dance', ['cheer', 'flights', 'think', 'opera', 'laugh', 'loudly'], prop='briefcase', enter=[-6, 0.6])],
  cam('wide', 'ibuka', 'truckR', 10), [['opera', cam('mid', 'ibuka', 'in', 10)], ['loudly', cam('close', 'ibuka', 'push', 0)]],
  card={'big': 'OPERA FAN', 'sub': 'ON LONG FLIGHTS', 'at': 'opera', 'color': 'lemon'})
b('setup', AIR, "So he takes his tape recorder on the plane. It's a Sony TC-D5. Heavy, clunky, and it cost about a thousand dollars. It's a lot to carry. And he can't play it out loud without bothering everybody on the plane.",
  [c('ibuka', [-1.4, 0.6], 'sad', ['facepalm', 'heavy', 'present', 'thousand', 'shrug', 'bothering'], prop='briefcase'), c('comm', [1.4, 0.6], 'angry', ['shock', 'bothering'], face=-1, enter=[6, 0.6], enterAt='bothering')],
  cam('mid', ['ibuka', 'comm'], 'in', 10, focus='ibuka'), [['thousand', cam('close', 'ibuka', 'push', 10)], ['bothering', cam('close', 'comm', 'in', -10)]],
  card={'big': '$1,000', 'sub': 'ONE HEAVY RECORDER', 'at': 'thousand', 'color': 'berry'})
b('setup', AIR, "Headphones, in case you've never worn them, are two tiny speakers that sit right over your ears. Only you can hear the music. For a flight, that's perfect. Everybody else just sees a man smiling for no reason.",
  [c('ibuka', [-1.4, 0.6], 'present', ['point', 'Headphones', 'wink', 'ears', 'laugh', 'smiling'], hat=HP, prop='walkman'), c('comm', [1.4, 0.6], 'confused', ['shrug', 'smiling'], face=-1, enter=[6, 0.6], enterAt='Everybody')],
  cam('mid', ['ibuka', 'comm'], 'in', 10, focus='ibuka'), [['ears', cam('close', 'ibuka', 'push', 10)], ['smiling', cam('close', 'comm', 'in', -10)]])
b('setup', AIR, "So Ibuka asks his team at Sony for something smaller. Something he can carry, and listen to all by himself, with headphones.",
  [c('ibuka', [-1.4, 0.6], 'think', ['point', 'smaller', 'wink', 'himself'], prop='paper')],
  cam('mid', 'ibuka', 'orbitL', 15), [['smaller', cam('close', 'ibuka', 'push', 10)], ['headphones', cam('mid', 'ibuka', 'out', 0)]],
  card={'big': 'SMALLER', 'sub': 'JUST FOR ONE PERSON', 'at': 'smaller', 'color': 'mint'})
b('setup', LAB, "The engineers have a tiny machine called the Pressman. Reporters use it to record interviews. It's small and light. So the team takes a Pressman and starts changing it.",
  [c('ohsone', [-1.2, -0.8], 'present', ['proud', 'Pressman', 'count', 'interviews', 'point', 'changing'], prop='tablet'), c('tech2', [1.4, -0.8], 'excited', ['type', 'changing'], face=-1, prop='laptop', enter=[6, -0.8], enterAt='team')],
  cam('wide', ['ohsone', 'tech2'], 'in', 10, focus='ohsone'), [['Pressman', cam('mid', 'ohsone', 'in', 10)], ['changing', cam('mid', ['ohsone', 'tech2'], 'orbitR', 10)]],
  card={'big': 'PRESSMAN', 'sub': 'A TINY RECORDER FOR REPORTERS', 'at': 'Pressman', 'color': 'sky'})
b('setup', LAB, "First, they take out the part that records. Just play. No record button. That makes it smaller and cheaper. Then they add stereo sound, so the music comes out in both ears.",
  [c('tech2', [1.4, -0.8], 'present', ['slam', 'records', 'point', 'record', 'excited', 'stereo'], prop='walkman', face=-1), c('ohsone', [-1.2, -0.8], 'count', ['clap', 'smaller', 'cheer', 'stereo'])],
  cam('mid', ['tech2', 'ohsone'], 'orbitL', 10, focus='tech2'), [['record', cam('close', 'tech2', 'push', -10)], ['stereo', cam('close', 'ohsone', 'in', 10)]],
  card={'big': 'NO RECORD BUTTON', 'at': 'record', 'color': 'berry'})
b('setup', LAB, "Stereo just means the sound comes from two sides, left and right, the way it does at a real concert. Even in a little box, it makes the music feel big and wide.",
  [c('tech2', [1.4, -0.8], 'point', ['present', 'Stereo', 'dance', 'concert', 'excited', 'wide'], prop='walkman', face=-1), c('ohsone', [-1.2, -0.8], 'dance', ['cheer', 'wide'], hat=HP)],
  cam('mid', ['tech2', 'ohsone'], 'orbitL', 10, focus='tech2'), [['concert', cam('close', 'tech2', 'push', -10)], ['wide', cam('wide', ['tech2', 'ohsone'], 'out', 10)]])
b('setup', LAB_N, "The team works late into the night. Their boss, Kozo Ohsone, isn't even sure they can finish in time. But somehow, they do.",
  [c('ohsone', [-1.2, -0.8], 'nervous', ['sleep', 'night', 'type', 'finish', 'cheer', 'somehow'], prop='laptop'), c('tech2', [1.4, -0.8], 'type', ['dance', 'somehow'], face=-1, prop='tablet')],
  cam('mid', ['ohsone', 'tech2'], 'in', 15, focus='ohsone'), [['night', cam('close', 'ohsone', 'push', 10)], ['somehow', cam('wide', ['ohsone', 'tech2'], 'out', 0)]],
  card={'big': 'LATE NIGHT', 'at': 'night', 'color': 'slate'})
b('setup', LAB, "And there it is. A little blue and silver box. It plays music through headphones. And nothing else. It does less than the Pressman. But it fits in a hand.",
  [c('ohsone', [-1.2, -0.8], 'present', ['proud', 'blue', 'wave', 'headphones', 'shrug', 'less'], prop='walkman'), c('tech2', [1.4, -0.8], 'clap', ['cheer', 'hand'], face=-1)],
  cam('close', 'ohsone', 'in', 10), [['blue', cam('extreme', 'ohsone', 'push', 5)], ['hand', cam('mid', ['ohsone', 'tech2'], 'out', 10)]],
  card={'big': 'BLUE + SILVER', 'sub': 'ONE BOX, ONE JOB', 'at': 'blue', 'color': 'sky'}, fx='flash')

# ================= SETUP 3: Morita tries it
b('setup', BOARD, "Ibuka takes it straight to his partner, Akio Morita. And Morita puts on the headphones. He presses play. And he listens.",
  [c('ibuka', [-5.0, -3.4], 'present', ['proud', 'partner', 'wave', 'Morita'], prop='walkman'), c('morita', [-3.4, -2.4], 'idle', ['think', 'headphones', 'excited', 'listens'], face=-1, hat=HP, enter=[0, -2.4], enterAt='straight')],
  cam('mid', ['ibuka', 'morita'], 'in', 15, focus='morita'), [['headphones', cam('close', 'morita', 'push', 10)], ['listens', cam('close', 'morita', 'in', -10)]])
b('setup', BOARD, "And his face lights up. Music in his ears, while he walks around the room. Just for him. Nobody else can hear a thing. He knows right away: this is a great idea.",
  [c('morita', [-3.4, -2.4], 'dance', ['cheer', 'lights', 'wink', 'great'], face=-1, hat=HP, prop='walkman', move=[['walks', [-2.2, -2.0]]]), c('ibuka', [-5.0, -3.4], 'cheer', ['clap', 'great'])],
  cam('mid', ['morita', 'ibuka'], 'orbitR', 10, focus='morita'), [['Nobody', cam('close', 'morita', 'push', 10)], ['great', cam('mid', ['morita', 'ibuka'], 'out', 10)]],
  card={'big': 'GREAT IDEA!', 'at': 'great', 'color': 'mint'}, fx='flash')
b('setup', BOARD, "Morita has a hunch. People love music. They go to work, to school, to the park. What if they could take their favorite songs along everywhere?",
  [c('morita', [-3.4, -2.4], 'think', ['point', 'hunch', 'present', 'park', 'excited', 'everywhere'], face=-1, prop='walkman')],
  cam('mid', 'morita', 'in', 15), [['park', cam('close', 'morita', 'push', 10)], ['everywhere', cam('mid', 'morita', 'out', 10)]])

# ================= MOCK
b('setup', BOARD, "Here's how Morita thinks. Portable tape recorders, the kind that record, are not selling very well. So maybe people don't want to record. Maybe they just want to listen.",
  [c('morita', [-3.4, -2.4], 'think', ['point', 'thinks', 'shrug', 'recorders', 'wink', 'listen'], face=-1, prop='paper'), c('ibuka', [-5.0, -3.4], 'excited', ['clap', 'listen'])],
  cam('mid', ['morita', 'ibuka'], 'in', 15, focus='morita'), [['recorders', cam('close', 'morita', 'push', 10)], ['listen', cam('mid', ['morita', 'ibuka'], 'out', 10)]],
  card={'big': 'MAYBE PEOPLE JUST WANT TO LISTEN', 'at': 'listen', 'color': 'lemon'})
b('mock', BOARD2, "But when Morita shows it around Sony, the grown-ups in suits are not impressed. They look at it. They turn it over. They look for the record button. And there isn't one.",
  [c('doubt', [-5.0, -3.4], 'suspicious', ['confused', 'turn', 'shrug', 'look', 'shock', 'isn\'t'], prop='walkman'), c('doubt2', [-3.4, -2.4], 'cross', ['shrug', 'isn\'t'], face=-1)],
  cam('mid', ['doubt', 'doubt2'], 'in', 15, focus='doubt'), [['record', cam('close', 'doubt', 'push', 10)], ['isn\'t', cam('close', 'doubt2', 'in', -10)]])
b('mock', BOARD2, "Picture the sales pitch. Hello! Here is a tape player. It can't record. It has no speaker. Please buy it. The people in the meeting stare at him in silence.",
  [c('doubt2', [-5.0, -3.4], 'pitch', ['wave', 'Hello', 'present', 'record', 'nervous', 'buy'], prop='walkman'), c('doubt', [-3.4, -2.4], 'bored', ['cross', 'silence'], face=-1)],
  cam('mid', ['doubt2', 'doubt'], 'orbitR', 10, focus='doubt2'), [['record', cam('close', 'doubt2', 'push', 10)], ['silence', cam('close', 'doubt', 'in', 0)]])
b('mock', BOARD2, "A tape player that can't record? Why would anybody buy that? That's like selling a bicycle with no pedals. Sony's own sales people say it will never sell.",
  [c('doubt', [-5.0, -3.4], 'laugh', ['slam', 'Why', 'point', 'bicycle', 'cross', 'never'], prop='paper'), c('doubt2', [-3.4, -2.4], 'smug', ['laugh', 'pedals', 'point', 'sell'], face=-1)],
  cam('mid', ['doubt', 'doubt2'], 'orbitR', 10, focus='doubt'), [['bicycle', cam('close', 'doubt', 'push', -10)], ['never', cam('close', 'doubt2', 'in', 10)]],
  card={'big': '"IT WON\'T SELL"', 'sub': 'SONY SALES PEOPLE', 'at': 'never', 'color': 'berry'}, fx='shake')
b('mock', BOARD2, "In business, a flop means a product that fails. Nobody buys it. It sits on the shelf, collecting dust, and everyone pretends it was never their idea. Nobody at Sony wants to be near a flop.",
  [c('doubt2', [-5.0, -3.4], 'cross', ['shrug', 'flop', 'sad', 'dust', 'facepalm', 'near'], prop='paper'), c('doubt', [-3.4, -2.4], 'nervous', ['scared', 'idea'], face=-1)],
  cam('mid', ['doubt2', 'doubt'], 'orbitL', 10, focus='doubt2'), [['dust', cam('close', 'doubt2', 'push', 0)], ['idea', cam('close', 'doubt', 'in', 10)]],
  card={'big': 'FLOP', 'sub': 'A PRODUCT THAT FAILS', 'at': 'flop', 'color': 'berry'})
b('mock', BOARD2, "Even the shops aren't excited. Everybody agrees, a music player has to record. That's what customers want. At least, that's what everybody thinks.",
  [c('clerk', [-5.0, -3.4], 'cross', ['shrug', 'shops', 'facepalm', 'record'], prop='paper'), c('doubt', [-3.4, -2.4], 'smug', ['laugh', 'thinks'], face=-1)],
  cam('mid', ['clerk', 'doubt'], 'in', 15, focus='clerk'), [['record', cam('close', 'clerk', 'push', 0)]])
b('mock', BOARD, "Morita later wrote in his book that everybody gave him a hard time. But he's the boss, and he has a feeling. So he says: we build it anyway.",
  [c('morita', [-3.4, -2.4], 'hips', ['angry', 'wrote', 'sad', 'time', 'determined', 'anyway'], face=-1, prop='book'), c('doubt', [-5.0, -3.4], 'facepalm', ['shrug', 'anyway'])],
  cam('mid', ['morita', 'doubt'], 'in', 10, focus='morita'), [['feeling', cam('close', 'morita', 'push', 10)], ['anyway', cam('mid', ['morita', 'doubt'], 'out', 10)]],
  card={'big': '"BUILD IT ANYWAY"', 'sub': 'MORITA, THE BOSS', 'at': 'anyway', 'color': 'mint'})
b('mock', BOARD3, "Now it needs a name. And the name they choose is a funny one. Walkman. It's a play on the Pressman. A man who walks, and listens.",
  [c('morita', [-3.4, -2.4], 'present', ['think', 'name', 'proud', 'Walkman', 'point', 'walks'], face=-1, prop='walkman'), c('tech2', [-5.0, -3.4], 'laugh', ['clap', 'Pressman'])],
  cam('mid', ['morita', 'tech2'], 'orbitL', 10, focus='morita'), [['Walkman', cam('close', 'morita', 'push', 10)], ['listens', cam('mid', ['morita', 'tech2'], 'out', 10)]],
  card={'big': 'WALKMAN', 'sub': 'A PLAY ON "PRESSMAN"', 'at': 'Walkman', 'color': 'lemon'}, fx='flash')
b('mock', BOARD4, "Not everybody loves the name. Sony's sales offices in other countries say it sounds odd. So the first Walkmans get different names around the world.",
  [c('doubt2', [-5.0, -3.4], 'shrug', ['confused', 'odd', 'point', 'world'], prop='paper'), c('doubt', [-3.4, -2.4], 'facepalm', ['shrug', 'names'], face=-1)],
  cam('mid', ['doubt2', 'doubt'], 'in', 15, focus='doubt2'), [['odd', cam('close', 'doubt2', 'push', 10)], ['names', cam('close', 'doubt', 'in', -10)]])
b('mock', BOARD4, "In America it's called the Soundabout. In England, the Stowaway. In Sweden, the Freestyle. Imagine if your name changed every time you crossed a border.",
  [c('doubt', [-3.4, -2.4], 'present', ['point', 'America', 'wave', 'England', 'shrug', 'Sweden'], prop='sign:SOUNDABOUT', face=-1), c('doubt2', [-5.0, -3.4], 'laugh', ['cheer', 'border'])],
  cam('mid', ['doubt', 'doubt2'], 'orbitR', 10, focus='doubt'), [['England', cam('close', 'doubt', 'push', 10)], ['border', cam('mid', ['doubt', 'doubt2'], 'out', 10)]],
  card={'big': '3 NAMES', 'sub': 'SOUNDABOUT, STOWAWAY, FREESTYLE', 'at': 'Soundabout', 'color': 'slate'})

# ================= ESC1: the launch
b('esc1', LAB, "One more change. Sony gives the Walkman two headphone jacks. So two friends can share a song. And a little button, called Hotline, lets them talk to each other without taking the headphones off.",
  [c('tech2', [1.4, -0.8], 'present', ['count', 'jacks', 'point', 'share', 'wave', 'Hotline'], prop='walkman', face=-1), c('ohsone', [-1.2, -0.8], 'cheer', ['clap', 'friends', 'excited', 'talk'], hat=HP)],
  cam('mid', ['tech2', 'ohsone'], 'in', 10, focus='tech2'), [['Hotline', cam('close', 'tech2', 'push', -10)], ['talk', cam('close', 'ohsone', 'in', 10)]],
  card={'big': '2 JACKS + HOTLINE', 'sub': 'LISTEN TOGETHER', 'at': 'two', 'color': 'sky'})
b('esc1', FACTORY, "In nineteen seventy-nine, the first thirty thousand Walkmans are built in a factory. Boxes, belts, workers in blue. And Sony hopes somebody wants them.",
  [c('staff', [-1.2, -0.2], 'count', ['present', 'built', 'wave', 'factory', 'nervous', 'hopes'], prop='walkman', enter=[-6, -0.2])],
  cam('wide', 'staff', 'in', 10), [['factory', cam('mid', 'staff', 'orbitR', 10)], ['hopes', cam('close', 'staff', 'push', 0)]],
  card={'big': '30,000 BUILT', 'sub': 'THE FIRST BATCH', 'at': 'thirty', 'color': 'lemon'})
b('esc1', NEWS, "The day it goes on sale is the first of July. The price? About thirty-three thousand yen. That's about a hundred and fifty dollars. Sony shows it to the press. And the reporters just shrug.",
  [c('anchor', [-1.0, 0.2], 'talk', ['point', 'July', 'count', 'yen', 'present', 'press'], prop='walkman'), c('press', [1.6, 0.2], 'bored', ['shrug', 'shrug'], face=-1, enter=[6, 0.2], enterAt='reporters')],
  cam('mid', ['anchor', 'press'], 'in', 10, focus='anchor'), [['yen', cam('close', 'anchor', 'push', 0)], ['shrug', cam('close', 'press', 'in', -10)]],
  card={'big': 'JULY 1, 1979', 'sub': '¥33,000 (~$150)', 'at': 'July', 'color': 'mint'})
b('esc1', NEWS, "A music player you can't record on? Interesting. Not very. The press is unimpressed. Sony has a tough crowd.",
  [c('press', [1.6, 0.2], 'bored', ['laugh', 'Interesting', 'shrug', 'Not', 'cross', 'unimpressed'], face=-1, prop='paper'), c('anchor', [-1.0, 0.2], 'nervous', ['sad', 'crowd'], hat=HP, prop='walkman')],
  cam('mid', ['press', 'anchor'], 'orbitL', 10, focus='press'), [['Not', cam('close', 'press', 'push', 10)], ['crowd', cam('close', 'anchor', 'in', 0)]])
b('esc1', TOWN, "So Sony tries something new. Instead of explaining the Walkman, they show it. Sony workers walk through Tokyo wearing Walkmans. They hand headphones to strangers. Try it, they say.",
  [c('staff', [-1.6, -1.2], 'dance', ['wave', 'workers', 'point', 'Tokyo', 'present', 'strangers'], prop='walkman', enter=[-6, -1.2]), c('gran', [1.4, -1.2], 'confused', ['shock', 'strangers', 'cheer', 'say'], face=-1, prop='sign:TRY IT', enter=[6, -1.2], enterAt='hand')],
  cam('wide', ['staff', 'gran'], 'truckR', 10), [['Tokyo', cam('mid', 'staff', 'in', 10)], ['strangers', cam('close', 'gran', 'push', -10)]],
  card={'big': '"TRY IT"', 'sub': 'SONY HANDS OUT HEADPHONES', 'at': 'Try', 'color': 'lemon'})
b('esc1', PARK, "And people try it. Their eyes go wide. Music, right in their ears, while the world walks by. Nothing in a shop window can explain that feeling. You just have to hear it.",
  [c('gran', [-1.2, 0.2], 'dance', ['shock', 'eyes', 'cheer', 'ears', 'wink', 'hear'], hat=HP, prop='walkman'), c('comm', [1.4, 0.2], 'excited', ['dance', 'feeling'], face=-1, hat=HP, enter=[6, 0.2], enterAt='people')],
  cam('mid', ['gran', 'comm'], 'orbitR', 10, focus='gran'), [['ears', cam('close', 'gran', 'push', 10)], ['hear', cam('mid', ['gran', 'comm'], 'out', 10)]])
b('esc1', SHOP, "But at first, the shops stay quiet. According to some stories, barely three thousand Walkmans sell in the first month. The doubters feel pretty smart.",
  [c('clerk', [-1.2, -0.2], 'bored', ['sad', 'quiet', 'shrug', 'three'], prop='walkman'), c('doubt', [1.6, -0.2], 'smug', ['laugh', 'smart'], face=-1, prop='paper', enter=[6, -0.2], enterAt='doubters')],
  cam('wide', ['clerk', 'doubt'], 'in', 10, focus='clerk'), [['three', cam('mid', 'clerk', 'push', 0)], ['smart', cam('close', 'doubt', 'in', -10)]],
  card={'big': '~3,000', 'sub': 'FIRST MONTH, SOME ACCOUNTS SAY', 'at': 'three', 'color': 'slate'})
b('esc1', SHOP, "Then something happens. Somebody tries a Walkman. Tells a friend. That friend tells two more. And the word spreads from person to person like a song stuck in your head.",
  [c('fan', [-1.2, -0.2], 'excited', ['point', 'friend', 'wave', 'two', 'dance', 'head'], hat=HP, prop='walkman'), c('fan2', [1.4, -0.2], 'cheer', ['clap', 'spreads'], face=-1, hat=HP, prop='walkman', enter=[6, -0.2], enterAt='friend')],
  cam('wide', ['fan', 'fan2'], 'truckL', 10), [['two', cam('mid', ['fan', 'fan2'], 'in', 10)], ['head', cam('close', 'fan2', 'push', -10)]])
b('esc1', SHOP2, "By the end of the summer, the first thirty thousand are gone. Sold out. Sony expected about five thousand a month. Instead, they sold about thirty thousand in two months.",
  [c('clerk', [-1.2, -0.2], 'cheer', ['shock', 'summer', 'shrug', 'Sold', 'count', 'five'], prop='sign:SOLD OUT'), c('fan2', [1.4, -0.2], 'angry', ['sad', 'thirty'], face=-1, prop='money', enter=[6, -0.2], enterAt='Instead')],
  cam('wide', ['clerk', 'fan2'], 'in', 10, focus='clerk'), [['Sold', cam('mid', 'clerk', 'push', 10)], ['thirty', cam('close', 'fan2', 'in', -10)]],
  card={'big': 'SOLD OUT!', 'sub': '~30,000 IN 2 MONTHS', 'at': 'Sold', 'color': 'mint'}, fx='flash')
b('esc1', TOWN, "Soon the streets of Tokyo have a new sound. Or actually, no sound. Just people nodding their heads and singing along, completely out of tune. Because they can't hear themselves.",
  [c('fan', [-1.6, -1.2], 'dance', ['laugh', 'Tokyo', 'cheer', 'nodding', 'cry', 'tune'], hat=HP, prop='walkman', enter=[-6, -1.2]), c('fan2', [1.4, -1.2], 'dance', ['wave', 'singing'], face=-1, hat=HP, prop='walkman', enter=[6, -1.2], enterAt='Just')],
  cam('wide', ['fan', 'fan2'], 'truckR', 10), [['nodding', cam('mid', 'fan', 'in', 10)], ['tune', cam('close', 'fan2', 'push', -10)]])
b('esc1', BOARD2, "Back at Sony, the people who said it would flop are very quiet. One of them looks at the numbers. And then he asks Morita, very politely: can we order more?",
  [c('doubt', [-5.0, -3.4], 'embarrassed', ['nervous', 'quiet', 'shrug', 'numbers', 'sad', 'more'], prop='paper'), c('morita', [-3.4, -2.4], 'smug', ['wink', 'more'], face=-1, prop='walkman')],
  cam('mid', ['doubt', 'morita'], 'in', 15, focus='doubt'), [['numbers', cam('close', 'doubt', 'push', 10)], ['more', cam('close', 'morita', 'in', -10)]],
  card={'big': 'CAN WE ORDER MORE?', 'at': 'order', 'color': 'lemon'}, fx='shake')

# ================= ESC2: the world
b('esc2', HARBOUR, "And so the Walkman sets sail. In nineteen eighty it reaches America as the Soundabout. Other countries get theirs too, in boxes stacked high on big ships.",
  [c('staff', [-1.2, 0.2], 'wave', ['cheer', 'sets', 'point', 'America', 'present', 'ships'], prop='walkman')],
  cam('wide', 'staff', 'truckR', 10), [['America', cam('mid', 'staff', 'in', 10)], ['ships', cam('wide', 'staff', 'out', -10)]],
  card={'big': '1980', 'sub': 'THE WALKMAN GOES WORLDWIDE', 'at': 'eighty', 'color': 'sky'})
b('esc2', STATION, "Suddenly, a boring train ride isn't boring anymore. Everyone in the carriage is in their own little music bubble, tapping their feet. Nobody talks. Everybody grooves.",
  [c('comm', [-1.2, 0.4], 'dance', ['laugh', 'boring', 'wink', 'bubble', 'cheer', 'grooves'], hat=HP, prop='walkman'), c('fan2', [1.4, 0.4], 'dance', ['clap', 'talks'], face=-1, hat=HP, prop='walkman', enter=[6, 0.4], enterAt='Everyone')],
  cam('wide', ['comm', 'fan2'], 'truckR', 0), [['bubble', cam('mid', 'comm', 'in', 10)], ['grooves', cam('mid', ['comm', 'fan2'], 'orbitL', 0)]])
b('esc2', PARK, "People jog with it. Walk the dog with it. Do their chores with it. Every ordinary thing suddenly has a soundtrack, like a movie where you're the star.",
  [c('jog', [-1.2, 0.2], 'run', ['dance', 'jog', 'cheer', 'chores', 'wink', 'movie'], hat=HP, prop='walkman', move=[['jog', [0.2, 0.2]]]), c('gran', [1.6, 0.2], 'dance', ['laugh', 'star'], face=-1, hat=HP, prop='walkman')],
  cam('wide', ['jog', 'gran'], 'truckL', 10), [['chores', cam('mid', 'jog', 'in', 10)], ['star', cam('close', 'gran', 'push', 0)]])
b('esc2', BEACH, "The Walkman goes to the beach. It goes on bikes. It goes on skateboards. Anywhere you can walk, you can listen.",
  [c('fan', [-1.2, 0.2], 'dance', ['cheer', 'beach', 'run', 'bikes', 'excited', 'skateboards'], hat=HP, prop='walkman'), c('fan2', [1.4, 0.2], 'wave', ['dance', 'listen'], face=-1, hat=HP, prop='walkman')],
  cam('wide', ['fan', 'fan2'], 'truckR', 10), [['bikes', cam('mid', 'fan', 'in', 10)], ['listen', cam('wide', ['fan', 'fan2'], 'orbitL', 10)]])
b('esc2', HOME, "And the grown-ups? Well, even they get a little bit jealous. Because when the kids put on headphones, the house suddenly gets very, very quiet.",
  [c('gran', [-3.4, -3.9], 'think', ['laugh', 'grown-ups', 'sad', 'jealous', 'sleep', 'quiet'], hat=HP, prop='walkman')],
  cam('mid', 'gran', 'in', 15), [['jealous', cam('close', 'gran', 'push', 10)], ['quiet', cam('mid', 'gran', 'out', 15)]])
b('esc2', SHOP, "Shops that once ignored it now keep the Walkman right by the door. Parents, teenagers, grandmas. Everybody wants to listen to their own songs, their own way.",
  [c('clerk', [-1.2, -0.2], 'present', ['wave', 'door', 'point', 'Parents', 'cheer', 'songs'], prop='walkman'), c('gran', [1.4, -0.2], 'excited', ['dance', 'grandmas'], face=-1, hat=HP, prop='walkman', enter=[6, -0.2], enterAt='Parents')],
  cam('wide', ['clerk', 'gran'], 'truckL', 10), [['door', cam('mid', 'clerk', 'in', 10)], ['songs', cam('close', 'gran', 'push', -10)]])
b('esc2', STREET_N, "Sony's competitors see the crowds and think: we want a piece of this. Soon, there are other brands of little cassette players. But everybody still says Walkman.",
  [c('doubt2', [-1.6, -1.2], 'suspicious', ['think', 'competitors', 'point', 'piece', 'shrug', 'brands'], prop='walkman', enter=[-6, -1.2]), c('comm', [1.4, -1.2], 'dance', ['cheer', 'Walkman'], face=-1, hat=HP, prop='walkman', enter=[6, -1.2], enterAt='still')],
  cam('wide', ['doubt2', 'comm'], 'in', 10), [['brands', cam('mid', 'doubt2', 'push', 10)], ['Walkman', cam('close', 'comm', 'in', -10)]])
b('esc2', NEWS2, "Sony even makes a famous advertisement with a monkey. Just a monkey, sitting calmly, listening to music with headphones on. People love it. If it works for a monkey, it can work for you.",
  [c('anchor', [-1.0, 0.2], 'laugh', ['point', 'advertisement', 'shock', 'monkey', 'cheer', 'headphones'], hat=HP, prop='walkman'), c('press', [1.6, 0.2], 'laugh', ['clap', 'monkey'], face=-1, prop='paper', enter=[6, 0.2], enterAt='Just')],
  cam('mid', ['anchor', 'press'], 'orbitR', 10, focus='anchor'), [['monkey', cam('close', 'anchor', 'push', 0)], ['works', cam('mid', ['anchor', 'press'], 'out', 10)]],
  card={'big': 'THE MONKEY AD', 'sub': 'A CALM, HAPPY LISTENER', 'at': 'monkey', 'color': 'lemon'})

# ================= ESC3: the numbers
b('esc3', FACTORY, "And the Walkman factories keep running. Hundreds of thousands. Then millions. By the end of March nineteen ninety-nine, Sony has sold a hundred and eighty-six million cassette Walkmans.",
  [c('staff', [-1.2, -0.2], 'cheer', ['dance', 'running', 'count', 'millions', 'shock', 'Walkmans'], prop='walkman', enter=[-6, -0.2])],
  cam('wide', 'staff', 'in', 10), [['millions', cam('mid', 'staff', 'orbitR', 10)], ['Walkmans', cam('close', 'staff', 'push', 0)]],
  card={'big': '186 MILLION', 'sub': 'CASSETTE WALKMANS BY 1999', 'at': 'hundred', 'color': 'mint'}, fx='flash')
b('esc3', SCHOOL, "That's more than all the people living in Germany and France put together. And remember, these are just tape players with no record button.",
  [c('tech2', [0.25, -4.5], 'point', ['shock', 'Germany', 'count', 'France', 'laugh', 'button'], prop='book')],
  cam('wide', 'board', 'in', 0, h=2.2), [['Germany', cam('mid', 'tech2', 'push', 10)], ['button', cam('close', 'tech2', 'in', 0)]])
b('esc3', NEWS3, "If you add the newer models, the total is more than two hundred million cassette players. And the Walkman name gets bigger than Sony ever dreamed.",
  [c('anchor', [-1.0, 0.2], 'cheer', ['present', 'newer', 'count', 'million', 'dance', 'dreamed'], prop='walkman')],
  cam('mid', 'anchor', 'in', 10), [['million', cam('close', 'anchor', 'push', 0)]],
  card={'big': '200+ MILLION', 'sub': 'CASSETTE WALKMANS', 'at': 'million', 'color': 'lemon'}, fx='flash')
b('esc3', NEWS3, "Think about that for a second. Hundreds of millions of people, all walking around with their own personal soundtrack. And it all started with one man who wanted a quiet flight.",
  [c('anchor', [-1.0, 0.2], 'think', ['shock', 'Hundreds', 'point', 'soundtrack', 'proud', 'flight'], prop='walkman'), c('press', [1.6, 0.2], 'sleep', ['wave', 'quiet'], face=-1, hat=HP, enter=[6, 0.2], enterAt='Think')],
  cam('mid', ['anchor', 'press'], 'in', 10, focus='anchor'), [['soundtrack', cam('close', 'anchor', 'push', 0)], ['flight', cam('close', 'press', 'in', -10)]])
b('esc3', MUSEUM, "The idea changes how we listen to music for the next forty years. After the cassette, there are CD players. Then little players that hold thousands of songs. And later, phones.",
  [c('opera', [-1.2, 0.0], 'present', ['think', 'forty', 'point', 'CD', 'wave', 'phones'], prop='phone'), c('comm', [1.4, 0.0], 'wave', ['dance', 'phones'], face=-1, hat=HP, prop='phone')],
  cam('wide', ['opera', 'comm'], 'in', 10), [['CD', cam('mid', 'opera', 'push', 10)], ['phones', cam('wide', ['opera', 'comm'], 'orbitR', 10)]])
b('esc3', MUSEUM, "In twenty ten, thirty-one years after the first one, Sony stops making new cassette Walkmans. The cassette was out of style. But the idea, music that follows you everywhere, never went away.",
  [c('morita', [-1.2, 0.0], 'sad', ['wave', 'twenty', 'think', 'cassette', 'proud', 'everywhere'], prop='walkman', enter=[-6, 0.0])],
  cam('mid', 'morita', 'in', 10), [['cassette', cam('close', 'morita', 'push', 0)], ['everywhere', cam('wide', 'morita', 'out', 10)]],
  card={'big': '2010', 'sub': 'AFTER 31 YEARS', 'at': 'twenty', 'color': 'slate'})

# ================= YOUSEE
b('yousee', SCHOOL, "You see, here's the funny part. The doubters were thinking about what the Walkman couldn't do. No recording. No speaker. No sharing it with the whole room.",
  [c('tech2', [0.25, -4.5], 'point', ['present', 'doubters', 'shrug', 'recording', 'cross', 'speaker', 'sad', 'room'], prop='book')],
  cam('wide', 'board', 'in', 0, h=2.2), [['doubters', cam('mid', 'tech2', 'push', 10)], ['room', cam('close', 'tech2', 'orbitL', 0)]])
b('yousee', SCHOOL, "But that was the whole point. By doing less, it could be smaller, lighter and cheaper. It did one thing, played your music for you, and it did it perfectly.",
  [c('tech2', [0.25, -4.5], 'proud', ['wink', 'point', 'cheer', 'perfectly'], prop='walkman')],
  cam('wide', 'board', 'in', 0, h=2.2), [['smaller', cam('mid', 'tech2', 'push', 10)], ['perfectly', cam('close', 'tech2', 'in', 0)]],
  card={'big': 'DOING LESS', 'sub': 'WAS THE POINT', 'at': 'less', 'color': 'mint'})
b('yousee', SCHOOL, "Think of it like a spoon. A spoon doesn't cut, doesn't stab, doesn't open cans. It only does one job. But everybody loves their spoon, because it does that job really well.",
  [c('tech2', [0.25, -4.5], 'present', ['think', 'spoon', 'shrug', 'cut', 'laugh', 'well'], prop='coffee')],
  cam('wide', 'board', 'in', 0, h=2.2), [['cut', cam('mid', 'tech2', 'push', 10)], ['well', cam('close', 'tech2', 'orbitR', 0)]])
b('yousee', CONCERT, "And Masaru Ibuka? He just wanted to listen to opera on a plane without bothering anybody. He ended up changing music for the whole planet.",
  [c('ibuka', [-1.0, 0.2], 'proud', ['wave', 'opera', 'dance', 'bothering', 'cheer', 'planet'], hat=HP, prop='walkman', enter=[-6, 0.2])],
  cam('wide', 'ibuka', 'in', 10), [['opera', cam('mid', 'ibuka', 'orbitR', 10)], ['planet', cam('close', 'ibuka', 'push', 0)]])

# ================= PAYOFF
b('payoff', BOARD2, "So the people who said it would flop? They had good reasons. A music player with no record button. It sounded silly. And it sold about two hundred million.",
  [c('doubt', [-5.0, -3.4], 'facepalm', ['shock', 'flop', 'cry', 'silly', 'fall', 'million'], prop='paper'), c('morita', [-3.4, -2.4], 'smug', ['wink', 'million'], face=-1, prop='walkman', hat=HP)],
  cam('mid', ['doubt', 'morita'], 'in', 15, focus='doubt'), [['silly', cam('close', 'doubt', 'push', 10)], ['million', cam('close', 'morita', 'in', -10)]],
  card={'big': '"IT WILL FLOP"', 'sub': '→ 200 MILLION SOLD', 'at': 'flop', 'color': 'berry'}, fx='shake')
b('payoff', BOARD3, "Let's recap. A man wanted opera on a plane. His engineers took a tiny recorder and took out the part that records. The boss ignored the doubters. And the world couldn't stop listening.",
  [c('morita', [-3.4, -2.4], 'present', ['point', 'recap', 'wave', 'engineers', 'cheer', 'listening'], face=-1, hat=HP, prop='walkman'), c('ibuka', [-5.0, -3.4], 'dance', ['clap', 'listening'], hat=HP)],
  cam('mid', ['morita', 'ibuka'], 'orbitL', 10, focus='morita'), [['engineers', cam('close', 'morita', 'push', 10)], ['listening', cam('mid', ['morita', 'ibuka'], 'out', 10)]])
b('payoff', PARK, "A gadget that couldn't record anything. And everybody who said it would flop still got to hear it. Through headphones. Very loud.",
  [c('doubt', [-1.2, 0.2], 'dance', ['cry', 'record', 'cheer', 'flop', 'dance', 'loud'], hat=HP, prop='walkman'), c('comm', [1.4, 0.2], 'laugh', ['clap', 'loud'], face=-1, hat=HP, prop='walkman')],
  cam('wide', ['doubt', 'comm'], 'in', 10, focus='doubt'), [['flop', cam('mid', 'doubt', 'push', 10)], ['loud', cam('close', 'comm', 'in', 0)]], fx='flash')
b('outro', PARK, "Follow for more true stories like this.",
  [c('morita', [-1.6, 0.0], 'wave', prop='walkman'), c('ibuka', [0.0, 0.1], 'wave', hat=HP, prop='walkman'), c('doubt', [1.6, 0.2], 'facepalm', hat=HP, face=-1)],
  cam('wide', ['morita', 'ibuka', 'doubt'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

# ---- sanity: every trigger word must occur in the narration
def words(s): return [w.strip(".,?!:;\"'").lower() for w in re.split(r'\s+', s)] + [w.lower() for w in re.split(r'[^A-Za-z\'-]+', s)]
for i, d in enumerate(B):
    ws = set(words(d['say']))
    def chk(w, where):
        if w.lower().strip(".,?!") not in ws and not any(w.lower() in x for x in ws): print('WARN beat', i, where, 'word not in say:', w)
    for ch in d['cast']:
        for k in range(1, len(ch.get('then', [])), 2): chk(ch['then'][k], ch['id'] + ' then')
        for w, _ in ch.get('move', []): chk(w, ch['id'] + ' move')
        if 'enterAt' in ch: chk(ch['enterAt'], ch['id'] + ' enterAt')
    for w, _ in d.get('cams', []): chk(w, 'cams')
    cd = d.get('card')
    if cd and isinstance(cd.get('at'), str): chk(cd['at'], 'card')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'sony_walkman_no_record_button', 'long': True,
  'highlight': ['Walkman', 'flop', 'Sony', 'Ibuka', 'Morita', 'record', 'thirty', 'million', 'Pressman', 'headphones', 'Hotline', 'sold', 'speaker'],
  'caps': [['nineteen seventy-nine', '1979'], ['nineteen eighty', '1980'], ['nineteen ninety-nine', '1999'], ['twenty ten', '2010'],
           ['thirty-three thousand yen', '¥33,000'], ['a hundred and fifty dollars', '$150'], ['hundred and eighty-six million', '186 million'],
           ['two hundred million', '200 million'], ['about thirty thousand', '~30,000'], ['five thousand', '5,000'], ['thirty thousand', '30,000'],
           ['three thousand', '3,000'], ['a thousand dollars', '$1,000'], ['thirty-one years', '31 years'], ['forty years', '40 years']],
  'cast': CAST,
  'thumb': {'top': 'SONY\'S BOSSES SAID', 'big': 'IT WILL FLOP', 'pill': 'THEN IT SOLD 200 MILLION', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'doubt', 'pose': 'laugh', 'prop': 'walkman', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
