import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
LAB={"type":"lab","board":["RADAR","TEST #12"],"props":[{"type":"satelliteDish","at":[1.4,-2.7],"s":0.7,"mark":"radar"},{"type":"popcornBucket","at":[4.6,-2.3],"y":1.01}]}
GIANT={"type":"factory","text":"RADARANGE","props":[{"type":"microwave","at":[0.6,-4.6],"s":6,"ry":-0.15,"mark":"oven"}]}
DINER={"type":"diner","props":[{"type":"microwave","at":[-1.4,-2.8],"s":5,"ry":0.3,"mark":"oven"}]}
SHOP={"type":"supermarket","sign":"KITCHEN","props":[{"type":"kitchenTable","at":[0.9,-4.4]},{"type":"microwave","at":[0.9,-4.4],"y":0.77,"s":1.6,"mark":"oven"}]}
HOME={"type":"living","tv":False,"night":False,"props":[{"type":"microwave","at":[-0.5,-2.6],"y":0.4,"s":1.6,"ry":0.2,"mark":"oven"}]}
BOARD={"type":"boardroom","sign":"RAYTHEON","screen":"PATENT BONUS"}
beats=[
 dict(part="hook",loc=LAB,cam=C("mid","percy",20,"in",focus="percy",dist=4.2),
  cams=[["microwave",C("mid",["percy","radar"],-10,"push")]],
  cast=[dict(id="percy",at=[0.2,-1.0],pose="shock",prop="candybar:melt",then=["disgust","candy","point","microwave"],face=1)],
  card=dict(big="MELTED?!",sub="",at=0,color="lemon"),
  say="A melted candy bar invented the microwave."),
 dict(part="setup",loc=LAB,cam=C("wide",["percy","radar"],15,"push",focus="percy"),
  cams=[["radar",C("mid",["percy","radar"],-15,"orbitL",focus="percy")]],
  cast=[dict(id="percy",at=[0.4,-1.2],enter=[-6,0],pose="type",prop="laptop",then=["point","radar"],face=1)],
  card=dict(big="1940s",sub="RADAR ENGINEER",at="forties",color="mint"),
  say="In the nineteen forties, Percy Spencer worked on radar machines."),
 dict(part="setup",loc=LAB,cam=C("mid",["percy","sam"],10,"in",focus="percy"),
  cams=[["melted",C("close","percy",15,"in",focus="percy")]],
  cast=[dict(id="percy",at=[0.4,-1.2],pose="present",prop="candybar",then=["think","pocket","shock","melted"],face=1),
        dict(id="sam",at=[-1.6,-0.6],enter=[-7,0],pose="talk",then=["laugh","melted"],face=1)],
  card=dict(big="CHOCOLATE",sub="MELTED IN HIS POCKET",at="chocolate",color="#ff8a3d"),
  say="The story goes: he stood next to one, and the chocolate bar in his pocket melted!"),
 dict(part="esc1",level=1,loc=LAB,cam=C("mid",["percy","radar"],-10,"in",focus="percy"),
  cams=[["Pop",C("wide",["percy","sam"],10,"push",focus="sam")]],
  cast=[dict(id="percy",at=[0.6,-1.4],pose="present",prop="popcorn",then=["excited","Pop","cheer","lab"],face=1),
        dict(id="sam",at=[-1.8,-0.6],enter=[-7,0],enterAt="Pop",run=True,pose="scared",then=["surprised","lab"],face=1)],
  card=dict(big="POP! POP!",sub="POPCORN EVERYWHERE",at="Pop",color="lemon"),fx="shake",
  say="So he held popcorn next to the machine. Pop, pop, pop! Popcorn flew all over the lab!"),
 dict(part="esc2",level=2,loc=GIANT,cam=C("wide",["percy","oven"],10,"push",focus="oven",dist=10,h=2.2),
  cams=[["seven",C("wide",["boss","oven"],-15,"rise",focus="boss",dist=8.5)]],
  cast=[dict(id="percy",at=[-1.0,-1.2],enter=[-8,0],pose="point",then=["proud","tall"],face=1),
        dict(id="boss",at=[0.8,-1.0],pose="present",then=["cheer","seven"],face=-1)],
  card=dict(big="750 POUNDS",sub="ALMOST 6 FEET TALL",at="seven",color="#ff8a3d"),
  say="His company built the first microwave oven. It was almost six feet tall, and weighed seven hundred fifty pounds!"),
 dict(part="mock",level=2,loc=DINER,cam=C("full",["cook","oven"],15,"in",focus="cook",dist=7.5),
  cams=[["Way",C("mid",["cook","oven"],-10,"in",focus="cook",dist=5.5)]],
  cast=[dict(id="cook",at=[0.8,-1.4],enter=[6,-1],pose="shock",prop="money",then=["laugh","Way","point","homes"],face=1)],
  card=dict(big="$5,000",sub="TOO BIG FOR HOMES",at="five",color="berry"),
  say="And it cost five thousand dollars. Way too big and too pricey for most homes."),
 dict(part="esc3",level=3,loc=SHOP,cam=C("full",["cook","oven"],0,"push",focus="cook",dist=6.5),
  cams=[["counter",C("mid",["oven","cook"],10,"in",focus="oven",dist=4.5)]],
  cast=[dict(id="cook",at=[-0.6,-3.0],enter=[-6,-1],pose="count",prop="money",then=["excited","small","cheer","counter"],face=1)],
  card=dict(big="1967",sub="FITS ON THE COUNTER",at="nineteen",color="mint"),
  say="But in nineteen sixty-seven, a small one finally fit on the kitchen counter."),
 dict(part="yousee",loc=HOME,cam=C("full",["cook","kid","oven"],-20,"push",focus="cook",dist=6.5),
  cams=[["one",C("mid",["cook","kid","oven"],-25,"in",focus="kid",dist=5)]],
  cast=[dict(id="cook",at=[-1.4,-3.4],pose="present",prop="popcorn",then=["dance","Today"],face=1),
        dict(id="kid",at=[-0.2,-3.6],enter=[5,-2],pose="cheer",prop="popcorn",then=["dance","one"],face=-1)],
  card=dict(big="9 OUT OF 10",sub="US HOMES HAVE ONE",at="nine",color="lemon"),
  say="Today, nine out of ten American homes have one."),
 dict(part="payoff",loc=BOARD,cam=C("mid",["boss","percy"],10,"in",focus="boss"),
  cams=[["two",C("close","percy",15,"in",focus="percy")]],
  cast=[dict(id="boss",at=[-1.0,-3.0],pose="present",prop="cheque:$2 BONUS",then=["smug","two"],face=1),
        dict(id="percy",at=[0.8,-3.0],enter=[6,-1],pose="excited",prop="candybar:melt",then=["shock","two","fall","bonus"],face=-1)],
  card=dict(big="$2",sub="FOR THE MICROWAVE",at="two",color="lemon"),
  say="And Spencer's reward from his company for inventing it? A two dollar bonus."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=BOARD,cam=C("mid",["boss","percy"],0,"out"),
  cast=[dict(id="boss",at=[-1.0,-3.0],pose="wave",prop="cheque:$2 BONUS",face=1),
        dict(id="percy",at=[0.8,-3.0],pose="cry",prop="candybar:melt",face=-1)],say="")
]
story={"style":"cine","slug":"microwave_melted_candy_bar","length":"medium",
 "highlight":["candy bar","microwave","radar","chocolate","popcorn","six feet","five thousand","counter","nine out of ten","two dollar"],
 "caps":[["nineteen forties","1940s"],["seven hundred fifty pounds","750 POUNDS"],["five thousand dollars","$5,000"],["nineteen sixty-seven","1967"],["nine out of ten","9 out of 10"],["two dollar","$2"]],
 "cast":{"percy":{"preset":"scientist1","hair":"#5a3b28","hairStyle":"slick","glasses":True,"tie":"#ff4f7b"},
  "sam":{"preset":"scientist2","outfit":"labcoat"},
  "boss":{"preset":"ceo2","jacket":"#3a3356","tie":"#ffd23f"},
  "cook":{"preset":"grandma1","outfit":"apron","shirt":"#2fd6a3"},
  "kid":{"preset":"student1","shirt":"#ff8a3d"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2026-12-14-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
