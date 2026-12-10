import json,os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
FAC={"type":"factory","text":"VIENNA CANDY","col":"#2fd6a3","props":[{"type":"workbench","at":[1.4,-3.6]},{"type":"gumballMachine","at":[-1.8,-3.4]}]}
VIE={"type":"town","sign":"VIENNA","golden":True,"props":[{"type":"kiosk","at":[2.0,-1.4],"ry":-0.4}]}
SCH={"type":"school","board":["PfeffErminZ","= P E Z"]}
FAIR={"type":"hq","sign":"VIENNA TRADE FAIR"}
USA={"type":"supermarket","sign":"CANDY","props":[{"type":"cardboardBox","at":[1.9,-3.4]}]}
BOARD={"type":"startup","sign":"PEZ","board":["NEW PLAN:","KIDS!"]}
TOYS={"type":"supermarket","sign":"TOYS","props":[{"type":"giftBox","at":[-1.9,-3.4]},{"type":"balloons","at":[2.2,-3.8]}]}
beats=[
 dict(part="hook",loc=FAC,cam=C("mid","eddy",20,"in",focus="eddy",dist=4.2),
  cams=[["smoking",C("close","eddy",-10,"push",focus="eddy")]],
  cast=[dict(id="eddy",at=[-0.2,-2.2],pose="present",prop="pez:plain",then=["proud","grown","point","smoking"],face=1)],
  card=dict(big="FOR GROWN-UPS?!",sub="PEZ WAS MADE FOR SMOKERS",at=0,color="lemon"),
  say="PEZ candy was made for grown-ups who wanted to quit smoking."),
 dict(part="setup",loc=VIE,cam=C("wide","eddy",15,"truckL",focus="eddy",dist=6.5),
  cams=[["peppermint",C("mid","eddy",-10,"in",focus="eddy")]],
  cast=[dict(id="eddy",at=[0.0,-0.6],enter=[-7,0],pose="wave",prop="pez:plain",then=["present","peppermint"],face=1)],
  card=dict(big="1927",sub="VIENNA, AUSTRIA",at="nineteen",color="mint"),
  say="Vienna, Austria, nineteen twenty-seven. Eduard Haas makes a strong peppermint candy."),
 dict(part="setup",loc=SCH,cam=C("wide","board",0,"push",h=2.2),
  cams=[["P,",C("mid","eddy",10,"in",focus="eddy")]],
  cast=[dict(id="eddy",at=[0.25,-4.5],pose="point",prop="pen",then=["present","P,","wink","Z."],face=1)],
  card=dict(big="P - E - Z",sub="PEPPERMINT IN GERMAN",at="P,",color="#ff8a3d"),
  say="The name? Peppermint in German is Pfefferminz. P, E, Z."),
 dict(part="esc1",level=1,loc=FAIR,cam=C("mid",["eddy","guest"],10,"in",focus="eddy",dist=4.8),
  cams=[["Click",C("close","eddy",-10,"in",focus="eddy")]],
  cast=[dict(id="eddy",at=[3.4,-1.4],enter=[-2,-1],pose="present",prop="pez:plain",then=["excited","Click"],face=1),
        dict(id="guest",at=[4.8,-1.4],pose="confused",then=["surprised","Click","clap","pops"],face=-1)],
  card=dict(big="CLICK!",sub="A MINT POPS OUT",at="Click",color="mint"),
  say="Later came a little dispenser that looked like a lighter. Click, and a mint pops out."),
 dict(part="mock",level=2,loc=USA,cam=C("mid",["clerk","eddy"],10,"in",focus="clerk",dist=4.8),
  cams=[["slow",C("close","clerk",-10,"in",focus="clerk")]],
  cast=[dict(id="eddy",at=[-0.8,-2.6],enter=[-7,-1],pose="pitch",prop="pez:plain",then=["sad","slow"],face=1),
        dict(id="clerk",at=[0.7,-2.6],pose="cross",then=["laugh","care","shrug","slow"],face=-1)],
  card=dict(big="NO THANKS",sub="AMERICA DIDN'T CARE",at="care",color="berry"),
  say="Then PEZ came to America. But Americans didn't care about an anti-smoking mint. Sales were slow."),
 dict(part="esc2",level=2,loc=BOARD,cam=C("mid",["eddy","boss"],10,"in",focus="eddy",dist=4.8),
  cams=[["kids",C("close","eddy",-10,"in",focus="eddy")]],
  cast=[dict(id="eddy",at=[-0.8,-1.4],pose="slam",prop="pez:#ff8a3d",then=["present","fruit","cheer","kids"],face=1),
        dict(id="boss",at=[0.7,-1.4],pose="think",then=["shock","fruit","thumbs","kids"],face=-1)],
  card=dict(big="FRUIT + KIDS",sub="NO MORE MINT",at="fruit",color="lemon"),
  say="So PEZ changed everything: fruit flavors instead of mint, and made for kids!"),
 dict(part="esc3",level=3,loc=TOYS,cam=C("mid",["kid","kid2"],10,"in",focus="kid",dist=5),
  cams=[["Santa",C("close","kid",-10,"in",focus="kid")],["robot",C("mid",["kid2","kid"],-10,"in",focus="kid2")]],
  cast=[dict(id="kid",at=[-0.7,-2.6],pose="present",prop="pez:#ff4f7b",then=["cheer","Santa"],face=1),
        dict(id="kid2",at=[0.8,-2.6],enter=[7,-1],run=True,pose="excited",prop="pez:#9aa0a8",then=["dance","robot","present","heads"],face=-1)],
  card=dict(big="A TOY!",sub="SANTA, A ROBOT, CARTOON HEADS",at="toy",color="mint"),
  say="Here's the crazy part: the dispenser became a toy. Santa Claus, a robot, and later, cartoon heads on top."),
 dict(part="payoff",loc=TOYS,cam=C("mid",["eddy","kid"],10,"in",focus="eddy",dist=5),
  cams=[["billions",C("full",["eddy","kid","clerk"],-10,"push",focus="kid",dist=6.5)]],
  cast=[dict(id="eddy",at=[-0.9,-2.6],pose="present",prop="pez",then=["proud","kids","dance","billions"],face=1),
        dict(id="kid",at=[0.4,-2.6],pose="excited",prop="pez:#ff4f7b",then=["cheer","billions"],face=-1),
        dict(id="clerk",at=[1.6,-2.6],enter=[7,-1],enterAt="billions",pose="shock",then=["facepalm","alone"],face=-1)],
  card=dict(big="BILLIONS",sub="EATEN EVERY YEAR IN THE US",at="billions",color="lemon"),
  say="The mint for smokers became a candy toy for kids. Today, billions of PEZ are eaten every year in the US alone."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=TOYS,cam=C("mid",["eddy","kid","clerk"],0,"out",dist=6),
  cast=[dict(id="eddy",at=[-0.9,-2.6],pose="wave",prop="pez",face=1),dict(id="kid",at=[0.4,-2.6],pose="wave",prop="pez:#ff4f7b",face=-1),dict(id="clerk",at=[1.6,-2.6],pose="cry",face=-1)],say="")
]
story={"style":"cine","slug":"pez_quit_smoking_mint","length":"medium",
 "highlight":["PEZ","grown-ups","quit smoking","Eduard Haas","peppermint","P, E, Z","Click","didn't care","fruit","kids","toy","billions"],
 "caps":[["nineteen twenty-seven","1927"]],
 "cast":{"eddy":{"preset":"inventor2","mustache":True,"hair":"#3a2a1a","jacket":"#3a3356"},
  "guest":{"preset":"grandpa1"},"clerk":{"preset":"clerk1","shirt":"#ff8a3d"},
  "boss":{"preset":"ceo1","jacket":"#6b4de6"},"kid":{"preset":"student2","shirt":"#2fd6a3"},"kid2":{"preset":"student1","shirt":"#ffd23f","hairStyle":"afro","skin":"#8a5a3a"}},
 "beats":beats}
os.makedirs('/home/claude/jobs/2027-01-30-1',exist_ok=True)
json.dump(story,open('/home/claude/jobs/2027-01-30-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
