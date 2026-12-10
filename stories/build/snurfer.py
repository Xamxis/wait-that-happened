import json, os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
J='/home/claude/jobs/2027-02-15-1'; os.makedirs(J,exist_ok=True)
SNOW={"type":"snowvillage","props":[{"type":"snowman","at":[3.2,-3.6]},{"type":"mountain","at":[-8,-30],"s":3}]}
HOME={"type":"garage","sign":"POPPEN","props":[{"type":"workbench","at":[0.2,-4.4]},{"type":"toolbox","at":[2.4,-3.2]}]}
FACT={"type":"factory","text":"SNURFER"}
RES={"type":"snowvillage","sign":"SKI RESORT","props":[{"type":"barrier","at":[3.4,-3.4],"s":1.2},{"type":"streetSign","at":[-2.6,-2.6]},{"type":"mountain","at":[6,-28],"s":3.4}]}
OLY={"type":"stadium","score":"NAGANO 1998","props":[{"type":"podium","at":[0.2,-3.4]}]}
beats=[
 dict(part="hook",loc=RES,cam=C("mid",["guard","rider"],0,"push",focus="guard",dist=5.2),
  cams=[["banned",C("mid",["guard","rider"],-10,"in",focus="guard")]],
  cast=[dict(id="guard",at=[0.6,-1.8],pose="angry",prop="sign:NO BOARDS",then=["point","banned"],face=-1),
        dict(id="rider",at=[-0.6,-1.8],enter=[-6,-1],pose="present",prop="snurfer",then=["shock","banned"],face=1)],
  card=dict(big="BANNED!",sub="NO SNOWBOARDS",at=0,color="berry"),
  say="Snowboards were once banned from ski hills."),
 dict(part="setup",loc=HOME,cam=C("mid",["sherman"],-15,"truckR",focus="sherman",dist=4.6),
  cams=[["tied",C("close","sherman",10,"in",focus="sherman")]],
  cast=[dict(id="sherman",at=[-0.2,-2.6],enter=[-6,-1],pose="type",prop="snurfer",then=["present","tied","proud","daughter"],face=1)],
  card=dict(big="XMAS 1965",sub="TWO SKIS TIED TOGETHER",at="Christmas",color="mint"),
  say="On Christmas Day, nineteen sixty-five, engineer Sherman Poppen tied two skis together, so his daughter could ride the snow standing up."),
 dict(part="esc1",level=1,loc=SNOW,cam=C("full",["sherman","nancy"],15,"truckL",focus="sherman",dist=6),
  cams=[["Snurfer",C("mid",["sherman","nancy"],-10,"in",focus="nancy")]],
  cast=[dict(id="sherman",at=[-0.7,-1.8],enter=[-7,-1],run=True,pose="cheer",prop="snurfer",then=["excited","named"],face=1),
        dict(id="nancy",at=[0.8,-2.0],pose="think",then=["point","Snurfer","wink","surfer"],face=-1)],
  card=dict(big="SNURFER",sub="SNOW + SURFER",at="Snurfer",color="lemon"),
  say="His wife Nancy named it the Snurfer: snow plus surfer."),
 dict(part="esc2",level=2,loc=FACT,cam=C("mid",["boss","sherman"],10,"in",focus="boss"),
  cams=[["snurfing",C("wide",["boss","sherman"],-10,"orbitR",focus="sherman",dist=6.5)]],
  cast=[dict(id="boss",at=[0.6,-2.0],enter=[7,-1],pose="count",prop="money",then=["thumbs","toy"],face=-1),
        dict(id="sherman",at=[-0.7,-1.8],pose="present",prop="snurfer",then=["dance","snurfing"],face=1)],
  card=dict(big="A TOY HIT",sub="1966",at="toy",color="mint"),
  say="A big company sold it as a toy, and soon hundreds of thousands of people were snurfing."),
 dict(part="mock",loc=RES,cam=C("mid",["guard","rider"],0,"in",focus="guard",dist=5.2),
  cams=[["lifts",C("mid",["guard","guard2","rider"],-10,"push",focus="guard")]],
  cast=[dict(id="rider",at=[-0.6,-1.8],enter=[-7,-1],pose="excited",prop="snurfer",then=["sad","lifts"],face=1),
        dict(id="guard",at=[0.6,-1.8],pose="cross",then=["slam","No","laugh","lifts"],face=-1),
        dict(id="guard2",at=[2.0,-2.2],enter=[8,-1],pose="smug",prop="sign:SKIS ONLY",then=["laugh","lifts"],face=-1)],
  card=dict(big="NO BOARDS!",sub="NOT ON OUR LIFTS",at="lifts",color="berry"),
  say="But ski resorts said: No way! Snowboarders were not allowed on the lifts."),
 dict(part="esc3",level=3,loc=SNOW,cam=C("full",["rider"],-15,"truckR",focus="rider",dist=6),
  cams=[["better",C("mid",["rider"],10,"in",focus="rider")]],
  cast=[dict(id="rider",at=[0.0,-1.8],enter=[-7,-1],pose="nervous",prop="snurfer",move=[["forty",[1.2,-2.2]]],then=["sad","forty","determined","better"],face=1)],
  card=dict(big="ONLY ~40",sub="RESORTS SAID YES (1985)",at="forty",color="#ff8a3d"),
  say="Even in nineteen eighty-five, only about forty ski resorts in America let them ride. But it gets better."),
 dict(part="payoff",loc=OLY,cam=C("wide",["rider","guard"],10,"push",focus="rider",dist=6.5),
  cams=[["Olympic",C("mid",["rider","guard"],0,"in",focus="rider")],["three",C("mid",["guard"],-10,"in",focus="guard")]],
  cast=[dict(id="rider",at=[0.2,-2.6],y=0.6,pose="cheer",prop="trophy",then=["proud","Olympic"],face=1),
        dict(id="guard",at=[1.8,-2.2],enter=[8,-1],enterAt="Olympic",pose="shock",prop="snurfer",then=["fall","three"],face=-1),
        dict(id="sherman",at=[-1.4,-2.2],enter=[-7,-1],pose="clap",then=["proud","three"],face=1)],
  card=dict(big="OLYMPICS!",sub="NAGANO, JAPAN, 1998",at="nineteen",until="three",color="lemon"),
  say="In nineteen ninety-eight, snowboarding became an Olympic sport. And today, only three ski hills in North America still ban it."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=OLY,cam=C("mid",["sherman","rider","guard"],0,"out"),
  cast=[dict(id="sherman",at=[-1.4,-2.2],pose="wave",prop="snurfer",face=1),dict(id="rider",at=[0.2,-2.6],y=0.6,pose="wave",prop="trophy",face=1),dict(id="guard",at=[1.8,-2.2],pose="facepalm",face=-1)],say="")
]
story={"style":"cine","slug":"snowboard_banned_snurfer","length":"medium",
 "highlight":["banned","Snowboards","Christmas","two skis","Snurfer","snurfing","No way","lifts","years","Olympic"],
 "caps":[["nineteen eighty-five","1985"],["forty","40"],["three ski hills","3 ski hills"],["nineteen sixty-five","1965"],["nineteen ninety-eight","1998"]],
 "cast":{"sherman":{"preset":"inventor1","outfit":None,"shirt":"#2f6fd8","jacket":"#c0392b","hat":{"type":"beanie","color":"#c0392b"},"scarf":"#2fd6a3"},
  "nancy":{"preset":"teacher2","hat":{"type":"beanie","color":"#ff4f7b"},"scarf":"#ffffff"},
  "boss":{"preset":"ceo1","jacket":"#2b3a5a","beard":False,"mustache":True},
  "rider":{"preset":"student1","outfit":"hoodie","shirt":"#ff8a3d","hat":{"type":"beanie","color":"#6b4de6"}},
  "guard":{"preset":"guard1"},"guard2":{"preset":"guard2"}},
 "beats":beats}
def clean(o):
  if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
  if isinstance(o,list): return [clean(v) for v in o]
  return o
json.dump(clean(story),open(J+'/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
