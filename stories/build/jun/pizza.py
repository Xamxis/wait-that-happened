import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
LAU={"type":"launchpad","rocketCol":"#e8e8f0","props":[]}
PIZ={"type":"diner","props":[{"type":"pizza","at":[-2.4,-3.6]}]}
LAB={"type":"lab","props":[]}
SPA={"type":"lab","board":"SPACE STATION","props":[{"type":"satelliteDish","at":[3.2,-5.5]}]}
TOWN={"type":"town","sign":"PIZZA HUT"}
beats=[
 dict(part="hook",loc=PIZ,cam=C("mid",["chef"],10,"push",focus="chef",dist=4.6),
  cams=[["space",C("close","chef",-10,"in",focus="chef")]],
  cast=[dict(id="chef",at=[-0.4,-3.0],pose="present",prop="pizza",then=["excited","space"],face=1)],
  card=dict(big="PIZZA IN SPACE",sub="REALLY!",at=0,color="lemon"),
  say="Pizza Hut once delivered a pizza to outer space."),
 dict(part="setup",loc=LAU,cam=C("mid",["boss","chef"],-12,"in",focus="boss",dist=6),
  cams=[["million",C("wide",["boss","chef"],14,"rise",focus="boss",dist=8)]],
  cast=[dict(id="boss",at=[-0.9,-2.8],pose="present",prop="money",then=["pitch","million"],face=1),
        dict(id="chef",at=[1.0,-2.8],enter=[7,-1],pose="present",prop="pizza",then=["cheer","million"],face=-1)],
  card=dict(big="~$1 MILLION",sub="REPORTEDLY",at="million",color="mint"),
  say="In two thousand one, Pizza Hut reportedly paid about a million dollars to send one pizza to the International Space Station."),
 dict(part="mock",loc=LAB,cam=C("mid",["boss","chef"],10,"in",focus="boss",dist=5.8),
  cams=[["mold",C("close","boss",-10,"in",focus="boss")]],
  cast=[dict(id="boss",at=[-0.9,-2.8],pose="cross",then=["angry","failed","slam","mold"],face=1),
        dict(id="chef",at=[1.0,-2.8],pose="present",prop="pizza",then=["scared","mold"],face=-1)],
  card=dict(big="60-DAY TEST",sub="PEPPERONI GREW MOLD",at="sixty-day",color="berry"),
  say="But Russian officials ran a sixty-day test on the toppings. Pepperoni grew mold, and it failed."),
 dict(part="esc1",level=1,loc=PIZ,cam=C("mid",["chef"],-10,"in",focus="chef",dist=5),
  cams=[["salami",C("close","chef",10,"push",focus="chef")]],
  cast=[dict(id="chef",at=[-0.4,-3.0],pose="write",prop="pen",then=["present","salami","proud","six"],face=1)],
  card=dict(big="SALAMI",sub="NO PEPPERONI",at="salami",color="tang"),
  say="So the chefs used salami instead. The pizza was six inches wide, vacuum-sealed, and extra salty."),
 dict(part="esc2",level=2,loc=LAU,cam=C("wide",["boss","chef"],12,"rise",focus="boss",dist=8.5),
  cams=[["rocket",C("mid","chef",-10,"in",focus="chef",dist=5)]],
  cast=[dict(id="chef",at=[1.0,-2.8],pose="present",prop="pizza",then=["wave","rocket"],face=-1),
        dict(id="boss",at=[-0.9,-2.8],pose="point",then=["cheer","rocket"],face=1)],
  card=dict(big="LIFT OFF",sub="ONE SMALL PIZZA",at="rocket",color="lemon"),
  say="Then it rode a Russian rocket up to the space station, orbiting Earth high above the clouds."),
 dict(part="esc3",level=3,loc=SPA,cam=C("mid",["astro"],-10,"in",focus="astro",dist=5),
  cams=[["bite",C("close","astro",12,"in",focus="astro")]],
  cast=[dict(id="astro",at=[-0.2,-3.0],pose="cheer",prop="pizza",then=["excited","oven","laugh","bite"],face=1)],
  card=dict(big="FIRST BITE",sub="YURI USACHOV",at="commander",color="mint"),
  say="The crew warmed it in a space oven. Station commander Yuri Usachov took the first bite."),
 dict(part="payoff",loc=TOWN,cam=C("mid",["astro","chef"],10,"in",focus="astro",dist=5.4),
  cams=[["delivery",C("close","chef",-10,"in",focus="chef")]],
  cast=[dict(id="astro",at=[-0.9,-2.0],pose="proud",prop="pizza",then=["cheer","delivery"],face=1),
        dict(id="chef",at=[1.0,-2.0],enter=[7,-1],pose="cheer",then=["dance","delivery"],face=-1)],
  card=dict(big="NO PEPPERONI",sub="FIRST DELIVERY IN SPACE",at="delivery",color="lemon"),
  say="The first pizza delivery in space had no pepperoni, because pepperoni grew mold."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=TOWN,cam=C("mid",["astro","chef"],0,"out",dist=6),
  cast=[dict(id="astro",at=[-0.9,-2.0],pose="cheer",prop="pizza",face=1),dict(id="chef",at=[1.0,-2.0],pose="wave",face=-1)],say="")
]
save('2027-06-04',{"style":"cine","slug":"pizza_hut_pizza_in_space","length":"medium",
 "highlight":["Pizza Hut","space","pepperoni","salami","first bite"],
 "caps":[["two thousand one","2001"],["a million dollars","$1 MILLION"],["sixty-day","60-DAY"],["six inches","6 INCHES"]],
 "cast":{"boss":{"preset":"ceo1"},"chef":{"preset":"chef1","hat":{"type":"chef","color":"#d94f3a"}},"astro":{"preset":"astronaut1"}},
 "beats":beats})
