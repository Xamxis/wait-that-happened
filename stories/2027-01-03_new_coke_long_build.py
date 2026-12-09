# Generator for the 2027-01-03 long video (New Coke, 1985), 3D "cine" style, landscape. Made 2026-12-10 as stock (Vorrat).
# python3 stories/2027-01-03_new_coke_long_build.py <out.json>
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
SODAS = lambda at: [{'type': 'soda', 'at': [at[0] + i * .18, at[1]], 'y': .95, 'col': '#d8302a' if i % 2 else '#2a5bd8'} for i in range(5)]
PHARM = {'type': 'town', 'sign': 'PHARMACY', 'window': 'SODA  5 CENTS', 'golden': True}
COKEBOARD = {'type': 'boardroom', 'sign': 'COCA-COLA', 'screen': 'COKE vs PEPSI\nWE ARE LOSING'}
COKEBOARD2 = {'type': 'boardroom', 'sign': 'COCA-COLA', 'screen': 'NEW RECIPE?'}
COKEBOARD3 = {'type': 'boardroom', 'sign': 'COCA-COLA', 'screen': 'CALLS TODAY\n8,000'}
COKEBOARD4 = {'type': 'boardroom', 'sign': 'COCA-COLA', 'screen': 'BRING IT\nBACK?'}
PEPSIBOARD = {'type': 'boardroom', 'sign': 'PEPSI', 'screen': 'THEY BLINKED!'}
PEPSIBOARD2 = {'type': 'boardroom', 'sign': 'PEPSI', 'screen': 'UH OH'}
TASTE = {'type': 'diner', 'sign': 'TASTE TEST', 'props': [{'type': 'soda', 'at': [-1.0, -2.9], 'y': .9}, {'type': 'soda', 'at': [0.6, -2.9], 'y': .9, 'col': '#2a5bd8'}]}
MALL = {'type': 'supermarket', 'sign': 'TASTE CHALLENGE', 'props': [{'type': 'vendingMachine', 'at': [2.6, -1.6]}, {'type': 'soda', 'at': [0.2, -1.2], 'col': '#2a5bd8'}]}
LAB = {'type': 'lab', 'board': 'SWEETER\nRECIPE', 'props': [{'type': 'testTubes', 'at': [2.2, -1.6]}, {'type': 'soda', 'at': [-2.0, -1.6], 'y': .9}]}
STAGE = {'type': 'concert', 'screen': 'NEW COKE\nAPRIL 23, 1985'}
NEWS = {'type': 'newsroom', 'screen': 'COKE CHANGES\nITS RECIPE', 'sign': 'EVENING NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'BREAKING NEWS\nOLD COKE IS BACK', 'sign': 'SPECIAL REPORT'}
STORE = {'type': 'supermarket', 'sign': 'SUPERMARKET', 'props': [{'type': 'cardboardBox', 'at': [-2.6, -1.4]}, {'type': 'cardboardBox', 'at': [-2.9, -1.8], 's': 1.2}]}
HOTLINE = {'type': 'startup', 'sign': 'COKE HOTLINE', 'board': 'CALLS PER DAY\n400 > 1,500 > 8,000', 'props': [{'type': 'rotaryPhone', 'at': [1.6, -1.6], 'y': .8}]}
PARK = {'type': 'park', 'props': [{'type': 'billboard', 'at': [3.5, -6.0]}]}
TOWN = {'type': 'town', 'sign': 'SEATTLE', 'window': 'OLD COLA DRINKERS'}
COURT = {'type': 'courtroom'}
LIVING = {'type': 'living', 'screen': 'SPECIAL\nREPORT'}
HQ = {'type': 'hq', 'sign': 'COCA-COLA'}
FACTORY = {'type': 'factory', 'col': '#c8352b', 'text': 'COKE CLASSIC', 'props': [{'type': 'conveyor', 'at': [0, -3.2]}, {'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'container', 'at': [4.5, -4.5]}]}
SENATE = {'type': 'courtroom'}
CASTLE = {'type': 'museum', 'sign': 'COLA HISTORY', 'props': [{'type': 'column', 'at': [0.0, -1.2], 's': .45}, {'type': 'soda', 'at': [0.0, -1.2], 'y': .95, 's': 3}]}
LOT = {'type': 'lot', 'props': [{'type': 'vendingMachine', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [2.8, -1.4]}]}
STADIUM = {'type': 'stadium', 'score': 'CLASSIC 1  NEW 0'}

CAST = {
 'goiz': {'preset': 'ceo2', 'skin': '#e9b48c', 'hair': '#2e211b', 'hairStyle': 'slick', 'jacket': '#1f2d4a', 'tie': '#d8302a', 'shirt': '#ffffff', 'beard': False, 'glasses': False, 'earrings': False, 'lashes': False},
 'keough': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#e8e8e8', 'hairStyle': 'swoop', 'jacket': '#6a6a78', 'tie': '#d8302a', 'build': 'round', 'beard': False, 'glasses': True},
 'enrico': {'preset': 'banker1', 'skin': '#f0c8a8', 'hair': '#3b2416', 'hairStyle': 'swoop', 'vest': '#2a5bd8', 'tie': '#7fd3ff', 'mustache': True},
 'pepsi2': {'preset': 'lawyer2', 'jacket': '#2a5bd8', 'tie': '#ffffff'},
 'chemist': {'preset': 'scientist2', 'shirt': '#ffd23f'},
 'mullins': {'preset': 'grandpa1', 'shirt': '#d8302a', 'vest': '#3a3356', 'hat': {'type': 'cap', 'color': '#d8302a'}},
 'tester1': {'preset': 'student1', 'shirt': '#2fd6a3', 'hairStyle': 'ponytail', 'hair': '#6b4630'},
 'tester2': {'preset': 'tourist1', 'shirt': '#ff8a3d'},
 'grandma': {'preset': 'grandma2', 'dress': '#6b4de6'},
 'operator': {'preset': 'clerk1', 'hat': {'type': 'headset', 'color': '#3a3356'}, 'shirt': '#ffffff'},
 'anchor': {'preset': 'host1', 'jacket': '#3a3356', 'tie': '#ffd23f'},
 'judge': {'preset': 'judge1'},
 'senator': {'preset': 'lawyer1', 'jacket': '#3b4f7a', 'tie': '#d8302a', 'hair': '#c8c8c8'},
 'pharm': {'preset': 'inventor1', 'mustache': True, 'hair': '#5a3a20', 'outfit': 'apron'},
 'fan': {'preset': 'student2', 'shirt': '#d8302a'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK
b('hook', NEWS2, "Coca-Cola once changed its secret recipe. America went crazy.",
  [c('anchor', [0.7, -0.5], 'shock', ['point', 'America'], prop='paper', face=-1), c('fan', [-1.6, -0.6], 'angry', ['slam', 'crazy'], prop='can:NEW', enter=[-6, -0.6])],
  cam('mid', ['fan', 'anchor'], 'in', 10, focus='fan'), [['America', cam('close', 'fan', 'push', 10)]],
  card={'big': 'NEW RECIPE?!', 'sub': 'AMERICA WENT CRAZY', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', TOWN, "People protested in the streets. They poured the new drink down the drain. They took the company to court.",
  [c('mullins', [-1.6, -1.2], 'angry', ['present', 'poured', 'point', 'court'], prop='sign:BRING IT BACK'), c('fan', [0.4, -1.2], 'disgust', ['angry', 'court'], prop='can:NEW', face=-1, enter=[5, -1.2])],
  cam('wide', ['mullins', 'fan'], 'truckR', 10), [['poured', cam('mid', 'fan', 'in', -10)], ['court', cam('close', 'mullins', 'push', 10)]],
  card={'big': 'DOWN THE DRAIN', 'at': 'poured', 'color': 'slate'})
b('hook', HOTLINE, "The phones rang up to eight thousand times a day. And after just seventy-nine days, Coca-Cola had to say sorry.",
  [c('operator', [0.6, -0.9], 'phone', ['scared', 'eight', 'dizzy', 'sorry'], prop='phone', face=-1), c('keough', [-1.8, -1.2], 'nervous', ['embarrassed', 'sorry'], enter=[-6, -1.2], enterAt='after')],
  cam('mid', ['operator', 'keough'], 'in', 15, focus='operator'), [['eight', cam('close', 'operator', 'push', -10)], ['sorry', cam('close', 'keough', 'in', 10)]],
  card={'big': '79 DAYS', 'sub': 'THEN THEY SAID SORRY', 'at': 'seventy-nine', 'color': 'lemon'}, fx='shake')
b('hook', STAGE, "This is the true story of New Coke. The drink that was supposed to beat Pepsi, and instead started a soda war.",
  [c('goiz', [-1.0, 0.2], 'present', ['proud', 'supposed', 'shock', 'war'], prop='can:NEW'), c('enrico', [1.4, 0.4], 'smug', ['laugh', 'instead'], prop='bluecan:PEPSI', face=-1, enter=[6, 0.4], enterAt='Pepsi')],
  cam('wide', ['goiz', 'enrico'], 'orbitR', -10, focus='goiz'), [['Pepsi', cam('mid', 'enrico', 'in', 10)], ['war', cam('mid', ['goiz', 'enrico'], 'out', 0)]],
  card={'big': 'NEW COKE', 'sub': 'THE SODA WAR', 'at': 'New', 'color': 'berry'})

# ================= SETUP 1: the recipe and the problem
b('setup', PHARM, "Let's go back. Way back. To eighteen eighty-six. A pharmacist in Atlanta mixes up a sweet, fizzy drink. He calls it Coca-Cola.",
  [c('pharm', [-1.6, -1.2], 'think', ['excited', 'mixes', 'present', 'Coca-Cola'], prop='can:COLA', enter=[-6, -1.2])],
  cam('wide', 'pharm', 'truckR', 10), [['mixes', cam('mid', 'pharm', 'in', 20)], ['Coca-Cola', cam('close', 'pharm', 'push', 0)]],
  card={'big': '1886', 'sub': 'THE FIRST COCA-COLA', 'at': 'eighteen', 'color': 'lemon'})
b('setup', PHARM, "A pharmacist is someone who sells medicine. But this drink becomes way more popular than any medicine.",
  [c('pharm', [-1.6, -1.2], 'pitch', ['point', 'medicine', 'cheer', 'popular'], prop='can:COLA'), c('tester1', [0.4, -1.2], 'excited', ['dance', 'popular'], prop='can:COLA', face=-1, enter=[5, -1.2], enterAt='drink')],
  cam('mid', ['pharm', 'tester1'], 'orbitL', 15, focus='pharm'), [['popular', cam('mid', 'tester1', 'in', -10)]])
b('setup', PHARM, "Soon you can buy it everywhere. In shops, at baseball games, at the movies. Over the years, Coke becomes one of the most famous drinks on the planet.",
  [c('tester1', [-1.6, -1.2], 'dance', ['present', 'baseball', 'cheer', 'planet'], prop='can:COLA'), c('fan', [0.4, -1.2], 'excited', ['clap', 'planet'], prop='can:COLA', face=-1, enter=[5, -1.2])],
  cam('wide', ['tester1', 'fan'], 'orbitR', 10), [['baseball', cam('mid', 'tester1', 'in', 10)], ['planet', cam('wide', ['tester1', 'fan'], 'crane', 0)]],
  card={'big': 'WORLD FAMOUS', 'at': 'planet', 'color': 'mint'})
b('setup', CASTLE, "For almost one hundred years, the recipe stays a secret. And it stays the same. People love it exactly the way it is.",
  [c('fan', [-1.6, 0.6], 'present', ['wink', 'secret', 'cheer', 'love'], prop='can:COKE'), c('grandma', [1.2, 0.6], 'proud', ['clap', 'love'], prop='can:COKE', face=-1)],
  cam('wide', ['fan', 'grandma'], 'crane', 0), [['secret', cam('close', 'fan', 'push', 10)], ['love', cam('mid', ['fan', 'grandma'], 'in', 10)]],
  card={'big': 'TOP SECRET', 'sub': 'THE RECIPE', 'at': 'secret', 'color': 'berry'})
b('setup', CASTLE, "After World War Two, about six out of every ten colas people drink are Coca-Cola. Coke is the king of soda.",
  [c('fan', [-1.6, 0.6], 'count', ['proud', 'king'], prop='money'), c('grandma', [1.2, 0.6], 'cheer', ['dance', 'king'], prop='can:COKE', face=-1)],
  cam('mid', ['fan', 'grandma'], 'orbitR', 10), [['six', cam('close', 'fan', 'in', 10)], ['king', cam('wide', ['fan', 'grandma'], 'out', 0)]],
  card={'big': '6 OUT OF 10', 'sub': 'COLAS WERE COKE', 'at': 'six', 'color': 'lemon'})
b('setup', PEPSIBOARD2, "But there's another cola. A blue one. It's called Pepsi. And Pepsi wants the crown.",
  [c('enrico', [-5.0, -3.4], 'suspicious', ['smug', 'Pepsi', 'point', 'crown'], prop='bluecan:PEPSI'), c('pepsi2', [-3.6, -2.6], 'nervous', ['excited', 'crown'], face=-1)],
  cam('mid', ['enrico', 'pepsi2'], 'in', 20, focus='enrico'), [['Pepsi', cam('close', 'enrico', 'push', 10)], ['crown', cam('mid', ['enrico', 'pepsi2'], 'orbitL', -10)]],
  card={'big': 'PEPSI', 'sub': 'WANTS THE CROWN', 'at': 'Pepsi', 'color': 'sky'})
b('setup', MALL, "So Pepsi tries a sneaky trick. They set up tables in shopping malls. You get two cups with no labels. You taste both, and pick your favorite.",
  [c('pepsi2', [0.2, -1.0], 'pitch', ['present', 'two', 'point', 'favorite'], prop='bluecan:???'), c('tester1', [-1.2, -0.6], 'think', ['confused', 'taste', 'excited', 'favorite'], prop='coffee', enter=[-6, -0.6])],
  cam('wide', ['pepsi2', 'tester1'], 'truckL', 10), [['two', cam('mid', 'tester1', 'in', 10)], ['favorite', cam('close', 'pepsi2', 'push', -10)]],
  card={'big': 'BLIND TASTE TEST', 'sub': 'NO LABELS', 'at': 'two', 'color': 'sky'})
b('setup', MALL, "It's called the Pepsi Challenge. And here's the problem for Coke. Lots of people pick Pepsi.",
  [c('tester1', [-1.2, -0.6], 'excited', ['cheer', 'Lots'], prop='bluecan:PEPSI'), c('pepsi2', [0.2, -1.0], 'laugh', ['dance', 'Lots'], prop='sign:PEPSI WINS', face=-1)],
  cam('mid', ['tester1', 'pepsi2'], 'in', 10), [['problem', cam('close', 'tester1', 'push', 10)], ['Lots', cam('wide', ['tester1', 'pepsi2'], 'orbitR', 10)]],
  card={'big': 'PEPSI CHALLENGE', 'at': 'Pepsi', 'color': 'sky'}, fx='shake')
b('setup', MALL, "Why? Pepsi is a little sweeter. And when you only take one small sip, sweeter usually wins.",
  [c('tester1', [-1.2, -0.6], 'think', ['wink', 'sweeter', 'present', 'wins'], prop='bluecan:PEPSI')],
  cam('close', 'tester1', 'in', 10), [['sip', cam('extreme', 'tester1', 'push', 0)], ['wins', cam('mid', 'tester1', 'out', 10)]],
  card={'big': 'ONE SIP', 'sub': 'SWEETER WINS', 'at': 'sip', 'color': 'lemon'})
b('setup', LAB, "So Coke runs its own secret blind tests. Surely people will pick Coke, right? Nope. Same result. Lots of people pick Pepsi.",
  [c('chemist', [-1.2, -0.8], 'present', ['think', 'Surely', 'shock', 'Nope', 'facepalm', 'Pepsi'], prop='bluecan:PEPSI'), c('tester2', [1.0, -1.0], 'excited', ['cheer', 'Pepsi'], prop='bluecan:???', face=-1, enter=[5, -1.0])],
  cam('mid', ['chemist', 'tester2'], 'in', 10, focus='chemist'), [['Nope', cam('close', 'chemist', 'push', 10)], ['Pepsi', cam('mid', ['chemist', 'tester2'], 'orbitR', 10)]],
  card={'big': 'NOPE', 'sub': 'SAME RESULT', 'at': 'Nope', 'color': 'berry'}, fx='shake')
b('setup', COKEBOARD, "At Coca-Cola, the bosses are worried. Year after year, Coke is losing more and more drinkers to Pepsi.",
  [c('goiz', [-5.0, -3.4], 'nervous', ['facepalm', 'losing']), c('keough', [-3.6, -2.6], 'sad', ['point', 'Pepsi'], prop='paper', face=-1)],
  cam('mid', ['goiz', 'keough'], 'in', 20, focus='goiz'), [['losing', cam('close', 'goiz', 'push', 10)]],
  card={'big': 'LOSING', 'sub': 'YEAR AFTER YEAR', 'at': 'losing', 'color': 'berry'})
b('setup', COKEBOARD, "For Coke, that feels terrible. Imagine your favorite team losing to the team next door. Every single year. And the other team's fans laughing at you.",
  [c('keough', [-3.6, -2.6], 'sad', ['cry', 'losing', 'angry', 'laughing'], prop='ball', face=-1), c('goiz', [-5.0, -3.4], 'facepalm', ['angry', 'laughing'])],
  cam('mid', ['goiz', 'keough'], 'orbitR', 10, focus='keough'), [['losing', cam('close', 'keough', 'push', -10)], ['laughing', cam('close', 'goiz', 'in', 10)]])
b('setup', COKEBOARD, "By the early nineteen-eighties, Coke's share is down to less than a quarter. Imagine a pizza cut in four. Coke used to have more than half. Now it has less than one slice.",
  [c('goiz', [-5.0, -3.4], 'shock', ['count', 'pizza', 'cry', 'slice'], prop='paper'), c('keough', [-3.6, -2.6], 'facepalm', ['shock', 'slice'], face=-1)],
  cam('mid', ['goiz', 'keough'], 'orbitL', 10), [['pizza', cam('close', 'goiz', 'in', 10)], ['slice', cam('close', 'keough', 'push', -10)]],
  card={'big': 'LESS THAN 1/4', 'sub': 'OF ALL COLAS', 'at': 'quarter', 'color': 'berry'}, fx='shake')
b('setup', COKEBOARD, "The big boss of Coca-Cola is a man named Roberto Goizueta. He's a chemist, and he's not afraid of big moves.",
  [c('goiz', [-5.0, -3.4], 'determined', ['proud', 'chemist', 'point', 'moves'], prop='can:COKE'), c('keough', [-3.6, -2.6], 'idle', ['clap', 'moves'], face=-1)],
  cam('close', 'goiz', 'in', 15), [['chemist', cam('mid', 'goiz', 'orbitR', 10)]],
  card={'big': 'ROBERTO GOIZUETA', 'sub': 'BOSS OF COCA-COLA', 'at': 'Roberto', 'color': 'mint'})
b('setup', COKEBOARD2, "His partner is the company president, Donald Keough. Together, they ask a dangerous question. What if we change the recipe?",
  [c('keough', [-3.6, -2.6], 'wave', ['think', 'question'], face=-1, enter=[0, -0.8]), c('goiz', [-5.0, -3.4], 'think', ['point', 'change'], prop='can:COKE')],
  cam('mid', ['goiz', 'keough'], 'in', 15, focus='keough'), [['question', cam('close', 'goiz', 'push', 10)]],
  card={'big': 'DONALD KEOUGH', 'sub': 'PRESIDENT', 'at': 'Donald', 'color': 'mint'})
b('setup', COKEBOARD2, "Remember, nobody has changed the taste of Coke in ninety-nine years. That's like changing the rules of soccer.",
  [c('keough', [-3.6, -2.6], 'scared', ['nervous', 'soccer'], prop='ball', face=-1), c('goiz', [-5.0, -3.4], 'shrug', ['wink', 'soccer'])],
  cam('mid', ['goiz', 'keough'], 'orbitR', 10), [['soccer', cam('close', 'keough', 'push', -10)]],
  card={'big': '99 YEARS', 'sub': 'SAME TASTE', 'at': 'ninety-nine', 'color': 'lemon'})

# ================= SETUP 2: the new recipe and the tests
b('setup', LAB, "So the Coke scientists get to work. They mix and test new recipes. And the one they like best is sweeter. A lot like Pepsi.",
  [c('chemist', [-1.2, -0.8], 'type', ['present', 'sweeter', 'wink', 'Pepsi'], prop='can:TEST'), c('goiz', [1.0, -1.0], 'think', ['excited', 'best'], face=-1, enter=[5, -1.0])],
  cam('wide', ['chemist', 'goiz'], 'in', 10, focus='chemist'), [['sweeter', cam('close', 'chemist', 'push', 10)], ['Pepsi', cam('mid', 'goiz', 'in', -10)]],
  card={'big': 'SWEETER', 'sub': 'THE NEW RECIPE', 'at': 'sweeter', 'color': 'lemon'})
b('setup', TASTE, "Then they test it. On almost two hundred thousand people. That's like filling a giant stadium. Twice.",
  [c('tester1', [-1.4, -2.4], 'excited', ['count', 'hundred', 'cheer', 'Twice'], prop='can:NEW'), c('tester2', [0.4, -2.4], 'think', ['clap', 'Twice'], prop='can:OLD', face=-1)],
  cam('wide', ['tester1', 'tester2'], 'truckR', 10), [['hundred', cam('mid', ['tester1', 'tester2'], 'in', 10)], ['Twice', cam('close', 'tester2', 'push', -10)]],
  card={'big': '~200,000', 'sub': 'TASTE TESTERS', 'at': 'two', 'color': 'lemon'})
b('setup', TASTE, "And the results are amazing. In the tests, most people like the new recipe better than old Coke. And better than Pepsi too.",
  [c('tester1', [-1.4, -2.4], 'cheer', ['dance', 'better'], prop='can:NEW'), c('tester2', [0.4, -2.4], 'disgust', ['shrug', 'Pepsi'], prop='bluecan:PEPSI', face=-1), c('chemist', [2.2, -2.8], 'proud', ['clap', 'amazing'], prop='paper', face=-1)],
  cam('wide', ['tester1', 'tester2', 'chemist'], 'in', 0), [['new', cam('close', 'tester1', 'push', 10)], ['Pepsi', cam('mid', ['tester2', 'chemist'], 'orbitL', -10)]],
  card={'big': 'NEW WINS!', 'at': 'new', 'color': 'mint'})
b('setup', TASTE, "But the testers were asked about taste. Nobody really asked them the big question. How would you feel if the old Coke disappeared forever?",
  [c('chemist', [2.2, -2.8], 'think', ['nervous', 'Nobody', 'shock', 'forever'], prop='paper', face=-1), c('tester2', [0.4, -2.4], 'idle', ['sad', 'disappeared'], prop='can:OLD', face=-1)],
  cam('mid', ['chemist', 'tester2'], 'in', 10, focus='chemist'), [['Nobody', cam('close', 'chemist', 'push', -10)], ['forever', cam('close', 'tester2', 'in', 10)]],
  card={'big': 'GONE FOREVER?', 'sub': 'NOBODY ASKED THIS', 'at': 'forever', 'color': 'berry'}, fx='shake')
b('setup', COKEBOARD2, "Here's the crazy part. Coke doesn't just add a new drink. They take the old one away. Completely. No more old Coke in the shops.",
  [c('goiz', [-5.0, -3.4], 'present', ['slam', 'away', 'cross', 'shops'], prop='can:NEW'), c('keough', [-3.6, -2.6], 'thumbs', ['nervous', 'Completely'], face=-1)],
  cam('mid', ['goiz', 'keough'], 'in', 15), [['away', cam('close', 'goiz', 'push', 10)], ['shops', cam('mid', ['goiz', 'keough'], 'orbitR', 10)]],
  card={'big': 'OLD COKE: GONE', 'at': 'away', 'color': 'berry'}, fx='shake')

# ================= MOCK: the launch and Pepsi's party
b('mock', STAGE, "April twenty-third, nineteen eighty-five. Coca-Cola invites reporters to a big press event in New York. Lights. Cameras. Music.",
  [c('goiz', [-1.0, 0.2], 'wave', ['proud', 'Lights', 'cheer', 'Music'], prop='can:NEW', enter=[-6, 0.2]), c('anchor', [1.6, 0.4], 'talk', ['point', 'Cameras'], prop='mic', face=-1)],
  cam('wide', ['goiz', 'anchor'], 'crane', 0), [['Lights', cam('mid', 'goiz', 'in', 10)], ['Music', cam('wide', ['goiz', 'anchor'], 'orbitR', 10)]],
  card={'big': 'APRIL 23, 1985', 'at': 'April', 'color': 'lemon'})
b('mock', STAGE, "Mister Goizueta holds up the new Coke. He says it tastes smoother, rounder, and bolder. And he calls it, quote, the surest move ever made.",
  [c('goiz', [-1.0, 0.2], 'present', ['proud', 'smoother', 'dance', 'rounder', 'point', 'surest'], prop='can:NEW')],
  cam('mid', 'goiz', 'in', 15), [['smoother', cam('close', 'goiz', 'push', 0)], ['surest', cam('mid', 'goiz', 'orbitL', -10)]],
  card={'big': '"THE SUREST MOVE"', 'sub': 'EVER MADE', 'at': 'surest', 'color': 'mint'})
b('mock', NEWS, "The news is everywhere. Coke changed its recipe. Every TV station talks about it.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'recipe', 'shock', 'Every'], prop='paper', face=-1)],
  cam('mid', 'anchor', 'in', -10), [['recipe', cam('close', 'anchor', 'push', 0)]])
b('mock', TOWN, "Reporters go out on the street and ask people. What do you think of the new Coke? And the answers are, let's say, not great.",
  [c('anchor', [0.6, -1.4], 'talk', ['present', 'think', 'point', 'answers'], prop='mic', face=-1, enter=[5, -1.4]), c('tester2', [-1.6, -1.2], 'disgust', ['shrug', 'answers', 'facepalm', 'great'], prop='can:NEW')],
  cam('mid', ['anchor', 'tester2'], 'in', 10), [['think', cam('close', 'tester2', 'push', 10)], ['great', cam('mid', ['anchor', 'tester2'], 'orbitL', 10)]],
  card={'big': 'NOT GREAT', 'at': 'great', 'color': 'slate'})
b('mock', PEPSIBOARD, "And over at Pepsi? They are partying. The Pepsi boss, Roger Enrico, gives all his workers a day off. A holiday. Just to celebrate.",
  [c('enrico', [-5.0, -3.4], 'laugh', ['cheer', 'day', 'dance', 'celebrate'], prop='bluecan:PEPSI'), c('pepsi2', [-3.6, -2.6], 'dance', ['cheer', 'holiday'], prop='sign:DAY OFF!', face=-1)],
  cam('mid', ['enrico', 'pepsi2'], 'in', 20, focus='enrico'), [['Roger', cam('close', 'enrico', 'push', 10)], ['holiday', cam('mid', ['enrico', 'pepsi2'], 'orbitL', -10)]],
  card={'big': 'DAY OFF!', 'sub': 'PEPSI CELEBRATES', 'at': 'day', 'color': 'sky'}, fx='shake')
b('mock', PEPSIBOARD, "Then Pepsi buys a whole page in the newspaper to brag. It basically says: we stared at each other for years. And the other guy just blinked.",
  [c('enrico', [-5.0, -3.4], 'smug', ['present', 'newspaper', 'laugh', 'blinked'], prop='paper'), c('pepsi2', [-3.6, -2.6], 'laugh', ['clap', 'blinked'], face=-1)],
  cam('mid', ['enrico', 'pepsi2'], 'orbitR', 10), [['newspaper', cam('close', 'enrico', 'in', 10)], ['blinked', cam('extreme', 'enrico', 'push', 0)]],
  card={'big': '"THEY BLINKED"', 'sub': 'PEPSI BRAGS', 'at': 'blinked', 'color': 'sky'})
b('mock', PEPSIBOARD, "You know a staring contest? Two people stare at each other, and whoever blinks first loses. Pepsi was saying: Coke blinked. Coke lost.",
  [c('enrico', [-5.0, -3.4], 'suspicious', ['wink', 'blinks', 'laugh', 'lost'], prop='bluecan:PEPSI'), c('pepsi2', [-3.6, -2.6], 'suspicious', ['clap', 'lost'], face=-1)],
  cam('close', 'enrico', 'in', 15), [['blinks', cam('extreme', 'enrico', 'push', 0)], ['lost', cam('mid', ['enrico', 'pepsi2'], 'orbitR', 10)]],
  card={'big': 'STARING CONTEST', 'sub': 'WHO BLINKS LOSES', 'at': 'staring', 'color': 'sky'})
b('mock', PEPSIBOARD, "In other words: Coke got scared. Coke copied us. Pepsi wins. Ha ha ha.",
  [c('enrico', [-5.0, -3.4], 'laugh', ['point', 'copied', 'dance', 'Ha'], prop='bluecan:PEPSI'), c('pepsi2', [-3.6, -2.6], 'laugh', ['fall', 'Ha'], face=-1)],
  cam('close', 'enrico', 'in', 10), [['copied', cam('mid', ['enrico', 'pepsi2'], 'in', 15)]],
  card={'big': 'HA HA HA', 'at': 'Ha', 'color': 'sky'}, fx='shake')

# ================= ESC 1: angry fans
b('esc1', STORE, "And at first, people do buy New Coke. After all, it's new. Everybody wants to try it.",
  [c('tester1', [-1.2, -0.2], 'excited', ['present', 'try'], prop='can:NEW', enter=[-6, -0.2]), c('fan', [0.6, -0.4], 'think', ['shrug', 'try'], prop='can:NEW', face=-1)],
  cam('wide', ['tester1', 'fan'], 'truckR', 10), [['new', cam('mid', 'tester1', 'in', 10)], ['try', cam('mid', ['tester1', 'fan'], 'orbitL', 10)]], level=1)
b('esc1', STORE, "Coke even makes a big TV commercial for it. Happy people. Fizzy cans. Everybody smiling. It all looks perfect.",
  [c('fan', [0.6, -0.4], 'present', ['wink', 'Happy', 'cheer', 'perfect'], prop='can:NEW', face=-1), c('tester1', [-1.2, -0.2], 'dance', ['thumbs', 'smiling'], prop='can:NEW')],
  cam('mid', ['fan', 'tester1'], 'orbitR', 10), [['Fizzy', cam('close', 'fan', 'push', -10)], ['perfect', cam('wide', ['fan', 'tester1'], 'out', 0)]], level=1)
b('esc1', STORE, "But then something strange happens. People don't just dislike the new taste. They are angry. Really angry.",
  [c('fan', [0.6, -0.4], 'disgust', ['angry', 'angry', 'slam', 'Really'], prop='can:NEW', face=-1), c('tester1', [-1.2, -0.2], 'confused', ['scared', 'Really'], prop='can:NEW')],
  cam('mid', ['fan', 'tester1'], 'in', 15, focus='fan'), [['angry', cam('close', 'fan', 'push', -10)]], level=1,
  card={'big': 'ANGRY', 'at': 'angry', 'color': 'berry'}, fx='shake')
b('esc1', STORE, "Because it feels like someone took away a piece of their childhood. Old Coke was the drink at birthday parties, baseball games, summer picnics.",
  [c('grandma', [-1.2, -0.2], 'sad', ['cry', 'childhood', 'present', 'birthday'], prop='can:OLD', enter=[-6, -0.2]), c('fan', [0.6, -0.4], 'sad', ['nervous', 'picnics'], face=-1)],
  cam('mid', ['grandma', 'fan'], 'in', 10, focus='grandma'), [['childhood', cam('close', 'grandma', 'push', 10)], ['picnics', cam('mid', ['grandma', 'fan'], 'orbitR', 10)]], level=1,
  card={'big': 'THEIR CHILDHOOD', 'sub': 'TAKEN AWAY', 'at': 'childhood', 'color': 'slate'})
b('esc1', HOTLINE, "So people pick up the phone. Before the change, Coke's hotline got about four hundred calls a day.",
  [c('operator', [0.6, -0.9], 'phone', ['idle', 'hundred'], prop='phone', face=-1)],
  cam('mid', 'operator', 'in', 10), [['four', cam('close', 'operator', 'push', 0)]], level=1,
  card={'big': '400 CALLS', 'sub': 'A DAY, BEFORE', 'at': 'four', 'color': 'mint'})
b('esc1', HOTLINE, "A hotline is a phone number you can call to talk to the company. Usually people call to ask a question. Or to say thank you.",
  [c('operator', [0.6, -0.9], 'phone', ['wave', 'question', 'proud', 'thank'], prop='phone', face=-1)],
  cam('close', 'operator', 'in', 10), [['thank', cam('mid', 'operator', 'orbitL', 10)]], level=1)
b('esc1', HOTLINE, "Now? Fifteen hundred a day. Then, within weeks, it's up to eight thousand calls a day. The company has to hire extra people just to answer the phone.",
  [c('operator', [0.6, -0.9], 'phone', ['scared', 'eight', 'dizzy', 'extra'], prop='phone', face=-1), c('tester2', [-1.3, -0.3], 'phone', ['wave', 'extra'], prop='phone', enter=[-6, -0.3], enterAt='extra')],
  cam('mid', ['operator', 'tester2'], 'orbitL', 15, focus='operator'), [['eight', cam('close', 'operator', 'push', -10)], ['extra', cam('wide', ['operator', 'tester2'], 'out', 0)]], level=1,
  card={'big': '8,000 CALLS', 'sub': 'EVERY DAY', 'at': 'eight', 'color': 'berry'}, fx='shake')
b('esc1', HOTLINE, "And the letters! Thousands of them. One letter is addressed to, quote, Chief Dodo, The Coca-Cola Company.",
  [c('operator', [0.6, -0.9], 'surprised', ['laugh', 'Chief'], prop='envelope', face=-1), c('grandma', [-1.3, -0.3], 'angry', ['point', 'Chief'], prop='paper', enter=[-6, -0.3])],
  cam('mid', ['operator', 'grandma'], 'in', 10), [['Chief', cam('close', 'operator', 'push', -10)]], level=1,
  card={'big': '"CHIEF DODO"', 'sub': 'DEAR COCA-COLA...', 'at': 'Chief', 'color': 'lemon'})
b('esc1', COKEBOARD3, "A dodo is a bird that went extinct because it wasn't very smart. So yes. That letter was for the big boss.",
  [c('goiz', [-5.0, -3.4], 'embarrassed', ['facepalm', 'boss'], prop='envelope'), c('keough', [-3.6, -2.6], 'laugh', ['nervous', 'boss'], face=-1)],
  cam('mid', ['goiz', 'keough'], 'in', 15, focus='goiz'), [['boss', cam('close', 'goiz', 'push', 10)]], level=1)
b('esc1', TOWN, "In Seattle, a man named Gay Mullins gets so angry, he starts a club. The Old Cola Drinkers of America.",
  [c('mullins', [-1.6, -1.2], 'angry', ['present', 'club', 'proud', 'Old'], prop='sign:OLD COLA CLUB', enter=[-6, -1.2])],
  cam('wide', 'mullins', 'truckR', 10), [['club', cam('mid', 'mullins', 'in', 10)], ['Old', cam('close', 'mullins', 'push', 0)]], level=1,
  card={'big': 'OLD COLA DRINKERS', 'sub': 'OF AMERICA', 'at': 'Old', 'color': 'berry'})
b('esc1', TOWN, "He pours New Coke down the drain in front of reporters. He sets up phone lines for angry fans. Thousands of people join.",
  [c('mullins', [-1.6, -1.2], 'disgust', ['present', 'drain', 'phone', 'phone', 'cheer', 'Thousands'], prop='can:NEW'), c('anchor', [0.6, -1.4], 'talk', ['shock', 'drain'], prop='mic', face=-1, enter=[5, -1.4])],
  cam('mid', ['mullins', 'anchor'], 'in', 15, focus='mullins'), [['drain', cam('close', 'mullins', 'push', 10)], ['Thousands', cam('wide', ['mullins', 'anchor'], 'out', 0)]], level=1,
  card={'big': 'DOWN THE DRAIN', 'at': 'drain', 'color': 'slate'})

# ================= ESC 2: protests, court, Castro
b('esc1', TOWN, "On the phone, angry fans can talk about how much they miss the old Coke. It's like a support group. For soda.",
  [c('mullins', [-1.6, -1.2], 'phone', ['sad', 'miss', 'cry', 'soda'], prop='phone'), c('grandma', [0.6, -1.4], 'phone', ['cry', 'support'], prop='phone', face=-1, enter=[5, -1.4])],
  cam('mid', ['mullins', 'grandma'], 'in', 10), [['miss', cam('close', 'mullins', 'push', 10)], ['soda', cam('close', 'grandma', 'in', -10)]], level=1,
  card={'big': 'SUPPORT GROUP', 'sub': 'FOR SODA', 'at': 'support', 'color': 'slate'})
b('esc2', PARK, "But it gets worse. People march with signs. One sign says: our children will never know real refreshment.",
  [c('mullins', [-1.2, 0.6], 'angry', ['point', 'march'], prop='sign:WE WANT OLD COKE', enter=[-6, 0.6]), c('grandma', [1.0, 0.6], 'cry', ['present', 'children'], prop='sign:REAL COKE!', face=-1, enter=[6, 0.6])],
  cam('wide', ['mullins', 'grandma'], 'truckR', 10), [['march', cam('mid', 'mullins', 'in', 10)], ['children', cam('close', 'grandma', 'push', -10)]], level=2,
  card={'big': 'PROTESTS', 'at': 'march', 'color': 'berry'}, fx='shake')
b('esc2', PARK, "Imagine being so sad about a soda that you carry a sign about it. That's how much people loved their Coke.",
  [c('grandma', [1.0, 0.6], 'cry', ['sad', 'loved'], prop='sign:REAL COKE!', face=-1), c('mullins', [-1.2, 0.6], 'sad', ['cry', 'loved'], prop='can:OLD')],
  cam('mid', ['grandma', 'mullins'], 'orbitL', 10), [['loved', cam('close', 'mullins', 'push', 10)]], level=2)
b('esc2', PARK, "Some fans drive to other countries, where old Coke is still sold, and bring it home like treasure.",
  [c('fan', [-1.2, 0.6], 'run', ['present', 'treasure'], prop='can:OLD', enter=[-6, 0.6]), c('grandma', [1.0, 0.6], 'excited', ['cheer', 'treasure'], face=-1)],
  cam('wide', ['fan', 'grandma'], 'truckR', 10), [['treasure', cam('close', 'fan', 'push', 10)]], level=2)
b('esc2', COURT, "Then Mister Mullins takes Coca-Cola to court. He wants a judge to force them to bring old Coke back.",
  [c('mullins', [-1.6, 1.4], 'point', ['slam', 'force'], prop='paper', enter=[-6, 1.4]), c('judge', [0.0, -4.8], 'think', ['suspicious', 'judge'])],
  cam('wide', ['mullins', 'judge'], 'in', 0), [['judge', cam('mid', 'judge', 'in', 10)], ['back', cam('close', 'mullins', 'push', 10)]], level=2,
  card={'big': 'COKE vs FANS', 'sub': 'IN COURT', 'at': 'court', 'color': 'slate'})
b('esc2', COURT, "Think about that. A man goes to court, in a suit, in front of a judge. Because he misses the taste of his soda.",
  [c('mullins', [-1.6, 1.4], 'pitch', ['present', 'judge', 'cry', 'soda'], prop='can:OLD'), c('judge', [0.0, -4.8], 'bored', ['confused', 'soda'])],
  cam('mid', 'mullins', 'orbitR', 10), [['judge', cam('wide', ['mullins', 'judge'], 'in', 0)], ['soda', cam('close', 'mullins', 'push', 10)]], level=2)
b('esc2', COURT, "The judge throws the case out. And then he says something funny. He says he actually prefers Pepsi.",
  [c('judge', [0.0, -4.8], 'cross', ['slam', 'throws', 'wink', 'Pepsi'], prop='bluecan:PEPSI'), c('mullins', [-1.6, 1.4], 'shock', ['fall', 'Pepsi'], face=1)],
  cam('mid', 'judge', 'in', 10), [['Pepsi', cam('wide', ['mullins', 'judge'], 'orbitR', 10)]], level=2,
  card={'big': '"I LIKE PEPSI"', 'sub': 'THE JUDGE', 'at': 'Pepsi', 'color': 'sky'}, fx='shake')
b('esc2', TASTE, "And here's the funniest part. A newspaper gives Mister Mullins a blind taste test. No labels. Can he find his beloved old Coke?",
  [c('mullins', [-1.4, -2.4], 'think', ['confused', 'blind', 'suspicious', 'beloved'], prop='coffee', enter=[-6, -2.4]), c('anchor', [0.4, -2.4], 'present', ['point', 'labels'], prop='bluecan:???', face=-1)],
  cam('mid', ['mullins', 'anchor'], 'in', 15, focus='mullins'), [['blind', cam('close', 'mullins', 'push', 10)], ['beloved', cam('mid', ['mullins', 'anchor'], 'orbitL', 10)]], level=2,
  card={'big': 'BLIND TEST', 'sub': 'FOR THE BIGGEST FAN', 'at': 'blind', 'color': 'lemon'})
b('esc2', TASTE, "He can't. In the blind tests, he actually seems to like New Coke better. The man who poured it down the drain.",
  [c('mullins', [-1.4, -2.4], 'excited', ['shock', 'better', 'embarrassed', 'drain'], prop='can:NEW'), c('anchor', [0.4, -2.4], 'laugh', ['clap', 'drain'], face=-1)],
  cam('close', 'mullins', 'in', 10), [['better', cam('extreme', 'mullins', 'push', 0)], ['drain', cam('mid', ['mullins', 'anchor'], 'out', 10)]], level=2,
  card={'big': 'OOPS', 'sub': 'HE PICKED NEW COKE', 'at': 'better', 'color': 'berry'}, fx='shake')
b('esc2', TASTE, "Wait. Let's say that again. The leader of the old Coke fan club could not tell the two drinks apart.",
  [c('anchor', [0.4, -2.4], 'laugh', ['point', 'leader', 'fall', 'apart'], face=-1), c('mullins', [-1.4, -2.4], 'embarrassed', ['facepalm', 'apart'], prop='can:OLD')],
  cam('mid', ['anchor', 'mullins'], 'orbitL', 10), [['leader', cam('close', 'anchor', 'push', -10)], ['apart', cam('close', 'mullins', 'in', 10)]], level=2)
b('esc2', TASTE, "So it was never really about the taste. It was about the feeling.",
  [c('mullins', [-1.4, -2.4], 'shrug', ['sad', 'feeling'], prop='can:NEW')],
  cam('mid', 'mullins', 'orbitR', 10), [['feeling', cam('close', 'mullins', 'push', 0)]], level=2,
  card={'big': 'THE FEELING', 'at': 'feeling', 'color': 'mint'})
b('esc2', NEWS, "Even Fidel Castro, the leader of Cuba, gets into it. He makes fun of New Coke as a sign that America is falling apart.",
  [c('anchor', [0.7, -0.5], 'talk', ['laugh', 'Castro', 'shrug', 'apart'], prop='paper', face=-1)],
  cam('mid', 'anchor', 'in', -10), [['Castro', cam('close', 'anchor', 'push', 0)]], level=2,
  card={'big': 'EVEN CUBA', 'sub': 'MAKES FUN OF IT', 'at': 'Castro', 'color': 'slate'})
b('esc2', COKEBOARD3, "And Mister Goizueta's own father? He hates New Coke too. Goizueta later joked it was the only time his father ever agreed with Castro.",
  [c('goiz', [-5.0, -3.4], 'facepalm', ['embarrassed', 'joked', 'shrug', 'Castro'], prop='phone'), c('keough', [-3.6, -2.6], 'laugh', ['wink', 'Castro'], face=-1)],
  cam('mid', ['goiz', 'keough'], 'in', 15, focus='goiz'), [['father', cam('close', 'goiz', 'push', 10)], ['Castro', cam('mid', ['goiz', 'keough'], 'orbitL', -10)]], level=2,
  card={'big': 'EVEN HIS DAD', 'at': 'father', 'color': 'berry'}, fx='shake')

# ================= ESC 3: the comeback
b('esc3', COKEBOARD4, "Inside Coca-Cola, the bosses are sweating. Every day, the calls, the letters, the jokes on TV.",
  [c('goiz', [-5.0, -3.4], 'nervous', ['scared', 'calls', 'facepalm', 'jokes']), c('keough', [-3.6, -2.6], 'phone', ['dizzy', 'letters'], prop='phone', face=-1)],
  cam('mid', ['goiz', 'keough'], 'in', 20), [['calls', cam('close', 'keough', 'push', -10)], ['jokes', cam('close', 'goiz', 'in', 10)]], level=3,
  card={'big': 'SWEATING', 'at': 'sweating', 'color': 'berry'})
b('esc3', NEWS, "Comedians make jokes about New Coke on TV every night. It becomes the most famous flop in America.",
  [c('anchor', [0.7, -0.5], 'laugh', ['point', 'jokes', 'fall', 'flop'], prop='can:NEW', face=-1)],
  cam('mid', 'anchor', 'in', -10), [['flop', cam('close', 'anchor', 'push', 0)]], level=3,
  card={'big': 'FLOP', 'sub': 'OF THE YEAR', 'at': 'flop', 'color': 'berry'}, fx='shake')
b('esc3', COKEBOARD4, "And then they make a decision. Old Coke is coming back.",
  [c('goiz', [-5.0, -3.4], 'determined', ['slam', 'decision', 'present', 'back'], prop='can:OLD'), c('keough', [-3.6, -2.6], 'surprised', ['cheer', 'back'], face=-1)],
  cam('close', 'goiz', 'in', 10), [['back', cam('mid', ['goiz', 'keough'], 'orbitR', 10)]], level=3,
  card={'big': 'OLD COKE IS BACK', 'at': 'back', 'color': 'mint'}, fx='flash')
b('esc3', LIVING, "July tenth, nineteen eighty-five. Millions of people are watching a TV show in the afternoon. Suddenly, the show stops.",
  [c('grandma', [-0.6, -2.8], 'sit', ['shock', 'Suddenly'], prop='popcorn'), c('fan', [0.7, -3.7], 'idle', ['surprised', 'stops'], prop='can:NEW', face=-1)],
  cam('mid', ['grandma', 'fan'], 'in', -30), [['Suddenly', cam('close', 'grandma', 'push', -30)]], level=3,
  card={'big': 'JULY 10, 1985', 'at': 'July', 'color': 'lemon'})
b('esc3', NEWS2, "A famous news anchor, Peter Jennings, interrupts the show with a special report. Breaking news. Old Coke is coming back.",
  [c('anchor', [0.7, -0.5], 'talk', ['point', 'Breaking', 'present', 'Old'], prop='can:OLD', face=-1)],
  cam('mid', 'anchor', 'in', -10), [['Breaking', cam('close', 'anchor', 'push', 0)], ['Old', cam('mid', 'anchor', 'orbitL', 10)]], level=3,
  card={'big': 'BREAKING NEWS', 'sub': 'OLD COKE IS BACK', 'at': 'Breaking', 'color': 'berry'}, fx='shake')
b('esc3', LIVING, "A TV show was stopped for a soda. That's how big this was.",
  [c('grandma', [-0.6, -2.8], 'cheer', ['dance', 'soda'], prop='can:OLD'), c('fan', [0.7, -3.7], 'excited', ['cheer', 'big'], prop='can:OLD', face=-1)],
  cam('mid', ['grandma', 'fan'], 'orbitR', -30), [['big', cam('close', 'fan', 'push', -25)]], level=3)
b('esc3', NEWS2, "Even a United States senator, David Pryor, talks about it in the Senate. He calls it a meaningful moment in U.S. history.",
  [c('senator', [-1.6, -0.6], 'pitch', ['proud', 'meaningful', 'cheer', 'history'], prop='can:OLD', enter=[-6, -0.6]), c('anchor', [0.7, -0.5], 'clap', ['laugh', 'history'], face=-1)],
  cam('mid', ['senator', 'anchor'], 'in', 10, focus='senator'), [['meaningful', cam('close', 'senator', 'push', 10)]], level=3,
  card={'big': 'U.S. SENATE', 'sub': '"A MEANINGFUL MOMENT"', 'at': 'meaningful', 'color': 'mint'})
b('esc3', HQ, "On July eleventh, Coca-Cola makes it official. The old recipe is back, with a new name. Coca-Cola Classic. Just seventy-nine days after New Coke came out.",
  [c('keough', [-1.0, 0.0], 'present', ['proud', 'Classic', 'count', 'seventy-nine'], prop='can:CLASSIC'), c('goiz', [1.2, 0.0], 'wave', ['nervous', 'seventy-nine'], prop='can:NEW', face=-1, enter=[6, 0])],
  cam('wide', ['keough', 'goiz'], 'in', 10), [['Classic', cam('close', 'keough', 'push', 10)], ['seventy-nine', cam('mid', ['keough', 'goiz'], 'orbitL', 10)]], level=3,
  card={'big': 'COCA-COLA CLASSIC', 'sub': 'AFTER 79 DAYS', 'at': 'Classic', 'color': 'berry'})
b('esc3', STORE, "Now the shops have two kinds of Coke on the shelf. The new one. And the classic one. And guess which one people grab?",
  [c('fan', [-1.2, -0.2], 'think', ['present', 'new', 'excited', 'classic', 'run', 'grab'], prop='can:CLASSIC', enter=[-6, -0.2]), c('tester1', [0.6, -0.4], 'cheer', ['dance', 'grab'], prop='can:CLASSIC', face=-1)],
  cam('wide', ['fan', 'tester1'], 'truckR', 10), [['classic', cam('mid', 'fan', 'in', 10)], ['grab', cam('close', 'tester1', 'push', -10)]], level=3,
  card={'big': 'NEW or CLASSIC?', 'at': 'two', 'color': 'lemon'})
b('esc3', HQ, "Mister Keough even explains it on TV. All their tests could not measure how much people loved the old Coke. He calls it a deep and abiding emotional attachment. Basically: people loved it like an old friend.",
  [c('keough', [-1.0, 0.0], 'talk', ['think', 'measure', 'present', 'deep', 'sad', 'friend'], prop='can:CLASSIC')],
  cam('mid', 'keough', 'in', 10), [['measure', cam('close', 'keough', 'push', 0)], ['friend', cam('mid', 'keough', 'orbitR', 10)]], level=3,
  card={'big': 'LIKE AN OLD FRIEND', 'at': 'friend', 'color': 'mint'})
b('esc3', FACTORY, "And the fans? They go wild. In the factories, the old recipe starts flowing again.",
  [c('fan', [-1.2, 0.0], 'cheer', ['dance', 'wild'], prop='can:CLASSIC', enter=[-6, 0]), c('mullins', [1.0, 0.0], 'excited', ['cheer', 'flowing'], prop='can:CLASSIC', face=-1)],
  cam('wide', ['fan', 'mullins'], 'crane', 0), [['wild', cam('mid', 'fan', 'in', 10)], ['flowing', cam('wide', ['fan', 'mullins'], 'orbitR', 10)]], level=3,
  card={'big': 'IT\'S BACK!', 'at': 'wild', 'color': 'mint'}, fx='flash')

# ================= YOU SEE
b('yousee', COKEBOARD4, "Now some people think Coke did all of this on purpose. A secret plan to make people love old Coke even more.",
  [c('goiz', [-5.0, -3.4], 'suspicious', ['wink', 'purpose', 'shrug', 'more'], prop='can:CLASSIC'), c('keough', [-3.6, -2.6], 'think', ['confused', 'secret'], face=-1)],
  cam('mid', ['goiz', 'keough'], 'in', 15), [['purpose', cam('close', 'goiz', 'push', 10)]],
  card={'big': 'A SECRET PLAN?', 'at': 'secret', 'color': 'slate'})
b('yousee', COKEBOARD4, "Mister Keough had the perfect answer. We're not that dumb. And we're not that smart.",
  [c('keough', [-3.6, -2.6], 'shrug', ['laugh', 'dumb', 'wink', 'smart'], face=-1), c('goiz', [-5.0, -3.4], 'laugh', ['clap', 'smart'])],
  cam('close', 'keough', 'in', -10), [['smart', cam('mid', ['goiz', 'keough'], 'orbitL', 10)]],
  card={'big': '"NOT THAT DUMB"', 'sub': '"NOT THAT SMART"', 'at': 'dumb', 'color': 'lemon'})
b('yousee', COKEBOARD4, "Because no company would ever plan to get eight thousand angry phone calls a day. And letters calling the boss a dodo.",
  [c('goiz', [-5.0, -3.4], 'embarrassed', ['facepalm', 'dodo'], prop='envelope'), c('keough', [-3.6, -2.6], 'phone', ['dizzy', 'eight'], prop='phone', face=-1)],
  cam('mid', ['goiz', 'keough'], 'in', 15), [['dodo', cam('close', 'goiz', 'push', 10)]])
b('yousee', CASTLE, "You see, the tests asked the wrong question. They asked, which sip tastes better? But nobody buys Coke for one sip. They buy it because of memories.",
  [c('fan', [-1.6, 0.6], 'present', ['think', 'sip', 'proud', 'memories'], prop='can:CLASSIC'), c('grandma', [1.2, 0.6], 'idle', ['cry', 'memories'], prop='can:CLASSIC', face=-1)],
  cam('mid', ['fan', 'grandma'], 'in', 10), [['sip', cam('close', 'fan', 'push', 10)], ['memories', cam('close', 'grandma', 'in', -10)]],
  card={'big': 'MEMORIES', 'sub': '> ONE SIP', 'at': 'memories', 'color': 'mint'})
b('yousee', CASTLE, "Coke didn't just change a drink. It took away something people felt was theirs.",
  [c('grandma', [1.2, 0.6], 'hips', ['point', 'theirs'], prop='can:CLASSIC', face=-1)],
  cam('mid', 'grandma', 'orbitR', -10), [['theirs', cam('close', 'grandma', 'push', 0)]])

# ================= PAYOFF
b('yousee', LIVING, "And the funny thing? In twenty nineteen, New Coke came back for a short time. For a TV show set in the summer of nineteen eighty-five.",
  [c('fan', [0.7, -3.7], 'present', ['laugh', 'back', 'wink', 'summer'], prop='can:NEW', face=-1), c('grandma', [-0.6, -2.8], 'sit', ['shock', 'back', 'laugh', 'summer'], prop='popcorn')],
  cam('mid', ['grandma', 'fan'], 'in', -30), [['back', cam('close', 'fan', 'push', -25)]],
  card={'big': '2019', 'sub': 'NEW COKE RETURNS (BRIEFLY)', 'at': 'twenty', 'color': 'lemon'})
b('payoff', STADIUM, "So what happened next? By the end of nineteen eighty-five, Coca-Cola Classic was selling way more than New Coke.",
  [c('fan', [-1.4, 0.4], 'cheer', ['dance', 'Classic'], prop='can:CLASSIC'), c('tester2', [1.4, 0.6], 'shrug', ['sad', 'New'], prop='can:NEW', face=-1)],
  cam('wide', ['fan', 'tester2'], 'in', 0), [['Classic', cam('mid', 'fan', 'in', 10)], ['New', cam('close', 'tester2', 'push', -10)]],
  card={'big': 'CLASSIC WINS', 'at': 'Classic', 'color': 'mint'})
b('payoff', STADIUM, "New Coke was later renamed Coke Two. And in two thousand two, it disappeared for good.",
  [c('tester2', [1.4, 0.6], 'wave', ['sad', 'disappeared'], prop='can:COKE II', face=-1, move=[['disappeared', [6, 0.6]]])],
  cam('mid', 'tester2', 'truckR', 10), [['disappeared', cam('wide', 'tester2', 'out', 0)]],
  card={'big': 'COKE II', 'sub': 'GONE IN 2002', 'at': 'Two', 'color': 'slate'})
b('payoff', PEPSIBOARD2, "And Pepsi? The company that took a day off to celebrate? Coke Classic sold more than Pepsi too.",
  [c('enrico', [-5.0, -3.4], 'smug', ['shock', 'Classic', 'cry', 'too'], prop='bluecan:PEPSI'), c('pepsi2', [-3.6, -2.6], 'dance', ['fall', 'too'], prop='sign:DAY OFF!', face=-1)],
  cam('mid', ['enrico', 'pepsi2'], 'in', 20, focus='enrico'), [['Classic', cam('close', 'enrico', 'push', 10)], ['too', cam('mid', ['enrico', 'pepsi2'], 'orbitL', -10)]],
  card={'big': 'UH OH, PEPSI', 'at': 'Classic', 'color': 'sky'}, fx='shake')
b('payoff', HQ, "Coca-Cola had made the biggest mistake in its history, and it ended up more loved than ever.",
  [c('keough', [-1.0, 0.0], 'embarrassed', ['proud', 'loved'], prop='can:CLASSIC'), c('goiz', [1.2, 0.0], 'facepalm', ['cheer', 'loved'], prop='can:CLASSIC', face=-1)],
  cam('mid', ['keough', 'goiz'], 'in', 10), [['mistake', cam('close', 'goiz', 'push', -10)], ['loved', cam('wide', ['keough', 'goiz'], 'out', 0)]])
b('payoff', LOT, "And all those angry phone calls? They showed Coke something no taste test ever could. People didn't just drink Coke. They loved it.",
  [c('operator', [-1.2, 0.0], 'phone', ['proud', 'taste', 'cheer', 'loved'], prop='phone'), c('fan', [1.2, 0.0], 'present', ['dance', 'loved'], prop='can:CLASSIC', face=-1, enter=[6, 0])],
  cam('wide', ['operator', 'fan'], 'in', 10), [['taste', cam('close', 'operator', 'push', 10)], ['loved', cam('mid', ['operator', 'fan'], 'orbitR', 10)]],
  card={'big': 'THEY LOVED IT', 'at': 'loved', 'color': 'mint'})
b('payoff', PEPSIBOARD2, "Pepsi said the other guy blinked. Turns out, he just closed his eyes for seventy-nine days.",
  [c('enrico', [-5.0, -3.4], 'shock', ['facepalm', 'Turns', 'cry', 'seventy-nine'], prop='bluecan:PEPSI'), c('goiz', [-3.6, -2.6], 'wink', ['present', 'closed', 'laugh', 'seventy-nine'], prop='can:CLASSIC', face=-1, enter=[0, -0.8], enterAt='Turns')],
  cam('mid', ['enrico', 'goiz'], 'in', 15, focus='goiz'), [['Turns', cam('close', 'goiz', 'push', -10)], ['seventy-nine', cam('mid', ['enrico', 'goiz'], 'orbitR', 10)]],
  card={'big': 'JUST BLINKED', 'sub': 'FOR 79 DAYS', 'at': 'closed', 'color': 'berry'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('fan', [-1.6, 0.0], 'wave', prop='can:CLASSIC'), c('keough', [0.0, 0.1], 'wave', prop='can:CLASSIC'), c('enrico', [1.6, 0.2], 'facepalm', prop='bluecan:PEPSI', face=-1)],
  cam('wide', ['fan', 'keough', 'enrico'], 'out', 0), endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'new_coke_79_days', 'long': True,
  'highlight': ['Coke', 'Coca-Cola', 'Pepsi', 'New', 'Classic', 'angry', 'recipe', 'blinked', 'Dodo', 'drain', 'seventy-nine', 'eight', 'Castro', 'back', 'sweeter', 'memories'],
  'caps': [['eighteen eighty-six', '1886'], ['nineteen eighty-five', '1985'], ['nineteen-eighties', '1980s'], ['two thousand two', '2002'], ['seventy-nine', '79'],
           ['eight thousand', '8,000'], ['four hundred', '400'], ['Fifteen hundred', '1,500'], ['two hundred thousand', '200,000'], ['ninety-nine', '99'], ['twenty nineteen', '2019'],
           ['one hundred', '100'], ['twenty-third', '23rd'], ['Coke Two', 'Coke II']],
  'cast': CAST,
  'thumb': {'top': 'COCA-COLA CHANGED ITS RECIPE', 'big': '79 DAYS', 'pill': 'OF TOTAL CHAOS', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'goiz', 'pose': 'shock', 'prop': 'can:NEW', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
