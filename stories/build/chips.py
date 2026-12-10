import json,os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
HALL={"type":"diner","sign":"MOON'S LAKE HOUSE","props":[{"type":"potatoes","at":[1.4,-4.2],"y":1.13}]}
KIT={"type":"diner","sign":"MOON'S LAKE HOUSE","props":[{"type":"stove","at":[1.6,-3.6]},{"type":"kitchenTable","at":[0.2,-3.4]},{"type":"potatoes","at":[0.2,-3.4],"y":0.77}]}
LAKE={"type":"park","props":[{"type":"pond","at":[2.5,-5]},{"type":"boat","at":[-3,-7],"s":0.8}]}
TOWN={"type":"town","sign":"SARATOGA CHIPS","golden":True}
CRUM={"type":"diner","sign":"CRUM'S PLACE","props":[{"type":"kitchenTable","at":[1.6,-3.2]}]}
SHOP={"type":"supermarket","sign":"CHIPS","props":[{"type":"cardboardBox","at":[1.9,-3.4]}]}
beats=[
 dict(part="hook",loc=HALL,cam=C("mid","george",20,"in",focus="george",dist=4.2),
  cams=[["annoy",C("close","george",-10,"push",focus="george")]],
  cast=[dict(id="george",at=[-0.2,-2.0],pose="present",prop="chips",then=["smug","annoy","wink","customer"],face=1)],
  card=dict(big="REVENGE SNACK",sub="FOR A PICKY GUEST",at=0,color="lemon"),
  say="Potato chips were invented to annoy a picky customer."),
 dict(part="setup",loc=LAKE,cam=C("wide","george",15,"truckL",focus="george",dist=6.5),
  cams=[["Crum",C("mid","george",-10,"in",focus="george")]],
  cast=[dict(id="george",at=[0.0,-0.4],enter=[-7,0],pose="wave",prop="potato:plain",then=["proud","Crum","present","Moon's"],face=1)],
  card=dict(big="1853",sub="SARATOGA SPRINGS, NEW YORK",at="eighteen",color="mint"),
  say="At least, that's the famous story. Eighteen fifty-three, Saratoga Springs, New York. Chef George Crum cooks at Moon's Lake House."),
 dict(part="mock",level=1,loc=HALL,cam=C("mid",["rich","waiter"],10,"in",focus="rich",dist=4.8),
  cams=[["Again",C("close","rich",-15,"in",focus="rich")]],
  cast=[dict(id="rich",at=[-0.7,-1.8],pose="angry",prop="burger",then=["slam","thick","laugh","Again","angry","Too"],face=1),
        dict(id="waiter",at=[0.8,-1.9],enter=[7,-1],run=True,pose="nervous",then=["shock","Again","run","Too"],face=-1)],
  card=dict(big="TOO THICK!",sub="SENT BACK TO THE KITCHEN",at="thick",color="berry"),
  say="A rich guest sends his fried potatoes back. Too thick! Again! Too thick!"),
 dict(part="esc1",level=1,loc=KIT,cam=C("mid","george",15,"in",focus="george",dist=4.4),
  cams=[["paper",C("close","george",-10,"in",focus="george")],["salts",C("mid","george",10,"in",focus="george")]],
  cast=[dict(id="george",at=[-0.4,-2.0],pose="angry",prop="potato:plain",then=["slam","slices","present","paper","count","salts"],face=1)],
  card=dict(big="PAPER THIN",sub="FRIED ROCK HARD",at="paper",color="#ff8a3d"),
  say="George gets annoyed. He slices the potatoes paper thin, fries them rock hard, and salts them."),
 dict(part="esc2",level=2,loc=HALL,cam=C("mid",["rich","george"],10,"in",focus="rich",dist=4.8),
  cams=[["loves",C("close","rich",-10,"in",focus="rich")]],
  cast=[dict(id="george",at=[0.8,-1.9],enter=[7,-1],pose="smug",prop="chips:one",then=["shock","loves"],face=-1),
        dict(id="rich",at=[-0.7,-1.8],pose="confused",prop="chips",then=["excited","crunches","cheer","loves"],face=1)],
  card=dict(big="CRUNCH!",sub="HE LOVES THEM",at="loves",color="mint"),
  say="Take that! But the guest crunches one... and loves it!"),
 dict(part="esc3",level=3,loc=TOWN,cam=C("mid",["fan","fan2"],10,"push",focus="fan",dist=5),
  cams=[["Saratoga",C("mid",["fan2","fan"],-10,"orbitL",focus="fan2")]],
  cast=[dict(id="fan",at=[-0.9,-0.6],enter=[-7,0],run=True,pose="excited",prop="chips",then=["dance","Saratoga"],face=1),
        dict(id="fan2",at=[0.6,-0.6],enter=[7,0],run=True,pose="cheer",prop="chips:#2fd6a3",then=["present","Saratoga"],face=-1)],
  card=dict(big="SARATOGA CHIPS",sub="EVERYONE WANTS THEM",at="Saratoga",color="lemon"),
  say="And then it got wild. Soon everyone wanted them. People called them Saratoga Chips."),
 dict(part="esc3",level=3,loc=CRUM,cam=C("mid",["george","fan"],10,"in",focus="george",dist=5),
  cams=[["every",C("close","george",-10,"push",focus="george")]],
  cast=[dict(id="george",at=[-0.6,-2.0],pose="proud",prop="chips",then=["present","basket","wave","every"],face=1),
        dict(id="fan",at=[0.9,-2.0],enter=[7,-1],pose="excited",prop="chips:one",then=["cheer","table"],face=-1)],
  card=dict(big="1860",sub="HIS OWN RESTAURANT",at="restaurant",color="mint"),
  say="George opened his own restaurant, with a basket of chips on every table."),
 dict(part="yousee",loc=KIT,cam=C("mid",["prof","george"],10,"in",focus="prof",dist=5),
  cams=[["famous",C("close","george",-10,"in",focus="george")]],
  cast=[dict(id="prof",at=[0.8,-2.0],pose="point",prop="book",then=["think","earlier"],face=-1),
        dict(id="george",at=[-0.6,-2.0],pose="shrug",prop="chips",then=["proud","famous"],face=1)],
  card=dict(big="NOT THE FIRST",sub="BUT HE MADE THEM FAMOUS",at="famous",color="#ff8a3d"),
  say="You see, other cooks fried thin potatoes earlier. But George made them famous."),
 dict(part="payoff",loc=SHOP,cam=C("mid",["kid","rich"],10,"in",focus="kid",dist=5),
  cams=[["picky",C("close","rich",-10,"in",focus="rich")]],
  cast=[dict(id="kid",at=[-0.8,-2.6],pose="present",prop="chips",then=["cheer","snacks"],face=1),
        dict(id="rich",at=[0.8,-2.6],pose="smug",prop="chips:one",then=["facepalm","picky"],face=-1)],
  card=dict(big="PICKY EATER",sub="= WORLD FAMOUS SNACK",at="picky",color="lemon"),
  say="Today, chips are one of the most loved snacks on Earth. All thanks to one picky eater."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=SHOP,cam=C("mid",["kid","rich"],0,"out"),
  cast=[dict(id="kid",at=[-0.7,-2.6],pose="wave",prop="chips",face=1),dict(id="rich",at=[0.8,-2.6],pose="cry",prop="chips:one",face=-1)],say="")
]
story={"style":"cine","slug":"potato_chips_picky_customer","length":"medium",
 "highlight":["Potato chips","annoy","picky","George Crum","Too thick","paper thin","rock hard","loves","Saratoga Chips","every table","famous"],
 "caps":[["Eighteen fifty-three","1853"]],
 "cast":{"george":{"preset":"chef1","skin":"#8a5a3a","hair":"#1d1433","hairStyle":"curly"},
  "rich":{"preset":"banker1","hat":{"type":"top","color":"#1d1433"},"mustache":True},
  "waiter":{"preset":"waiter2"},"fan":{"preset":"tourist1","shirt":"#ff4f7b"},"fan2":{"preset":"grandma1"},
  "prof":{"preset":"teacher1"},"kid":{"preset":"student1","shirt":"#ffd23f"}},
 "beats":beats}
os.makedirs('/home/claude/jobs/2027-01-29-1',exist_ok=True)
json.dump(story,open('/home/claude/jobs/2027-01-29-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
