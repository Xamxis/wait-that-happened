import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
SPACE={"type":"launchpad","rocketCol":"#e8e8f0","props":[{"type":"trampoline","at":[0.0,-2.4],"w":3.0,"d":1.8}]}
CIRCUS={"type":"park","props":[{"type":"tent","at":[-3.6,-6.0],"s":1.8},{"type":"balloons","at":[3.0,-3.2]},{"type":"trampoline","at":[0.0,-2.4],"w":2.6,"d":1.6}]}
GAR={"type":"garage","carCol":"#3fb6a8","props":[{"type":"workbench","at":[2.4,-3.0]},{"type":"toolbox","at":[-2.5,-2.4]}]}
GAR2={"type":"garage","carCol":"#ff8a3d","props":[{"type":"trampoline","at":[0.0,-2.4],"w":2.4,"d":1.5},{"type":"toolbox","at":[-2.8,-2.8]}]}
CAMP={"type":"park","props":[{"type":"tent","at":[-3.6,-5.5],"s":1.6},{"type":"campfire","at":[3.0,-3.0]},{"type":"trampoline","at":[0.0,-2.4],"w":2.6,"d":1.6}]}
STAD={"type":"stadium","score":"2000","props":[{"type":"trampoline","at":[0.0,-2.4],"w":3.0,"d":1.8}]}
MEX={"type":"town","sign":"CIRCUS","window":"TRAMPOLIN"}
beats=[
 dict(part="hook",loc=SPACE,cam=C("wide",["astro"],12,"push",focus="astro",dist=6),
  cams=[["junk",C("mid","astro",-12,"in",focus="astro")]],
  cast=[dict(id="astro",at=[0.0,-2.4],y=0.62,pose="cheer",then=["dance","junk"],face=-1)],
  card=dict(big="MADE FROM JUNK",sub="ASTRONAUTS TRAINED ON IT",at=0,color="lemon"),
  say="Astronauts trained on a bouncy toy built from junk."),
 dict(part="setup",loc=CIRCUS,cam=C("wide",["george","acro"],-10,"truckR",focus="george",dist=6.4),
  cams=[["net",C("mid",["acro"],12,"in",focus="acro")]],
  cast=[dict(id="george",at=[-1.6,-1.2],enter=[-7,0],pose="surprised",then=["excited","net"],face=1),
        dict(id="acro",at=[0.0,-2.4],y=0.62,pose="cheer",then=["dance","net"],face=-1)],
  card=dict(big="1930",sub="A 16-YEAR-OLD WATCHES",at="nineteen",color="mint"),
  say="In nineteen thirty, sixteen-year-old George Nissen watched circus acrobats land on a safety net."),
 dict(part="esc1",level=1,loc=GAR,cam=C("mid",["george"],12,"in",focus="george",dist=4.4),
  cams=[["junkyard",C("close","george",-12,"push",focus="george")]],
  cast=[dict(id="george",at=[-0.3,-1.3],enter=[-6,0],pose="think",prop="toolbox",then=["proud","junkyard","pitch","tubes"],face=1)],
  card=dict(big="JUNKYARD STEEL",sub="CANVAS + OLD INNER TUBES",at="junkyard",color="#ff8a3d"),
  say="He wanted to bounce like them. In his parents' garage, he built a frame from junkyard steel, canvas, and old inner tubes."),
 dict(part="esc2",level=2,loc=CAMP,cam=C("wide",["george","kid1","kid2"],-12,"orbitR",focus="george",dist=6.6),
  cams=[["loved",C("mid",["kid1","kid2"],12,"in",focus="kid1")]],
  cast=[dict(id="george",at=[-2.0,-1.2],pose="present",then=["proud","loved"],face=1),
        dict(id="kid1",at=[-0.3,-2.4],y=0.62,pose="cheer",then=["dance","loved"],face=-1),
        dict(id="kid2",at=[0.9,-2.4],y=0.62,pose="excited",then=["cheer","loved"],face=-1)],
  say="He tried it at a summer camp, and the kids loved it."),
 dict(part="esc3",level=3,loc=MEX,cam=C("mid",["george","acro"],12,"in",focus="george",dist=4.8),
  cams=[["diving",C("close","george",-12,"in",focus="george")]],
  cast=[dict(id="george",at=[-0.7,-1.4],enter=[-3.0,0],pose="point",then=["surprised","diving","wink","trampoline"],face=1),
        dict(id="acro",at=[1.0,-1.4],enter=[3.2,0],pose="talk",then=["present","diving"],face=-1)],
  card=dict(big="TRAMPOLÍN",sub="SPANISH FOR DIVING BOARD",at="Spanish",color="berry"),
  say="Traveling with circus acts, he heard the Spanish word for diving board: trampolín. So he named his rig the trampoline."),
 dict(part="yousee",loc=STAD,cam=C("wide",["jumper","jumper2"],-10,"push",focus="jumper",dist=7),
  cams=[["Olympic",C("mid",["jumper"],12,"in",focus="jumper")]],
  cast=[dict(id="jumper",at=[-0.5,-2.4],y=0.62,pose="cheer",then=["dance","Olympic"],face=1),
        dict(id="jumper2",at=[1.0,-2.4],y=0.62,pose="dance",face=-1)],
  card=dict(big="OLYMPIC SPORT",sub="SINCE THE YEAR 2000",at="Olympic",color="lemon"),
  say="Later, astronauts trained on it, and in the year two thousand, it became an Olympic sport."),
 dict(part="payoff",loc=SPACE,cam=C("wide",["astro","george"],8,"push",focus="george",dist=6.6),
  cams=[["junk",C("mid",["george","astro"],-12,"in",focus="george")]],
  cast=[dict(id="george",at=[-2.0,-1.0],pose="proud",then=["wink","junk"],face=1),
        dict(id="astro",at=[0.0,-2.4],y=0.62,pose="cheer",then=["dance","junk"],face=-1)],
  card=dict(big="TEEN + JUNK",sub="= TRAMPOLINE",at="teenager",until="pile",color="mint"),
  say="Not bad for a teenager and a pile of junk."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=SPACE,cam=C("mid",["george","astro"],0,"out"),
  cast=[dict(id="george",at=[-2.0,-1.0],pose="wave",face=1),dict(id="astro",at=[0.0,-2.4],y=0.62,pose="wave",face=-1)],say="")
]
save('2027-03-08',{"style":"cine","slug":"trampoline_junkyard_teenager","length":"medium",
 "highlight":["junk","astronauts","George Nissen","safety net","junkyard steel","summer camp","trampolín","trampoline","Olympic sport","teenager"],
 "caps":[["nineteen thirty","1930"],["two thousand","2000"]],
 "cast":{"astro":{"preset":"astronaut1"},"george":{"preset":"student1","outfit":"overalls","shirt":"#ff8a3d","hair":"#6a4a2a"},
  "acro":{"preset":"popstar1","outfit":"stripes","hairStyle":"mohawk"},"kid1":{"preset":"student1","shirt":"#2fd6a3"},"kid2":{"preset":"student2","shirt":"#ff4f7b"},
  "jumper":{"preset":"soccer1","outfit":"jersey"},"jumper2":{"preset":"soccer2"}},
 "beats":beats})
