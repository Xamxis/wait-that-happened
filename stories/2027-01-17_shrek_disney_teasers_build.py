# Generator for the 3 teaser Shorts of the 2027-01-17 Shrek vs Disney long video (vertical, cine).
# python3 stories/2027-01-17_shrek_disney_teasers_build.py <jobs root>   -> <root>/2027-01-17-t1/story.json ...
import json, sys, os, copy
_root = sys.argv[1]
sys.argv = ['x', '/tmp/_shrek_long.json']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-17_shrek_disney_long_build.py')).read())

FOLLOW = 'FULL 10-MIN STORY: LINK BELOW'
def outro(loc, cast, on):
    b('outro', loc, '', cast, cam('wide', on, 'out', 0))
def make(name, extra):
    s = {'style': 'cine', 'slug': 'shrek_' + name, 'length': 'teaser', 'teaser_for': '2027-01-17_1_shrek_disney_ogre',
         'follow': FOLLOW, 'cast': CAST, 'beats': copy.deepcopy(B)}
    s['beats'][-1]['endcard'] = 'FULL STORY: LINK BELOW'
    s.update(extra)
    d = os.path.join(_root, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'story.json'), 'w'), indent=1)
    print(name, len(B), 'beats', sum(len(x['say'].split()) for x in B), 'words')
    B.clear()

CAPS = [['nineteen ninety-one', '1991'], ['two hundred seventy million dollars', '$270 million'], ['nine hundred twenty-nine million dollars', '$929 million'],
        ['four hundred eighty-four million dollars', '$484 million'], ['sixty million dollars', '$60 million'], ['four to five million dollars', '$4-5 million'],
        ['October second', 'October 2']]
B.clear()
# ---------------- T1: the "cheap copy" he never watched
b('hook', PIXAR_N, "He called a movie a cheap copy, without watching it.",
  [c('lass', [-0.9, -0.6], 'smug', ['cross', 'cheap', 'shrug', 'watching'], prop='paper'), c('anim', [1.1, -0.6], 'laugh', ['clap', 'copy'], face=-1)],
  cam('mid', ['lass', 'anim'], 'in', 10, focus='lass'), [['cheap', cam('close', 'lass', 'push', 10)]],
  card={'big': 'NEVER WATCHED IT', 'at': 0, 'color': 'berry'}, fx='shake')
b('setup', DW_HQ, "It was Antz, the first computer cartoon from DreamWorks, a new studio started by a man who had just left Disney.",
  [c('katz', [-1.0, 0.0], 'proud', ['present', 'Antz', 'point', 'Disney'], prop='clapper'), c('spiel', [1.0, 0.0], 'clap', ['cheer', 'Antz'], face=-1)],
  cam('mid', ['katz', 'spiel'], 'in', 10), [['Antz', cam('close', 'katz', 'push', 10)]],
  card={'big': 'ANTZ', 'sub': 'DREAMWORKS\' FIRST', 'at': 'Antz', 'color': 'lemon'})
b('mock', PIXAR_N, "But Pixar was making an ant movie too, A Bug's Life. Its boss, John Lasseter, read about Antz in the news and called to yell.",
  [c('lass', [-0.9, -0.6], 'angry', ['slam', 'ant', 'phone', 'yell'], prop='phone'), c('anim', [1.1, -0.6], 'shock', ['scared', 'yell'], face=-1)],
  cam('mid', ['lass', 'anim'], 'in', 10, focus='lass'), [['yell', cam('close', 'lass', 'push', 10)]],
  card={'big': 'SAME IDEA?!', 'at': 'ant', 'color': 'berry'}, fx='shake')
b('esc1', PIXAR, "Pixar's boss Steve Jobs said Katzenberg knew about the bug movie the day he left Disney. Katzenberg said no. His ant idea was from a pitch in nineteen ninety-one.",
  [c('jobs', [-0.9, -0.6], 'point', ['angry', 'knew', 'cross', 'said'], enter=[-5, -0.6]), c('katz', [1.1, -0.6], 'cross', ['shrug', 'no', 'point', 'pitch'], face=-1)],
  cam('mid', ['jobs', 'katz'], 'orbitR', 10), [['Katzenberg', cam('close', 'katz', 'push', -10)]],
  card={'big': '"HE KNEW!"', 'sub': 'vs "NO WAY"', 'at': 'knew', 'color': 'slate'}, level=1)
b('esc2', SCHOOL2, "Then Katzenberg moved Antz up by five months, to October second, so it would reach cinemas first.",
  [c('katz', [-0.9, -4.4], 'excited', ['point', 'moved', 'cheer', 'first'], prop='clapper'), c('lass', [1.0, -4.4], 'shock', ['scared', 'moved'], face=-1)],
  cam('mid', ['katz', 'lass'], 'in', 0, h=2.0), [['first', cam('close', 'katz', 'push', 10)]],
  card={'big': 'OCT 2 vs NOV 25', 'at': 'moved', 'color': 'lemon'}, level=2)
b('esc3', PIXAR_N, "Lasseter called Antz a schlock version of his movie. That means a cheap copy.",
  [c('lass', [-0.9, -0.6], 'smug', ['point', 'called', 'laugh', 'cheap'], prop='paper'), c('anim', [1.1, -0.6], 'laugh', ['clap', 'cheap'], face=-1)],
  cam('close', 'lass', 'in', 10), [['cheap', cam('mid', ['lass', 'anim'], 'out', 10)]],
  card={'big': '"SCHLOCK VERSION"', 'at': 'schlock', 'color': 'berry'}, level=3)
b('payoff', PIXAR_N, "Then he admitted he had never watched it.",
  [c('lass', [-0.9, -0.6], 'embarrassed', ['facepalm', 'admitted', 'shrug', 'watched'], prop='paper'), c('anim', [1.1, -0.6], 'surprised', ['shock', 'never'], face=-1)],
  cam('mid', ['lass', 'anim'], 'in', 10, focus='lass'), [['never', cam('close', 'lass', 'push', 10)]],
  card={'big': 'NEVER WATCHED IT', 'at': 'never', 'color': 'lemon'}, level=3, fx='shake')
outro(PIXAR_N, [c('lass', [-0.9, -0.6], 'facepalm', prop='paper'), c('anim', [1.1, -0.6], 'laugh', face=-1)], ['lass', 'anim'])
make('2027-01-17-t1', {'highlight': ['cheap', 'copy', 'Antz', 'yell', 'knew', 'schlock', 'never', 'watched'], 'caps': CAPS})

# ---------------- T2: the biggest number
b('hook', STADIUM, "A grumpy ogre movie made almost half a billion dollars.",
  [c('ogre', [-0.9, -0.6], 'cheer', ['dance', 'half', 'jump', 'dollars'], prop='money'), c('katz', [1.1, -0.6], 'excited', ['clap', 'billion'], face=-1)],
  cam('mid', ['ogre', 'katz'], 'in', 10, focus='ogre'), [['half', cam('close', 'ogre', 'push', 10)]],
  card={'big': '$484 MILLION', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', DW_BOARD, "It was Shrek, and it only cost about sixty million dollars to make.",
  [c('katz', [-0.9, -0.8], 'present', ['count', 'sixty', 'cheer', 'make'], prop='money'), c('geff', [1.1, -0.8], 'think', ['nod', 'sixty'], face=-1)],
  cam('mid', ['katz', 'geff'], 'in', 10), [['sixty', cam('close', 'katz', 'push', 10)]],
  card={'big': '$60 MILLION', 'sub': 'WHAT IT COST', 'at': 'sixty', 'color': 'mint'})
b('mock', DIS_B2, "Its boss, Jeffrey Katzenberg, had left Disney after being passed over for a top job. Now he wanted to beat his old company.",
  [c('katz', [-0.9, -0.8], 'determined', ['sad', 'passed', 'point', 'beat'], prop='contract'), c('eis', [1.1, -0.8], 'smug', ['cross', 'job'], face=-1, prop='trophy')],
  cam('mid', ['katz', 'eis'], 'in', 10, focus='katz'), [['beat', cam('close', 'katz', 'push', 10)]],
  card={'big': 'PASSED OVER', 'at': 'passed', 'color': 'berry'})
b('esc1', DIS_HQ, "The movie poked fun at Disney fairy tales. One critic called it a spoof of everything Disney.",
  [c('rep', [-0.9, 0.0], 'excited', ['point', 'poked', 'present', 'spoof'], prop='paper'), c('eis', [1.1, 0.0], 'angry', ['cross', 'Disney', 'slam', 'everything'], face=-1)],
  cam('mid', ['rep', 'eis'], 'in', 10, focus='rep'), [['spoof', cam('close', 'eis', 'push', -10)]],
  card={'big': '"SPOOF OF EVERYTHING DISNEY"', 'at': 'spoof', 'color': 'berry'}, level=1)
b('esc2', OSCARS, "It won the very first Oscar for animated movies, beating Monsters, Inc., from Pixar.",
  [c('warner', [-0.9, -0.8], 'cheer', ['jump', 'first', 'present', 'Monsters'], prop='trophy'), c('lass', [1.1, -0.8], 'sad', ['facepalm', 'beating'], face=-1)],
  cam('mid', ['warner', 'lass'], 'in', 10, focus='warner'), [['Monsters', cam('close', 'lass', 'push', -10)]],
  card={'big': 'FIRST ANIMATED OSCAR', 'at': 'first', 'color': 'lemon'}, level=2, fx='flash')
b('esc3', STADIUM2, "And Shrek 2 made nine hundred twenty-nine million dollars, the biggest cartoon ever at that time.",
  [c('ogre', [-0.9, -0.6], 'dance', ['cheer', 'nine', 'jump', 'biggest'], prop='money'), c('kid', [1.1, -0.6], 'excited', ['clap', 'million'], face=-1, prop='popcorn')],
  cam('mid', ['ogre', 'kid'], 'in', 10), [['biggest', cam('close', 'ogre', 'push', 10)]],
  card={'big': '$929 MILLION', 'sub': 'SHREK 2', 'at': 'nine', 'color': 'mint'}, level=3, fx='flash')
b('payoff', DIS_B, "All because one man did not get a job.",
  [c('eis', [1.1, -0.8], 'sad', ['facepalm', 'one', 'cry', 'job'], face=-1), c('katz', [-0.9, -0.8], 'smug', ['proud', 'one', 'laugh', 'job'], prop='trophy')],
  cam('mid', ['eis', 'katz'], 'in', 10, focus='katz'), [['job', cam('close', 'eis', 'push', -10)]],
  card={'big': 'ONE JOB', 'at': 'job', 'color': 'lemon'}, level=3, fx='shake')
outro(DW_HQ, [c('ogre', [-0.9, 0.0], 'wave', prop='trophy'), c('katz', [1.1, 0.0], 'laugh', face=-1)], ['ogre', 'katz'])
make('2027-01-17-t2', {'highlight': ['ogre', 'billion', 'sixty', 'Disney', 'spoof', 'first', 'Oscar', 'biggest', 'job'], 'caps': CAPS})

# ---------------- T3: the accent redo
b('hook', STUDIO, "He recorded a whole movie. Then he did it all again.",
  [c('myers', [-0.9, -0.8], 'talk', ['laugh', 'whole', 'shrug', 'again'], prop='mic'), c('anim', [1.1, -0.8], 'shock', ['scared', 'again'], face=-1)],
  cam('mid', ['myers', 'anim'], 'in', 10, focus='myers'), [['again', cam('close', 'myers', 'push', 10)]],
  card={'big': 'ALL AGAIN!', 'at': 0, 'color': 'lemon'}, fx='shake')
b('setup', STUDIO, "Actor Mike Myers voiced Shrek, the grumpy ogre. He recorded his lines in a big Canadian-sounding accent.",
  [c('myers', [-0.9, -0.8], 'talk', ['point', 'Shrek', 'laugh', 'Canadian'], prop='mic'), c('ogre', [1.1, -0.8], 'idle', ['wave', 'ogre'], face=-1, enter=[5, -0.8])],
  cam('mid', ['myers', 'ogre'], 'orbitR', 10), [['Canadian', cam('close', 'myers', 'push', 10)]],
  card={'big': 'MIKE MYERS', 'sub': 'VOICE OF SHREK', 'at': 'Mike', 'color': 'mint'})
b('mock', STUDIO, "Then he watched an early version of the movie and thought the ogre sounded wrong.",
  [c('myers', [-0.9, -0.8], 'think', ['disgust', 'wrong', 'shrug', 'wrong'], prop='mic'), c('anim', [1.1, -0.8], 'surprised', ['confused', 'early'], face=-1)],
  cam('close', 'myers', 'in', 10), [['wrong', cam('mid', ['myers', 'anim'], 'out', 10)]],
  card={'big': 'SOUNDS WRONG?', 'at': 'wrong', 'color': 'berry'})
b('esc1', STUDIO, "So he asked to redo every line. In a Scottish accent.",
  [c('myers', [-0.9, -0.8], 'excited', ['point', 'redo', 'cheer', 'Scottish'], prop='mic'), c('anim', [1.1, -0.8], 'nervous', ['facepalm', 'Scottish'], face=-1)],
  cam('mid', ['myers', 'anim'], 'in', 10, focus='myers'), [['Scottish', cam('close', 'myers', 'push', 10)]],
  card={'big': 'SCOTTISH OGRE', 'at': 'Scottish', 'color': 'mint'}, level=1)
b('esc2', DW_BOARD, "Katzenberg guessed that would cost about four to five million dollars, because scenes had to be animated again.",
  [c('katz', [-0.9, -0.8], 'angry', ['count', 'four', 'dizzy', 'again'], prop='money'), c('geff', [1.1, -0.8], 'shock', ['scared', 'million'], face=-1)],
  cam('mid', ['katz', 'geff'], 'in', 10, focus='katz'), [['million', cam('close', 'katz', 'push', 10)]],
  card={'big': '$4-5 MILLION', 'at': 'four', 'color': 'lemon'}, level=2, fx='shake')
b('esc3', DW_BOARD, "He did not want to say yes. But in the end he choked out a yes.",
  [c('katz', [-0.9, -0.8], 'sad', ['facepalm', 'want', 'cry', 'yes'], prop='money'), c('myers', [1.1, -0.8], 'wink', ['cheer', 'yes'], face=-1)],
  cam('mid', ['katz', 'myers'], 'in', 10, focus='katz'), [['yes', cam('close', 'katz', 'push', 10)]],
  card={'big': '"YES..."', 'at': 'yes', 'color': 'slate'}, level=3)
b('payoff', STUDIO, "Later he said the change turned the movie from junk into gold.",
  [c('katz', [-0.9, -0.8], 'proud', ['cheer', 'later', 'present', 'gold'], prop='trophy'), c('myers', [1.1, -0.8], 'laugh', ['dance', 'gold'], face=-1)],
  cam('mid', ['katz', 'myers'], 'in', 10), [['gold', cam('close', 'katz', 'push', 10)]],
  card={'big': 'JUNK -> GOLD', 'at': 'junk', 'color': 'lemon'}, level=3, fx='flash')
outro(STUDIO, [c('myers', [-0.9, -0.8], 'wave', prop='mic'), c('katz', [1.1, -0.8], 'cheer', face=-1)], ['myers', 'katz'])
make('2027-01-17-t3', {'highlight': ['again', 'Scottish', 'wrong', 'million', 'yes', 'gold', 'junk', 'Canadian'], 'caps': CAPS})
