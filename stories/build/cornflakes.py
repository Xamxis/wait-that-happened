import json,os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
KIT={"type":"diner","sign":"HEALTH KITCHEN","props":[{"type":"stove","at":[1.6,-3.6]},{"type":"kitchenTable","at":[0.2,-3.4]},{"type":"grandClock","at":[-2.0,-3.8]}]}
SAN={"type":"town","sign":"HEALTH CENTER","golden":True,"props":[{"type":"bicycle","at":[2.2,-1.2],"ry":0.4}]}
HALL={"type":"diner","sign":"HEALTH CENTER","props":[{"type":"cerealBox","at":[1.4,-4.2],"y":1.13,"col":"#ffd23f"}]}
OFF={"type":"startup","sign":"KELLOGG","board":["NO SUGAR!","- JOHN"]}
COURT={"type":"courtroom"}
SHOP={"type":"supermarket","sign":"CEREAL","props":[{"type":"cerealBox","at":[1.9,-3.4],"s":1.6,"col":"#ff8a3d"},{"type":"cerealBox","at":[-1.9,-3.4],"s":1.6,"col":"#2fd6a3"}]}
beats=[
 dict(part="hook",loc=KIT,cam=C("mid","will",20,"in",focus="will",dist=4.2),
  cams=[["forgot",C("close","will",-10,"push",focus="will")]],
  cast=[dict(id="will",at=[-0.2,-2.0],pose="present",prop="cereal:#ffd23f",then=["shock","forgot","facepalm","wheat"],face=1)],
  card=dict(big="OOPS!",sub="A FORGOTTEN POT OF WHEAT",at=0,color="lemon"),
  say="Corn Flakes exist because someone forgot a pot of wheat."),
 dict(part="setup",loc=SAN,cam=C("wide",["john","will"],15,"truckL",focus="john",dist=6.8),
  cams=[["healthy",C("mid",["john","will"],-10,"in",focus="john")]],
  cast=[dict(id="john",at=[-0.7,-0.6],enter=[-7,0],pose="proud",prop="book",then=["point","plain"],face=1),
        dict(id="will",at=[0.8,-0.6],enter=[7,0],pose="wave",prop="paper",then=["count","healthy"],face=-1)],
  card=dict(big="1894",sub="THE KELLOGG BROTHERS",at="Eighteen",color="mint"),
  say="Eighteen ninety-four, Michigan. Brothers John and Will Kellogg run a big health center, with very plain, healthy food."),
 dict(part="esc1",level=1,loc=KIT,cam=C("mid","will",15,"in",focus="will",dist=4.6),
  cams=[["Way",C("close","will",-10,"in",focus="will")]],
  cast=[dict(id="will",at=[-0.4,-2.0],enter=[-7,-1],run=True,pose="present",prop="pietin",then=["shock","standing","facepalm","Way"],face=1)],
  card=dict(big="WAY TOO LONG",sub="COOKED WHEAT LEFT STANDING",at="left",color="#ff8a3d"),
  say="One day, a batch of cooked wheat is left standing too long. Way too long!"),
 dict(part="esc2",level=2,loc=KIT,cam=C("mid",["will","john"],10,"in",focus="will",dist=4.8),
  cams=[["flakes",C("close","will",-10,"in",focus="will")],["Crunchy",C("mid",["john","will"],10,"in",focus="john")]],
  cast=[dict(id="will",at=[-0.7,-2.0],pose="slam",prop="pietin",then=["shock","flakes","present","toast"],face=1),
        dict(id="john",at=[0.8,-2.0],pose="confused",prop="ricebowl",then=["excited","Crunchy"],face=-1)],
  card=dict(big="FLAKES!",sub="TOASTED AND CRUNCHY",at="flakes",color="mint"),
  say="They roll it out anyway, and it breaks into thin flakes. They toast them. Crunchy!"),
 dict(part="esc2",level=2,loc=HALL,cam=C("mid",["guest","will"],10,"push",focus="guest",dist=5),
  cams=[["tastier",C("close","guest",-10,"in",focus="guest")]],
  cast=[dict(id="will",at=[0.8,-1.9],pose="present",prop="cereal:#ffd23f",then=["proud","corn"],face=-1),
        dict(id="guest",at=[-0.7,-1.8],enter=[-7,-1],pose="excited",prop="ricebowl",then=["cheer","tastier"],face=1)],
  card=dict(big="CORN!",sub="EVEN TASTIER",at="corn",color="lemon"),
  say="Later they try the trick with corn. Even tastier!"),
 dict(part="mock",level=2,loc=OFF,cam=C("mid",["john","will"],10,"in",focus="john",dist=4.8),
  cams=[["furious",C("close","john",-15,"in",focus="john")]],
  cast=[dict(id="will",at=[0.7,-1.4],pose="present",prop="cereal:#ffd23f",then=["wink","sugar","shock","furious"],face=-1),
        dict(id="john",at=[-0.8,-1.4],pose="think",prop="book",then=["angry","furious","slam","terrible"],face=1)],
  card=dict(big="SUGAR?!",sub="JOHN WAS FURIOUS",at="sugar",color="berry"),
  say="Then Will adds sugar. John is furious! He thinks sugar is terrible for you."),
 dict(part="esc3",level=3,loc=COURT,cam=C("wide",["john","will"],10,"push",focus="will",dist=6.5),
  cams=[["name",C("mid",["john","will"],-10,"in",focus="john")],["court",C("mid",["judge"],10,"in",focus="judge")]],
  cast=[dict(id="will",at=[0.8,-1.0],enter=[7,0],pose="pitch",prop="cereal:#ffd23f",then=["angry","name","point","court"],face=-1),
        dict(id="john",at=[-0.8,-1.0],enter=[-7,0],pose="angry",prop="contract",then=["slam","name","angry","court"],face=1),
        dict(id="judge",at=[0.0,-3.4],pose="think",prop="paper",then=["shock","court"],face=1)],
  card=dict(big="IN COURT",sub="FIGHTING OVER THEIR OWN NAME",at="court",color="#ff8a3d"),
  say="And then it got worse. Will starts his own cereal company, and the brothers fight over their own last name, all the way to court."),
 dict(part="payoff",loc=SHOP,cam=C("mid",["will","john"],10,"in",focus="will",dist=5),
  cams=[["John",C("close","john",-10,"in",focus="john")]],
  cast=[dict(id="will",at=[-0.8,-2.6],pose="cheer",prop="cereal:#ffd23f",then=["present","box","proud","John"],face=1),
        dict(id="john",at=[0.8,-2.6],enter=[7,-1],pose="shock",prop="book",then=["cry","never"],face=-1)],
  card=dict(big="WILL WON",sub="HIS NAME IS ON THE BOX",at="won",color="lemon"),
  say="Will won. That's why his name is on the box today. And John? He was banned from putting his name on cereal."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=SHOP,cam=C("mid",["will","john"],0,"out"),
  cast=[dict(id="will",at=[-0.8,-2.6],pose="wave",prop="cereal:#ffd23f",face=1),dict(id="john",at=[0.8,-2.6],pose="facepalm",prop="book",face=-1)],say="")
]
story={"style":"cine","slug":"corn_flakes_forgotten_wheat","length":"medium",
 "highlight":["Corn Flakes","forgot","wheat","Kellogg","too long","flakes","Crunchy","corn","sugar","furious","court","won","banned"],
 "caps":[["Eighteen ninety-four","1894"]],
 "cast":{"john":{"preset":"doctor1","beard":True,"hair":"#e8e2d0","glasses":True},
  "will":{"preset":"ceo1","beard":False,"mustache":True,"hair":"#6b4630","jacket":"#2a5a8a","tie":"#ffd23f"},
  "guest":{"preset":"tourist1","shirt":"#ff8a3d"},"judge":{"preset":"judge1"}},
 "beats":beats}
os.makedirs('/home/claude/jobs/2027-02-01-1',exist_ok=True)
json.dump(story,open('/home/claude/jobs/2027-02-01-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
