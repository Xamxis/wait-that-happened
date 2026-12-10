import json, os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
J='/home/claude/jobs/2027-02-19-1'; os.makedirs(J,exist_ok=True)
NEWS={"type":"newsroom","screen":"ROCKETS? HA!","props":[{"type":"newspaperStack","at":[2.4,-2.6]}]}
LAB={"type":"school","board":["EARTH -> MOON","ROCKET!"]}
FARM={"type":"park","props":[{"type":"woodFence","at":[-3,-5]},{"type":"hayBale","at":[3.2,-3.8]},{"type":"flowerBed","at":[0.4,-4.6],"s":1.4},{"type":"rocket","at":[1.6,-2.6],"s":0.35,"mark":"rocket"}]}
PAD={"type":"launchpad"}
beats=[
 dict(part="hook",loc=NEWS,cam=C("mid",["editor"],15,"push",focus="editor",dist=4.4),
  cams=[["never",C("close","editor",-10,"in",focus="editor")]],
  cast=[dict(id="editor",at=[-0.4,-1.2],pose="laugh",prop="minirocket",then=["smug","never","point","space"],face=1)],
  card=dict(big="IMPOSSIBLE!",sub="ROCKETS IN SPACE?",at=0,color="berry"),
  say="A newspaper said rockets could never work in space."),
 dict(part="setup",loc=LAB,cam=C("wide","board",0,"in",h=2.2),
  cams=[["Moon",C("mid",["robert"],10,"in",focus="robert")]],
  cast=[dict(id="robert",at=[0.6,-4.5],enter=[3,-3.6],pose="point",prop="minirocket",then=["present","Moon","excited","day"],face=-1)],
  card=dict(big="1920",sub="TO THE MOON?",at="Moon",color="mint"),
  say="In nineteen twenty, scientist Robert Goddard said a rocket could one day reach the Moon."),
 dict(part="mock",loc=NEWS,cam=C("mid",["editor","editor2"],10,"in",focus="editor"),
  cams=[["high schools",C("close","editor",-15,"push",focus="editor")]],
  cast=[dict(id="editor",at=[-0.4,-1.2],pose="type",prop="paper",then=["laugh","laughed","point","knowledge"],face=1),
        dict(id="editor2",at=[1.0,-1.4],enter=[7,-1],pose="laugh",prop="coffee",then=["clap","high schools"],face=-1)],
  card=dict(big="HA HA HA",sub="\"KNOWLEDGE ... IN HIGH SCHOOLS\"",at="laughed",color="berry"),
  say="The New York Times laughed. It said Goddard seemed to lack the knowledge taught daily in high schools."),
 dict(part="yousee",loc=NEWS,cam=C("mid",["editor"],-15,"orbitL",focus="editor"),
  cams=[["push",C("close","editor",10,"in",focus="editor")]],
  cast=[dict(id="editor",at=[-0.4,-1.2],pose="hips",then=["think","air","slam","push"],face=1)],
  card=dict(big="NO AIR?",sub="NOTHING TO PUSH ON!",at="air",color="lemon"),
  say="You see, they thought a rocket needs air to push against."),
 dict(part="esc1",level=1,loc=FARM,cam=C("full",["robert","rocket"],15,"truckL",focus="robert",dist=6),
  cams=[["liquid",C("mid",["robert","rocket"],-10,"in",focus="robert")]],
  cast=[dict(id="robert",at=[-0.8,-1.8],enter=[-7,-1],pose="determined",prop="minirocket",then=["present","nineteen","cheer","liquid"],face=1)],
  card=dict(big="1926",sub="FIRST LIQUID-FUEL ROCKET",at="nineteen",color="mint"),
  say="Goddard kept going. In nineteen twenty-six, he launched the world's first liquid-fuel rocket."),
 dict(part="esc2",level=2,loc=FARM,cam=C("mid",["robert"],-10,"rise",focus="robert"),
  cams=[["cabbage",C("full",["robert","rocket"],10,"drop",focus="robert",dist=6)]],
  cast=[dict(id="robert",at=[-0.8,-1.8],pose="excited",prop="minirocket",then=["surprised","seconds","embarrassed","cabbage"],face=1)],
  card=dict(big="2.5 SECONDS",sub="...INTO A CABBAGE FIELD",at="two",color="#ff8a3d"),fx="shake",
  say="It flew for just two and a half seconds, and landed in a cabbage field. But here's the best part."),
 dict(part="esc3",level=3,loc=PAD,cam=C("wide",["astro1","astro2"],10,"rise",focus="astro1",dist=7),
  cams=[["Moon",C("mid",["astro1","astro2"],-10,"in",focus="astro1")]],
  cast=[dict(id="astro1",at=[-0.7,-1.8],enter=[-7,-1],pose="wave",then=["cheer","Moon"],face=1),
        dict(id="astro2",at=[0.7,-2.0],enter=[7,-1],pose="thumbs",then=["cheer","Moon"],face=-1)],
  card=dict(big="JULY 1969",sub="OFF TO THE MOON",at="July",color="lemon"),
  say="In July nineteen sixty-nine, astronauts blasted off to the Moon."),
 dict(part="payoff",loc=NEWS,cam=C("mid",["editor","editor2"],10,"push",focus="editor"),
  cams=[["regrets",C("close","editor",-10,"in",focus="editor")]],
  cast=[dict(id="editor",at=[-0.4,-1.2],pose="embarrassed",prop="paper",then=["cry","regrets"],face=1),
        dict(id="editor2",at=[1.0,-1.4],pose="facepalm",then=["fall","regrets"],face=-1)],
  card=dict(big="SORRY!",sub="\"THE TIMES REGRETS THE ERROR\"",at="regrets",color="berry"),
  say="And the New York Times printed a correction: rockets do work in space. The Times regrets the error."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=PAD,cam=C("mid",["astro1","astro2"],0,"out"),
  cast=[dict(id="astro1",at=[-0.7,-1.8],pose="wave",prop="minirocket",face=1),dict(id="astro2",at=[0.7,-2.0],pose="wave",face=-1)],say="")
]
story={"style":"cine","slug":"rockets_times_regrets_the_error","length":"medium",
 "highlight":["never work in space","Robert Goddard","Moon","laughed","high schools","air","liquid-fuel rocket","cabbage field","blasted off","regrets the error"],
 "caps":[["nineteen twenty-six","1926"],["nineteen twenty","1920"],["nineteen sixty-nine","1969"],["two and a half seconds","2.5 seconds"]],
 "cast":{"editor":{"preset":"reporter1","glasses":True,"jacket":"#2b3a5a","mustache":True},"editor2":{"preset":"reporter2","shirt":"#ff8a3d"},
  "robert":{"preset":"scientist1","hairStyle":"bald","hair":"#3a2a20","mustache":True},
  "astro1":{"preset":"astronaut1"},"astro2":{"preset":"astronaut2"}},
 "beats":beats}
def clean(o):
  if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
  if isinstance(o,list): return [clean(v) for v in o]
  return o
json.dump(clean(story),open(J+'/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
