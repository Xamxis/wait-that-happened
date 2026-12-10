import json, os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
J='/home/claude/jobs/2027-02-12-1'; os.makedirs(J,exist_ok=True)
SHOP={"type":"startup","sign":"MATTEL","board":["NEW DOLL?","GROWN-UP!"],"props":[{"type":"cardboardBox","at":[2.6,-3.6]},{"type":"teddyBear","at":[-2.6,-3.4],"s":1.2}]}
HOME={"type":"living","tv":False,"props":[{"type":"bookStack","at":[2.2,-4.2]}]}
BOARD={"type":"boardroom","sign":"MATTEL","screen":"NO WAY"}
FAIR={"type":"hq","sign":"TOY FAIR 1959","props":[{"type":"giftBox","at":[3.6,-3.2]},{"type":"balloons","at":[6.4,-3.6]},{"type":"kiosk","at":[-3.8,-4.6]}]}
STORE={"type":"supermarket","sign":"TOYS","props":[{"type":"cardboardBox","at":[2.4,-3.3]},{"type":"giftBox","at":[-2.4,-3.3]}]}
beats=[
 dict(part="hook",loc=STORE,cam=C("mid",["ruth"],15,"push",focus="ruth",dist=4.2),
  cams=[["never",C("close","ruth",-10,"in",focus="ruth")]],
  cast=[dict(id="ruth",at=[-0.2,-2.6],pose="present",prop="doll",then=["nervous","never"],face=1)],
  card=dict(big="ALMOST NEVER",sub="MADE!",at=0,color="berry"),
  say="This famous doll was almost never made."),
 dict(part="setup",loc=HOME,cam=C("mid",["ruth"],-25,"truckL",focus="ruth",dist=4.6),
  cams=[["paper",C("mid","ruth",-35,"in",focus="ruth",dist=5)]],
  cast=[dict(id="ruth",at=[-0.6,-2.8],enter=[-5,-2],pose="think",prop="paper",then=["present","paper","excited","grown"],face=1)],
  card=dict(big="1950s",sub="PAPER DOLLS",at="fifties",color="mint"),
  say="In the fifties, Ruth Handler saw her daughter Barbara play with paper dolls of grown-up women."),
 dict(part="mock",loc=BOARD,cam=C("mid",["ruth","boss"],10,"in",focus="ruth"),
  cams=[["mom",C("mid",["boss","boss2"],-15,"orbitL",focus="boss")]],
  cast=[dict(id="ruth",at=[-1.0,-0.6],enter=[-7,0],pose="pitch",prop="doll",then=["shock","mom"],face=1),
        dict(id="boss",at=[0.4,-0.6],pose="cross",then=["laugh","company","shrug","mom"],face=-1),
        dict(id="boss2",at=[1.6,-1.0],pose="smug",then=["laugh","mom"],face=-1)],
  card=dict(big="NO WAY!",sub="MOMS WON'T BUY IT",at="mom",color="berry"),
  say="Ruth wanted a real grown-up doll. But people at her own company, Mattel, said moms would never buy it."),
 dict(part="esc1",level=1,loc=SHOP,cam=C("mid",["ruth"],10,"orbitR",focus="ruth"),
  cams=[["Barbie",C("close","ruth",-10,"in",focus="ruth")]],
  cast=[dict(id="ruth",at=[0.0,-2.2],pose="determined",prop="doll",then=["slam","pushing","present","Barbie"],face=1)],
  card=dict(big="BARBIE",sub="NAMED AFTER BARBARA",at="Barbie",color="lemon"),
  say="Ruth kept pushing, and she named the doll Barbie."),
 dict(part="esc2",level=2,loc=FAIR,cam=C("wide",["ruth","buyer"],15,"push",focus="ruth",dist=7),
  cams=[["Toy",C("mid",["ruth","buyer"],0,"in",focus="ruth")]],
  cast=[dict(id="ruth",at=[3.6,-1.4],enter=[-3,0],pose="wave",prop="doll",then=["present","Toy"],face=1),
        dict(id="buyer",at=[5.0,-1.6],enter=[10,-1],pose="think",then=["suspicious","Toy"],face=-1)],
  card=dict(big="MARCH 1959",sub="TOY FAIR, NEW YORK",at="March",color="mint"),
  say="In March nineteen fifty-nine, she showed Barbie at the big Toy Fair in New York."),
 dict(part="esc3",level=3,loc=FAIR,cam=C("mid",["buyer","buyer2"],-15,"in",focus="buyer"),
  cams=[["doubted",C("mid",["ruth","buyer"],10,"orbitL",focus="ruth")]],
  cast=[dict(id="buyer",at=[5.0,-1.6],pose="cross",then=["laugh","impressed","shrug","doubted"],face=-1),
        dict(id="buyer2",at=[6.2,-2.0],enter=[11,-1],pose="bored",then=["laugh","doubted"],face=-1),
        dict(id="ruth",at=[3.6,-1.4],pose="nervous",prop="doll",then=["sad","doubted"],face=1)],
  card=dict(big="MEH...",sub="BUYERS DOUBTED HER",at="doubted",color="berry"),
  say="The toy buyers were not impressed. They doubted she would sell. But here's the crazy part."),
 dict(part="yousee",loc=STORE,cam=C("mid",["ruth","clerk"],10,"in",focus="ruth"),
  cams=[["anything",C("close","ruth",-10,"push",focus="ruth")]],
  cast=[dict(id="ruth",at=[-0.6,-2.6],pose="point",prop="doll",then=["present","Barbie","proud","anything"],face=1),
        dict(id="clerk",at=[0.8,-2.8],enter=[7,-1],pose="surprised",prop="money",then=["excited","anything"],face=-1)],
  card=dict(big="BE ANYTHING",sub="NOT JUST A BABY",at="anything",color="lemon"),
  say="You see, almost every doll back then was a baby. Barbie was a grown-up who could be anything."),
 dict(part="payoff",loc=STORE,cam=C("wide",["clerk","ruth","boss"],10,"push",focus="ruth",dist=6.5),
  cams=[["three dollars",C("mid",["ruth","clerk"],0,"in",focus="ruth")],["famous",C("mid",["boss","ruth"],-15,"in",focus="boss")]],
  cast=[dict(id="clerk",at=[0.8,-2.8],pose="count",prop="money",then=["cheer","three dollars"],face=-1),
        dict(id="ruth",at=[-0.6,-2.6],pose="cheer",prop="doll",then=["proud","famous"],face=1),
        dict(id="boss",at=[2.2,-3.0],enter=[8,-1],enterAt="three dollars",pose="shock",then=["fall","famous"],face=-1)],
  card=dict(big="300,000",sub="SOLD IN YEAR ONE",at="three hundred",until="famous",color="lemon"),
  say="Mattel sold three hundred thousand Barbies in the first year, for three dollars each. Now she's the most famous doll in the world."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=STORE,cam=C("mid",["clerk","ruth","boss"],0,"out"),
  cast=[dict(id="clerk",at=[0.8,-2.8],pose="wave",prop="money",face=-1),dict(id="ruth",at=[-0.6,-2.6],pose="wave",prop="doll",face=1),dict(id="boss",at=[2.2,-3.0],pose="facepalm",face=-1)],say="")
]
story={"style":"cine","slug":"barbie_moms_wont_buy","length":"medium",
 "highlight":["doll","Ruth Handler","Barbie","Mattel","never","Toy Fair","not impressed","anything","three hundred thousand","famous"],
 "caps":[["fifties","1950s"],["nineteen fifty-nine","1959"],["three hundred thousand","300,000"],["three dollars","$3"]],
 "cast":{"ruth":{"preset":"ceo2","hairStyle":"bob","hair":"#5a3a22","jacket":"#ff4f7b","tie":None,"necklace":"#ffffff"},
  "boss":{"preset":"ceo1","jacket":"#4a4a52"},"boss2":{"preset":"banker1"},
  "buyer":{"preset":"clerk1","jacket":"#6b4de6"},"buyer2":{"preset":"lawyer1"},
  "clerk":{"preset":"clerk2","shirt":"#2fd6a3"}},
 "beats":beats}
def clean(o):
  if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
  if isinstance(o,list): return [clean(v) for v in o]
  return o
json.dump(clean(story),open(J+'/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
