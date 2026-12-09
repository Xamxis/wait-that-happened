import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
DOGB=lambda at,**k: dict({"type":"dog","at":at,"mark":"dog","burrs":True},**k)
ALPS={"type":"park","props":[DOGB([0.75,-2.4],ry=3.14,s=1.2),{"type":"mountain","at":[-6,-30],"s":3},{"type":"mountain","at":[8,-34],"s":3.5},{"type":"log","at":[-2.5,-4]}]}
HOME={"type":"living","tv":False,"night":False,"props":[DOGB([0.2,-2.6],y=0.4,ry=2.6,sit=True,s=1.1)]}
LAB={"type":"lab","board":["HOOKS!","x 1000s"],"props":[{"type":"microscope","at":[-3.7,-1.8],"y":1.01,"s":2.6,"mark":"scope"}]}
MILL={"type":"factory","text":"LYON WEAVING"}
PAT={"type":"hq","sign":"PATENT OFFICE"}
SPACE={"type":"launchpad"}
SHOP={"type":"supermarket","sign":"SHOES","props":[DOGB([0.7,-3.0],ry=2.8,sit=True,burrs=False,s=1.2)]}
beats=[
 dict(part="hook",loc=ALPS,cam=C("mid",["george","dog"],15,"in",focus="george",dist=4.6),
  cams=[["dog",C("mid",["dog","george"],-10,"push",focus="dog")]],
  cast=[dict(id="george",at=[-0.6,-2.4],pose="present",prop="burr",then=["shock","burrs","point","dog"],face=1)],
  card=dict(big="COPIED?!",sub="FROM A DOG'S FUR",at=0,color="lemon"),
  say="Velcro was copied from the prickly burrs on a dog."),
 dict(part="setup",loc=ALPS,cam=C("wide",["george","dog"],25,"truckL",focus="george",dist=7),
  cams=[["Alps",C("mid",["george","dog"],5,"orbitR",focus="george")]],
  cast=[dict(id="george",at=[-0.6,-2.4],enter=[-7,-1],pose="wave",then=["proud","Alps"],face=1)],
  card=dict(big="1941",sub="HIKING IN THE ALPS",at="nineteen",color="mint"),
  say="In nineteen forty-one, Swiss engineer George de Mestral went hiking in the Alps with his dog."),
 dict(part="setup",loc=HOME,cam=C("mid",["george","dog"],-20,"in",focus="george",dist=4.8),
  cams=[["burrs",C("close","george",-15,"in",focus="george")]],
  cast=[dict(id="george",at=[-0.7,-3.3],enter=[-5,-2],pose="disgust",prop="burr",then=["angry","burrs","nervous","stuck"],face=1)],
  card=dict(big="BURRS!",sub="STUCK EVERYWHERE",at="burrs",color="#ff8a3d"),
  say="Back home, he and the dog were covered in burrs that just stuck and stuck."),
 dict(part="esc1",level=1,loc=LAB,cam=C("full",["george","scope"],10,"in",focus="george",dist=6),
  cams=[["hooks",C("mid",["george","scope"],0,"in",focus="george",dist=5)]],
  cast=[dict(id="george",at=[-4.4,-0.9],pose="think",prop="burr",then=["surprised","microscope","excited","hooks"],face=1)],
  card=dict(big="TINY HOOKS",sub="THOUSANDS OF THEM",at="hooks",color="lemon"),
  say="Under a microscope, he saw why: thousands of tiny hooks!"),
 dict(part="mock",loc=MILL,cam=C("mid",["george","weaver"],10,"in",focus="george"),
  cams=[["laughed",C("full",["weaver","weaver2","george"],-10,"orbitL",focus="weaver",dist=6)]],
  cast=[dict(id="george",at=[-0.9,-2.8],enter=[-7,-1],pose="pitch",prop="burr:strip",then=["nervous","laughed"],face=1),
        dict(id="weaver",at=[0.5,-2.8],pose="cross",then=["laugh","laughed","point","seriously"],face=-1),
        dict(id="weaver2",at=[1.6,-3.2],pose="smug",then=["laugh","laughed"],face=-1)],
  card=dict(big="HA HA HA",sub="NOBODY TOOK IT SERIOUSLY",at="laughed",color="berry"),
  say="He wanted a fastener made of hooks and loops. Few people took him seriously. Some laughed."),
 dict(part="esc2",level=2,loc=MILL,cam=C("mid",["george","helper"],-10,"in",focus="helper"),
  cams=[["wore",C("close","george",10,"in",focus="george")]],
  cast=[dict(id="helper",at=[0.8,-2.8],enter=[7,-1],pose="thumbs",prop="burr:strip",then=["shrug","wore"],face=-1),
        dict(id="george",at=[-0.8,-2.8],pose="excited",then=["cry","wore"],face=1)],
  card=dict(big="ONE WEAVER",sub="IN LYON, FRANCE",at="one",until="cotton",color="mint"),
  say="Only one weaver in Lyon, France, believed in it. But his cotton strips wore out fast."),
 dict(part="esc3",level=3,loc=PAT,cam=C("wide",["george"],15,"push",focus="george",dist=6),
  cams=[["patent",C("mid","george",-10,"in",focus="george")]],
  cast=[dict(id="george",at=[0.0,-1.6],enter=[-7,0],pose="type",prop="burr:strip",then=["determined","nylon","present","nineteen","cheer","patent"],face=1)],
  card=dict(big="1955",sub="PATENT!",at="nineteen",color="lemon"),
  say="So he switched to nylon. It took about ten years, but in nineteen fifty-five, he got his patent."),
 dict(part="yousee",loc=SHOP,cam=C("mid",["george","dog"],10,"in",focus="george",dist=4.8),
  cams=[["hook",C("close","george",-10,"in",focus="george")]],
  cast=[dict(id="george",at=[-0.4,-3.0],pose="present",prop="burr:strip",then=["point","velvet","wink","hook"],face=1)],
  card=dict(big="VEL + CRO",sub="VELVET + HOOK (FRENCH)",at="velvet",color="#ff8a3d"),
  say="You see, the name Velcro comes from the French words for velvet and hook."),
 dict(part="payoff",loc=SPACE,cam=C("wide",["astro","george"],10,"push",focus="astro",dist=7),
  cams=[["astronauts",C("mid",["astro","weaver"],-10,"in",focus="astro")],["dog",C("mid",["weaver"],10,"in",focus="weaver")]],
  cast=[dict(id="astro",at=[-0.9,-2.0],enter=[-7,-1],pose="present",prop="burr:strip",then=["cheer","astronauts"],face=1),
        dict(id="george",at=[0.5,-2.2],pose="count",prop="money",then=["proud","astronauts"],face=-1),
        dict(id="weaver",at=[1.9,-2.6],enter=[7,-1],enterAt="astronauts",pose="shock",then=["fall","dog"],face=-1)],
  card=dict(big="60 MILLION",sub="YARDS A YEAR",at="sixty",until="astronauts",color="lemon"),
  say="Soon his company sold sixty million yards a year. Even astronauts used it. All thanks to one messy dog."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=SPACE,cam=C("mid",["astro","george","weaver"],0,"out"),
  cast=[dict(id="astro",at=[-0.9,-2.0],pose="wave",prop="burr:strip",face=1),dict(id="george",at=[0.5,-2.2],pose="wave",prop="burr",face=-1),dict(id="weaver",at=[1.9,-2.6],pose="facepalm",face=-1)],say="")
]
story={"style":"cine","slug":"velcro_dog_burrs","length":"medium",
 "highlight":["Velcro","burrs","dog","Alps","microscope","hooks","laughed","nylon","patent","velvet","astronauts","sixty million"],
 "caps":[["nineteen forty-one","1941"],["nineteen fifty-five","1955"],["sixty million yards","60 MILLION YARDS"],["ten years","10 years"]],
 "cast":{"george":{"preset":"explorer1","hairStyle":"slick","hair":"#3a2a20","mustache":True},
  "weaver":{"preset":"artist2","shirt":"#ff4f7b"},"weaver2":{"preset":"builder2"},
  "helper":{"preset":"artist1","outfit":"apron","shirt":"#ffd23f"},
  "astro":{"preset":"astronaut1"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2026-12-12-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
