import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
SCH={"type":"school","board":["DESIGN CLASS"]}
OFF={"type":"startup","sign":"TOY FIRM","board":["NEW GAMES"]}
LAB={"type":"lab","board":["SURGERY GAME"],"props":[{"type":"testTubes","at":[2.2,-3.6]}]}
SHOP={"type":"town","sign":"TOY SHOP","window":"GAMES"}
LIV={"type":"living","tv":False,"wall":"#f4efe2"}
beats=[
 dict(part="hook",loc=SCH,cam=C("mid",["john","kid"],10,"push",focus="john",dist=5),
  cams=[["only",C("close","john",-10,"in",focus="john")]],
  cast=[dict(id="john",at=[-0.8,-3.0],pose="sad",prop="gamebox:#e8c8a0",then=["shock","only","cry"],face=1),
        dict(id="kid",at=[0.9,-3.0],enter=[7,-1],pose="cheer",prop="gamebox:#e8c8a0",then=["laugh","only","dance"],face=-1)],
  card=dict(big="$500",sub="FOR A FAMOUS GAME",at=0,color="lemon"),
  say="He invented the game Operation, and got only five hundred dollars."),
 dict(part="setup",loc=SCH,cam=C("wide",["john"],12,"truckL",focus="john",dist=6),
  cams=[["probe",C("mid","john",-10,"in",focus="john")]],
  cast=[dict(id="john",at=[-0.4,-3.4],enter=[-6,-1],pose="present",prop="gamebox:#c8a070",then=["point","probe","proud"],face=1)],
  card=dict(big="DEATH VALLEY",sub="HIS CLASS PROJECT, EARLY 1960s",at="school",color="tang"),
  say="John Spinello was a design student at the University of Illinois. His class project was a desert game where you guide a metal probe without touching the sides."),
 dict(part="mock",level=1,loc=OFF,cam=C("mid",["john","glass"],-12,"in",focus="glass",dist=5.2),
  cams=[["job",C("close","john",10,"in",focus="john")]],
  cast=[dict(id="john",at=[-1.0,-3.4],enter=[-6,-1],pose="present",prop="gamebox:#c8a070",then=["nervous","job","excited"],face=1),
        dict(id="glass",at=[1.0,-3.4],pose="smug",prop="money",then=["laugh","job","count"],face=-1)],
  card=dict(big="$500 + A JOB",sub="THE TOY FIRM'S OFFER",at="five",color="berry"),
  say="A Chicago toy company liked it. They paid him five hundred dollars, and promised him a job."),
 dict(part="esc1",level=2,loc=LAB,cam=C("mid",["taft","glass"],10,"in",focus="taft",dist=5.2),
  cams=[["surgery",C("close","taft",-10,"in",focus="taft")]],
  cast=[dict(id="taft",at=[-0.8,-3.0],pose="pitch",prop="gamebox:#c8a070",then=["idea","surgery","proud"],face=1),
        dict(id="glass",at=[0.9,-3.0],enter=[7,-1],pose="think",prop="paper",then=["point","surgery","cheer"],face=-1)],
  card=dict(big="SURGERY!",sub="MILTON BRADLEY, 1965",at="surgery",color="mint"),
  say="Then a game designer at Milton Bradley turned it into a surgery game. Players had to pull out funny body parts without a buzz."),
 dict(part="esc2",level=3,loc=LIV,cam=C("mid",["kid","kid2"],-25,"in",focus="kid",dist=5),
  cams=[["buzz",C("close","kid2",25,"in",focus="kid2")]],
  cast=[dict(id="kid",at=[-0.8,-3.0],pose="nervous",prop="gamebox:#e8c8a0",then=["scared","buzz","fall"],face=1),
        dict(id="kid2",at=[0.9,-3.0],pose="laugh",then=["point","buzz","dance"],face=-1)],
  card=dict(big="BZZZT!",sub="KIDS LOVED IT",at="buzz",color="lemon"),
  say="Kids loved it. Every wrong move made it buzz, and everyone screamed with laughter."),
 dict(part="payoff",loc=SHOP,cam=C("mid",["john","kid"],10,"in",focus="john",dist=5.4),
  cams=[["job",C("close","john",-10,"push",focus="john")]],
  cast=[dict(id="john",at=[-0.9,-2.2],pose="facepalm",prop="gamebox:#e8c8a0",then=["sad","job","cry"],face=1),
        dict(id="kid",at=[0.9,-2.2],enter=[7,-1],pose="cheer",prop="gamebox:#e8c8a0",then=["dance","job","laugh"],face=-1)],
  card=dict(big="NO JOB",sub="IT NEVER CAME",at="job",color="berry"),
  say="The game sold for decades. And the job? According to reports, it never came."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=SHOP,cam=C("mid",["john","kid"],0,"out",dist=6.0),
  cast=[dict(id="john",at=[-0.9,-2.2],pose="cry",face=1),dict(id="kid",at=[0.9,-2.2],pose="wave",prop="gamebox:#e8c8a0",face=-1)],say="")
]
save('2027-04-06',{"style":"cine","slug":"operation_game_500_dollars","length":"medium",
 "highlight":["Operation","five hundred dollars","probe","job","surgery game","buzz","never came"],
 "caps":[["five hundred dollars","$500"],["nineteen sixty-five","1965"]],
 "cast":{"john":{"preset":"student1","hairStyle":"curly","shirt":"#2fd6a3"},"glass":{"preset":"ceo1","tie":"#ff4f7b"},"taft":{"preset":"inventor1"},"kid":{"preset":"student2","shirt":"#ff8a3d"},"kid2":{"preset":"student1","shirt":"#6b4de6"}},
 "beats":beats})
