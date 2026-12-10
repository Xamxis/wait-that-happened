import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
FAIR={"type":"park","golden":True,"props":[{"type":"ferrisWheel","at":[2,-26],"r":11,"mark":"wheel"},{"type":"balloons","at":[-3,-4]},{"type":"foodCart","at":[4.5,-3.5]}]}
PARIS={"type":"park","props":[{"type":"eiffel","at":[0,-28],"h":34,"mark":"tower"}]}
MEET={"type":"startup","sign":"WORLD'S FAIR","board":["BEAT","EIFFEL?"]}
LAB={"type":"lab","board":["SAFE?","YES!"]}
beats=[
 dict(part="hook",loc=FAIR,cam=C("mid","george",20,"in",focus="george",dist=6.5,h=1.6,lookH=2.8),
  cams=[["everywhere",C("mid","george",-10,"push",focus="george")]],
  cast=[dict(id="george",at=[-0.4,-0.8],pose="present",prop="paper",then=["point","crazy","proud","everywhere"],face=1)],
  card=dict(big="CRAZY?!",sub="",at=0,color="lemon"),
  say="This giant wheel was called crazy. Now it's everywhere."),
 dict(part="setup",loc=PARIS,cam=C("full",["boss"],-30,"push",focus="boss",dist=8,h=1.5,lookH=3),
  cams=[["beat",C("mid","boss",-15,"in",focus="boss")]],
  cast=[dict(id="boss",at=[0,-1.0],enter=[-7,0],pose="angry",then=["point","Eiffel","slam","beat"],face=1)],
  card=dict(big="1893",sub="BEAT THE EIFFEL TOWER!",at="beat",color="mint"),
  caps=[["eighteen ninety-three","1893"]],
  say="In eighteen ninety-three, Chicago wanted something huge for its World's Fair, to beat the Eiffel Tower in Paris."),
 dict(part="mock",loc=MEET,cam=C("mid",["george","boss"],10,"in",focus="george",dist=5),
  cams=[["crackpot",C("mid",["boss","george"],-15,"orbitR",focus="boss")],["doubted",C("close","boss",10,"in",focus="boss")]],
  cast=[dict(id="george",at=[-0.8,-1.4],enter=[-7,0],pose="present",prop="paper",then=["pitch","wheel","nervous","crackpot"],face=1),
        dict(id="boss",at=[0.8,-1.4],pose="cross",then=["laugh","crackpot","smug","doubted"],face=-1)],
  card=dict(big="CRACKPOT!",sub="IT WILL NEVER WORK",at="crackpot",color="berry"),
  say="Engineer George Ferris drew a giant spinning wheel. The fair's bosses thought he was a crackpot, and doubted it could ever work."),
 dict(part="esc1",level=1,loc=LAB,cam=C("mid",["george","eng"],10,"in",focus="george",dist=5),
  cams=[["engineers",C("mid",["eng","george"],-15,"orbitL",focus="eng")]],
  cast=[dict(id="george",at=[-0.7,-1.4],pose="count",prop="money",then=["write","tests"],face=1),
        dict(id="eng",at=[0.8,-1.4],enter=[7,0],pose="present",prop="contract",then=["thumbs","engineers"],face=-1)],
  card=dict(big="SAFE!",sub="HE PAID FOR THE TESTS",at="safety",color="mint"),
  say="So Ferris paid for safety tests himself, and came back with top engineers on his side."),
 dict(part="esc2",level=2,loc=FAIR,cam=C("wide","wheel",35,"rise",dist=46,lookH=12),
  cams=[["thirty-six",C("full",["george","boss"],15,"in",focus="george",dist=7,lookH=2)]],
  cast=[dict(id="george",at=[-0.8,-0.8],pose="proud",then=["present","thirty-six"],prop="paper",face=1),
        dict(id="boss",at=[0.8,-0.8],pose="shock",then=["surprised","sixty"],face=-1)],
  card=dict(big="264 FEET TALL",sub="36 CARS, 60 PEOPLE EACH",at="two",color="lemon"),
  say="Here's the crazy part: his wheel was two hundred sixty-four feet tall, with thirty-six cars for sixty people each."),
 dict(part="esc3",level=3,loc=FAIR,cam=C("mid",["kid","fan"],10,"in",focus="kid",dist=5),
  cams=[["million",C("low","wheel",15,"rise",dist=30,lookH=12)]],
  cast=[dict(id="kid",at=[-0.8,-0.6],enter=[-7,0],run=True,pose="cheer",prop="popcorn",then=["excited","once"],face=1),
        dict(id="fan",at=[0.8,-0.6],enter=[7,0],pose="dance",prop="money",then=["cheer","million"],face=-1)],
  card=dict(big="1.4 MILLION",sub="RIDERS IN ONE SUMMER",at="million",color="lemon"),
  say="Over two thousand people could ride at once, and more than one point four million people did."),
 dict(part="payoff",loc=FAIR,cam=C("mid",["george","boss"],10,"in",focus="george",dist=5),
  cams=[["named",C("mid",["boss","george"],-15,"orbitL",focus="boss")],["Ferris",C("close","boss",10,"in",focus="boss")]],
  cast=[dict(id="george",at=[-0.8,-0.8],pose="wave",prop="paper",then=["proud","named","smug","Ferris"],face=1),
        dict(id="boss",at=[0.8,-0.8],pose="nervous",then=["facepalm","crackpot","cry","Ferris"],face=-1)],
  card=dict(big="FERRIS WHEEL",sub="NAMED AFTER THE CRACKPOT",at="Ferris",color="lemon"),
  say="Today giant wheels spin all over the world, and every one is named after the crackpot: the Ferris wheel."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=FAIR,cam=C("full",["george","boss"],0,"out",dist=7),
  cast=[dict(id="george",at=[-0.8,-0.8],pose="wave",prop="paper",face=1),dict(id="boss",at=[0.8,-0.8],pose="facepalm",face=-1)],say="")
]
caps=[]
for b in beats: caps+=b.pop('caps',[])
story={"style":"cine","slug":"ferris_wheel_crackpot","length":"medium",
 "highlight":["giant wheel","crazy","Eiffel Tower","crackpot","safety tests","two hundred sixty-four feet","thirty-six cars","one point four million","Ferris wheel"],
 "caps":caps+[["two hundred sixty-four feet","264 FEET"],["thirty-six cars","36 CARS"],["sixty people","60 PEOPLE"],["two thousand","2,000"],["one point four million","1.4 MILLION"]],
 "cast":{"george":{"preset":"inventor2","jacket":"#2f6fd8","hat":{"type":"top","color":"#3a3356"}},
  "boss":{"preset":"investor1","bowtie":"#ff4f7b"},"eng":{"preset":"builder2"},
  "kid":{"preset":"student1","shirt":"#ffd23f"},"fan":{"preset":"tourist2"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2027-01-22-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
