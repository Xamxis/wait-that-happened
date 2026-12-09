import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
HARB={"type":"harbour"}
YARD={"type":"factory","text":"SHIPYARD","props":[{"type":"workbench","at":[1.4,-3.6]},{"type":"toolbox","at":[1.2,-3.6],"y":0.9}]}
HOME={"type":"living","tv":False,"night":True,"props":[{"type":"bookStack","at":[0.3,-2.6],"y":0.4}]}
STORE={"type":"supermarket","sign":"TOYS","props":[{"type":"cardboardBox","at":[1.6,-3.4]},{"type":"giftBox","at":[-1.8,-3.6]}]}
DEMO={"type":"supermarket","sign":"GIMBELS TOYS","props":[{"type":"giftBox","at":[-1.8,-3.6]},{"type":"balloons","at":[2.2,-3.8]}]}
beats=[
 dict(part="hook",loc=YARD,cam=C("mid","rich",20,"in",focus="rich",dist=4.2),
  cams=[["toy",C("close","rich",-10,"push",focus="rich")]],
  cast=[dict(id="rich",at=[-0.2,-2.6],pose="present",prop="slinky",then=["surprised","falling","excited","toy"],face=1)],
  card=dict(big="OOPS!",sub="",at=0,until="toy",color="lemon"),
  say="One falling spring became a world famous toy."),
 dict(part="setup",loc=HARB,cam=C("wide","rich",20,"truckL",focus="rich",dist=7),
  cams=[["springs",C("mid","rich",-10,"in",focus="rich")]],
  cast=[dict(id="rich",at=[0.0,-1.0],enter=[-7,0],pose="point",prop="paper",then=["think","springs"],face=1)],
  card=dict(big="1943",sub="ENGINEER AT A SHIPYARD",at="nineteen",color="mint"),
  say="In nineteen forty-three, engineer Richard James was working with springs for ships."),
 dict(part="setup",loc=YARD,cam=C("mid",["rich","pal"],10,"in",focus="rich"),
  cams=[["flip",C("close","rich",15,"in",focus="rich")]],
  cast=[dict(id="rich",at=[-0.6,-2.6],pose="shock",prop="slinky",then=["surprised","stepping","dance","flip"],face=1),
        dict(id="pal",at=[1.0,-2.8],enter=[7,-1],pose="confused",then=["laugh","flip"],face=-1)],
  card=dict(big="FLIP! FLOP!",sub="IT KEPT WALKING",at="flip",color="#ff8a3d"),
  say="He saw a spring fall, and instead of just landing, it kept stepping. Flip, flop, flip!"),
 dict(part="esc1",level=1,loc=HOME,cam=C("mid",["betty","rich"],-25,"in",focus="betty",dist=5),
  cams=[["Slinky",C("close","betty",-20,"in",focus="betty")]],
  cast=[dict(id="betty",at=[-0.8,-3.4],pose="think",prop="book",then=["excited","Slinky","proud","graceful"],face=1),
        dict(id="rich",at=[0.6,-3.6],enter=[5,-2],pose="present",prop="slinky",then=["cheer","Slinky"],face=-1)],
  card=dict(big="SLINKY",sub="= SLEEK AND GRACEFUL",at="Slinky",color="lemon"),
  say="His wife Betty flipped through a dictionary for a name and found Slinky. It means sleek and graceful."),
 dict(part="mock",level=1,loc=STORE,cam=C("mid",["rich","clerk"],10,"in",focus="clerk"),
  cams=[["nobody",C("mid",["clerk","rich"],-15,"orbitL",focus="rich")]],
  cast=[dict(id="rich",at=[-0.8,-2.8],enter=[-7,-1],pose="pitch",prop="slinky",then=["nervous","nobody","sad","bought"],face=1),
        dict(id="clerk",at=[0.8,-2.8],pose="cross",then=["laugh","want","shrug","nobody"],face=-1)],
  card=dict(big="NO THANKS",sub="TOY STORES SAID NO",at="want",color="berry"),
  say="But toy stores didn't want it. And at first, almost nobody bought one."),
 dict(part="esc2",level=2,loc=DEMO,cam=C("wide",["rich"],15,"push",focus="rich",dist=6.5),
  cams=[["ramp",C("mid",["rich","kid1"],-10,"in",focus="rich")]],
  cast=[dict(id="rich",at=[0.0,-2.4],enter=[-7,-1],pose="present",prop="slinky",then=["point","ramp","excited","store"],face=1),
        dict(id="kid1",at=[1.5,-2.8],enter=[7,-1],enterAt="ramp",pose="surprised",then=["excited","store"],face=-1)],
  card=dict(big="LIVE DEMO",sub="NOVEMBER 1945",at="November",color="mint"),
  say="So in November nineteen forty-five, Richard let it walk down a ramp in a big Philadelphia store."),
 dict(part="esc3",level=3,loc=DEMO,cam=C("mid",["kid1","kid2","rich"],-10,"in",focus="kid1"),
  cams=[["ninety",C("full",["rich","kid1","kid2"],10,"out",focus="rich")]],
  cast=[dict(id="rich",at=[-1.4,-2.6],pose="count",prop="money",then=["cheer","ninety"],face=1),
        dict(id="kid1",at=[0.0,-2.4],pose="cheer",prop="slinky",then=["dance","ninety"],face=-1),
        dict(id="kid2",at=[1.3,-2.6],enter=[7,-1],run=True,pose="excited",prop="money",then=["cheer","ninety"],face=-1)],
  card=dict(big="400",sub="SOLD IN 90 MINUTES",at="Four",color="lemon"),fx="shake",
  say="Four hundred Slinkys sold in ninety minutes!"),
 dict(part="payoff",loc=STORE,cam=C("mid",["rich","betty"],10,"in",focus="rich"),
  cams=[["fell",C("mid",["clerk"],-10,"in",focus="clerk")]],
  cast=[dict(id="rich",at=[-1.2,-2.8],pose="proud",prop="slinky",then=["dance","million"],face=1),
        dict(id="betty",at=[0.2,-2.8],pose="cheer",prop="slinky:#ff4f7b",face=-1),
        dict(id="clerk",at=[1.6,-2.6],enter=[7,-1],pose="shock",then=["fall","fell"],face=-1)],
  card=dict(big="300 MILLION",sub="SOLD",at="three",until="fell",color="lemon"),
  say="Today, about three hundred million have been sold. Not bad for a spring that fell."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=STORE,cam=C("mid",["rich","betty","clerk"],0,"out"),
  cast=[dict(id="rich",at=[-1.2,-2.8],pose="wave",prop="slinky",face=1),dict(id="betty",at=[0.2,-2.8],pose="wave",prop="slinky:#ff4f7b",face=-1),dict(id="clerk",at=[1.6,-2.6],pose="facepalm",face=-1)],say="")
]
story={"style":"cine","slug":"slinky_falling_spring","length":"medium",
 "highlight":["spring","toy","ships","Flip","flop","dictionary","Slinky","didn't","ramp","Four hundred","three hundred million"],
 "caps":[["nineteen forty-three","1943"],["nineteen forty-five","1945"],["Four hundred","400"],["ninety minutes","90 MINUTES"],["three hundred million","300 MILLION"]],
 "cast":{"rich":{"preset":"inventor2","outfit":"overalls","shirt":"#2fd6a3","hair":"#6b4630","hairStyle":"swoop","glasses":False},
  "pal":{"preset":"builder1"},"betty":{"preset":"teacher1","dress":"#ff4f7b","hairStyle":"curly"},
  "clerk":{"preset":"clerk2","vest":"#6b4de6"},"kid1":{"preset":"tourist1"},"kid2":{"preset":"grandpa2"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2026-12-15-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
