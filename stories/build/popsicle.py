import json,os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
PORCH={"type":"town","sign":"OAKLAND","night":True,"props":[{"type":"soda","at":[1.4,-1.0],"s":1.4}]}
DAY={"type":"town","sign":"OAKLAND","golden":True}
HOME={"type":"living","tv":False,"night":True,"props":[{"type":"kitchenTable","at":[0.6,-3.6]},{"type":"soda","at":[0.6,-3.6],"y":0.77,"s":1.2}]}
BEACH={"type":"beach","props":[{"type":"foodCart","at":[1.8,-1.6],"ry":-0.3,"mark":"cart"},{"type":"umbrellaBeach","at":[-2.6,-2.4]}]}
FAM={"type":"living","tv":False,"night":False}
SHOP={"type":"supermarket","sign":"FROZEN TREATS","props":[{"type":"icecream","at":[1.9,-3.4],"s":1.6}]}
beats=[
 dict(part="hook",loc=PORCH,cam=C("mid","frank",20,"in",focus="frank",dist=4.2),
  cams=[["accident",C("close","frank",-10,"push",focus="frank")]],
  cast=[dict(id="frank",at=[-0.2,-0.6],pose="present",prop="popsicle",then=["excited","accident"],face=1)],
  card=dict(big="AGE 11",sub="INVENTED THE POPSICLE",at=0,color="lemon"),
  say="An eleven-year-old invented the Popsicle. By accident."),
 dict(part="setup",loc=HOME,cam=C("mid","frank",15,"in",focus="frank",dist=4.4),
  cams=[["stick",C("close","frank",-10,"in",focus="frank")]],
  cast=[dict(id="frank",at=[-0.6,-2.8],enter=[-6,-2],pose="pitch",prop="popsicle:glass",then=["present","stick","proud","stir"],face=1)],
  card=dict(big="1905",sub="SODA POWDER + WATER",at="nineteen",color="mint"),
  say="In nineteen oh five, Frank Epperson mixed soda powder and water, with a wooden stick to stir it."),
 dict(part="esc1",level=1,loc=PORCH,cam=C("wide","frank",15,"truckL",focus="frank",dist=6.5),
  cams=[["freezing",C("mid","frank",-15,"in",focus="frank")]],
  cast=[dict(id="frank",at=[0.2,-0.6],pose="present",prop="popsicle:glass",move=[["forgot",[-3.5,-0.4]]],then=["sleep","freezing"],face=-1)],
  card=dict(big="FORGOTTEN!",sub="OUTSIDE ON A FREEZING NIGHT",at="forgot",color="#ff8a3d"),
  say="Then he forgot the cup outside, on the porch. On a freezing cold night."),
 dict(part="esc2",level=2,loc=DAY,cam=C("mid","frank",20,"in",focus="frank",dist=4.4),
  cams=[["licked",C("close","frank",-10,"in",focus="frank")]],
  cast=[dict(id="frank",at=[0.0,-0.6],enter=[-6,0],run=True,pose="shock",prop="popsicle:glass",then=["present","stick","excited","licked","cheer","Delicious"],face=1)],
  card=dict(big="FROZEN!",sub="SODA ON A STICK",at="frozen",color="mint"),
  say="Next morning: a frozen block of soda, on a stick. He licked it. Delicious!"),
 dict(part="esc2",level=2,loc=BEACH,cam=C("mid",["frank","fan"],10,"push",focus="frank",dist=5),
  cams=[["sold",C("mid",["fan","frank"],-15,"orbitL",focus="fan")]],
  cast=[dict(id="frank",at=[0.6,-1.0],pose="present",prop="popsicle:#ff4f7b",then=["count","sold"],face=-1),
        dict(id="fan",at=[-0.9,-0.8],enter=[-7,0],enterAt="sold",run=True,pose="excited",prop="money",then=["cheer","beach"],face=1)],
  card=dict(big="1923",sub="FROZEN TREATS FOR SALE",at="nineteen",color="lemon"),
  say="But here's the crazy part: he waited until nineteen twenty-three. Then grown-up Frank sold his frozen treats to beach crowds."),
 dict(part="mock",level=2,loc=FAM,cam=C("mid",["frank","kid1"],0,"push",focus="frank",dist=5.6),
  cams=[["laughed",C("mid",["kid1","frank"],-10,"in",focus="kid1",dist=5)]],
  cast=[dict(id="frank",at=[-0.6,-3.0],pose="proud",prop="sign:EPSICLE",then=["confused","laughed","facepalm","Pop"],face=1),
        dict(id="kid1",at=[0.7,-3.1],pose="laugh",prop="popsicle:#2fd6a3",then=["point","Pop"],face=-1)],
  card=dict(big="EPSICLE?!",sub="HIS KIDS SAID: POP'S 'SICLE!",at="Epsicles",color="berry"),
  say="He called them Epsicles. His own kids laughed at that name. They called it Pop's 'sicle."),
 dict(part="esc3",level=3,loc=SHOP,cam=C("mid",["kid1"],10,"in",focus="kid1",dist=4.6),
  cams=[["share",C("mid",["kid1","kid2"],-10,"in",focus="kid1",dist=5.2)]],
  cast=[dict(id="kid1",at=[-0.6,-2.6],pose="present",prop="popsicle:twin",then=["cheer","share"],face=1),
        dict(id="kid2",at=[0.8,-2.6],enter=[7,-1],pose="excited",prop="money",then=["dance","five"],face=-1)],
  card=dict(big="5 CENTS",sub="TWO STICKS, TWO KIDS",at="five",color="mint"),
  say="Later came a twin stick version, so two kids could share one for five cents."),
 dict(part="payoff",loc=PORCH,cam=C("mid",["frank","kid1"],10,"in",focus="frank",dist=5),
  cams=[["forgot",C("close","frank",-10,"in",focus="frank")]],
  cast=[dict(id="frank",at=[-0.6,-0.6],pose="present",prop="popsicle",then=["proud","forgot","laugh","outside"],face=1),
        dict(id="kid1",at=[0.9,-0.6],enter=[7,0],pose="excited",prop="popsicle:twin",then=["cheer","forgot"],face=-1)],
  card=dict(big="MILLIONS",sub="EATEN EVERY YEAR",at="hundreds",color="lemon"),
  say="Today, Popsicles are eaten by the hundreds of millions every year. All because a kid forgot his drink outside."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=PORCH,cam=C("mid",["frank","kid1"],0,"out"),
  cast=[dict(id="frank",at=[-0.6,-0.6],pose="wave",prop="popsicle",face=1),dict(id="kid1",at=[0.9,-0.6],pose="wave",prop="popsicle:twin",face=-1)],say="")
]
story={"style":"cine","slug":"popsicle_kid_accident","length":"medium",
 "highlight":["eleven-year-old","Popsicle","accident","forgot","freezing","frozen","Delicious","Epsicles","Pop's 'sicle","five cents","hundreds of millions"],
 "caps":[["eleven-year-old","11-year-old"],["nineteen oh five","1905"],["nineteen twenty-three","1923"],["five cents","5 cents"]],
 "cast":{"frank":{"preset":"student1","shirt":"#2fd6a3","hairStyle":"spiky","hair":"#6b4630"},
  "fan":{"preset":"tourist2","shirt":"#ff8a3d"},
  "kid1":{"preset":"student2","shirt":"#ff4f7b"},"kid2":{"preset":"student1","shirt":"#6b4de6","hairStyle":"curly","hair":"#2a1a10"}},
 "beats":beats}
os.makedirs('/home/claude/jobs/2027-01-26-1',exist_ok=True)
json.dump(story,open('/home/claude/jobs/2027-01-26-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
