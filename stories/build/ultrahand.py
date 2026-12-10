import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
CARDS={"type":"factory","text":"NINTENDO PLAYING CARDS","props":[{"type":"workbench","at":[1.6,-3.4]},{"type":"toolbox","at":[1.5,-3.4],"y":0.9}]}
SHOP={"type":"factory","text":"MACHINE SHOP","props":[{"type":"workbench","at":[-1.4,-3.4]},{"type":"gear","at":[1.8,-3.6]}]}
OFF={"type":"startup","sign":"PRESIDENT","board":["SALES","DOWN"]}
STORE={"type":"supermarket","sign":"TOYS","props":[{"type":"giftBox","at":[-1.9,-3.4]},{"type":"cardboardBox","at":[2.0,-3.4]}]}
HOME={"type":"living","tv":False,"night":False}
beats=[
 dict(part="hook",loc=SHOP,cam=C("mid","gun",20,"in",focus="gun",dist=4.2),
  cams=[["caught",C("mid",["gun","boss"],-10,"push",focus="boss")]],
  cast=[dict(id="gun",at=[-0.3,-2.4],pose="present",prop="grabber",then=["scared","caught"],face=1),
        dict(id="boss",at=[1.1,-2.4],enter=[7,-1],enterAt="worker",pose="suspicious",then=["angry","caught"],face=-1)],
  card=dict(big="CAUGHT!",sub="",at=0,color="berry"),
  say="A Nintendo worker got caught with a homemade toy at work."),
 dict(part="setup",loc=CARDS,cam=C("wide","gun",15,"truckL",focus="gun",dist=6.5),
  cams=[["Nintendo",C("mid","gun",-10,"in",focus="gun")]],
  cast=[dict(id="gun",at=[0.0,-2.2],enter=[-7,-1],pose="type",prop="notes:#ff4f7b",then=["point","machines","present","cards"],face=1)],
  card=dict(big="1965",sub="NINTENDO MADE PLAYING CARDS",at="nineteen",color="mint"),
  say="In nineteen sixty-five, Gunpei Yokoi was hired to keep the machines running at Nintendo, which back then mostly made playing cards."),
 dict(part="setup",loc=SHOP,cam=C("mid","gun",15,"in",focus="gun",dist=4.6),
  cams=[["stretched",C("close","gun",-10,"in",focus="gun")]],
  cast=[dict(id="gun",at=[-0.2,-2.4],pose="think",prop="grabber",then=["excited","stretched","laugh","fun"],face=1)],
  card=dict(big="STRETCHY ARM",sub="BUILT JUST FOR FUN",at="grabbing",color="lemon"),
  say="But in his spare time, he built a grabbing arm that stretched way out, just for fun."),
 dict(part="mock",level=1,loc=OFF,cam=C("mid",["boss","gun"],10,"in",focus="boss"),
  cams=[["trouble",C("close","gun",-10,"in",focus="gun")]],
  cast=[dict(id="boss",at=[-0.8,-1.8],pose="cross",then=["angry","found","point","trouble"],face=1),
        dict(id="gun",at=[0.8,-1.8],enter=[7,-1],pose="nervous",prop="grabber",then=["scared","trouble"],face=-1)],
  card=dict(big="UH-OH",sub="CALLED TO THE BOSS",at="president",color="berry"),
  say="Then the company president, Hiroshi Yamauchi, found out. Yokoi was sure he was in big trouble."),
 dict(part="esc1",level=2,loc=OFF,cam=C("mid",["boss","gun"],-10,"in",focus="boss"),
  cams=[["game",C("mid",["gun","boss"],15,"orbitR",focus="gun")]],
  cast=[dict(id="boss",at=[-0.8,-1.8],pose="point",prop="ball",then=["laugh","game"],face=1),
        dict(id="gun",at=[0.8,-1.8],pose="shock",prop="grabber",then=["excited","game","cheer","toy"],face=-1)],
  card=dict(big="MAKE IT A GAME!",sub="",at="Make",color="lemon"),
  say="Instead, the boss said: make it a game! Turn it into a toy!"),
 dict(part="esc2",level=3,loc=STORE,cam=C("wide",["kid","gun"],10,"push",focus="kid",dist=6.5),
  cams=[["million",C("mid",["kid","gun","kid2"],-10,"in",focus="kid")]],
  cast=[dict(id="kid",at=[-1.2,-2.6],enter=[-7,-1],run=True,pose="excited",prop="grabber:#2fd6a3",then=["cheer","million"],face=1),
        dict(id="gun",at=[0.2,-2.6],pose="count",prop="money",then=["dance","million"],face=-1),
        dict(id="kid2",at=[1.5,-2.6],enter=[7,-1],enterAt="Hand",pose="present",prop="grabber",then=["cheer","million"],face=-1)],
  card=dict(big="1 MILLION+",sub="ULTRA HANDS SOLD",at="million",color="lemon"),fx="shake",
  say="He called it the Ultra Hand. Kids everywhere wanted one, and it sold more than a million!"),
 dict(part="payoff",loc=HOME,cam=C("mid",["gun","boss"],-20,"in",focus="gun",dist=5),
  cams=[["Not",C("close","boss",-25,"in",focus="boss")]],
  cast=[dict(id="gun",at=[-1.0,-3.4],pose="present",prop="handheld",then=["proud","Boy","wink","work"],face=1),
        dict(id="boss",at=[0.4,-3.6],enter=[5,-2],pose="surprised",prop="grabber",then=["laugh","work"],face=-1)],
  card=dict(big="GAME BOY",sub="INVENTED BY YOKOI",at="Game",until="Not",color="mint"),
  say="And Yokoi? He later invented the famous Game Boy. Not bad for a guy who got caught playing at work."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=HOME,cam=C("mid",["gun","boss"],-20,"out"),
  cast=[dict(id="gun",at=[-1.0,-3.4],pose="wave",prop="handheld",face=1),dict(id="boss",at=[0.4,-3.6],pose="wave",prop="grabber",face=-1)],say="")
]
story={"style":"cine","slug":"nintendo_ultra_hand","length":"medium",
 "highlight":["Nintendo","caught","toy","playing card","spare time","grabbing arm","trouble","game","Ultra Hand","million","Game Boy"],
 "caps":[["nineteen sixty-five","1965"],["more than a million","1 MILLION+"]],
 "cast":{"gun":{"preset":"mechanic1","hair":"#1d1433","hairStyle":"slick","glasses":True},
  "boss":{"preset":"ceo1","jacket":"#3a3356","tie":"#ff4f7b","glasses":True,"beard":False,"hairStyle":"swoop","hair":"#1d1433"},
  "kid":{"preset":"student2"},"kid2":{"preset":"tourist2"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2026-12-18-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
