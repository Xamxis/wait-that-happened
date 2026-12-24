# Generator for the 2027-02-24 long video (Pokemon Go: a Google April Fools' joke becomes a real game), 3D "cine" style, landscape.
# Made 2026-12-24 as stock (Vorrat), Lang-Thread B.   python3 stories/2027-02-24_pokemon_go_long_build.py <out.json>
import json, sys, re
B = []
def words(say):
    return [m.group(0).strip("'") for m in re.finditer(r"[A-Za-z']+", say) if len(m.group(0).strip("'")) >= 4]
def spread(say, k, off=0.0):
    ws = words(say)
    if not ws: return []
    idx = []
    for i in range(k):
        j = min(max(int(len(ws) * (0.12 + off + (0.78 * (i + 0.5) / k))), 0), len(ws) - 1)
        if j not in idx: idx.append(j)
    return [ws[j] for j in idx]
def c(id, at, poses, say, off=0.0, **kw):
    d = {'id': id, 'at': at, 'pose': poses[0]}
    if len(poses) > 1:
        th = []
        for p, w in zip(poses[1:], spread(say, len(poses) - 1, off)): th += [p, w]
        d['then'] = th
    d.update(kw); return d
SHOTS = ['in', 'orbitL', 'orbitR', 'truckR', 'in', 'orbitL', 'truckL', 'crane']
def b(part, loc, say, cast, card=None, cams=None, cam=None, **kw):
    i = len(B); ids = [x['id'] for x in cast]
    w = words(say)
    k1 = w[len(w) // 3] if len(w) > 3 else None
    k2 = w[(2 * len(w)) // 3] if len(w) > 5 else None
    yaw = [10, -10, 15, -15, 5, -5][i % 6]
    camd = cam or {'shot': 'wide' if len(ids) > 2 else 'mid', 'on': ids if len(ids) > 1 else ids[0], 'move': SHOTS[i % len(SHOTS)], 'yaw': yaw}
    if len(ids) > 1 and 'focus' not in camd: camd['focus'] = ids[0]
    if cams is None:
        cams = []
        if k1: cams.append([k1, {'shot': 'close', 'on': ids[0], 'move': 'push', 'yaw': yaw}])
        if k2: cams.append([k2, {'shot': 'mid' if len(ids) > 1 else 'close', 'on': ids if len(ids) > 1 else ids[0], 'move': 'out', 'yaw': -yaw}])
    d = {'part': part, 'loc': loc, 'cam': camd, 'cast': cast, 'say': say}
    if cams: d['cams'] = cams
    if card:
        card = dict(card)
        if 'at' not in card: card['at'] = w[0] if w else 0
        d['card'] = card
    d.update(kw); B.append(d)

ZS = {'lab': -0.4, 'startup': -3.4, 'town': -1.2, 'airport': 0.5, 'concert': 0.3, 'park': 1.5, 'school': -1.0, 'lot': 0.0, 'museum': -0.4, 'news': -0.5, 'newsroom': -0.5, 'living': -3.6}
ROT = [['present', 'point', 'cheer'], ['think', 'pitch', 'laugh'], ['excited', 'present', 'proud'], ['talk', 'point', 'shock'], ['proud', 'wink', 'cheer'], ['surprised', 'present', 'clap']]
ROT2 = [['idle', 'surprised', 'clap'], ['confused', 'think', 'excited'], ['clap', 'cheer', 'laugh'], ['shock', 'cross', 'facepalm'], ['laugh', 'clap', 'cheer'], ['excited', 'wink', 'dance']]
def E(part, L, say, people, card=None, poses=None, **kw):
    """people: list of (id, x, prop[, poses][, enter]) ; z from location type"""
    z = ZS[L['type']]
    cast = []
    for k, p in enumerate(people):
        id, x, prop = p[0], p[1], p[2]
        ps = p[3] if len(p) > 3 and p[3] else (ROT if k == 0 else ROT2)[(len(B) + k) % 6]
        extra = {}
        if prop: extra['prop'] = prop
        if x > 0.3 and len(people) > 1: extra['face'] = -1
        if len(p) > 4 and p[4]: extra['enter'] = [-6 if x < 0 else 6, z]
        cast.append(c(id, [x, z], ps, say, **extra))
    b(part, L, say, cast, card=card, **kw)

# ---------------- locations
MAPS = {'type': 'lab', 'board': 'MAPS TEAM', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'cardboardBox', 'at': [3.0, -1.2]}]}
MAPS2 = {'type': 'lab', 'board': 'APRIL FOOLS!', 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}, {'type': 'toolbox', 'at': [3.0, -1.0]}]}
EARTH = {'type': 'lab', 'board': 'ZOOM IN!', 'props': [{'type': 'workbench', 'at': [3.0, -1.4]}, {'type': 'cardboardBox', 'at': [-3.0, -1.2]}]}
NIA = {'type': 'startup', 'sign': 'NIANTIC', 'board': 'INGRESS'}
NIA2 = {'type': 'startup', 'sign': 'NIANTIC', 'board': 'POKEMON GO?'}
NIA3 = {'type': 'startup', 'sign': 'NIANTIC', 'board': 'SERVERS!'}
TOWN = {'type': 'town', 'sign': 'LANDMARK', 'window': 'REAL PLACES'}
TOWN2 = {'type': 'town', 'sign': 'CATCH THEM', 'window': 'PLAY OUTSIDE'}
PARK = {'type': 'park'}
LOT = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [3.2, -1.0]}]}
AIRPORT = {'type': 'airport', 'dest': 'TOKYO'}
AIRPORT2 = {'type': 'airport', 'dest': 'LONDON'}
SCHOOL = {'type': 'school', 'board': 'POKEMON?'}
NEWS = {'type': 'newsroom', 'screen': '500 MILLION\nDOWNLOADS', 'sign': 'GAME NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': 'NINTENDO\nSHARES', 'sign': 'MONEY NEWS'}
NEWS3 = {'type': 'newsroom', 'screen': 'DOWN 18%', 'sign': 'MONEY NEWS'}
FEST = {'type': 'concert', 'screen': 'GO FEST\nCHICAGO'}
MUSEUM = {'type': 'museum', 'sign': 'HALL OF RECORDS', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}
LIVING = {'type': 'living', 'tv': False, 'wall': '#d9e4f5', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'armchair', 'at': [-5.6, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}]}

CAST = {
 'hanke': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#6b4630', 'hairStyle': 'swoop', 'beard': True, 'shirt': '#4a6a8a', 'glasses': False, 'earrings': False, 'lashes': False},
 'nomura': {'preset': 'coder1', 'skin': '#e8b894', 'hair': '#1d1d24', 'hairStyle': 'swoop', 'shirt': '#2fd6a3', 'glasses': True, 'beard': False, 'earrings': False, 'lashes': False},
 'ishi': {'preset': 'ceo1', 'skin': '#e8b894', 'hair': '#9a9aa6', 'hairStyle': 'slick', 'jacket': '#c8352b', 'tie': '#ffd23f', 'mustache': False, 'beard': False},
 'staff': {'preset': 'coder2', 'skin': '#e8b894', 'hair': '#2a1d12', 'hairStyle': 'spiky', 'shirt': '#ff8a3d', 'earrings': False, 'lashes': False},
 'ops': {'preset': 'mechanic1', 'skin': '#d9a37e'},
 'googler': {'preset': 'founder2', 'skin': '#f5d0b0', 'earrings': False},
 'trader': {'preset': 'banker1', 'skin': '#f2c4a0'},
 'trader2': {'preset': 'lawyer1', 'skin': '#d9a37e', 'jacket': '#1d3f8f', 'tie': '#ffd23f'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'host': {'preset': 'host1', 'skin': '#d9a37e'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#3b8de6'},
 'mom': {'preset': 'teacher2', 'dress': '#ff7eb6'},
 'dad': {'preset': 'builder2', 'shirt': '#2b9d5a'},
 'grandpa': {'preset': 'grandpa1'},
 'grandma': {'preset': 'grandma1'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}
PH = 'phone'

# ================= HOOK
E('hook', LOT, "A joke video from Google turned into a game with five hundred million downloads.",
  [('kid', -1.0, PH, ['cheer', 'present', 'cheer', 'dance']), ('kid2', 1.4, PH, ['excited', 'clap', 'cheer'])],
  card={'big': '500 MILLION', 'sub': 'DOWNLOADS FROM A JOKE', 'at': 0, 'color': 'lemon'}, fx='shake')
E('hook', PARK, "Kids, parents, even grandparents walked outside, staring at their phones, hunting for little cartoon monsters.",
  [('mom', -1.4, PH), ('grandpa', 1.0, PH), ('kid', -3.6, PH)],
  card={'big': 'EVERYONE WENT OUTSIDE', 'at': 'grandparents', 'color': 'mint'})
E('hook', NEWS2, "And one big company's stock crashed that same week, even though the game was a smash hit.",
  [('anchor', 0.7, 'paper', ['talk', 'point', 'shock', 'shrug'])],
  card={'big': 'HIT GAME, CRASHING STOCK', 'at': 'stock', 'color': 'berry'})
E('hook', PARK, "This is the true story of Pokémon Go. And the April Fools' joke that nobody took seriously.",
  [('nomura', -0.6, 'laptop', ['proud', 'wink', 'present', 'cheer']), ('kid', 1.4, PH)],
  card={'big': 'POKÉMON GO', 'sub': 'TRUE STORY', 'at': 'Pokémon', 'color': 'sky'})

# ================= SETUP: Hanke, Keyhole, Ingress
E('setup', EARTH, "Our story starts with a man named John Hanke. He is crazy about maps. In two thousand four, Google buys his small mapmaking company.",
  [('hanke', -1.4, 'paper', ['wave', 'proud', 'point', 'present'], True), ('googler', 1.2, 'laptop')],
  card={'big': '2004', 'sub': 'GOOGLE BUYS HIS MAP COMPANY', 'at': 'two', 'color': 'sky'})
E('setup', EARTH, "That company's technology becomes Google Earth. You know, the program where you can zoom from outer space all the way down to your own house.",
  [('hanke', -1.4, 'laptop', ['present', 'point', 'cheer', 'proud']), ('googler', 1.2, 'tablet')],
  card={'big': 'GOOGLE EARTH', 'sub': 'SPACE TO YOUR HOUSE', 'at': 'Earth', 'color': 'mint'})
E('setup', MAPS, "For years Hanke runs the team behind Google Maps and Google Earth. Then, in two thousand ten, he starts a tiny team of his own inside Google.",
  [('hanke', -1.4, 'paper', ['think', 'present', 'point', 'cheer']), ('staff', 1.2, 'laptop')],
  card={'big': 'A TINY TEAM', 'sub': 'INSIDE GOOGLE, 2010', 'at': 'tiny', 'color': 'lemon'})
E('setup', NIA, "It's called Niantic. Their job is simple: build apps that make people leave the couch and explore the real world.",
  [('hanke', -1.6, PH, ['pitch', 'present', 'point', 'cheer']), ('staff', 0.4, 'laptop', ['type', 'think', 'excited'])],
  card={'big': 'NIANTIC', 'sub': 'GET OFF THE COUCH', 'at': 'Niantic', 'color': 'sky'})
E('setup', NIA, "In two thousand twelve they release a game called Ingress. Two teams walk around real streets, fighting over real places like statues and fountains.",
  [('hanke', -1.6, PH, ['excited', 'present', 'point', 'cheer']), ('staff', 0.4, PH, ['idle', 'excited', 'clap'])],
  card={'big': 'INGRESS', 'sub': 'A GAME ON REAL STREETS', 'at': 'Ingress', 'color': 'mint'})
E('setup', TOWN, "Ingress players have a blast. But the game stays small, a cult hit, loved by a few, ignored by most. And it hasn't made much money.",
  [('hanke', -1.6, PH, ['proud', 'think', 'shrug', 'facepalm']), ('staff', 0.4, 'paper', ['idle', 'cross', 'sad'], False)],
  card={'big': 'SMALL, NOT RICH', 'sub': 'A CULT HIT', 'at': 'small', 'color': 'berry'})
E('setup', TOWN, "So Hanke's little team needs a miracle. A game so fun that millions of normal people would want to play it. But what could it be?",
  [('hanke', -1.6, 'paper', ['think', 'pitch', 'point', 'excited']), ('staff', 0.4, PH, ['confused', 'think', 'shrug'])],
  card={'big': 'NEED A MIRACLE', 'at': 'miracle', 'color': 'lemon'})
# ================= SETUP: the joke
E('setup', MAPS2, "Meanwhile, down the hall, an engineer named Tatsuo Nomura is planning a prank. Google loves April Fools' Day, and every year, each team tries to out-silly the others.",
  [('nomura', -1.4, 'laptop', ['wave', 'smug', 'present', 'laugh'], True), ('googler', 1.2, 'paper')],
  card={'big': 'APRIL FOOLS!', 'sub': 'GOOGLE LOVES A PRANK', 'at': 'April', 'color': 'lemon'})
E('setup', MAPS2, "At Google, workers can spend a fifth of their time on fun side projects. Nomura's side project is the silliest one yet: hiding Pokémon inside Google Maps.",
  [('nomura', -1.4, 'laptop', ['present', 'type', 'laugh', 'cheer']), ('googler', 1.2, 'tablet')],
  card={'big': 'POKÉMON IN MAPS?!', 'at': 'Pokémon', 'color': 'sky'})
E('setup', SCHOOL, "Pokémon began in Japan in nineteen ninety-six, as video games for the Game Boy. Trainers walk around, catch monsters, and train them to battle.",
  [('kid', -1.2, 'handheld', ['present', 'excited', 'point', 'cheer']), ('kid2', 1.2, 'handheld', ['clap', 'cheer', 'dance'])],
  card={'big': 'POKÉMON, 1996', 'sub': 'STARTED ON THE GAME BOY', 'at': 'Japan', 'color': 'lemon'})
E('setup', SCHOOL, "If you've never heard of Pokémon, here's the quick version. They're pocket-sized monsters, and kids all over the world try to catch every single one.",
  [('kid', -1.2, 'ball', ['present', 'excited', 'point', 'cheer']), ('kid2', 1.2, 'ball', ['clap', 'cheer', 'dance'])],
  card={'big': 'GOTTA CATCH THEM', 'sub': 'POCKET-SIZED MONSTERS', 'at': 'monsters', 'color': 'mint'})
E('setup', MAPS2, "On March thirty-first, twenty fourteen, Google releases the video. The announcer says Google is hunting for a brand-new Pokémon Master.",
  [('nomura', -1.4, 'laptop', ['proud', 'present', 'point', 'cheer']), ('staff', 1.2, 'tablet')],
  card={'big': 'MARCH 31, 2014', 'sub': 'THE JOKE GOES LIVE', 'at': 'March', 'color': 'lemon'})
E('setup', TOWN, "In the joke, Pokémon are hiding on real streets, in forests, and on mountaintops. Open Google Maps, spot one, tap, and catch it!",
  [('kid', -1.6, PH, ['excited', 'point', 'cheer', 'dance']), ('mom', 0.4, PH, ['laugh', 'surprised', 'clap'])],
  card={'big': 'SPOT IT. TAP IT. CATCH IT.', 'at': 'Open', 'color': 'mint'})
E('setup', MAPS2, "Catch them all, and you earn a pretend job title on a pretend business card: Pokémon Master. Ha, ha. April Fools!",
  [('nomura', -1.4, 'paper', ['laugh', 'present', 'cheer', 'dance']), ('googler', 1.2, 'paper')],
  card={'big': 'POKÉMON MASTER', 'sub': 'A PRETEND JOB', 'at': 'earn', 'color': 'lemon'})
E('mock', MAPS2, "It was meant to last one day, like a whoopee cushion. By April second, everyone expected it to be forgotten. A funny video, nothing more.",
  [('googler', -1.4, 'paper', ['smug', 'laugh', 'cross', 'shrug']), ('nomura', 1.2, 'laptop', ['idle', 'confused', 'think'])],
  card={'big': 'JUST A JOKE', 'sub': 'GONE BY APRIL 2', 'at': 'whoopee', 'color': 'berry'})
E('mock', MAPS2, "But one person watching the video was not laughing. Hanke looked at it and thought: wait. What if this wasn't a joke?",
  [('hanke', -1.4, 'laptop', ['surprised', 'think', 'point', 'excited'], True), ('nomura', 1.2, 'laptop')],
  card={'big': 'WHAT IF IT WAS REAL?', 'at': 'laughing', 'color': 'lemon'}, fx='flash')
E('setup', NIA2, "Think about it. His team already built Ingress, a game where you walk to real places. Swap the fighting for catching Pokémon, and boom: a game the whole world already loves.",
  [('hanke', -1.6, 'paper', ['excited', 'pitch', 'present', 'cheer']), ('nomura', 0.4, 'laptop', ['think', 'surprised', 'clap'])],
  card={'big': 'INGRESS + POKÉMON', 'at': 'Swap', 'color': 'mint'})
E('setup', NIA2, "So Nomura, the prankster, introduces the Ingress game to Tsunekazu Ishihara. He's the boss of The Pokémon Company, the company that runs all things Pokémon.",
  [('nomura', -1.6, PH, ['wave', 'present', 'point', 'cheer'], True), ('ishi', 0.4, PH, ['idle', 'think', 'surprised'], True)],
  card={'big': 'THE POKÉMON COMPANY', 'sub': 'MEET THE BOSS', 'at': 'Ishihara', 'color': 'sky'})
E('esc1', NIA2, "Hanke has a big way of describing the idea. The whole world is the game board. Every street is a level, every park is an arena, and you are the player.",
  [('hanke', -1.6, 'paper', ['pitch', 'present', 'point', 'cheer']), ('ishi', 0.4, 'tablet', ['idle', 'think', 'excited', 'clap'])],
  card={'big': 'THE WORLD IS THE BOARD', 'at': 'board', 'color': 'sky'}, level=1)
E('esc1', NIA2, "By June twenty fourteen, people from The Pokémon Company are working at Google's headquarters, planning a real game. Nintendo, the company behind the Pokémon video games, joins in too.",
  [('ishi', -1.6, 'tablet', ['present', 'point', 'proud', 'cheer']), ('hanke', 0.4, 'laptop', ['excited', 'clap', 'cheer'])],
  card={'big': 'JUNE 2014', 'sub': 'THE REAL GAME BEGINS', 'at': 'June', 'color': 'lemon'}, level=1)
E('esc1', NIA2, "Together Google, Nintendo and The Pokémon Company put in about thirty million dollars. Hanke's tiny team has two years to pull it off. Or the money runs out.",
  [('hanke', -1.6, 'money', ['present', 'count', 'point', 'nervous']), ('ishi', 0.4, 'cheque', ['proud', 'present', 'cheer'])],
  card={'big': '$30 MILLION', 'sub': 'ABOUT', 'at': 'thirty', 'color': 'mint'}, level=1)
E('esc1', NIA2, "Here's a clever trick. Ingress players had already marked thousands of cool real-world places on the map. Statues, murals, fountains. Those become the stops in Pokémon Go.",
  [('hanke', -1.6, 'paper', ['think', 'pitch', 'present', 'cheer']), ('staff', 0.4, PH, ['surprised', 'point', 'clap'])],
  card={'big': 'REAL PLACES = STOPS', 'at': 'clever', 'color': 'sky'}, level=1)
E('esc1', NIA2, "In September twenty fifteen, they announce it to the world. A game where the monsters live in your neighborhood, and you have to walk to find them.",
  [('hanke', -1.6, PH, ['wave', 'present', 'point', 'cheer']), ('ishi', 0.4, PH, ['clap', 'proud', 'cheer'])],
  card={'big': 'SEPTEMBER 2015', 'sub': 'IT\'S OFFICIAL', 'at': 'September', 'color': 'lemon'}, level=1)
E('esc1', NIA2, "A month later, Niantic leaves Google and becomes its own company. Hanke's little team is on its own now. And the clock is ticking.",
  [('hanke', -1.6, 'briefcase', ['wave', 'proud', 'think', 'nervous'], True), ('staff', 0.4, 'laptop', ['clap', 'cheer', 'excited'])],
  card={'big': 'OCTOBER 2015', 'sub': 'NIANTIC GOES SOLO', 'at': 'month', 'color': 'sky'}, level=1)

E('esc1', NIA2, "Now, the team has a puzzle. How do you make a monster appear in your real street? Their answer: your phone's camera and its map.",
  [('hanke', -1.6, PH, ['think', 'pitch', 'present', 'excited']), ('nomura', 0.4, 'laptop', ['type', 'think', 'point'])],
  card={'big': 'CAMERA + MAP', 'at': 'puzzle', 'color': 'sky'}, level=1)
E('esc1', PARK, "Point your phone at your kitchen table, and a Pokémon pops up, sitting right next to your cereal bowl. Try explaining that to your grandma in nineteen eighty-five.",
  [('kid', -1.2, PH, ['excited', 'point', 'laugh', 'cheer']), ('grandma', 1.0, 'cereal', ['surprised', 'confused', 'shock', 'clap'])],
  card={'big': 'MONSTER ON YOUR TABLE', 'at': 'kitchen', 'color': 'mint'}, level=1)
E('esc1', TOWN, "And here's the trick that gets people moving. To hatch a mystery egg, you have to walk kilometers. The game counts your steps. No walking, no baby monster.",
  [('mom', -1.6, 'ball', ['present', 'point', 'laugh', 'cheer']), ('kid', 0.4, PH, ['excited', 'run', 'cheer'])],
  card={'big': 'WALK TO HATCH EGGS', 'at': 'hatch', 'color': 'lemon'}, level=1)
E('esc1', NIA2, "But the money is nearly gone, and the monsters are hard to build. Hanke's team sleeps at the office, fixes bugs, and fixes the bugs that fix the bugs.",
  [('hanke', -1.6, 'coffee', ['nervous', 'sleep', 'think', 'facepalm']), ('staff', 0.4, 'laptop', ['type', 'scared', 'sad', 'facepalm'])],
  card={'big': 'BUGS EVERYWHERE', 'at': 'money', 'color': 'berry'}, level=1)
# ================= ESC2: launch
E('esc2', NIA3, "Finally, it's launch day: July sixth, twenty sixteen. Pokémon Go goes live in the United States, Australia and New Zealand. Everyone at Niantic holds their breath.",
  [('hanke', -1.6, PH, ['excited', 'present', 'point', 'cheer']), ('staff', 0.4, 'laptop', ['nervous', 'type', 'clap'])],
  card={'big': 'JULY 6, 2016', 'sub': 'LAUNCH DAY', 'at': 'July', 'color': 'lemon'}, level=2, fx='flash')
E('esc2', NIA3, "Then the number of players explodes. Way more than anyone planned for. Fifty times more traffic than Niantic had expected, according to Google, which ran its servers.",
  [('staff', -1.6, 'laptop', ['shock', 'type', 'scared', 'facepalm']), ('hanke', 0.4, PH, ['surprised', 'think', 'shock'])],
  card={'big': '50x MORE PLAYERS', 'sub': 'THAN EXPECTED', 'at': 'Fifty', 'color': 'berry'}, level=2, fx='shake')
E('esc2', NIA3, "The servers crash. Players stare at error screens. Kids refresh and refresh. Engineers run around the office like it's a fire drill, and engineers from Google rush in to help.",
  [('ops', -1.6, 'laptop', ['scared', 'type', 'run', 'facepalm']), ('staff', 0.4, 'laptop', ['shock', 'type', 'scared'])],
  card={'big': 'SERVER ERROR!', 'at': 'servers', 'color': 'berry'}, level=2, fx='shake')
E('esc2', NIA3, "Later, Hanke admitted it plainly. They just weren't ready for what happened. Honestly, who would be?",
  [('hanke', -1.6, 'paper', ['sad', 'shrug', 'think', 'nervous']), ('ops', 0.4, 'laptop', ['idle', 'sad', 'shrug'])],
  card={'big': 'NOT READY!', 'at': 'admitted', 'color': 'lemon'}, level=2)
E('esc2', LIVING, "Meanwhile, kids in other countries are going nuts. Germany gets the game on July thirteenth. The United Kingdom, a day later. And Japan, the home of Pokémon, on July twenty-second.",
  [('kid', -1.4, PH, ['sad', 'cry', 'shock', 'cheer']), ('kid2', 0.8, PH, ['excited', 'point', 'clap', 'cheer'])],
  card={'big': 'JAPAN: JULY 22', 'sub': 'HOME OF POKÉMON', 'at': 'Germany', 'color': 'sky'}, level=2)
E('esc2', TOWN2, "Streets fill up. Parks fill up. People who never met start talking, just to say, hey, there's a monster behind that bench!",
  [('kid', -1.6, PH, ['point', 'excited', 'cheer', 'wave']), ('mom', 0.4, PH, ['surprised', 'point', 'laugh', 'clap'])],
  card={'big': 'MONSTER BEHIND THE BENCH!', 'at': 'Streets', 'color': 'mint'}, level=2)
E('esc2', PARK, "Grandparents joined in too. In the park, a grandpa and his grandson walked side by side, each one hunting, each one convinced he was winning.",
  [('grandpa', -1.2, PH, ['proud', 'point', 'laugh', 'cheer']), ('kid', 1.0, PH, ['excited', 'clap', 'cheer', 'dance'])],
  card={'big': 'ALL AGES', 'at': 'Grandparents', 'color': 'lemon'}, level=2)
E('esc2', TOWN2, "And everywhere you looked, the same thing. Crowds standing in a plaza at midnight, all staring at the same bush, and all whispering. There's a rare one over there!",
  [('kid', -1.6, PH, ['point', 'excited', 'run', 'cheer']), ('dad', 0.4, PH, ['surprised', 'point', 'laugh', 'dance'])],
  card={'big': 'A RARE ONE!', 'at': 'plaza', 'color': 'lemon'}, level=2)
E('esc2', NIA3, "While players hunted, the Niantic team stared at their screens in disbelief. The number of downloads kept climbing, hour after hour, day after day.",
  [('hanke', -1.6, 'laptop', ['shock', 'think', 'surprised', 'cheer']), ('staff', 0.4, 'laptop', ['clap', 'cheer', 'dance'])],
  card={'big': 'IT KEEPS CLIMBING', 'at': 'downloads', 'color': 'sky'}, level=2)
E('esc2', NEWS, "Within the first month, Pokémon Go was downloaded about one hundred thirty million times. It reached number one in the download charts of seventy countries at the same time.",
  [('anchor', 0.7, PH, ['talk', 'point', 'present', 'shock'])],
  card={'big': '130 MILLION', 'sub': 'IN ONE MONTH', 'at': 'month', 'color': 'mint'}, level=2, fx='shake')
E('esc2', MUSEUM, "It also became the fastest mobile game ever to make one hundred million dollars. It took just twenty days. Guinness World Records handed out five trophies.",
  [('hanke', -1.0, 'trophy', ['proud', 'present', 'cheer', 'dance']), ('staff', 1.4, 'money', ['clap', 'cheer', 'wink'], True)],
  card={'big': '$100 MILLION IN 20 DAYS', 'at': 'fastest', 'color': 'lemon'}, level=2)
E('esc2', NEWS, "By September eighth, the number hit five hundred million downloads. Eight weeks after launch. Half a billion! For a game that began as a joke.",
  [('anchor', 0.7, 'tablet', ['talk', 'point', 'shock', 'cheer'])],
  card={'big': '500 MILLION', 'sub': 'SEPTEMBER 2016', 'at': 'five', 'color': 'sky'}, level=2, fx='shake')

# ================= ESC3: Nintendo stock
E('esc3', NEWS2, "Now watch what happens to Nintendo. Everyone thinks Nintendo must be raking in cash. So investors buy its shares like crazy.",
  [('anchor', 0.7, 'paper', ['talk', 'point', 'present', 'shock'])],
  card={'big': 'EVERYONE BUYS NINTENDO', 'at': 'Nintendo', 'color': 'sky'}, level=3)
E('esc3', NEWS2, "A quick word for anyone new to stocks. A share is a tiny slice of a company. When people think the company will earn lots of money, they pay more for a slice, and the price goes up.",
  [('anchor', 0.7, 'paper', ['talk', 'present', 'point', 'cheer'])],
  card={'big': 'A SHARE = A TINY SLICE', 'at': 'stocks', 'color': 'mint'}, level=3)
E('esc3', NEWS2, "In just two weeks, Nintendo's shares more than double. The company is suddenly worth more than forty billion dollars.",
  [('trader', -1.0, 'money', ['cheer', 'count', 'dance', 'cheer']), ('trader2', 1.4, 'paper', ['clap', 'cheer', 'laugh'])],
  card={'big': 'SHARES DOUBLE', 'sub': 'WORTH $40+ BILLION', 'at': 'double', 'color': 'mint'}, level=3)
E('esc3', NEWS2, "But then, on Friday night, July twenty-second, Nintendo sends out a note. It says Pokémon Go will have only a small effect on its profits.",
  [('anchor', 0.7, 'paper', ['talk', 'shock', 'point', 'shrug'])],
  card={'big': 'SMALL EFFECT ON PROFIT', 'at': 'Friday', 'color': 'berry'}, level=3)
E('esc3', LOT, "The reason? Nintendo didn't make the game. Niantic did. And the Pokémon rights belong to The Pokémon Company, of which Nintendo owns only about a third.",
  [('trader', -1.4, 'paper', ['confused', 'think', 'shock', 'facepalm']), ('ishi', 1.0, 'paper', ['idle', 'point', 'shrug', 'cross'])],
  card={'big': 'ONLY ABOUT A THIRD', 'at': 'reason', 'color': 'lemon'}, level=3)
E('esc3', LIVING, "Imagine your friend bakes a giant pizza, and pays a cheese shop for the cheese. If you own a third of the cheese shop, you only get a slice of the cheese money. Not the whole pizza.",
  [('kid', -1.4, 'cereal', ['present', 'think', 'point', 'laugh']), ('kid2', 0.8, 'cereal', ['confused', 'laugh', 'clap', 'cheer'])],
  card={'big': 'ONLY A SLICE OF THE CHEESE', 'at': 'pizza', 'color': 'lemon'}, level=3)
E('esc3', NEWS3, "On Monday morning, traders hit the sell button. Nintendo's shares drop about eighteen percent in a single day.",
  [('trader', -1.0, 'phone', ['shock', 'scared', 'cry', 'facepalm']), ('trader2', 1.4, 'paper', ['fall', 'sad', 'facepalm'])],
  card={'big': 'DOWN 18%', 'sub': 'IN ONE DAY', 'at': 'eighteen', 'color': 'berry'}, level=3, fx='shake')
E('esc3', NEWS3, "The funniest part? The game was the biggest hit in years, and its stock still crashed. Even so, the shares were still way above where they were before the game launched.",
  [('anchor', 0.7, 'tablet', ['talk', 'laugh', 'present', 'shrug'])],
  card={'big': 'HIT GAME. SAD STOCK.', 'at': 'funniest', 'color': 'lemon'}, level=3)

# ================= more chaos: Go Fest
E('esc3', FEST, "A year later, Niantic throws a giant party in Chicago: Pokémon Go Fest. More than twenty thousand tickets sell out in under half an hour.",
  [('host', -0.8, 'mic', ['present', 'cheer', 'point', 'dance']), ('hanke', 1.6, 'trophy', ['clap', 'cheer', 'proud'], True)],
  card={'big': 'GO FEST, CHICAGO', 'sub': '20,000+ TICKETS', 'at': 'Chicago', 'color': 'sky'}, level=3)
E('esc3', FEST, "The big day arrives, and here's the problem. Thousands of people in one park, all on their phones. The networks give up. Nobody can play a phone game, on their phones.",
  [('kid', -1.2, PH, ['excited', 'sad', 'cry', 'facepalm']), ('mom', 1.0, PH, ['laugh', 'shock', 'cross', 'facepalm'])],
  card={'big': 'NO SIGNAL!', 'at': 'problem', 'color': 'berry'}, level=3, fx='shake')
E('esc3', FEST, "Niantic said sorry. It refunded every ticket and gave each visitor a hundred dollars of in-game coins. Even the biggest hits have a bad day.",
  [('hanke', -1.2, 'envelope', ['sad', 'present', 'shrug', 'nervous']), ('host', 1.0, 'money', ['idle', 'sad', 'clap'])],
  card={'big': 'REFUND + $100 COINS', 'at': 'sorry', 'color': 'lemon'}, level=3)

# ================= YOU SEE
E('yousee', TOWN2, "You see, Pokémon Go worked because it got people outside. Not on the couch, not in a bedroom. Out on real streets, with real friends, looking at real places.",
  [('kid', -1.6, PH, ['present', 'point', 'cheer', 'dance']), ('mom', 0.4, PH, ['laugh', 'clap', 'cheer'])],
  card={'big': 'GET OUT. PLAY.', 'at': 'outside', 'color': 'mint'})
E('yousee', TOWN2, "Here's what makes the story special. The people who made it didn't plan a world record. They planned a small game for fans of maps. The world had other ideas.",
  [('hanke', -1.6, PH, ['think', 'present', 'laugh', 'cheer']), ('nomura', 0.4, 'laptop', ['proud', 'clap', 'laugh'])],
  card={'big': 'A SMALL GAME FOR MAP FANS', 'at': 'special', 'color': 'mint'})
E('yousee', TOWN2, "And it worked because it used something that had been sitting there all along. Maps, phones and a monster that millions of kids already loved.",
  [('nomura', -1.6, 'laptop', ['proud', 'present', 'point', 'cheer']), ('kid', 0.4, PH, ['excited', 'cheer', 'wink'])],
  card={'big': 'MAP + PHONE + POKÉMON', 'at': 'sitting', 'color': 'sky'})
E('yousee', NEWS, "By twenty nineteen, Pokémon Go passed one billion downloads. And it's still played today, every single day, by millions of people.",
  [('anchor', 0.7, PH, ['talk', 'present', 'cheer', 'shock'])],
  card={'big': '1 BILLION', 'sub': 'DOWNLOADS BY 2019', 'at': 'nineteen', 'color': 'lemon'}, fx='shake')

# ================= PAYOFF
E('yousee', MUSEUM, "At the end of that year, Pokémon Go won the awards for best mobile game and best family game at The Game Awards. A game for kids, grandparents and everyone in between.",
  [('hanke', -1.0, 'trophy', ['proud', 'present', 'cheer', 'dance']), ('nomura', 1.4, 'trophy', ['clap', 'cheer', 'proud'], True)],
  card={'big': 'BEST FAMILY GAME', 'sub': 'THE GAME AWARDS 2016', 'at': 'awards', 'color': 'lemon'})
E('payoff', MAPS2, "So let's go back to where it all began. A prank. One day of silly pretend monsters on a map. Something people assumed would vanish by April second.",
  [('nomura', -1.0, 'laptop', ['proud', 'present', 'laugh', 'cheer']), ('googler', 1.4, 'paper', ['clap', 'cheer', 'laugh'])],
  card={'big': 'A ONE-DAY JOKE', 'at': 'prank', 'color': 'lemon'})
E('payoff', NIA, "Hanke's tiny team, short on money, with a game hardly anyone knew, took a joke seriously. And the joke made billions.",
  [('hanke', -1.6, 'trophy', ['proud', 'present', 'cheer', 'dance']), ('staff', 0.4, 'money', ['clap', 'cheer', 'dance'])],
  card={'big': 'THE JOKE MADE BILLIONS', 'at': 'billions', 'color': 'mint'}, fx='shake')
E('payoff', LOT, "A prank from Google turned into a game with a billion downloads. Not bad for a joke.",
  [('kid', -1.0, PH, ['cheer', 'present', 'dance']), ('kid2', 1.4, PH, ['cheer', 'clap', 'dance'])],
  card={'big': 'NOT BAD FOR A JOKE', 'at': 'joke', 'color': 'lemon'}, fx='shake')
b('outro', LOT, "Follow for more true stories like this.",
  [c('nomura', [-1.6, 0.0], ['wave'], "Follow", prop=PH), c('kid', [0.0, 0.1], ['wave'], "Follow", prop=PH), c('trader', [1.6, 0.2], ['facepalm'], "Follow", face=-1)],
  cam={'shot': 'wide', 'on': ['nomura', 'kid', 'trader'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'pokemon_go_april_fools_joke', 'long': True,
  'highlight': ['Pokémon', 'Go', 'Google', 'Niantic', 'Hanke', 'Nomura', 'Ingress', 'Nintendo', 'million', 'billion', 'joke', 'prank', 'servers', 'eighteen', 'fifty'],
  'caps': [['March thirty-first, twenty fourteen', 'March 31, 2014'], ['two thousand twelve', '2012'], ['two thousand four', '2004'], ['two thousand ten', '2010'], ['twenty fourteen', '2014'], ['twenty fifteen', '2015'], ['twenty sixteen', '2016'], ['twenty nineteen', '2019'],
           ['five hundred million', '500 million'], ['one hundred thirty million', '130 million'], ['one hundred million dollars', '$100 million'], ['thirty million dollars', '$30 million'], ['forty billion dollars', '$40 billion'], ['twenty thousand', '20,000'],
           ['one billion', '1 billion'], ['eighteen percent', '18%'], ['Fifty times', '50x'], ['twenty days', '20 days'], ['seventy countries', '70 countries'], ['a hundred dollars', '$100']],
  'cast': CAST,
  'thumb': {'top': 'A JOKE BECAME A GAME', 'big': '500 MILLION', 'pill': 'THE POKÉMON GO STORY', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'nomura', 'pose': 'laugh', 'prop': 'phone', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle', 'no': 'cross', 'yes': 'thumbs'}
for x in B:
    for ce in x['cast']:
        ce['pose'] = FIX.get(ce['pose'], ce['pose'])
        if ce.get('then'):
            ce['then'] = [FIX.get(w, w) if i % 2 == 0 else w for i, w in enumerate(ce['then'])]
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
    if len(x['cast']) % 1 or any(len(ce.get('then') or []) % 2 for ce in x['cast']): print('beat', i, 'odd then'); bad += 1
json.dump(story, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
