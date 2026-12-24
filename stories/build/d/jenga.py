import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
LIV={"type":"living","tv":False,"props":[{"type":"armchair","at":[-2.8,-3.4]},{"type":"lampFloor","at":[2.6,-4.2]}]}
LIV2={"type":"living","tv":False,"props":[{"type":"lampFloor","at":[-2.6,-4.2]},{"type":"armchair","at":[2.8,-3.4]}]}
FOREST={"type":"park","props":[{"type":"log","at":[2.4,-3.0]},{"type":"stump","at":[-2.6,-3.2]}]}
SHOP={"type":"workshop","props":[]} if False else {"type":"garage","props":[{"type":"workbench","at":[-2.4,-2.8]}]}
BOARD={"type":"boardroom","sign":"TOYS","screen":"NEW NAME?"}
TOWN={"type":"town","sign":"TOY SHOP","window":"JENGA"}
PARK={"type":"park","props":[{"type":"flowerBed","at":[2.6,-3.0]},{"type":"sunflower","at":[-2.8,-3.2]}]}
beats=[
 dict(part="hook",loc=BOARD,cam=C("mid",["leslie","boss"],12,"push",focus="boss",dist=4.8),
  cams=[["name",C("close","leslie",-10,"in",focus="leslie")]],
  cast=[dict(id="boss",at=[-0.9,-1.2],pose="angry",prop="clipboard" if False else "paper",then=["slam","name"],face=1),
        dict(id="leslie",at=[0.6,-1.2],pose="cross",prop="jenga",then=["smug","name"],face=-1)],
  card=dict(big="\"CHANGE IT!\"",sub="TOY BOSSES HATED THE NAME",at=0,color="lemon"),
  say="Toy bosses hated the name Jenga."),
 dict(part="setup",loc=FOREST,cam=C("wide",["leslie","kid"],-10,"truckR",focus="leslie",dist=6),
  cams=[["blocks",C("mid","leslie",12,"in",focus="leslie")]],
  cast=[dict(id="leslie",at=[-0.8,-1.2],enter=[-6,0],pose="point",prop="jenga",then=["present","blocks"],face=1),
        dict(id="kid",at=[1.2,-1.2],enter=[6,0],pose="excited",prop="brick",then=["cheer","blocks"],face=-1)],
  card=dict(big="WOOD BLOCKS",sub="A FAMILY GAME",at="blocks",color="mint"),
  say="Leslie Scott grew up in Africa, where her family played a game with stacked wooden blocks."),
 dict(part="esc1",level=1,loc=SHOP,cam=C("mid",["leslie"],12,"in",focus="leslie",dist=4.6),
  cams=[["England",C("close","leslie",-12,"push",focus="leslie")]],
  cast=[dict(id="leslie",at=[0.0,-1.2],pose="idle",prop="jenga",then=["proud","England"],face=-1),
        dict(id="kid",at=[-1.6,-1.4],enter=[-6,0],pose="clap",then=["cheer","England"],face=1)],
  card=dict(big="LEFTOVER WOOD",sub="HER OWN BLOCKS",at="leftover",color="berry"),
  say="She made her own blocks from leftover wood, and took the game to England, where her friends loved it."),
 dict(part="esc2",level=2,loc=LIV,cam=C("mid",["leslie","kid"],-12,"in",focus="leslie",dist=4.8),
  cams=[["Swahili",C("close","leslie",12,"in",focus="leslie")]],
  cast=[dict(id="leslie",at=[-0.7,-1.2],pose="present",prop="jenga",then=["pitch","Swahili"],face=1),
        dict(id="kid",at=[1.0,-1.2],pose="think",prop="brick",then=["wink","Swahili"],face=-1)],
  card=dict(big="JENGA",sub="SWAHILI: \"TO BUILD\"",at="Jenga",color="lemon"),
  say="She called it Jenga. That is Swahili for to build."),
 dict(part="mock",loc=BOARD,cam=C("mid",["boss","leslie"],12,"in",focus="boss",dist=4.8),
  cams=[["strange",C("close","boss",-12,"in",focus="boss")]],
  cast=[dict(id="boss",at=[-0.8,-1.2],pose="point",prop="jenga",then=["laugh","strange"],face=1),
        dict(id="leslie",at=[1.0,-1.2],enter=[6,0],pose="nervous",then=["think","strange"],face=-1)],
  card=dict(big="TOO STRANGE",sub="A BIG TOY COMPANY",at="strange",color="berry"),
  say="A big toy company wanted to sell the game. But it asked her to change that strange name."),
 dict(part="esc3",level=3,loc=BOARD,cam=C("mid",["leslie"],10,"push",focus="leslie",dist=4.2),
  cams=[["stayed",C("close","leslie",-14,"in",focus="leslie")]],
  cast=[dict(id="leslie",at=[0.2,-1.2],pose="cross",prop="jenga",then=["smug","stayed"],face=-1),
        dict(id="boss",at=[-1.4,-1.4],pose="facepalm",then=["sad","stayed"],face=1)],
  card=dict(big="\"NO.\"",sub="THE NAME STAYS",at="said",color="lemon"),
  say="Leslie said no. The name stayed."),
 dict(part="payoff",loc=TOWN,cam=C("wide",["leslie","kid","boss","girl"],8,"push",focus="leslie",dist=7),
  cams=[["tumbles",C("mid",["kid","girl"],-12,"in",focus="kid")]],
  cast=[dict(id="leslie",at=[-2.0,-1.4],pose="proud",then=["wave","tumbles"],face=1),
        dict(id="kid",at=[-0.4,-1.4],pose="cheer",prop="jenga:fall",then=["scared","tumbles"],face=1),
        dict(id="girl",at=[1.0,-1.4],pose="excited",then=["cheer","tumbles"],face=-1),
        dict(id="boss",at=[2.4,-1.4],pose="shrug",then=["laugh","tumbles"],face=-1)],
  card=dict(big="TENS OF MILLIONS",sub="OF GAMES SOLD",at="Today",until="tumbles",color="mint"),
  say="Today, tens of millions of games are sold, and kids around the world shout Jenga when the tower tumbles."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=TOWN,cam=C("mid",["leslie","kid","girl","boss"],0,"out"),
  cast=[dict(id="leslie",at=[-2.0,-1.4],pose="wave",face=1),dict(id="kid",at=[-0.4,-1.4],pose="wave",prop="jenga:fall",face=1),dict(id="girl",at=[1.0,-1.4],pose="wave",face=-1),dict(id="boss",at=[2.4,-1.4],pose="wave",face=-1)],say="")
]
save('2027-05-06',{"style":"cine","slug":"jenga_toy_bosses_hated_the_name","length":"medium",
 "highlight":["hated the name","Jenga","wooden blocks","leftover wood","Swahili for to build","strange name","said no","tens of millions"],
 "caps":[],
 "cast":{"leslie":{"preset":"inventor2","outfit":"dress","hair":"#4a2f1e"},"kid":{"preset":"student1","shirt":"#2fd6a3"},"girl":{"preset":"student2","shirt":"#ff4f7b"},"boss":{"preset":"ceo1","jacket":"#3a3356"}},
 "beats":beats})
