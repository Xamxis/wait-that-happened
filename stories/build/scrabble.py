import json, os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
J='/home/claude/jobs/2027-02-18-1'; os.makedirs(J,exist_ok=True)
APT={"type":"living","tv":False,"props":[{"type":"newspaperStack","at":[2.2,-4.0]},{"type":"boardGame","at":[0.0,-4.6]}]}
DESK={"type":"newsroom","screen":"E E E E E E E","props":[{"type":"newspaperStack","at":[2.4,-2.6]}]}
GAMECO={"type":"boardroom","sign":"GAME COMPANY","screen":"NO THANKS"}
SCHOOL={"type":"school","board":["2,400 SETS","LOST MONEY"],"props":[{"type":"gameBoxStack","at":[2.6,-3.2],"n":4,"text":"SCRABBLE"}]}
BEACH={"type":"beach","props":[{"type":"umbrellaBeach","at":[-2.6,-3.2]},{"type":"beachChair","at":[2.4,-3.0]},{"type":"boardGame","at":[0.2,-2.6]}]}
STORE={"type":"supermarket","sign":"GAMES","props":[{"type":"gameBoxStack","at":[2.6,-3.2],"n":6,"text":"SCRABBLE"},{"type":"gameBoxStack","at":[-2.6,-3.2],"n":5,"text":"SCRABBLE"}]}
beats=[
 dict(part="hook",loc=GAMECO,cam=C("mid",["alfred","boss"],10,"push",focus="boss",dist=4.6),
  cams=[["no",C("close","boss",-10,"in",focus="boss")]],
  cast=[dict(id="alfred",at=[-0.6,-0.6],pose="present",prop="gamebox:#c0392b",then=["sad","no"],face=1),
        dict(id="boss",at=[0.7,-0.6],pose="laugh",then=["slam","no"],face=-1)],
  card=dict(big="REJECTED!",sub="THE GAME: SCRABBLE",at=0,color="berry"),
  say="The biggest game companies said no to Scrabble."),
 dict(part="setup",loc=APT,cam=C("mid",["alfred"],-25,"truckR",focus="alfred",dist=4.6),
  cams=[["word",C("close","alfred",-30,"in",focus="alfred")]],
  cast=[dict(id="alfred",at=[-0.6,-2.8],enter=[-5,-2],pose="think",prop="pen",then=["excited","invented"],face=1)],
  card=dict(big="NO JOB",sub="1930s",at="out",color="mint"),
  say="In the nineteen thirties, an out-of-work architect named Alfred Butts invented a word game."),
 dict(part="esc1",level=1,loc=DESK,cam=C("mid",["alfred"],10,"in",focus="alfred"),
  cams=[["tile",C("close","alfred",-10,"push",focus="alfred")]],
  cast=[dict(id="alfred",at=[-0.3,-1.2],pose="count",prop="paper",then=["write","letters","present","tile"],face=1)],
  card=dict(big="COUNTING E's",sub="IN THE NEW YORK TIMES",at="letters",color="lemon"),
  say="He counted letters in newspapers like the New York Times to decide how many of each tile to make."),
 dict(part="mock",loc=GAMECO,cam=C("mid",["alfred","boss","boss2"],-10,"in",focus="boss"),
  cams=[["down",C("mid",["boss","boss2"],15,"orbitR",focus="boss2")]],
  cast=[dict(id="alfred",at=[-0.9,-0.6],enter=[-7,0],pose="pitch",prop="gamebox:#c0392b",then=["shock","down"],face=1),
        dict(id="boss",at=[0.4,-0.6],pose="cross",then=["laugh","Parker","point","down"],face=-1),
        dict(id="boss2",at=[1.6,-1.0],enter=[8,0],pose="smug",then=["laugh","down"],face=-1)],
  card=dict(big="NO THANKS",sub="PARKER BROS + MILTON BRADLEY",at="Parker",color="berry"),
  say="But big game makers like Parker Brothers and Milton Bradley turned it down."),
 dict(part="esc2",level=2,loc=SCHOOL,cam=C("mid",["james"],0,"in",focus="james"),
  cams=[["lost",C("mid",["james","alfred"],-10,"push",focus="james")]],
  cast=[dict(id="james",at=[0.25,-4.2],enter=[7,-3],pose="present",prop="gamebox:#c0392b",then=["proud","Scrabble","cry","lost"],face=-1),
        dict(id="alfred",at=[-1.0,-4.2],pose="thumbs",then=["facepalm","lost"],face=1)],
  card=dict(big="2,400 SETS",sub="AND THEY LOST MONEY",at="two",color="#ff8a3d"),
  say="Years later, a fan, James Brunot, named it Scrabble. In nineteen forty-nine his family made two thousand four hundred sets, and lost money. Then it got weird."),
 dict(part="esc3",level=3,loc=BEACH,cam=C("full",["macy"],15,"truckL",focus="macy",dist=6),
  cams=[["ordered",C("mid",["macy"],-10,"in",focus="macy")]],
  cast=[dict(id="macy",at=[0.0,-1.6],enter=[-7,-1],pose="excited",prop="gamebox:#c0392b",then=["laugh","played","phone","ordered"],face=1)],
  card=dict(big="ON VACATION",sub="THE BOSS OF MACY'S",at="boss",color="mint"),
  say="The story goes, the boss of Macy's, a giant store, played it on vacation, and ordered it for his store."),
 dict(part="payoff",loc=STORE,cam=C("wide",["james","macy","boss"],10,"push",focus="james",dist=6.5),
  cams=[["nineteen",C("mid",["james","macy"],0,"in",focus="james")],["hundred million",C("mid",["boss"],-10,"in",focus="boss")]],
  cast=[dict(id="james",at=[-0.6,-2.6],pose="count",prop="money",then=["cheer","nineteen"],face=1),
        dict(id="macy",at=[0.7,-2.8],pose="present",prop="gamebox:#c0392b",then=["dance","nineteen"],face=-1),
        dict(id="boss",at=[2.0,-3.0],enter=[8,-1],enterAt="Today",pose="shock",then=["fall","hundred million"],face=-1)],
  card=dict(big="4 MILLION",sub="SETS IN 1954",at="four",until="Today",color="lemon"),
  say="Stores ran out. In nineteen fifty-four, nearly four million sets were sold. Today, it's more than a hundred million."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=STORE,cam=C("mid",["james","macy","boss"],0,"out"),
  cast=[dict(id="james",at=[-0.6,-2.6],pose="wave",prop="gamebox:#c0392b",face=1),dict(id="macy",at=[0.7,-2.8],pose="wave",face=-1),dict(id="boss",at=[2.0,-3.0],pose="facepalm",face=-1)],say="")
]
story={"style":"cine","slug":"scrabble_rejected","length":"medium",
 "highlight":["Scrabble","said no","Alfred Butts","word game","letters","New York Times","turned it down","lost money","Macy's","vacation","four million","hundred million"],
 "caps":[["nineteen thirties","1930s"],["nineteen forty-nine","1949"],["two thousand four hundred","2,400"],["nineteen fifty-four","1954"],["four million","4 million"],["a hundred million","100 million"]],
 "cast":{"alfred":{"preset":"artist1","outfit":None,"hairStyle":"bald","hair":"#7a6a5a","glasses":True,"shirt":"#ffffff","vest":"#6b4630","bowtie":"#c0392b"},
  "boss":{"preset":"ceo1","jacket":"#1d1d24","beard":False},"boss2":{"preset":"banker1","vest":"#5a2a2a"},
  "james":{"preset":"founder2","shirt":"#ffd23f"},
  "macy":{"preset":"tourist1"}},
 "beats":beats}
def clean(o):
  if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
  if isinstance(o,list): return [clean(v) for v in o]
  return o
json.dump(clean(story),open(J+'/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
