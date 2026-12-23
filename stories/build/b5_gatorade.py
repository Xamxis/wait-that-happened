from b5_common import *
HOT={"type":"stadium","score":"FLORIDA","props":[{"type":"bleachers","at":[6,-9]}]}
LAB={"type":"lab","board":["WATER","+ SALTS","+ SUGAR"],"props":[{"type":"testTubes","at":[2.2,-3.6]},{"type":"microscope","at":[-2.2,-3.6]}]}
LAB2={"type":"lab","board":["TASTE: BLEH!"],"props":[{"type":"testTubes","at":[2.2,-3.6]}]}
BENCH={"type":"stadium","score":"B TEAM","props":[{"type":"bleachers","at":[6,-9]},{"type":"waterCooler","at":[2.8,-3.4]}]}
WIN={"type":"stadium","score":"ORANGE BOWL","props":[{"type":"podium","at":[0.2,-3.8]},{"type":"trophy3d","at":[2.6,-3.4]}]}
SHOP={"type":"supermarket","sign":"DRINKS","props":[{"type":"vendingMachine","at":[2.8,-4.0]},{"type":"giftBox","at":[-2.2,-3.6]}]}
beats=[
 dict(part="hook",loc=BENCH,cam=C("mid",["cade","pl"],10,"push",focus="pl",dist=5),
  cams=[["win",C("close","pl",-10,"in",focus="pl")]],
  cast=[dict(id="pl",at=[-0.7,-2.2],pose="disgust",prop="jug:#ffd23f",then=["shock","win"],face=1),
        dict(id="cade",at=[0.9,-2.2],enter=[7,-1],pose="present",prop="paper",then=["proud","win"],face=-1)],
  card=dict(big="YUCK!",sub="THE FIRST GATORADE",at=0,color="tang"),
  say="The first Gatorade tasted terrible. Then the team started winning."),
 dict(part="setup",loc=HOT,cam=C("wide",["pl","pl2"],15,"truckL",focus="pl",dist=7),
  cams=[["sick",C("mid",["pl","pl2"],-10,"in",focus="pl2")]],
  cast=[dict(id="pl",at=[-0.8,-2.2],pose="run",prop="football",then=["dizzy","sick","fall"],face=1),
        dict(id="pl2",at=[1.0,-2.2],enter=[8,-1],pose="scared",then=["dizzy","sick","sad"],face=-1)],
  card=dict(big="1965",sub="HOT FLORIDA SUN",at="Nineteen",color="lemon"),
  say="Nineteen sixty-five. Football players at the University of Florida kept getting sick in the hot sun."),
 dict(part="esc1",level=1,loc=LAB,cam=C("mid",["cade","doc"],10,"in",focus="cade",dist=5),
  cams=[["Gatorade",C("close","cade",-10,"in",focus="cade")]],
  cast=[dict(id="cade",at=[-0.8,-3.0],pose="present",prop="jug:#ffd23f",then=["idea","salts","proud","Gatorade"],face=1),
        dict(id="doc",at=[0.9,-3.0],enter=[7,-1],pose="type",prop="tablet",then=["think","salts","cheer","Gatorade"],face=-1)],
  card=dict(big="GATOR-ADE",sub="NAMED AFTER THE FLORIDA GATORS",at="Gatorade",color="mint"),
  say="Doctor Robert Cade and his team mixed water with salts that sweat takes out of your body. They named it Gatorade, after the Florida Gators."),
 dict(part="mock",level=2,loc=LAB2,cam=C("mid",["cade","pl"],10,"in",focus="pl",dist=4.8),
  cams=[["nasty",C("close","pl",-10,"in",focus="pl")]],
  cast=[dict(id="pl",at=[-0.8,-3.0],pose="disgust",prop="jug:#ffd23f",then=["sad","nasty","cry"],face=1),
        dict(id="cade",at=[0.9,-3.0],pose="nervous",then=["shrug","nasty","think"],face=-1)],
  card=dict(big="TASTES NASTY",sub="THE FIRST BATCH",at="nasty",color="berry"),
  say="There was one problem. The first batch tasted rather nasty."),
 dict(part="esc2",level=2,loc=LAB,cam=C("mid",["cade","doc"],10,"in",focus="cade",dist=5),
  cams=[["better",C("close","doc",-10,"in",focus="doc")]],
  cast=[dict(id="cade",at=[-0.8,-3.0],pose="pitch",prop="apple",then=["point","lemon","cheer","better"],face=1),
        dict(id="doc",at=[0.9,-3.0],pose="excited",prop="jug:#fff06a",then=["wink","better","dance"],face=-1)],
  card=dict(big="+ LEMON",sub="NOW IT TASTES GOOD",at="lemon",color="lemon"),
  say="So they added lemon juice. That made it much easier to drink."),
 dict(part="esc3",level=3,loc=BENCH,cam=C("mid",["pl","pl2","coach"],10,"in",focus="pl",dist=5.6),
  cams=[["tested",C("mid",["coach","pl2"],-10,"in",focus="coach")]],
  cast=[dict(id="pl",at=[-1.2,-2.4],pose="cheer",prop="jug:#fff06a",then=["laugh","B"],face=1),
        dict(id="pl2",at=[0.3,-2.4],enter=[7,-1],pose="excited",prop="jug:#fff06a",then=["dance","tested"],face=-1),
        dict(id="coach",at=[1.7,-2.4],enter=[8,-1],pose="cross",then=["proud","tested","thumbs"],face=-1)],
  card=dict(big="TEST TEAM",sub="THE B SQUAD DRANK IT FIRST",at="B",color="mint"),
  say="First, the B squad tested it, with the coach's permission. Soon the main team was drinking it too."),
 dict(part="payoff",loc=WIN,cam=C("mid",["pl","pl2","coach"],10,"in",focus="pl",dist=5.6),
  cams=[["helped",C("full",["pl","pl2","coach","cade"],-10,"push",focus="pl2",dist=7)]],
  cast=[dict(id="pl",at=[-1.2,-2.4],pose="cheer",prop="trophy",then=["proud","helped"],face=1),
        dict(id="pl2",at=[0.2,-2.4],pose="dance",prop="jug:#fff06a",then=["cheer","helped"],face=-1),
        dict(id="coach",at=[1.5,-2.4],pose="clap",then=["cheer","helped"],face=-1),
        dict(id="cade",at=[2.6,-2.4],enter=[8,-1],pose="wave",prop="jug:#fff06a",then=["proud","helped"],face=-1)],
  card=dict(big="FIRST WIN",sub="ORANGE BOWL",at="Orange",color="tang"),
  say="That season, the Gators won their first Orange Bowl, and many people said Gatorade helped. The drink that tasted nasty helped a team win."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=WIN,cam=C("mid",["pl","pl2","coach"],0,"out",dist=6.4),
  cast=[dict(id="pl",at=[-1.2,-2.4],pose="cheer",prop="trophy",face=1),dict(id="pl2",at=[0.2,-2.4],pose="wave",prop="jug:#fff06a",face=-1),dict(id="coach",at=[1.5,-2.4],pose="wave",face=-1)],say="")
]
story={"style":"cine","slug":"gatorade_first_taste_nasty","length":"medium",
 "highlight":["Gatorade","terrible","sick","hot sun","salts","nasty","lemon","Orange Bowl","helped"],
 "caps":[["Nineteen sixty-five","1965"]],
 "cast":{"cade":{"preset":"scientist1","hairStyle":"slick","lashes":False,"earrings":False,"hair":"#cfcfd8"},"doc":{"preset":"doctor1"},
  "pl":{"preset":"soccer1","hairStyle":"curly","skin":"#8a5a3a","jersey":"#ff8a3d"},"pl2":{"preset":"soccer2","hair":"#2a1a10"},"coach":{"preset":"coach1"}},
 "beats":beats}
save('2027-04-02',story)
