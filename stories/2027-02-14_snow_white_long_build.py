# Generator for the 2027-02-14 long video (Snow White: "Disney's Folly" -> standing ovation), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread 5.
# python3 stories/2027-02-14_snow_white_long_build.py <out.json>
# Compact spec: cast entry = "id x pose [p=prop] [e=enterX] [f] [z=Z] pose@word ..."   (f = face left)
import json, sys, re
B = []
def parse(s, z):
    t = s.split(); d = {'id': t[0], 'at': [float(t[1]), z], 'pose': t[2]}; then = []
    for w in t[3:]:
        if w.startswith('p='): d['prop'] = w[2:]
        elif w.startswith('e='): d['enter'] = [float(w[2:]), z]
        elif w.startswith('z='): d['at'][1] = float(w[2:])
        elif w == 'f': d['face'] = -1
        elif w.startswith('run@'): d['run'] = True
        elif '@' in w:
            p, k = w.split('@'); then += [p, k]
    if then: d['then'] = then
    return d
def b(part, L, say, cast, shot, on, yaw=10, move='in', c2=None, card=None, **kw):
    loc, z = L
    cs = [parse(x, z) for x in cast]
    ids = [x['id'] for x in cs]
    onv = ids if on == '*' else on
    d = {'part': part, 'loc': loc, 'say': say, 'cast': cs, 'cam': {'shot': shot, 'on': onv, 'move': move, 'yaw': yaw}}
    if c2:  # (word, shot, on, move, yaw)
        w, sh, o, mv, yw = c2
        d['cams'] = [[w, {'shot': sh, 'on': (ids if o == '*' else o), 'move': mv, 'yaw': yw}]]
    if card: d['card'] = card
    d.update(kw); B.append(d)

# ---------------- locations (loc dict, default z)
STUDIO = ({'type': 'startup', 'sign': 'DISNEY BROS.', 'board': 'MICKEY SHORTS', 'props': []}, -3.4)
STUDIO2 = ({'type': 'startup', 'sign': 'DISNEY STUDIO', 'board': 'SNOW WHITE?', 'props': []}, -3.4)
STUDIO3 = ({'type': 'startup', 'sign': 'DISNEY STUDIO', 'board': 'MONEY: 0', 'props': []}, -3.4)
LAB = ({'type': 'lab', 'board': 'SNOW WHITE', 'props': [{'type': 'easel', 'at': [-3.2, -1.2]}, {'type': 'easel', 'at': [3.4, -1.2]}, {'type': 'workbench', 'at': [-3.0, -1.8]}]}, -0.4)
LAB2 = ({'type': 'lab', 'board': 'THE 7 DWARFS', 'props': [{'type': 'easel', 'at': [-3.2, -1.2]}, {'type': 'easel', 'at': [3.4, -1.2]}, {'type': 'bookStack', 'at': [3.0, -1.8]}]}, -0.4)
FACT = ({'type': 'factory', 'col': '#7a9ad8', 'text': 'DISNEY', 'props': [{'type': 'conveyor', 'at': [0, -3.2]}, {'type': 'cardboardBox', 'at': [-3.0, -0.6]}, {'type': 'filingCabinet', 'at': [4.2, -2.6]}]}, -0.4)
HOME = ({'type': 'living', 'tv': False, 'wall': '#e8dcc0', 'props': [{'type': 'lampFloor', 'at': [-3.4, -5.0]}, {'type': 'grandClock', 'at': [3.4, -5.4]}, {'type': 'paintingFrame', 'at': [0, -5.8]}, {'type': 'armchair', 'at': [-5.6, -5.4]}]}, -3.6)
BANK = ({'type': 'boardroom', 'sign': 'BANK OF AMERICA', 'screen': 'LOAN:\n$250,000'}, -3.4)
BANK2 = ({'type': 'boardroom', 'sign': 'BANK OF AMERICA', 'screen': 'RISKY!'}, -3.4)
NEWS = ({'type': 'newsroom', 'screen': "DISNEY'S\nFOLLY?", 'sign': 'HOLLYWOOD NEWS'}, -0.5)
NEWS2 = ({'type': 'newsroom', 'screen': '$8 MILLION', 'sign': 'HOLLYWOOD NEWS'}, -0.5)
LOT = ({'type': 'lot', 'props': [{'type': 'cardboardBox', 'at': [-2.8, -1.4]}, {'type': 'balloons', 'at': [2.8, -1.4]}]}, 0.0)
PREM = ({'type': 'concert', 'screen': 'SNOW WHITE\nDEC 21, 1937'}, 0.2)
PREM2 = ({'type': 'concert', 'screen': 'STANDING\nOVATION'}, 0.2)
HQ = ({'type': 'hq', 'sign': 'DISNEY'}, 0.0)
MUSEUM = ({'type': 'museum', 'sign': 'AWARDS NIGHT', 'props': [{'type': 'podium', 'at': [2.2, -1.2]}, {'type': 'trophy3d', 'at': [2.2, -1.2], 'y': 1.0}]}, -0.4)
PARK = ({'type': 'park'}, 0.0)
SCHOOL = ({'type': 'school', 'board': 'SHORT CARTOONS\n7 MINUTES'}, -0.4)
CINEMA = ({'type': 'supermarket', 'sign': 'MOVIE THEATER', 'props': [{'type': 'popcornBucket', 'at': [-2.8, -1.4]}, {'type': 'popcornBucket', 'at': [2.8, -1.4]}]}, -0.4)

CAST = {
 'walt': {'preset': 'founder1', 'skin': '#f2c4a0', 'hair': '#2a1d12', 'hairStyle': 'slick', 'shirt': '#f4efe2', 'jacket': '#5b4a3a', 'tie': '#c8352b', 'mustache': True, 'beard': False, 'glasses': False, 'earrings': False, 'lashes': False},
 'roy': {'preset': 'banker2', 'skin': '#f0c8a8', 'hair': '#9a9aa6', 'hairStyle': 'bald', 'vest': '#4a5a7a', 'tie': '#1d1d24', 'glasses': True, 'mustache': False, 'beard': False, 'build': 'round', 'earrings': False, 'lashes': False},
 'lil': {'preset': 'teacher2', 'dress': '#c85a7a', 'skin': '#f2c4a0', 'hair': '#4a3320', 'hairStyle': 'bob'},
 'rosen': {'preset': 'banker1', 'skin': '#e8b894', 'hair': '#6b4630', 'hairStyle': 'slick', 'vest': '#2e7d32', 'tie': '#ffd23f', 'glasses': True, 'mustache': False, 'beard': False, 'earrings': False, 'lashes': False},
 'critic': {'preset': 'reporter1', 'skin': '#d9a37e', 'jacket': '#8a5a3a', 'hat': {'type': 'beret', 'color': '#3a3a48'}, 'mustache': True, 'earrings': False, 'lashes': False},
 'anna': {'preset': 'artist1', 'skin': '#f5d0b0', 'hair': '#e0b050', 'hairStyle': 'ponytail', 'dress': None, 'shirt': '#ff8a3d'},
 'ben': {'preset': 'artist2', 'skin': '#8a5a3a', 'hairStyle': 'afro', 'shirt': '#6b4de6', 'earrings': False, 'lashes': False, 'dress': None},
 'cy': {'preset': 'coder1', 'skin': '#d9a37e', 'hair': '#2a1d12', 'hairStyle': 'spiky', 'shirt': '#2fd6a3', 'glasses': True, 'beard': False, 'earrings': False, 'lashes': False},
 'star1': {'preset': 'popstar1', 'skin': '#f5d0b0', 'dress': '#d93a6e'},
 'star2': {'preset': 'host1', 'skin': '#e8b894', 'jacket': '#1d1d24', 'tie': '#e8453c', 'mustache': True, 'earrings': False, 'lashes': False},
 'fan': {'preset': 'grandma1', 'skin': '#f2c4a0'},
 'anchor': {'preset': 'reporter2', 'jacket': '#ff4f7b'},
 'rival': {'preset': 'ceo1', 'skin': '#d9a37e', 'hair': '#1d1d24', 'hairStyle': 'slick', 'jacket': '#3a3356', 'tie': '#2fd6a3', 'mustache': True, 'beard': False},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}

# ================= HOOK (4)
b('hook', NEWS, "Hollywood laughed at this movie before anyone had seen a single minute of it.",
  ['critic -0.6 smug p=paper laugh@laughed e=-6', 'anna 1.4 sad p=paper shrug@movie f'], 'mid', '*', 12, c2=('laughed', 'close', 'critic', 'push', 0),
  card={'big': 'HOLLYWOOD LAUGHED', 'at': 0, 'color': 'berry'}, fx='shake')
b('hook', SCHOOL, "A cartoon that lasts ninety minutes? Nobody will sit through that, said the experts. They even gave it a mean nickname.",
  ['critic -1.4 cross laugh@Nobody point@experts angry@nickname', 'cy 1.2 shock p=popcorn confused@sit shrug@experts f'], 'mid', '*', 15, c2=('nickname', 'close', 'critic', 'push', 10),
  card={'big': '90 MINUTES?!', 'at': 'ninety', 'color': 'lemon'})
b('hook', PREM2, "But on opening night, the whole theater jumped up and cheered. And the movie went on to earn eight million dollars.",
  ['star1 -1.8 cheer clap@cheered dance@earn', 'star2 0.0 clap cheer@jumped slam@million f', 'fan 1.8 cheer clap@cheered excited@eight f'], 'wide', '*', 5, move='crane', c2=('eight', 'mid', 'star2', 'in', 10),
  card={'big': '$8 MILLION', 'at': 'eight', 'color': 'mint'})
b('hook', LOT, "This is the true story of Snow White, and the man who bet everything on it. Hollywood called it Disney's Folly.",
  ['walt -1.0 proud wink@Snow present@bet p=paper', 'roy 1.4 nervous facepalm@everything shrug@Folly f'], 'wide', '*', 5, move='crane', c2=('Folly', 'mid', 'walt', 'in', 10),
  card={'big': "DISNEY'S FOLLY", 'sub': 'TRUE STORY', 'at': 'Folly', 'color': 'lemon'})

# ================= SETUP
b('setup', STUDIO, "Our story starts in Hollywood, in California, in nineteen thirty-four. A man named Walt Disney is famous all over the world, thanks to a cartoon mouse called Mickey.",
  ['walt -1.4 wave p=mouse:sketch proud@Hollywood point@California present@Mickey e=-6'], 'wide', 'walt', 10, move='truckR', c2=('Mickey', 'close', 'walt', 'push', 0),
  card={'big': '1934', 'sub': 'HOLLYWOOD', 'at': 'nineteen', 'color': 'lemon'})
b('setup', CINEMA, "Back then, cartoons were short. Seven minutes, maybe eight. People watched them in the movie theater, right before the main film. Like a snack before dinner.",
  ['walt -1.6 present p=popcorn laugh@Seven point@theater eat@snack', 'fan 1.2 cheer p=popcorn clap@watched laugh@dinner f e=6'], 'mid', '*', 10, c2=('snack', 'close', 'walt', 'push', 10),
  card={'big': '7 MINUTES', 'sub': 'A CARTOON, TOPS', 'at': 'Seven', 'color': 'sky'})
b('setup', CINEMA, "Back then, the stars of the show were real actors in real movies. Cartoons were the side dish. And Walt wanted to turn the side dish into the main course.",
  ['walt -1.6 pitch p=popcorn point@actors present@side shrug@dish cheer@main', 'fan 1.2 laugh p=popcorn clap@show cheer@course f'], 'mid', '*', 10, c2=('main', 'close', 'walt', 'push', 0),
  card={'big': 'SIDE DISH', 'sub': 'TO MAIN COURSE', 'at': 'side', 'color': 'lemon'})
b('setup', STUDIO, "Walt had a wild idea. What if a cartoon could be as long as a real movie? Ninety minutes of drawings. Nobody in the world had ever done that.",
  ['walt -1.4 think surprised@wild pitch@movie point@Ninety shrug@Nobody p=paper', 'cy 0.6 confused think@real shake@Nobody f e=6'], 'mid', '*', 10, c2=('Ninety', 'close', 'walt', 'push', 10),
  card={'big': 'FIRST EVER', 'sub': 'A 90-MINUTE CARTOON', 'at': 'Ninety', 'color': 'mint'})
b('setup', STUDIO, "To get a sense of how crazy that was, think about it. Every second of a cartoon is made of about twenty-four drawings. Ninety minutes means well over a hundred thousand pictures. Painted by hand.",
  ['walt -1.8 count p=paper think@think write@twenty-four dizzy@hundred', 'anna 0.2 write p=pen idle@second dizzy@hundred f e=6', 'ben 2.0 type bored@pictures sad@hand f e=7'], 'wide', '*', 10, move='orbitL', c2=('hundred', 'mid', 'walt', 'in', 10),
  card={'big': '24 DRAWINGS', 'sub': 'FOR EVERY SECOND', 'at': 'twenty-four', 'color': 'lemon'})
b('setup', STUDIO, "Here's how cartoons work. Artists draw one picture, then another that is just a tiny bit different, and then another. Flip through them fast, like a flip book, and the drawings seem to move and come alive.",
  ['anna -1.8 write p=paper pitch@picture point@different wave@flip', 'ben 0.2 present p=paper cheer@flip laugh@alive dance@alive f e=5', 'walt 2.4 clap proud@Artists think@fast f'], 'mid', '*', 12, c2=('flip', 'close', 'anna', 'push', 10),
  card={'big': 'FLIP BOOK MAGIC', 'sub': 'DRAWINGS THAT MOVE', 'at': 'flip', 'color': 'sky'})
b('setup', STUDIO, "So what story would fill ninety minutes? Walt picked an old fairy tale. A princess, a wicked queen, a magic mirror, and seven little men who dig for gems. Snow White.",
  ['walt -1.4 pitch present@picked p=book:#c8352b point@princess wink@mirror cheer@Snow'], 'mid', 'walt', 10, c2=('mirror', 'close', 'walt', 'push', 0),
  card={'big': 'SNOW WHITE', 'sub': 'AND THE SEVEN DWARFS', 'at': 'Snow', 'color': 'berry'})
b('setup', HOME, "At home, Walt told his wife Lillian and his brother Roy. Roy ran the money side of the studio. And Roy's face did something funny. He looked like he'd just bitten into a lemon.",
  ['walt -2.0 present p=book:#c8352b wave@home point@Lillian cheer@Roy', 'lil -0.4 clap smile@wife nervous@Roy f', 'roy 1.2 disgust facepalm@face shock@lemon f e=6'], 'wide', '*', 10, move='orbitR', c2=('lemon', 'close', 'roy', 'push', -10))
b('setup', HOME, "As the story goes, both of them tried to talk Walt out of it. Roy knew how much cartoons cost. A long one could cost ten times more than a short one. And a flop could end the whole studio.",
  ['roy -1.6 angry slam@talk count@cost p=money point@ten shock@studio', 'lil 0.4 nervous shake@tried facepalm@flop f', 'walt 2.2 think confused@story smug@long f'], 'wide', '*', 10, move='orbitL', c2=('studio', 'close', 'roy', 'push', 10),
  card={'big': 'RISKY!', 'sub': '10x THE PRICE OF A SHORT', 'at': 'ten', 'color': 'berry'}, fx='shake')
b('setup', STUDIO, "But Walt did not give up. He called his whole team together. And for hours, he acted out the entire movie. Every single scene.",
  ['walt -1.0 present pitch@called p=sign:SNOW dance@hours point@acted cheer@scene', 'anna 1.4 excited clap@team laugh@hours f e=6', 'ben 3.0 wave cheer@acted dizzy@scene f e=7', 'cy -3.0 wave shock@hours clap@Every e=-7'], 'wide', '*', 10, move='orbitR', c2=('acted', 'mid', 'walt', 'in', 10))
b('setup', STUDIO, "He played the princess. He played the wicked queen. He played all seven dwarfs, one after the other, with funny walks and silly voices. His team could not stop laughing.",
  ['walt -1.0 dance wink@princess angry@queen laugh@dwarfs fall@silly run@voices', 'anna 1.4 laugh clap@wicked cheer@laughing f', 'ben 3.0 laugh dizzy@walks clap@stop f e=7'], 'mid', '*', 12, c2=('dwarfs', 'wide', '*', 'out', 5),
  fx='shake')
b('setup', LAB2, "The dwarfs needed names. And the first ideas were hilarious. According to old studio notes, the team tried names like Jumpy, Deafy, Wheezy, Chesty and Burpy. Burpy!",
  ['walt -2.0 point p=paper think@names laugh@hilarious shrug@Wheezy', 'cy 0.4 laugh p=paper write@Jumpy cheer@Chesty f', 'anna 2.4 excited laugh@Burpy clap@Burpy f e=7'], 'wide', '*', 10, move='orbitL', c2=('Burpy', 'mid', 'anna', 'in', -10),
  card={'big': 'BURPY?!', 'sub': 'A REJECTED DWARF NAME', 'at': 'Burpy', 'color': 'lemon'}, fx='shake')
b('setup', LAB2, "In the end, they chose Doc, Grumpy, Happy, Sleepy, Bashful, Sneezy, and Dopey. And Dopey never speaks a single word. The team just could not find a voice that fit him.",
  ['walt -2.0 present p=paper point@Doc wink@Sneezy shrug@Dopey', 'ben 0.0 cheer clap@Happy sleep@Sleepy f', 'cy 2.0 confused think@voice shrug@fit f'], 'wide', '*', 10, move='truckR', c2=('Dopey', 'mid', 'walt', 'in', 10),
  card={'big': '7 DWARFS', 'sub': 'DOC · GRUMPY · HAPPY · SLEEPY · BASHFUL · SNEEZY · DOPEY', 'at': 'chose', 'color': 'mint'})
b('setup', LAB, "Then there was the princess herself. The studio held auditions for her voice. A young singer named Adriana Caselotti, just eighteen years old, got the part. And she had to sing, and talk, and giggle, all in a voice that sounded kind.",
  ['walt -1.8 point cheer@auditions present@singer wink@Adriana proud@part', 'ben 1.0 clap sing@sing laugh@giggle f e=6', 'anna 2.8 clap excited@giggle cheer@kind f e=7'], 'wide', '*', 10, move='truckR', c2=('part', 'mid', 'walt', 'in', 10),
  card={'big': 'ADRIANA CASELOTTI', 'sub': 'THE VOICE OF SNOW WHITE', 'at': 'Adriana', 'color': 'lemon'})
b('setup', FACT, "Snow White would take about three years to make. Roughly seven hundred and fifty artists drew and painted it. That is more people than most schools have students.",
  ['anna -1.8 write p=pen proud@years point@seven cheer@schools', 'ben 0.0 write p=pen excited@artists laugh@people f', 'cy 1.8 type shock@hundred dizzy@students f'], 'wide', '*', 10, move='crane', c2=('seven', 'mid', 'anna', 'in', 10),
  card={'big': '750 ARTISTS', 'sub': 'ABOUT 3 YEARS', 'at': 'seven', 'color': 'sky'})

# ================= MOCK
b('mock', NEWS, "But Hollywood was not impressed. Newspapers and film insiders had a joke. They did not call the project Snow White. They called it Disney's Folly.",
  ['critic -1.0 laugh p=paper smug@impressed point@joke present@Folly', 'anchor 1.4 talk p=mic point@Newspapers laugh@Folly f'], 'mid', '*', 12, c2=('Folly', 'close', 'critic', 'push', 0),
  card={'big': "DISNEY'S FOLLY", 'sub': 'A FOOLISH PROJECT', 'at': 'Folly', 'color': 'berry'}, fx='shake')
b('mock', NEWS, "A folly is a silly, expensive idea that is sure to fail. Like building a boat out of cheese. The experts were certain. Nobody would sit in a dark theater for ninety minutes, watching a cartoon.",
  ['critic -1.0 laugh cross@silly point@boat angry@experts shrug@Nobody', 'anchor 1.4 laugh p=mic cheer@cheese shake@watching f'], 'mid', '*', 12, c2=('boat', 'close', 'anchor', 'push', -10),
  card={'big': 'FOLLY =', 'sub': 'SILLY + EXPENSIVE + SURE TO FAIL', 'at': 'folly', 'color': 'lemon'})
b('mock', NEWS, "Some jokers said people would get bored in the first ten minutes. Others said they would fall asleep with their popcorn in their lap. A cartoon this long? It sounded as silly as a movie about a sneeze.",
  ['critic -1.0 laugh sleep@fall point@bored cheer@sneeze p=paper', 'anchor 1.4 laugh p=mic dance@popcorn clap@sneeze f'], 'mid', '*', 12, c2=('popcorn', 'close', 'anchor', 'push', -10))
b('mock', STUDIO2, "Even some of Walt's own friends worried. The studio was proud of its short cartoons, which made money. Why risk everything on one giant gamble?",
  ['roy -1.2 nervous count@money p=money shrug@risk facepalm@gamble', 'walt 1.2 determined cross@friends point@proud smug@giant f'], 'mid', '*', 12, c2=('gamble', 'close', 'roy', 'push', 10))

# ================= ESC 1: money problems
b('esc1', STUDIO3, "Walt started with a small budget. About two hundred and fifty thousand dollars, according to the early plans. That sounded like a lot of money. It was not.",
  ['walt -1.4 present p=cheque:$250,000 proud@small point@thousand smug@sounded', 'roy 1.0 think count@plans shake@not f'], 'mid', '*', 12, c2=('thousand', 'close', 'walt', 'push', 10),
  card={'big': '$250,000', 'sub': 'THE EARLY PLAN', 'at': 'hundred', 'color': 'mint'})
b('esc1', STUDIO3, "And here's the crazy part. Nobody really knew what a long cartoon would cost, because nobody had ever made one. It was like building a rocket with no instruction manual.",
  ['walt -1.4 shrug p=paper confused@Nobody point@cost laugh@rocket', 'roy 1.2 facepalm shake@crazy sad@manual f'], 'mid', '*', 12, c2=('rocket', 'close', 'walt', 'push', 0))
b('esc1', LAB, "Because every scene needed more work than anyone had planned. Walt wanted the animals to look real. The princess to move like a real person. The forest to feel deep and a little bit scary.",
  ['anna -2.0 write p=pencil think@scene pitch@animals present@person', 'ben 0.2 write p=pen excited@real nervous@scary f', 'walt 2.0 point cross@wanted proud@forest f'], 'wide', '*', 10, move='orbitR', c2=('forest', 'mid', 'walt', 'in', -10))
b('esc1', LAB, "So the team made scenes again and again. Sometimes a few seconds of movie took days. And any scene that wasn't perfect went straight into the trash.",
  ['anna -2.0 angry slam@again write@Sometimes dizzy@days', 'ben 0.2 sad p=paper cry@trash shrug@perfect f', 'walt 2.2 hips determined@perfect point@trash f'], 'mid', '*', 10, c2=('trash', 'close', 'ben', 'in', -10))
b('esc1', LAB2, "Even tiny things took forever. Take Sneezy's sneeze. One sneeze had to look funny, loud and real, all at once. Now try drawing that over and over until it feels right. Achoo!",
  ['anna -1.8 write p=pencil think@Sneezy dizzy@forever laugh@Achoo', 'ben 0.4 sad p=paper sneeze@sneeze shock@loud fall@Achoo f', 'walt 2.4 hips determined@funny cheer@right f'], 'wide', '*', 10, move='orbitR', c2=('Achoo', 'close', 'ben', 'in', -10), fx='shake')
b('esc1', STUDIO3, "Month after month, the bills got bigger. Roy kept doing the math. And the more he added up, the paler he got.",
  ['roy -1.4 count p=paper shock@bills sad@math dizzy@paler', 'walt 1.2 think nervous@Month shrug@added f'], 'mid', '*', 12, c2=('paler', 'close', 'roy', 'push', 10),
  card={'big': 'BILLS: UP', 'sub': 'MONEY LEFT: DOWN', 'at': 'bills', 'color': 'berry'}, fx='shake')

# ================= ESC 2: house + bank
b('esc2', STUDIO3, "Halfway through, the studio ran short of cash. The movie was not even close to finished. And Walt needed a huge new loan. A quarter of a million dollars, just to keep going.",
  ['walt -1.2 sad nervous@short facepalm@loan present@million p=cheque:$250,000', 'roy 1.4 shock slam@finished shake@loan f'], 'mid', '*', 12, c2=('loan', 'close', 'walt', 'push', 10),
  card={'big': 'NEED: $250,000', 'sub': 'JUST TO FINISH', 'at': 'quarter', 'color': 'lemon'})
b('esc2', STUDIO3, "A loan means borrowing money from a bank. You promise to pay it back later, and a bit extra. But if the movie flopped, there would be nothing to pay it back with. And the bank wanted to know that.",
  ['roy -1.4 present p=money count@borrowing point@bank nervous@flopped', 'walt 1.2 think nervous@promise shrug@nothing sad@know f'], 'mid', '*', 12, c2=('flopped', 'close', 'roy', 'push', 10),
  card={'big': 'A LOAN =', 'sub': 'BORROWED MONEY YOU MUST PAY BACK', 'at': 'loan', 'color': 'sky'})
b('esc2', HOME, "Some reports say Walt even put his own house on the line, and borrowed money against his car and his life insurance. Everything he owned was riding on seven little men and a princess.",
  ['walt -1.8 sad p=sign:HOUSE think@house nervous@car shrug@insurance', 'lil 0.4 scared p=paper facepalm@line sad@owned f', 'roy 2.4 facepalm shock@everything shake@princess f e=7'], 'wide', '*', 10, move='orbitL', c2=('everything', 'mid', 'walt', 'in', 10),
  card={'big': 'HOUSE AT RISK', 'sub': 'ACCORDING TO REPORTS', 'at': 'house', 'color': 'berry'}, fx='shake')
b('esc2', BANK, "So Walt went to a banker, Joseph Rosenberg, at the Bank of America. One more time, he asked for money for a movie that nobody believed in.",
  ['walt -5.0 pitch p=briefcase present@banker sad@money nervous@nobody e=-9', 'rosen -3.6 cross suspicious@Joseph think@movie f'], 'mid', '*', 18, c2=('money', 'close', 'walt', 'push', 10),
  card={'big': 'ONE MORE LOAN', 'at': 'One', 'color': 'sky'})
b('esc2', BANK2, "One story says a Hollywood insider warned the banker, I wouldn't put a dime in it. And Rosenberg had no reason to say yes. A cartoon this long had never made a cent.",
  ['rosen -5.0 cross shake@insider angry@dime shrug@yes', 'walt -3.6 nervous sad@warned think@cent f'], 'mid', '*', 18, c2=('dime', 'close', 'rosen', 'push', 10),
  card={'big': '"NOT A DIME"', 'sub': 'ONE INSIDER SAID', 'at': 'dime', 'color': 'berry'})

# ================= ESC 3: screening, nervous night
b('esc2', BANK, "And it was not just one loan. As the movie grew, the studio went back to the same bank again and again, over about three years. Each time, the amount got bigger. And each time, the banker asked: is it done yet?",
  ['walt -5.0 nervous p=briefcase shrug@again sad@bigger facepalm@done e=-9', 'rosen -3.6 cross suspicious@banker angry@yet shake@done f'], 'mid', '*', 18, c2=('done', 'close', 'rosen', 'push', 10),
  card={'big': '3 YEARS', 'sub': 'MORE AND MORE LOANS', 'at': 'three', 'color': 'berry'})
b('esc3', BANK, "So Walt did something bold. He invited the banker to watch unfinished scenes. Pencil sketches, half-painted pictures, no music. And Walt did the narration live, from memory.",
  ['walt -5.0 pitch p=paper present@bold point@sketches dance@narration', 'rosen -3.6 sit bored@unfinished sleep@sketches think@live f'], 'mid', '*', 18, c2=('narration', 'close', 'walt', 'push', 10))
b('esc3', BANK, "Walt sweated through the whole show. Later, he called it selling a quarter of a million dollars' worth of faith. And the banker? He showed no feelings at all. He even yawned.",
  ['walt -5.0 nervous dizzy@sweated sad@faith shock@yawned', 'rosen -3.6 bored sleep@feelings yawn@yawned f'], 'mid', '*', 18, c2=('yawned', 'close', 'rosen', 'push', 0),
  card={'big': 'HE YAWNED', 'at': 'yawned', 'color': 'berry'}, fx='shake')
b('esc3', BANK, "Then the lights came on. The banker stood up, said it was a nice day outside, and walked to the door. Walt was sure it was over. But on the way out, the banker said...",
  ['rosen -3.4 think cross@stood wave@door point@way z=-3.4 move@door', 'walt -5.0 scared facepalm@sure cry@over nervous@banker'], 'mid', '*', 18, c2=('banker', 'close', 'walt', 'push', 10))
b('esc3', BANK, "That thing is going to make a hatful of money. And just like that, the loan was approved. The princess was saved. For now.",
  ['rosen -3.6 point thumbs@hatful cheer@approved wink@saved', 'walt -5.0 cheer jump@money dance@approved clap@saved'], 'mid', '*', 18, c2=('approved', 'wide', '*', 'crane', 15),
  card={'big': '"A HATFUL OF MONEY"', 'sub': 'LOAN APPROVED', 'at': 'hatful', 'color': 'mint'}, fx='shake')
b('esc3', HOME, "Walt told the story for the rest of his life. And he liked to joke that, in the end, the banker was losing even more sleep than he was. A worried banker. That's the best kind of joke.",
  ['walt -1.8 laugh p=coffee wink@joke dance@sleep point@banker', 'lil 0.6 laugh clap@story sleep@sleep cheer@joke f'], 'mid', '*', 12, c2=('banker', 'close', 'walt', 'push', 10))
b('esc3', FACT, "Then came the final bill. Snow White ended up costing about one and a half million dollars. That is six times what Walt first planned. Everything was on the line.",
  ['roy -1.6 count p=cheque:$1.5M shock@bill dizzy@million faint@planned', 'walt 1.2 hips nervous@final shrug@six think@Everything f'], 'mid', '*', 12, c2=('six', 'close', 'roy', 'push', 10),
  card={'big': '$1.5 MILLION', 'sub': '6x THE FIRST PLAN', 'at': 'one', 'color': 'berry'}, fx='shake')

# ================= YOU SEE
b('yousee', LAB, "You see, the doubters were not stupid. They were thinking about cartoons the way people always had. Short, silly, and over quickly. Nobody had proof that a long one could work.",
  ['critic -1.8 think p=paper nod@doubters shrug@silly point@proof e=-6', 'walt 1.0 smug wink@Short cross@quickly confident@proof f'], 'mid', '*', 10, c2=('proof', 'close', 'walt', 'push', 10))
b('yousee', LAB, "And honestly, that's how big ideas usually go. When something has never been done, it is very easy to laugh. It is much harder to stop and ask, wait, what if this actually works?",
  ['critic -1.8 laugh cross@laugh point@easy think@wait shock@works p=paper e=-6', 'walt 1.2 wink smug@honestly present@harder cheer@works f'], 'mid', '*', 10, c2=('works', 'close', 'walt', 'push', 10))
b('yousee', LAB, "But Walt had a different thought. If the story is good, and you truly care about the characters, then you will happily sit and watch for ninety minutes. You only need to make people laugh, and make them cry.",
  ['walt -1.4 pitch present@story think@care point@ninety laugh@laugh cry@cry', 'anna 1.4 clap cheer@good laugh@laugh f'], 'mid', '*', 10, c2=('cry', 'close', 'walt', 'push', 0))
b('yousee', LAB, "So he did not just make a long cartoon. He made a long story with a funny dwarf, a scary witch, a very kind princess, and a happy ending. Everything a good movie needs.",
  ['walt -1.8 present p=sign:HAPPY ENDING point@funny angry@scary cheer@kind', 'anna 0.2 laugh dance@dwarf f', 'ben 2.2 scared cheer@scary clap@ending f e=7'], 'wide', '*', 10, move='truckL', c2=('ending', 'mid', 'walt', 'in', 10))

# ================= PAYOFF
b('payoff', FACT, "Finally, after three long years of drawing, painting and worrying, the last picture was done. Snow White was finished. All that was left was to show it to the world.",
  ['anna -1.8 cheer clap@drawing dance@painting hug@finished p=paper', 'ben 0.2 cheer clap@worrying jump@last f', 'walt 2.0 proud wave@done point@world f'], 'wide', '*', 10, move='crane', c2=('finished', 'mid', 'walt', 'in', 10))
b('payoff', PREM, "December twenty-first, nineteen thirty-seven. Opening night at the Carthay Circle Theatre in Los Angeles. Famous stars walk in, people like Judy Garland and Marlene Dietrich. Walt waits nervously in his seat.",
  ['star1 -1.8 wave proud@Famous wave@Garland smug@Dietrich p=sign:PREMIERE e=-7', 'star2 0.4 wave think@stars cheer@people f e=7', 'walt 2.4 nervous scared@waits facepalm@nervously sad@seat f'], 'wide', '*', 5, move='crane', c2=('nervously', 'close', 'walt', 'push', 10),
  card={'big': 'DEC 21, 1937', 'sub': 'OPENING NIGHT', 'at': 'December', 'color': 'lemon'})
b('payoff', PREM, "A premiere is the very first show of a movie, with a red carpet and fancy clothes. If the audience hates it, the news spreads by morning. If they love it, the whole country hears about it.",
  ['star1 -1.8 present smug@premiere point@carpet wave@clothes p=sign:PREMIERE', 'star2 0.6 cross laugh@hates cheer@love f', 'walt 2.6 nervous scared@news think@country f e=7'], 'wide', '*', 5, move='orbitR', c2=('love', 'close', 'walt', 'push', 10))
b('payoff', PREM, "The lights go down. The movie starts. And the audience does something nobody expected. They laugh at the dwarfs. They gasp at the witch. And at the sad scenes, many people cry.",
  ['fan -1.8 laugh p=popcorn clap@laugh gasp@gasp cry@cry', 'star2 0.2 laugh shock@witch cry@sad f', 'walt 2.2 surprised nervous@lights think@expected shock@dwarfs f'], 'wide', '*', 5, move='orbitL', c2=('cry', 'close', 'fan', 'push', 10), fx='shake')
b('payoff', PREM2, "When it ends, nobody moves. And then the whole theater stands up, clapping and cheering. A long, loud, standing ovation. For a cartoon.",
  ['star1 -2.0 cheer clap@clapping dance@cheering', 'star2 0.0 clap cheer@stands slam@ovation f', 'walt 2.2 cry cheer@moves jump@cartoon f', 'fan 4.0 cheer clap@ovation dance@loud f'], 'wide', '*', 5, move='crane', c2=('ovation', 'mid', 'walt', 'in', 10),
  card={'big': 'STANDING OVATION', 'at': 'ovation', 'color': 'mint'}, fx='shake')
b('payoff', PREM2, "A standing ovation is when an audience gets up from their seats, all together, because they liked something so much that clapping while sitting is not enough. Walt got one. And he had to wipe his eyes.",
  ['walt -1.6 cry p=paper cheer@ovation clap@clapping wave@wipe', 'fan 1.0 cheer clap@audience dance@seats f', 'star1 3.0 clap cheer@liked jump@enough f e=7'], 'wide', '*', 5, move='crane', c2=('wipe', 'close', 'walt', 'push', 10))
b('payoff', NEWS2, "The critics who called it a folly? Suddenly they were writing about how wonderful it was. In its first run, Snow White earned about eight million dollars around the world. A huge amount, back then.",
  ['critic -1.0 sad p=paper shrug@critics laugh@wonderful cry@amount', 'anchor 1.4 talk p=mic point@earned cheer@million thumbs@huge f'], 'mid', '*', 12, c2=('million', 'close', 'anchor', 'push', -10),
  card={'big': '$8 MILLION', 'sub': 'FIRST RUN, WORLDWIDE', 'at': 'eight', 'color': 'mint'})
b('payoff', NEWS2, "It was the highest-earning sound movie ever made, until Gone with the Wind came along two years later. Walt paid back every loan. And his house? Safe.",
  ['anchor 0.2 talk p=mic proud@highest point@Wind cheer@loan', 'walt 2.4 cheer p=money dance@loan wink@house f e=7'], 'mid', '*', 12, c2=('house', 'close', 'walt', 'push', 10))
b('payoff', HQ, "And with the profits, Walt built a brand-new, big studio in Burbank, California. It is still the home of Walt Disney Studios today. Folly money built the castle.",
  ['walt -1.0 proud present@brand point@Burbank cheer@castle p=sign:DISNEY e=-6', 'roy 1.6 laugh clap@studio proud@today f e=6'], 'wide', '*', 5, move='crane', c2=('castle', 'mid', 'walt', 'in', 10),
  card={'big': 'BURBANK', 'sub': 'BUILT WITH SNOW WHITE MONEY', 'at': 'Burbank', 'color': 'sky'})
b('payoff', HQ, "Within two years, the studio finished two more movies, Pinocchio and Fantasia. A whole new kind of movie had been born. The animated feature film.",
  ['walt -1.0 present p=sign:DISNEY point@Pinocchio cheer@Fantasia proud@born', 'anna 1.6 cheer clap@movies excited@feature f e=6'], 'wide', '*', 5, move='truckL', c2=('born', 'mid', 'walt', 'in', 10),
  card={'big': 'PINOCCHIO · FANTASIA', 'sub': 'WITHIN 2 YEARS', 'at': 'Pinocchio', 'color': 'lemon'})
b('payoff', MUSEUM, "And at the next Academy Awards, Walt got a very special trophy. One regular-sized golden statue, and seven tiny ones, one for each dwarf. A child star handed them to him.",
  ['walt -0.6 proud p=trophy cheer@regular present@seven dance@dwarf wink@handed', 'star1 1.8 wave clap@statue p=trophy smile@tiny f e=6'], 'mid', '*', 10, c2=('tiny', 'close', 'walt', 'push', 10),
  card={'big': '1 BIG + 7 TINY', 'sub': 'AN OSCAR FOR WALT', 'at': 'regular', 'color': 'lemon'})
b('payoff', MUSEUM, "And Snow White kept going. Over the years, it came back to movie theaters again and again, so that new kids, and their parents, and even their grandparents, could see it. The folly became a classic.",
  ['walt -0.6 proud p=trophy wave@kids cheer@parents dance@grandparents wink@classic', 'fan 1.8 clap cheer@theaters laugh@grandparents f e=6'], 'mid', '*', 10, c2=('classic', 'close', 'walt', 'push', 10))
b('payoff', PARK, "So a movie called a folly became the first full-length animated film, and one of the most loved movies ever. Hollywood laughed. Walt got the last laugh. And his biggest gamble was worth every penny.",
  ['walt -1.0 proud wink@folly cheer@loved laugh@laugh p=trophy', 'critic 1.6 sad cry@laughed facepalm@penny p=paper f e=6'], 'wide', '*', 5, move='crane', c2=('laugh', 'close', 'walt', 'push', 0),
  card={'big': 'LAST LAUGH', 'at': 'last', 'color': 'mint'})
b('payoff', PARK, "Disney's Folly. The idea everyone mocked is the reason we have every animated movie you love.",
  ['walt -1.0 cheer p=sign:SNOW dance@Folly present@reason clap@love', 'critic 1.6 embarrassed facepalm@mocked cry@movie f'], 'wide', '*', 5, move='crane', c2=('reason', 'mid', 'walt', 'in', 10))
b('outro', LOT, "Follow for more true stories like this.",
  ['walt -0.8 wave cheer@Follow wave@stories p=trophy', 'critic 1.4 cry facepalm@Follow wave@stories f'], 'wide', '*', 0, move='crane', c2=('stories', 'mid', 'walt', 'in', 10))

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'snow_white_disneys_folly', 'long': True,
  'highlight': ['Snow', 'White', 'Walt', 'Folly', 'Disney', 'Roy', 'Hollywood', 'ninety', 'million', 'ovation', 'loan', 'dwarfs', 'Burbank'],
  'caps': [['nineteen thirty-four', '1934'], ['nineteen thirty-seven', '1937'], ['two hundred and fifty thousand', '250,000'], ['ninety minutes', '90 minutes'], ['eight million', '8 million'],
           ['seven hundred and fifty', '750'], ['one and a half million', '1.5 million'], ['twenty-four', '24'], ['December twenty-first', 'December 21']],
  'cast': CAST,
  'thumb': {'top': 'EVERYONE CALLED IT', 'big': "DISNEY'S FOLLY", 'pill': 'THEN $8 MILLION HAPPENED', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'walt', 'pose': 'cheer', 'prop': 'sign:SNOW', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
  'beats': B,
}
FIX = {'nod': 'think', 'shake': 'cross', 'shout': 'angry', 'smile': 'idle', 'walk': 'idle', 'jump': 'cheer', 'money': 'count', 'stops': 'idle', 'eat': 'cheer', 'faint': 'fall', 'yawn': 'bored',
       'confident': 'proud', 'sneeze': 'shock', 'move': 'idle', 'gasp': 'shock', 'hug': 'cheer', 'sing': 'talk'}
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
json.dump(story, open(sys.argv[1], 'w'), indent=1)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
