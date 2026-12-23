from b5_common import *
GYM={"type":"stadium","score":"LANEY HIGH","props":[{"type":"basketHoop","at":[0.2,-3.9],"ry":0.0}]}
TRY={"type":"school","board":["TRYOUTS","50 BOYS"],"props":[{"type":"basketball","at":[1.8,-3.4]}]}
LIST={"type":"school","board":["VARSITY: LEROY","JUNIOR: MICHAEL"]}
HOME={"type":"living","tv":False,"night":True,"props":[{"type":"bed","at":[3.4,-5.2]},{"type":"lampFloor","at":[-2.4,-4.6]}]}
COURT={"type":"park","props":[{"type":"basketHoop","at":[2.6,-4.6],"ry":-0.5},{"type":"trafficCone","at":[-1.6,-3.2]}]}
NEWS={"type":"newsroom","screen":"CUT? OR JUNIOR TEAM?"}
beats=[
 dict(part="hook",loc=GYM,cam=C("mid",["mj","coach"],10,"push",focus="mj",dist=5),
  cams=[["team",C("close","mj",-10,"in",focus="mj")]],
  cast=[dict(id="mj",at=[-0.6,-2.0],pose="present",prop="ball",then=["nervous","team"],face=1),
        dict(id="coach",at=[1.0,-2.0],enter=[7,-1],pose="cross",then=["shrug","team"],face=-1)],
  card=dict(big="NOT PICKED?!",sub="MICHAEL JORDAN, AGE 15",at=0,color="berry"),
  say="Michael Jordan once didn't make his school team."),
 dict(part="setup",loc=TRY,cam=C("mid",["mj","kid"],-10,"truckR",focus="mj",dist=5),
  cams=[["fifty",C("wide",["mj","kid","kid2"],10,"in",focus="mj",dist=6.5)]],
  cast=[dict(id="mj",at=[-0.8,-2.4],enter=[-7,-1],pose="excited",prop="ball",then=["idle","fifty","nervous","tried"],face=1),
        dict(id="kid",at=[0.8,-2.4],enter=[7,-1],pose="wave",then=["cheer","fifty"],face=-1),
        dict(id="kid2",at=[2.2,-2.6],enter=[8,-1],pose="excited",prop="ball",then=["dance","fifty"],face=-1)],
  card=dict(big="50 BOYS",sub="LANEY HIGH, NORTH CAROLINA",at="fifty",color="mint"),
  say="He was fifteen, a sophomore in North Carolina, and about fifty boys tried out for the school team."),
 dict(part="mock",level=1,loc=LIST,cam=C("wide","board",0,"push",h=2.2),
  cams=[["taller",C("mid",["coach","mj"],10,"in",focus="coach")]],
  cast=[dict(id="coach",at=[0.9,-4.5],pose="point",prop="paper",then=["cross","tall","shrug","taller"],face=-1),
        dict(id="mj",at=[-0.5,-4.5],enter=[-7,-1],pose="hips",then=["shock","taller","sad"],face=1)],
  card=dict(big="TOO SHORT?",sub="HE WAS UNDER SIX FEET",at="tall",color="lemon"),
  say="The coach wanted tall players, and Jordan was under six feet. A taller boy, about six foot seven, got the top spot, and Jordan was sent to the junior team."),
 dict(part="esc1",level=1,loc=HOME,cam=C("mid","mj",-30,"in",focus="mj",dist=4.4),
  cams=[["cried",C("close","mj",-25,"in",focus="mj")]],
  cast=[dict(id="mj",at=[-0.6,-3.0],enter=[-6,-2],pose="sad",prop="ball",then=["cry","cried"],face=1)],
  card=dict(big="HE CRIED",sub="HE WENT HOME SAD",at="cried",color="sky"),
  say="Jordan says he went home, shut his door, and cried."),
 dict(part="esc2",level=2,loc=COURT,cam=C("full",["mj"],10,"truckL",focus="mj",dist=6.4),
  cams=[["junior",C("mid",["mj","kid"],-10,"in",focus="mj")]],
  cast=[dict(id="mj",at=[0.4,-2.4],enter=[-6,-1],run=True,pose="determined",prop="ball",then=["pitch","junior","cheer"],face=1),
        dict(id="kid",at=[-1.4,-2.8],enter=[-7,-2],pose="shock",then=["clap","junior"],face=1)],
  card=dict(big="TRAINING",sub="BEST ON THE JUNIOR TEAM",at="junior",color="mint"),
  say="Then he got to work. He practiced every day and became the best player on the junior team. Two years later, he was a star on the top team."),
 dict(part="yousee",loc=NEWS,cam=C("mid",["host","mj"],0,"in",focus="host",dist=5.2),
  cams=[["Jordan",C("mid",["host","mj"],-10,"in",focus="mj")]],
  cast=[dict(id="host",at=[-0.8,-3.0],pose="point",then=["think","Some"],face=1),
        dict(id="mj",at=[0.9,-3.0],enter=[7,-1],pose="cross",then=["smug","Jordan"],face=-1)],
  card=dict(big="CUT?",sub="OR JUST THE JUNIOR TEAM?",at="Some",color="lemon"),
  say="Some say it wasn't a real cut, just the junior team. Jordan still remembers it as one."),
 dict(part="payoff",loc=GYM,cam=C("mid",["mj","coach"],10,"in",focus="mj",dist=5),
  cams=[["six",C("full",["mj","coach","kid"],-10,"push",focus="mj",dist=6.5)]],
  cast=[dict(id="mj",at=[-0.6,-2.0],pose="present",prop="trophy",then=["proud","six","cheer"],face=1),
        dict(id="coach",at=[1.0,-2.0],pose="shrug",then=["facepalm","six"],face=-1),
        dict(id="kid",at=[2.4,-2.2],enter=[8,-1],pose="excited",prop="ball",then=["cheer","six"],face=-1)],
  card=dict(big="6 TITLES",sub="NBA CHAMPION",at="six",color="lemon"),
  say="Later he won six NBA championships. The boy who missed one team made all the big ones."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=GYM,cam=C("mid",["mj","coach","kid"],0,"out",dist=6),
  cast=[dict(id="mj",at=[-0.6,-2.0],pose="wave",prop="trophy",face=1),dict(id="coach",at=[1.0,-2.0],pose="facepalm",face=-1),dict(id="kid",at=[2.4,-2.2],pose="wave",prop="ball",face=-1)],say="")
]
story={"style":"cine","slug":"jordan_junior_team_cried","length":"medium",
 "highlight":["Michael Jordan","didn't make","fifty","tall","cried","junior team","six NBA championships"],
 "caps":[["fifty","50"],["fifteen","15"]],
 "cast":{"mj":{"preset":"basketball2","skin":"#8a5a3a","hairStyle":"spiky","hair":"#1d1433","lashes":False,"earrings":False},"coach":{"preset":"coach1"},"kid":{"preset":"student1","shirt":"#ff8a3d"},"kid2":{"preset":"student2","shirt":"#2fd6a3"},"host":{"preset":"host1"}},
 "beats":beats}
save('2027-03-26',story)
