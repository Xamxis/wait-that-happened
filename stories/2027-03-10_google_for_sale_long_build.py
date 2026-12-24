import json, sys, re
B = []
_n = [0]
def words(say):
    out = []
    for m in re.finditer(r"[A-Za-z']+", say):
        w = m.group(0).strip("'")
        if len(w) >= 4: out.append(w)
    return out
def spread(say, k, off=0.0):
    ws = words(say)
    if not ws: return []
    idx = []
    for i in range(k):
        j = int(len(ws) * (0.12 + off + (0.78 * (i + 0.5) / k)))
        j = min(max(j, 0), len(ws) - 1)
        if j not in idx: idx.append(j)
    return [ws[j] for j in idx]
def c(id, at, poses, say, off=0.0, **kw):
    """poses: list, first = initial pose, rest = changes spread over the sentence"""
    d = {'id': id, 'at': at, 'pose': poses[0]}
    if len(poses) > 1:
        ws = spread(say, len(poses) - 1, off)
        th = []
        for p, w in zip(poses[1:], ws): th += [p, w]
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
# Generator for the 2027-03-07 long video (Star Wars: Lucas keeps the toy rights, Fox thinks it won), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread E.
# python3 stories/2027-03-07_star_wars_rights_long_build.py <out.json>
def beat(part, loc, say, specs, card=None, **kw):
    cast = []
    for k, s in enumerate(specs):
        id, x, z, poses = s[0], s[1], s[2], s[3]
        o = dict(s[4]) if len(s) > 4 else {}
        if k == 1 and 'face' not in o: o['face'] = -1
        cast.append(c(id, [x, z], poses, say, **o))
    b(part, loc, say, cast, card=card, **kw)
# Generator for the 2027-03-10 long video "Google for sale" (Excite said no to $1M), 3D "cine" style, landscape. Made 2026-12-24 as stock (Vorrat), Lang-Thread F.
# python3 stories/2027-03-10_google_for_sale_long_build.py <out.json>
POS = {'lab': [(-1.4, -0.4), (1.2, -0.4)], 'garage': [(-1.4, -0.4), (1.2, -0.4)], 'startup': [(-1.4, -0.4), (1.2, -0.4)], 'factory': [(-1.4, -0.4), (1.2, -0.4)],
       'museum': [(-1.0, -0.4), (1.4, -0.4)], 'boardroom': [(-1.4, -3.0), (0.8, -3.0)], 'lot': [(-1.4, 0.0), (1.4, 0.0)], 'newsroom': [(0.7, -0.5), (-1.2, -0.5)],
       'concert': [(-1.4, -0.4), (1.2, -0.4)], 'supermarket': [(-2.4, -1.0), (1.2, -1.0)], 'living': [(-1.4, -3.6), (0.8, -3.6)], 'park': [(-1.4, 0.0), (1.4, 0.0)], 'desert': [(-1.4, 0.0), (1.4, 0.0)]}
def K(big, at, color='sky', sub=None):
    d = {'big': big, 'at': at, 'color': color}
    if sub: d['sub'] = sub
    return d
def D(part, loc, say, a, b=None, card=None, **kw):
    ps = POS[loc['type']]
    specs = []
    for k, s in enumerate([a, b] if b else [a]):
        o = dict(s[2]) if len(s) > 2 else {}
        if o.pop('in', False): o['enter'] = [6, ps[k][1]]
        specs.append((s[0], ps[k][0], ps[k][1], s[1], o))
    beat(part, loc, say, specs, card=card, **kw)
def LAB(board, extra=None): return {'type': 'lab', 'board': board, 'props': [{'type': 'workbench', 'at': [-3.0, -1.4]}] + (extra or [])}
CLASS = LAB('BACKRUB', [{'type': 'laptop3d', 'at': [3.0, -1.2]}]) if False else LAB('BACKRUB')
LEGO = LAB('LEGO SERVER', [{'type': 'brickTower', 'at': [3.0, -1.2]}])
LEGO2 = LAB('60 MILLION PAGES', [{'type': 'brickTower', 'at': [3.0, -1.2]}, {'type': 'mainframe', 'at': [-3.4, -1.2]}])
CAMPUS = {'type': 'park'}
EXC = {'type': 'boardroom', 'sign': 'EXCITE', 'screen': 'GOOGLE: $1M?'}
EXC2 = {'type': 'boardroom', 'sign': 'EXCITE', 'screen': '$750,000?'}
EXC3 = {'type': 'boardroom', 'sign': 'EXCITE', 'screen': 'NO THANKS'}
EXC4 = {'type': 'boardroom', 'sign': 'EXCITE', 'screen': 'BANKRUPT'}
YAH = {'type': 'boardroom', 'sign': 'YAHOO', 'screen': 'BUY GOOGLE?'}
YAH2 = {'type': 'boardroom', 'sign': 'YAHOO', 'screen': 'NO DEAL'}
MSFT = {'type': 'boardroom', 'sign': 'MICROSOFT', 'screen': 'TEAM UP?'}
OFFICE = {'type': 'startup', 'sign': 'GOOGLE', 'board': 'SEARCH'}
GARAGE = {'type': 'garage', 'props': [{'type': 'workbench', 'at': [-2.6, -1.6]}, {'type': 'cardboardBox', 'at': [2.4, -1.2]}]}
INVEST = {'type': 'boardroom', 'sign': 'SUN', 'screen': 'WOW'}
NEWS = {'type': 'newsroom', 'screen': 'GOOGLE IPO: $85', 'sign': 'MONEY NEWS'}
NEWS2 = {'type': 'newsroom', 'screen': '$23 BILLION', 'sign': 'MONEY NEWS'}
NEWS3 = {'type': 'newsroom', 'screen': '$2 TRILLION', 'sign': 'MONEY NEWS'}
FEST = {'type': 'desert'}
PARTY = {'type': 'concert', 'screen': 'GOOGLE'}
LINE = {'type': 'lot', 'props': [{'type': 'balloons', 'at': [-2.8, -1.4]}]}
SCHOOL = {'type': 'park'}
CAST = {
 'page': {'preset': 'student1', 'skin': '#f2c4a0', 'hair': '#2a1d12', 'hairStyle': 'swoop', 'shirt': '#3b8de6', 'beard': False, 'glasses': False},
 'brin': {'preset': 'student2', 'skin': '#f5d0b0', 'hair': '#5a3b22', 'hairStyle': 'curly', 'shirt': '#e8453c', 'beard': False, 'glasses': False},
 'bell': {'preset': 'ceo1', 'skin': '#e8b894', 'hair': '#4a3a2a', 'hairStyle': 'slick', 'jacket': '#6b4de6', 'tie': '#ffd23f', 'beard': False, 'mustache': True},
 'khosla': {'preset': 'investor1', 'skin': '#b8825a', 'hair': '#1d1433', 'hairStyle': 'slick', 'jacket': '#2b9d5a', 'tie': '#ffffff', 'beard': False},
 'andy': {'preset': 'coder1', 'skin': '#e8b894', 'hair': '#9a8a7a', 'hairStyle': 'swoop', 'shirt': '#ffd23f', 'beard': True, 'glasses': True},
 'semel': {'preset': 'ceo1', 'skin': '#f2c4a0', 'hair': '#c8c8d0', 'hairStyle': 'slick', 'jacket': '#7a2fd0', 'tie': '#ff4f7b', 'beard': False},
 'exec': {'preset': 'lawyer1', 'skin': '#d9a37e', 'jacket': '#4a4a58', 'tie': '#e8453c'},
 'msboss': {'preset': 'banker1', 'skin': '#f5d0b0', 'jacket': '#2f6fd8', 'tie': '#ffffff', 'beard': False},
 'wojcicki': {'preset': 'teacher2', 'dress': '#3fbf6f'},
 'anchor': {'preset': 'reporter1', 'jacket': '#ff4f7b'},
 'kid': {'preset': 'student1', 'shirt': '#ff8a3d'},
 'kid2': {'preset': 'student2', 'shirt': '#3b8de6'},
}
CAST = {k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in CAST.items()}
P1 = 'cheque:$1,000,000'

# ================= HOOK
D('hook', EXC, "Two students once tried to sell Google for one million dollars. And a boss said no.",
  ('bell', ['cross', 'angry', 'laugh', 'smug'], {}), ('page', ['present', 'sad', 'shrug'], {'prop': P1, 'in': True}),
  card=K('SOLD FOR $1 MILLION?', 0, 'lemon', 'NOPE'), fx='shake')
D('hook', NEWS3, "Today that company is worth more than two trillion dollars. That's two thousand billion.",
  ('anchor', ['talk', 'shock', 'present', 'cheer'], {'prop': 'cheque:$2 TRILLION'}),
  card=K('$2 TRILLION', 'trillion', 'mint', 'TODAY'))
D('hook', EXC3, "So who said no? And how did that boss end up? Here's the true story of how Google almost got sold for pocket change.",
  ('bell', ['smug', 'laugh', 'cross', 'facepalm'], {'prop': 'paper'}), ('brin', ['sad', 'shrug', 'facepalm'], {'in': True}),
  card=K('ALMOST SOLD', 'almost', 'berry', 'POCKET CHANGE'))

D('hook', LINE, "This story has two sides. Two students who heard no, again and again, and one boss who is still famous for it. Let's start with the students.",
  ('page', ['sad', 'determined', 'point', 'proud'], {}), ('brin', ['shrug', 'cross', 'cheer'], {'in': True}),
  card=K('TWO SIDES', 'sides', 'sky'))
# ================= SETUP
D('setup', CAMPUS, "It starts in the summer of nineteen ninety-five at Stanford University in California. A student named Sergey Brin was showing a newcomer, Larry Page, around campus.",
  ('brin', ['present', 'point', 'talk', 'wave'], {}), ('page', ['idle', 'confused', 'think'], {'in': True}),
  card=K('STANFORD', 'Stanford', 'sky', '1995'))
D('setup', CAMPUS, "They became friends and partners. A year later, in nineteen ninety-six, they started a school project: a search engine for the web. They called it BackRub.",
  ('page', ['point', 'present', 'cheer', 'laugh'], {'prop': 'laptop'}), ('brin', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('BACKRUB', 'BackRub', 'lemon', 'A SCHOOL PROJECT'))
D('setup', CLASS, "In those days, the web was growing like crazy. New pages popped up every day. Finding the right one was like hunting for one sock in a mountain of laundry.",
  ('page', ['shrug', 'confused', 'facepalm', 'think'], {'prop': 'paper'}), ('brin', ['nervous', 'idle', 'facepalm'], {'in': True}),
  card=K('A MOUNTAIN OF PAGES', 'mountain', 'berry'))
D('setup', CLASS, "A search engine is like a giant librarian. You ask a question, and it finds the right pages out of millions. Back then, many search engines gave messy answers.",
  ('page', ['pitch', 'point', 'shrug', 'facepalm'], {'prop': 'book'}), ('brin', ['think', 'idle', 'nervous'], {'in': True}),
  card=K('MESSY ANSWERS', 'messy', 'berry'))
D('setup', CLASS, "So Page and Brin tried something different. Instead of only counting words, they counted links. A link is a click-able road from one page to another.",
  ('brin', ['point', 'present', 'excited', 'cheer'], {}), ('page', ['think', 'point', 'nod', 'proud'], {'in': True}),
  card=K('COUNT THE LINKS', 'links', 'sky'))
D('setup', CLASS, "Think of it as a popularity vote. If lots of pages link to a page, that page must matter. And a link from an important page counts even more.",
  ('page', ['pitch', 'present', 'count', 'proud'], {'prop': 'paper'}), ('brin', ['clap', 'cheer', 'thumbs'], {'in': True}),
  card=K('LINKS = VOTES', 'popularity', 'mint'))
D('setup', CLASS, "The idea came from science. When lots of scientific papers mention one paper, scientists treat it as important. Page and Brin used the same trick on web pages.",
  ('page', ['pitch', 'point', 'present', 'wink'], {'prop': 'book'}), ('brin', ['think', 'nod', 'cheer'], {'in': True}),
  card=K('SCIENCE TRICK', 'science', 'mint'))
D('setup', CLASS, "They named the method PageRank. Rank, because it ranks pages, and Page, after Larry. The names were not hard to guess.",
  ('page', ['proud', 'point', 'smug', 'wink'], {}), ('brin', ['laugh', 'clap', 'cheer'], {'in': True}),
  card=K('PAGERANK', 'PageRank', 'lemon'))
D('setup', LEGO, "To test it, they needed lots of storage. So they built the computer's case out of Lego bricks. It held ten disk drives, four gigabytes each.",
  ('brin', ['present', 'point', 'cheer', 'proud'], {'prop': 'brick'}), ('page', ['excited', 'clap', 'present'], {'prop': 'brick', 'in': True}),
  card=K('A LEGO COMPUTER', 'Lego', 'sky', '10 DISKS'))
D('setup', LEGO, "The project grew so fast that it used nearly half of Stanford's whole internet connection. Imagine your sister streaming movies, but a thousand times worse.",
  ('page', ['shock', 'scared', 'nervous', 'facepalm'], {}), ('exec', ['angry', 'cross', 'slam'], {'in': True}),
  card=K('HALF OF STANFORD', 'half', 'berry', 'INTERNET USED'))
D('setup', LEGO2, "Soon it needed a better name than BackRub. They chose Google, from the word googol, a number with a one and a hundred zeros.",
  ('brin', ['point', 'present', 'think', 'cheer'], {'prop': 'sign:GOOGLE'}), ('page', ['laugh', 'clap', 'dance'], {'in': True}),
  card=K('GOOGOL = 1 + 100 ZEROS', 'googol', 'lemon'))
D('setup', LEGO2, "Here's a funny twist. The story goes that a classmate suggested the word googolplex. Larry shortened it to googol. Then the classmate typed it into a domain search, and misspelled it as google. Larry liked it.",
  ('page', ['laugh', 'point', 'confused', 'cheer'], {}), ('kid', ['type', 'shrug', 'embarrassed'], {'in': True, 'prop': 'laptop'}),
  card=K('A SPELLING MISTAKE?', 'misspelled', 'lemon'))
D('setup', LEGO2, "They registered google dot com on September fifteenth, nineteen ninety-seven. A typo became one of the most famous words on Earth.",
  ('brin', ['type', 'cheer', 'dance', 'proud'], {'prop': 'laptop'}), ('page', ['clap', 'cheer', 'laugh'], {'in': True}),
  card=K('GOOGLE.COM', 'registered', 'sky', 'SEPT 15, 1997'))
D('setup', LEGO2, "By the end of nineteen ninety-eight, Google knew about sixty million web pages. More than anyone could read in a lifetime.",
  ('page', ['present', 'proud', 'point', 'cheer'], {}), ('brin', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('60 MILLION PAGES', 'million', 'mint'))

# ================= MOCK
D('mock', CAMPUS, "Now Larry and Sergey faced a choice. Finish school, or build a company? And there was a simple option: sell the search engine to somebody bigger.",
  ('page', ['think', 'shrug', 'point', 'nervous'], {}), ('brin', ['think', 'idle', 'present'], {'in': True}),
  card=K('SELL IT?', 'simple', 'sky'))
D('mock', EXC, "So in early nineteen ninety-nine they visited Excite, one of the most visited websites in the world. Its boss was a man named George Bell.",
  ('bell', ['smug', 'cross', 'present', 'laugh'], {}), ('page', ['nervous', 'idle', 'present'], {'in': True, 'prop': 'laptop'}),
  card=K('EXCITE', 'Excite', 'sky', 'GEORGE BELL'))
D('mock', EXC, "Excite was a portal. That's a website with news, weather, e-mail and a search box, all on one page. Millions of people visited it.",
  ('bell', ['present', 'point', 'cheer', 'proud'], {'prop': 'tablet'}), ('page', ['think', 'idle', 'nervous'], {'in': True}),
  card=K('A PORTAL', 'portal', 'sky', 'NEWS + MAIL + SEARCH'))
D('mock', EXC, "They offered to sell their whole search engine for one million dollars. For a company worth billions, that was less than a snack.",
  ('page', ['pitch', 'present', 'point', 'shrug'], {'prop': P1}), ('bell', ['cross', 'bored', 'smug'], {'in': True}),
  card=K('$1,000,000', 'million', 'lemon', 'THE PRICE'))
D('mock', EXC, "To Excite, a million dollars was small change. The big merger it signed that same year was six thousand seven hundred times bigger.",
  ('bell', ['laugh', 'smug', 'count', 'cheer'], {'prop': 'money'}), ('page', ['sad', 'shrug', 'idle'], {'in': True}),
  card=K('6,700 TIMES BIGGER', 'times', 'lemon'))
D('mock', EXC2, "A famous investor named Vinod Khosla helped with the talks. He told them to ask for less. So the price dropped to seven hundred fifty thousand dollars.",
  ('khosla', ['talk', 'point', 'present', 'shrug'], {'prop': 'paper'}), ('page', ['sad', 'nervous', 'idle'], {'in': True}),
  card=K('$750,000', 'seven', 'lemon', 'EVEN CHEAPER'))
D('mock', EXC2, "An investor is someone who puts money into a company, hoping it grows. Khosla was one, and he talked the students into asking for less.",
  ('khosla', ['talk', 'point', 'present', 'nod'], {}), ('bell', ['cross', 'bored', 'smug'], {'in': True}),
  card=K('WHAT IS AN INVESTOR?', 'investor', 'sky'))
D('mock', EXC3, "And the Excite boss still said no. One telling says he even threw Khosla out of his office.",
  ('bell', ['angry', 'slam', 'cross', 'laugh'], {}), ('khosla', ['scared', 'shock', 'facepalm'], {'in': True}),
  card=K('NO.', 'said', 'berry'), fx='shake')
D('mock', EXC3, "Why? Bell later said Page wanted Excite to use Google's search instead of its own. Bell refused. Excite had its own search, and it felt just fine.",
  ('bell', ['cross', 'smug', 'point', 'laugh'], {'prop': 'phone'}), ('page', ['sad', 'present', 'shrug'], {'in': True}),
  card=K('"USE OURS!"', 'refused', 'berry'))
D('mock', EXC3, "Reports say other search companies passed too. Imagine hearing no, again and again, about your million-dollar idea.",
  ('exec', ['cross', 'bored', 'laugh', 'smug'], {}), ('page', ['sad', 'cry', 'facepalm'], {'in': True}),
  card=K('NO, NO, NO', 'again', 'berry'))

D('mock', CAMPUS, "So Larry and Sergey walked out with nothing but a no. Funny thing is, that no turned out to be the best thing that ever happened to them.",
  ('brin', ['sad', 'cross', 'shrug', 'think'], {}), ('page', ['sad', 'facepalm', 'wink'], {'in': True}),
  card=K('THE BEST "NO"?', 'nothing', 'lemon'))

# ================= ESC 1: money
D('esc1', CAMPUS, "So Larry and Sergey kept building. They didn't have a company or any money. They only had a search engine that people loved.",
  ('page', ['determined', 'point', 'think', 'proud'], {'prop': 'laptop'}), ('brin', ['type', 'excited', 'cheer'], {'in': True, 'prop': 'laptop'}),
  card=K('NO COMPANY. NO MONEY.', 'company', 'sky'), level=1)
D('esc1', INVEST, "In August of nineteen ninety-eight, they showed it to Andy Bechtolsheim, a co-founder of the computer company Sun Microsystems.",
  ('andy', ['think', 'point', 'present', 'wink'], {}), ('page', ['pitch', 'present', 'nervous'], {'in': True, 'prop': 'laptop'}),
  card=K('ANDY BECHTOLSHEIM', 'Bechtolsheim', 'sky', 'SUN MICROSYSTEMS'), level=1)
D('esc1', INVEST, "He saw how good it was, and decided almost right away. He wrote a cheque for one hundred thousand dollars.",
  ('andy', ['write', 'present', 'cheer', 'proud'], {'prop': 'cheque:$100,000'}), ('page', ['shock', 'cheer', 'jump'], {'in': True}),
  card=K('$100,000 CHEQUE', 'cheque', 'lemon'), level=1, fx='shake')
D('esc1', INVEST, "A cheque is a paper that tells a bank to pay someone money. That little paper was the first money Google ever got.",
  ('andy', ['present', 'point', 'think', 'cheer'], {'prop': 'cheque:$100,000'}), ('brin', ['excited', 'clap', 'cheer'], {'in': True}),
  card=K('FIRST MONEY EVER', 'first', 'lemon'), level=1)
D('esc1', INVEST, "The cheque said Google Incorporated. But there was one tiny problem. No company called Google Incorporated existed yet.",
  ('andy', ['present', 'think', 'confused', 'shrug'], {'prop': 'cheque:$100,000'}), ('brin', ['confused', 'nervous', 'facepalm'], {'in': True}),
  card=K('GOOGLE INC.?', 'tiny', 'berry', 'DOES NOT EXIST'), level=1)
D('esc1', GARAGE, "So they kept the cheque safe, and did the paperwork. On September fourth, nineteen ninety-eight, Google was officially born, in a friend's garage in Menlo Park.",
  ('page', ['present', 'cheer', 'dance', 'proud'], {'prop': 'cheque:$100,000'}), ('wojcicki', ['clap', 'cheer', 'wave'], {'in': True}),
  card=K('A GARAGE', 'garage', 'mint', 'SEPT 4, 1998'), level=1)
D('esc1', GARAGE, "Family, friends and a few other investors chipped in too. Soon the garage was crowded with computers, cables and very busy students.",
  ('page', ['type', 'point', 'think', 'cheer'], {'prop': 'laptop'}), ('brin', ['type', 'excited', 'dance'], {'in': True, 'prop': 'laptop'}),
  card=K('A BUSY GARAGE', 'garage', 'sky'), level=1)
D('esc1', GARAGE, "The garage belonged to Susan Wojcicki. She later joined the team, and years afterward she ran YouTube.",
  ('wojcicki', ['talk', 'point', 'proud', 'wave'], {}), ('brin', ['clap', 'cheer', 'laugh'], {'in': True}),
  card=K('SUSAN WOJCICKI', 'Susan', 'sky'), level=1)
D('esc1', FEST, "Their first Doodle, in that same year, was a stick figure behind the second O. It told fans the team was off at the Burning Man festival in the desert.",
  ('page', ['dance', 'cheer', 'wink', 'laugh'], {}), ('brin', ['dance', 'excited', 'cheer'], {'in': True}),
  card=K('FIRST DOODLE', 'Doodle', 'lemon', 'GONE TO THE DESERT'), level=1)
D('esc1', OFFICE, "In March nineteen ninety-nine they moved into their first real office, in Palo Alto. In June, two investment firms put in twenty-five million dollars.",
  ('page', ['cheer', 'present', 'dance', 'proud'], {'prop': 'money'}), ('brin', ['clap', 'cheer', 'count'], {'in': True, 'prop': 'money'}),
  card=K('$25 MILLION', 'twenty', 'lemon', 'JUNE 1999'), level=1)
D('esc1', OFFICE, "One of them was Kleiner Perkins, the firm where Vinod Khosla worked. Yes, the same Khosla who had tried to sell Google for less than a million.",
  ('khosla', ['laugh', 'wink', 'present', 'cheer'], {'prop': 'cheque:$25 MILLION'}), ('page', ['laugh', 'clap', 'cheer'], {'in': True}),
  card=K('SAME KHOSLA!', 'Khosla', 'mint'), level=1)

# ================= ESC 2: Excite's fate
D('esc2', EXC, "And what happened to Excite? In January nineteen ninety-nine, it joined another company, @Home, in a deal worth six point seven billion dollars.",
  ('bell', ['cheer', 'present', 'laugh', 'proud'], {'prop': 'cheque:$6.7 BILLION'}), ('exec', ['clap', 'cheer', 'laugh'], {'in': True}),
  card=K('$6.7 BILLION', 'billion', 'lemon', 'EXCITE + @HOME'), level=2)
D('esc2', EXC, "It all looked huge. One report says Excite was valued at around seven point eight billion dollars. That's seven thousand eight hundred million.",
  ('bell', ['smug', 'present', 'cheer', 'laugh'], {'prop': 'money'}), ('exec', ['count', 'cheer', 'dance'], {'in': True}),
  card=K('$7.8 BILLION', 'valued', 'mint', 'EXCITE'), level=2)
D('esc2', EXC4, "But then the dot-com bubble popped. That was a time when people had paid crazy prices for internet companies. In October two thousand one, Excite's parent company went bankrupt.",
  ('bell', ['scared', 'sad', 'facepalm', 'cry'], {}), ('exec', ['shock', 'sad', 'fall'], {'in': True}),
  card=K('BANKRUPT', 'bankrupt', 'berry', 'OCT 2001'), level=2, fx='shake')
D('esc2', EXC4, "That December, Excite.com was sold for about ten million dollars. Less than one hundredth of its old value.",
  ('bell', ['sad', 'present', 'shrug', 'cry'], {'prop': 'cheque:$10 MILLION'}), ('exec', ['sad', 'facepalm', 'cry'], {'in': True}),
  card=K('SOLD FOR $10 MILLION', 'December', 'berry', 'WAS WORTH $7.8B'), level=2)

D('esc2', EXC, "Now imagine Excite had said yes. Google would have been one small button on a website that went bankrupt two years later. You might never have heard of it.",
  ('bell', ['think', 'confused', 'shrug', 'shock'], {}), ('page', ['sad', 'scared', 'cry'], {'in': True}),
  card=K('WHAT IF YES?', 'imagine', 'sky'), level=2)
D('esc2', EXC4, "So when the boss said no, he didn't only lose a deal. He kept the whole internet from looking the way it does today.",
  ('bell', ['facepalm', 'sad', 'think', 'cry'], {}), ('exec', ['shock', 'shrug', 'sad'], {'in': True}),
  card=K('NO = HUGE MISTAKE', 'whole', 'berry'), level=2)

# ================= ESC 3: Yahoo + Microsoft
D('esc3', YAH, "Now meet Yahoo, another giant. It had started a few years earlier as a Stanford student project too. Yahoo used Google's search, and paid about seven million dollars a year for it.",
  ('semel', ['present', 'point', 'think', 'cheer'], {'prop': 'laptop'}), ('exec', ['type', 'nod', 'idle'], {'in': True}),
  card=K('YAHOO PAYS GOOGLE', 'Yahoo', 'sky', '~$7M A YEAR'), level=3)
D('esc3', YAH, "In the early two thousands, Yahoo's boss, Terry Semel, thought, why rent it? Let's just buy Google. So talks began.",
  ('semel', ['pitch', 'point', 'present', 'proud'], {'prop': 'contract'}), ('page', ['think', 'cross', 'idle'], {'in': True}),
  card=K('"LET\'S BUY GOOGLE"', 'buy', 'sky'), level=3)
D('esc3', YAH2, "Reports say Yahoo offered billions. The founders wanted even more. The exact numbers change depending on who tells it, but nobody could agree.",
  ('semel', ['angry', 'slam', 'cross', 'facepalm'], {}), ('page', ['cross', 'smug', 'shrug', 'wink'], {'in': True}),
  card=K('BILLIONS', 'billions', 'lemon', 'NO DEAL'), level=3, fx='shake')
D('esc3', YAH2, "Think about that. A few years earlier, Larry and Sergey were begging for someone to take Google for under a million dollars. Now they were turning down billions.",
  ('page', ['smug', 'cross', 'wink', 'laugh'], {}), ('semel', ['shock', 'angry', 'facepalm'], {'in': True}),
  card=K('NOW THEY SAID NO', 'turning', 'mint'), level=3)
D('esc3', YAH2, "No deal. Yahoo bought other search companies, and tried to catch up. But Google kept growing, faster and faster.",
  ('semel', ['sad', 'think', 'shrug', 'facepalm'], {}), ('exec', ['nervous', 'type', 'sad'], {'in': True}),
  card=K('TOO LATE', 'catch', 'berry'), level=3)
D('esc3', MSFT, "In two thousand three, even Microsoft asked about teaming up with Google, or even a merger. That did not happen either.",
  ('msboss', ['present', 'point', 'pitch', 'shrug'], {'prop': 'contract'}), ('brin', ['cross', 'smug', 'wink'], {'in': True}),
  card=K('MICROSOFT ASKS', 'Microsoft', 'sky', 'NOPE AGAIN'), level=3)
D('esc3', YAH2, "And in two thousand four, Yahoo stopped using Google's search and went on its own. The same search it had once tried to buy.",
  ('semel', ['sad', 'cross', 'angry', 'facepalm'], {}), ('exec', ['shrug', 'sad', 'cry'], {'in': True}),
  card=K('YAHOO GOES SOLO', 'stopped', 'berry', '2004'), level=3)

# ================= YOU SEE
D('yousee', EXC3, "You see, back then, many people thought big websites like Yahoo and Excite were the future. Their plan was to keep you on their pages, with news, mail and ads.",
  ('bell', ['present', 'point', 'cheer', 'smug'], {'prop': 'tablet'}), ('exec', ['clap', 'nod', 'cheer'], {'in': True}),
  card=K('KEEP THEM HERE', 'future', 'sky'))
D('yousee', YAH2, "One account says Yahoo's leaders feared that if people found answers too fast, they would see fewer ads. Speed looked like a problem.",
  ('semel', ['cross', 'think', 'shrug', 'smug'], {}), ('exec', ['nod', 'nervous', 'think'], {'in': True}),
  card=K('"TOO FAST!"', 'answers', 'berry'))
D('yousee', LEGO2, "Google was the opposite. You asked a question, got your answer fast, and left. To the big websites, that sounded like bad business.",
  ('page', ['pitch', 'point', 'present', 'proud'], {}), ('brin', ['cheer', 'clap', 'thumbs'], {'in': True}),
  card=K('ANSWER FAST. LEAVE.', 'opposite', 'mint'))
D('yousee', OFFICE, "But people loved how quick it was. Everyone needs to search, every day. And small ads next to the results paid the bills.",
  ('brin', ['present', 'point', 'cheer', 'count'], {'prop': 'money'}), ('page', ['proud', 'clap', 'cheer'], {'in': True}),
  card=K('EVERYBODY SEARCHES', 'search', 'lemon'))

D('yousee', OFFICE, "They also kept the front page simple: a white screen, one box, one button. No clutter, no hassle, just search.",
  ('page', ['point', 'present', 'proud', 'cheer'], {'prop': 'sign:SEARCH'}), ('brin', ['clap', 'thumbs', 'cheer'], {'in': True}),
  card=K('ONE BOX. ONE BUTTON.', 'screen', 'sky'))

# ================= PAYOFF
D('payoff', PARTY, "On August nineteenth, two thousand four, Google sold its first shares to the public. That's called an IPO, when a company sells tiny pieces of itself to anyone. Each piece cost eighty-five dollars.",
  ('page', ['cheer', 'jump', 'dance', 'cheer'], {}), ('brin', ['cheer', 'dance', 'clap'], {'in': True}),
  card=K('IPO', 'August', 'lemon', '$85 A SHARE'), fx='shake')
D('payoff', NEWS2, "The sale raised one point six seven billion dollars, and made Google worth more than twenty-three billion.",
  ('anchor', ['talk', 'shock', 'present', 'cheer'], {'prop': 'cheque:$23 BILLION'}),
  card=K('$23 BILLION', 'twenty', 'mint', 'GOOGLE'))
D('payoff', EXC3, "Do the math. The Excite boss turned down seven hundred fifty thousand dollars. Five years later, Google was worth about thirty thousand times that.",
  ('bell', ['facepalm', 'sad', 'cry', 'shock'], {'prop': 'cheque:$750,000'}), ('exec', ['shock', 'scared', 'cry'], {'in': True}),
  card=K('30,000 TIMES MORE', 'thirty', 'berry', '$750,000 vs $23 BILLION'), fx='shake')
D('payoff', NEWS3, "And that was only the start. Today, Google's parent company, Alphabet, is worth more than two trillion dollars.",
  ('anchor', ['talk', 'point', 'present', 'cheer'], {'prop': 'paper'}),
  card=K('$2 TRILLION+', 'trillion', 'mint', 'ALPHABET TODAY'))
D('payoff', OFFICE, "Google even became a verb. Today people say, just google it, about everything. Even about Google.",
  ('kid', ['type', 'laugh', 'present', 'cheer'], {'prop': 'laptop'}), ('kid2', ['laugh', 'point', 'clap'], {'in': True, 'prop': 'phone'}),
  card=K('"GOOGLE IT!"', 'verb', 'lemon'))
D('payoff', GARAGE, "Remember the garage in Menlo Park? Today Google has offices all over the world. And it all began with a no.",
  ('page', ['present', 'point', 'proud', 'wave'], {}), ('wojcicki', ['wave', 'cheer', 'clap'], {'in': True}),
  card=K('FROM A GARAGE', 'garage', 'mint'))
D('payoff', YAH2, "Yahoo was later sold to Verizon for about four point six billion dollars. And Excite? Most kids today have never heard of it.",
  ('semel', ['sad', 'shrug', 'cry', 'facepalm'], {}), ('bell', ['sad', 'cry', 'shrug'], {'in': True}),
  card=K('EXCITE? YAHOO?', 'Excite', 'berry'))
D('payoff', NEWS3, "We know the story partly because Vinod Khosla told it himself, on stage at a tech event in San Francisco, in two thousand ten.",
  ('khosla', ['talk', 'present', 'point', 'laugh'], {'prop': 'mic'}), ('anchor', ['clap', 'cheer', 'laugh'], {'in': True}),
  card=K('KHOSLA TELLS ALL', 'himself', 'sky', '2010'))
D('payoff', OFFICE, "Two students tried to sell Google for one million dollars. Everyone said no. Best no in history.",
  ('page', ['proud', 'present', 'cheer', 'dance'], {'prop': P1}), ('brin', ['clap', 'cheer', 'dance'], {'in': True}),
  card=K('BEST "NO" EVER', 'history', 'mint'), fx='shake')
D('outro', LINE, "Follow for more true stories like this.",
  ('page', ['wave'], {'prop': 'laptop'}), ('brin', ['wave'], {}), cam={'shot': 'wide', 'on': ['page', 'brin'], 'move': 'out', 'yaw': 0}, cams=[], endcard='NEW TRUE STORY TOMORROW')

story = {
  'style': 'cine', 'format': 'landscape', 'slug': 'google_for_sale_one_million', 'long': True,
  'highlight': ['Google', 'Excite', 'Yahoo', 'million', 'billion', 'trillion', 'Stanford', 'search', 'cheque', 'Lego', 'garage', 'no'],
  'caps': [['nineteen ninety-five', '1995'], ['nineteen ninety-six', '1996'], ['nineteen ninety-eight', '1998'], ['nineteen ninety-nine', '1999'], ['two thousand four', '2004'], ['two thousand three', '2003'], ['two thousand one', '2001'],
           ['one million dollars', '$1 million'], ['seven hundred fifty thousand dollars', '$750,000'], ['one hundred thousand dollars', '$100,000'], ['twenty-five million dollars', '$25 million'], ['six point seven billion dollars', '$6.7 billion'],
           ['seven point eight billion dollars', '$7.8 billion'], ['ten million dollars', '$10 million'], ['seven million dollars', '$7 million'], ['one point six seven billion dollars', '$1.67 billion'], ['twenty-three billion', '$23 billion'],
           ['two trillion dollars', '$2 trillion'], ['four point six billion dollars', '$4.6 billion'], ['eighty-five dollars', '$85'], ['sixty million', '60 million'], ['thirty thousand', '30,000']],
  'cast': CAST,
  'thumb': {'top': 'GOOGLE FOR SALE', 'big': '$1 MILLION', 'pill': 'THE BOSS WHO SAID NO', 'stamp': 'TRUE STORY', 'tx': 780, 'tw': 900,
            'cast': [{'id': 'bell', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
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
json.dump(story, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
print(len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words', bad, 'problems')
