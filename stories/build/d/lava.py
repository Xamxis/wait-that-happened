import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
LIV={"type":"living","tv":False,"props":[{"type":"lampFloor","at":[2.6,-4.2]},{"type":"armchair","at":[-2.8,-3.4]}]}
PUB={"type":"diner","sign":"PUB","props":[{"type":"coffeeCup","at":[-2.4,-3.0]},{"type":"stove","at":[2.7,-3.4]}]}
SHED={"type":"lab","board":["LAMP","IDEA"],"props":[{"type":"workbench","at":[-2.4,-2.6]},{"type":"testTubes","at":[2.4,-3.0]}]}
EXPO={"type":"museum","paintings":2,"props":[{"type":"podium","at":[2.6,-3.0]}]}
FAC={"type":"factory","text":"ASTRO","col":"#6b4de6"}
LAB={"type":"lab","board":["WAX","HEAT"],"props":[]}
beats=[
 dict(part="hook",loc=LIV,cam=C("mid",["walker","kid"],12,"push",focus="walker",dist=4.8),
  cams=[["egg",C("close","walker",-10,"in",focus="walker")]],
  cast=[dict(id="walker",at=[0.5,-1.2],pose="present",prop="lavalamp",then=["smug","egg"],face=-1),
        dict(id="kid",at=[-0.9,-1.2],pose="surprised",then=["think","egg"],face=1)],
  card=dict(big="EGG TIMER",sub="THE LAVA LAMP",at=0,color="lemon"),
  say="The lava lamp started as a pub egg timer."),
 dict(part="setup",loc=PUB,cam=C("wide",["walker","cook"],-10,"truckR",focus="walker",dist=6),
  cams=[["blobs",C("mid","walker",12,"in",focus="walker")]],
  cast=[dict(id="walker",at=[-0.8,-1.2],enter=[-6,0],pose="surprised",prop="lavalamp:#ffd23f",then=["point","blobs"],face=1),
        dict(id="cook",at=[1.2,-1.2],enter=[6,0],pose="idle",prop="egg",then=["present","blobs"],face=-1)],
  card=dict(big="IN A PUB",sub="ENGLAND",at="pub",color="mint"),
  say="In a pub, inventor Edward Craven Walker saw a glass shaker of blobs that floated up when it was heated. The pub used it to time boiled eggs."),
 dict(part="esc1",level=1,loc=SHED,cam=C("mid",["walker"],12,"in",focus="walker",dist=4.6),
  cams=[["years",C("close","walker",-12,"push",focus="walker")]],
  cast=[dict(id="walker",at=[0.0,-1.2],pose="think",prop="lavalamp:#2fd6a3",then=["type","years"],face=-1)],
  card=dict(big="YEARS",sub="OF TESTING",at="years",color="berry"),
  say="Walker loved watching those slow, floating blobs. So he spent years making a lamp from the idea."),
 dict(part="esc2",level=2,loc=EXPO,cam=C("mid",["walker","kid"],-12,"in",focus="walker",dist=4.8),
  cams=[["Astro",C("close","walker",12,"in",focus="walker")]],
  cast=[dict(id="walker",at=[-0.7,-1.2],pose="present",prop="lavalamp:#ff4f7b",then=["proud","Astro"],face=1),
        dict(id="kid",at=[1.0,-1.2],enter=[6,0],pose="clap",then=["cheer","Astro"],face=-1)],
  card=dict(big="1963",sub="THE ASTRO LAMP",at="sixty-three",color="lemon"),
  say="In nineteen sixty-three he showed it off as the Astro Lamp."),
 dict(part="yousee",loc=LAB,cam=C("mid",["walker"],-10,"push",focus="walker",dist=4.4),
  cams=[["sinks",C("close","walker",12,"in",focus="walker")]],
  cast=[dict(id="walker",at=[0.0,-1.2],pose="point",prop="lavalamp:#ff8a3d",then=["present","floats","think","sinks"],face=-1)],
  card=dict(big="HOT = UP",sub="COOL = DOWN",at="heats",color="mint"),
  say="You see, a bulb at the bottom heats the wax. The warm wax floats up, cools, and sinks again."),
 dict(part="esc3",level=3,loc=FAC,cam=C("wide",["walker","worker","kid"],10,"push",focus="walker",dist=7),
  cams=[["millions",C("mid","worker",-14,"in",focus="worker")]],
  cast=[dict(id="walker",at=[-1.6,-1.4],pose="count",prop="money",then=["cheer","millions"],face=1),
        dict(id="worker",at=[0.3,-1.4],enter=[7,0],pose="present",prop="lavalamp:#6b4de6",then=["dance","millions"],face=-1),
        dict(id="kid",at=[2.0,-1.2],enter=[7,0],pose="excited",prop="lavalamp:#2fd6a3",then=["dance","millions"],face=-1)],
  card=dict(big="MILLIONS",sub="OF LAMPS A YEAR",at="millions",color="lemon"),
  say="It was a hit. Soon people everywhere watched wax blobs rise and sink, and millions of lamps were sold every year."),
 dict(part="payoff",loc=LIV,cam=C("wide",["walker","kid","cook"],8,"push",focus="walker",dist=6.6),
  cams=[["boiled",C("mid","walker",-12,"in",focus="walker")]],
  cast=[dict(id="walker",at=[-1.4,-1.4],pose="proud",prop="lavalamp",then=["laugh","boiled"],face=1),
        dict(id="kid",at=[0.2,-1.4],pose="cheer",prop="lavalamp:#2fd6a3",then=["dance","boiled"],face=-1),
        dict(id="cook",at=[1.8,-1.4],pose="shrug",prop="egg",then=["facepalm","boiled"],face=-1)],
  card=dict(big="WORLD HIT",sub="FROM A TIMER",at="timer",until="loved",color="lemon"),
  say="A gadget for timing boiled eggs became a lamp loved all over the world."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=LIV,cam=C("mid",["walker","kid","cook"],0,"out"),
  cast=[dict(id="walker",at=[-1.4,-1.4],pose="wave",prop="lavalamp",face=1),dict(id="kid",at=[0.2,-1.4],pose="wave",prop="lavalamp:#2fd6a3",face=-1),dict(id="cook",at=[1.8,-1.4],pose="wave",face=-1)],say="")
]
save('2027-04-30',{"style":"cine","slug":"lava_lamp_pub_egg_timer","length":"medium",
 "highlight":["egg timer","lava lamp","Edward Craven Walker","blobs","years","Astro Lamp","millions","boiled eggs"],
 "caps":[["nineteen sixty-three","1963"]],
 "cast":{"walker":{"preset":"inventor1","outfit":"labcoat","mustache":True,"hair":"#9a9a9a"},
  "kid":{"preset":"student2","shirt":"#ff8a3d"},"cook":{"preset":"chef2"},"worker":{"preset":"mechanic1"}},
 "beats":beats})
