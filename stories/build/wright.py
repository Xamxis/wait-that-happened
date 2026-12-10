import json, os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
J='/home/claude/jobs/2027-02-13-1'; os.makedirs(J,exist_ok=True)
NEWS={"type":"newsroom","screen":"10,000,000 YEARS","props":[{"type":"newspaperStack","at":[2.4,-2.6]}]}
RIVER={"type":"harbour","props":[{"type":"boat","at":[3.5,-7],"ry":0.4,"s":1.2}]}
SHOP={"type":"garage","sign":"WRIGHT CYCLE CO.","props":[{"type":"bicycle","at":[2.4,-3.0],"ry":0.5},{"type":"bicycle","at":[-2.6,-3.4],"ry":-0.4},{"type":"workbench","at":[0.2,-4.4]}]}
DUNE={"type":"beach","props":[{"type":"kite","at":[4.5,-8],"s":1.4}]}
beats=[
 dict(part="hook",loc=NEWS,cam=C("mid",["editor"],15,"push",focus="editor",dist=4.4),
  cams=[["million",C("close","editor",-10,"in",focus="editor")]],
  cast=[dict(id="editor",at=[-0.4,-1.2],pose="present",prop="paper",then=["smug","flying","laugh","million"],face=1)],
  card=dict(big="10 MILLION",sub="YEARS TO FLY?!",at=0,color="lemon"),
  say="A newspaper said flying would take ten million years."),
 dict(part="setup",loc=RIVER,cam=C("wide",["pilot"],20,"truckR",focus="pilot",dist=7),
  cams=[["river",C("mid",["pilot"],-10,"in",focus="pilot")]],
  cast=[dict(id="pilot",at=[0.2,-1.6],enter=[-7,-1],run=True,pose="scared",prop="flyer",then=["fall","river","dizzy","Washington"],face=1)],
  card=dict(big="SPLASH!",sub="OCTOBER 1903",at="crashed",color="#ff8a3d"),fx="shake",
  say="October nineteen-oh-three. A famous flying machine crashed straight into a river near Washington."),
 dict(part="mock",loc=NEWS,cam=C("mid",["editor","editor2"],10,"in",focus="editor"),
  cams=[["ten million",C("close","editor",-15,"push",focus="editor")]],
  cast=[dict(id="editor",at=[-0.4,-1.2],pose="laugh",prop="paper",then=["type","wrote","laugh","ten million"],face=1),
        dict(id="editor2",at=[1.0,-1.4],enter=[7,-1],pose="laugh",prop="coffee",then=["point","wrote","laugh","ten million"],face=-1)],
  card=dict(big="1,000,000 TO",sub="10,000,000 YEARS",at="one million",color="berry"),
  say="The New York Times laughed. It wrote that a real flying machine might take one million to ten million years."),
 dict(part="esc1",level=1,loc=SHOP,cam=C("mid",["orville","wilbur"],10,"in",focus="orville"),
  cams=[["plane",C("mid",["orville","wilbur"],-15,"orbitR",focus="wilbur")]],
  cast=[dict(id="orville",at=[-0.6,-2.2],enter=[-7,-1],pose="type",prop="flyer",then=["present","plane"],face=1),
        dict(id="wilbur",at=[0.7,-2.4],pose="think",prop="pen",then=["excited","plane"],face=-1)],
  card=dict(big="BIKE SHOP",sub="DAYTON, OHIO",at="bicycle",color="mint"),
  say="Meanwhile, two bicycle makers from Ohio, Orville and Wilbur Wright, were building their own plane."),
 dict(part="esc2",level=2,loc=SHOP,cam=C("mid",["wilbur"],-10,"push",focus="wilbur"),
  cams=[["lab",C("mid",["orville","wilbur"],15,"orbitL",focus="orville")]],
  cast=[dict(id="wilbur",at=[0.7,-2.4],pose="shrug",then=["proud","lab"],face=-1),
        dict(id="orville",at=[-0.6,-2.2],pose="count",prop="flyer",then=["thumbs","lab"],face=1)],
  card=dict(big="NO DEGREE",sub="NO FANCY LAB",at="college",color="lemon"),
  say="Neither brother had a college degree. No big money. No fancy lab."),
 dict(part="esc3",level=3,loc=DUNE,cam=C("full",["orville","wilbur"],20,"truckL",focus="orville",dist=5.5),
  cams=[["sixty-nine",C("mid",["orville","wilbur"],0,"in",focus="orville")]],
  cast=[dict(id="orville",at=[-0.5,-1.8],enter=[-7,-1],pose="determined",prop="flyer",then=["excited","sixty-nine"],face=1),
        dict(id="wilbur",at=[0.5,-2.0],enter=[7,-1],pose="nervous",then=["cross","sixty-nine"],face=-1)],
  card=dict(big="69 DAYS",sub="AFTER THE ARTICLE",at="sixty-nine",color="mint"),
  say="And then, just sixty-nine days after that article, they went to the windy beach at Kitty Hawk."),
 dict(part="yousee",loc=DUNE,cam=C("mid",["orville"],-10,"rise",focus="orville"),
  cams=[["twelve",C("full",["orville","wilbur"],15,"rise",focus="orville",dist=6)]],
  cast=[dict(id="orville",at=[-0.6,-1.8],pose="run",prop="flyer",move=[["flew",[0.6,-1.6]]],then=["cheer","twelve"],face=1),
        dict(id="wilbur",at=[1.8,-2.2],pose="surprised",then=["cheer","twelve"],face=-1)],
  card=dict(big="12 SECONDS",sub="DEC 17, 1903",at="twelve",color="lemon"),
  say="On December seventeenth, nineteen-oh-three, Orville flew for twelve whole seconds."),
 dict(part="payoff",loc=NEWS,cam=C("mid",["editor","editor2"],10,"push",focus="editor"),
  cams=[["sixty-nine",C("close","editor",-10,"in",focus="editor")]],
  cast=[dict(id="editor",at=[-0.4,-1.2],pose="shock",prop="paper",then=["fall","sixty-nine"],face=1),
        dict(id="editor2",at=[1.0,-1.4],pose="facepalm",then=["dizzy","sixty-nine"],face=-1)],
  card=dict(big="10,000,000",sub="...OR 69 DAYS",at="Ten million",color="berry"),
  say="Ten million years turned out to be sixty-nine days."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=DUNE,cam=C("mid",["orville","wilbur"],0,"out"),
  cast=[dict(id="orville",at=[-0.6,-1.8],pose="wave",prop="flyer",face=1),dict(id="wilbur",at=[0.8,-2.0],pose="wave",face=-1)],say="")
]
story={"style":"cine","slug":"wright_brothers_ten_million_years","length":"medium",
 "highlight":["ten million years","crashed","New York Times","laughed","Wright","bicycle","college","sixty-nine days","Kitty Hawk","twelve"],
 "caps":[["nineteen-oh-three","1903"],["ten million","10 million"],["one million","1 million"],["sixty-nine","69"],["twelve","12"]],
 "cast":{"editor":{"preset":"reporter1","glasses":True,"jacket":"#3a3356"},"editor2":{"preset":"reporter2"},
  "pilot":{"preset":"pilot1","shirt":"#c9b48a"},
  "orville":{"preset":"inventor1","hairStyle":"slick","hair":"#3a2a20","mustache":True,"outfit":None,"shirt":"#ffffff","vest":"#6b4630","tie":"#1d1d24","hat":{"type":"cap","color":"#6b4630"}},
  "wilbur":{"preset":"inventor2","hairStyle":"bald","hair":"#3a2a20","outfit":None,"shirt":"#ffffff","jacket":"#2b2545","tie":"#1d1d24"}},
 "beats":beats}
def clean(o):
  if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
  if isinstance(o,list): return [clean(v) for v in o]
  return o
json.dump(clean(story),open(J+'/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
