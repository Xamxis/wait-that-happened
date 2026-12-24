import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
LAB={"type":"lab","board":["WATER","OUT!","RUST","OUT!"],"props":[{"type":"testTubes","at":[2.2,-3.6]},{"type":"microscope","at":[-2.2,-3.6]}]}
LAB2={"type":"lab","board":["TRY 38","TRY 39","TRY 40!"],"props":[{"type":"testTubes","at":[2.2,-3.6]},{"type":"workbench","at":[-2.4,-3.8]}]}
TOWN={"type":"town","sign":"ROCKET CHEMICAL"}
PAD={"type":"launchpad","rocketCol":"#e8e8f0","props":[]}
GAR={"type":"garage","carCol":"#2a6fd8","props":[{"type":"toolbox","at":[2.4,-3.2]}]}
STORE={"type":"supermarket","sign":"HARDWARE","props":[{"type":"giftBox","at":[-2.4,-3.6]}]}
beats=[
 dict(part="hook",loc=LAB2,cam=C("mid",["sci","tech"],10,"push",focus="sci",dist=4.8),
  cams=[["tries",C("close","sci",-10,"in",focus="sci")]],
  cast=[dict(id="sci",at=[-0.8,-3.0],pose="present",prop="bluecan:SPRAY",then=["proud","tries"],face=1),
        dict(id="tech",at=[0.9,-3.0],enter=[7,-1],pose="cheer",then=["clap","tries"],face=-1)],
  card=dict(big="40 TRIES",sub="TO GET IT RIGHT",at=0,color="lemon"),
  say="This famous spray took forty tries to get right."),
 dict(part="setup",loc=TOWN,cam=C("wide",["sci","tech"],-14,"truckR",focus="sci",dist=7),
  cams=[["rust",C("mid",["sci","tech"],12,"in",focus="tech")]],
  cast=[dict(id="sci",at=[-0.8,-1.6],enter=[-7,0],pose="point",prop="paper",then=["think","rust"],face=1),
        dict(id="tech",at=[1.0,-1.6],enter=[7,0],pose="shrug",then=["angry","rust"],face=-1)],
  card=dict(big="1953",sub="SAN DIEGO",at="Nineteen",color="mint"),
  say="In nineteen fifty-three, a tiny team of three people in San Diego wanted something that pushes water away and stops rust."),
 dict(part="esc1",level=1,loc=LAB,cam=C("mid",["sci","tech"],10,"in",focus="sci",dist=4.8),
  cams=[["testing",C("close","tech",-10,"in",focus="tech")]],
  cast=[dict(id="sci",at=[-0.8,-3.0],pose="write",prop="pen",then=["facepalm","kept","think","testing"],face=1),
        dict(id="tech",at=[0.9,-3.0],pose="nervous",prop="paper",then=["shrug","mixing","type","testing"],face=-1)],
  card=dict(big="MIX. TEST.",sub="AGAIN AND AGAIN",at="mixing",color="berry"),
  say="Their first tries did not work, so they kept mixing, testing, and mixing again."),
 dict(part="esc2",level=2,loc=LAB2,cam=C("mid",["sci","tech"],-8,"in",focus="sci",dist=5.8),
  cams=[["Water",C("mid","sci",8,"push",focus="sci",dist=5)]],
  cast=[dict(id="sci",at=[-0.8,-3.0],pose="cheer",prop="bluecan:SPRAY",then=["dance","Water","proud","fortieth"],face=1),
        dict(id="tech",at=[0.9,-3.0],pose="excited",then=["clap","Water","cheer","fortieth"],face=-1)],
  card=dict(big="WD = 40TH TRY",sub="WATER DISPLACEMENT",at="Water",color="lemon"),
  say="On the fortieth try, it worked. So the name is a lab note: W D, for Water Displacement."),
 dict(part="esc3",level=3,loc=PAD,cam=C("mid",["sci"],12,"in",focus="sci",dist=5.2),
  cams=[["skin",C("wide",["sci"],-14,"rise",focus="sci",dist=8)]],
  cast=[dict(id="sci",at=[-0.4,-2.6],enter=[-6,0],pose="point",prop="bluecan:SPRAY",then=["present","skin"],face=1)],
  card=dict(big="ATLAS MISSILE",sub="NO RUST ALLOWED",at="Atlas",color="tang"),
  say="First, it protected the skin of the Atlas missile from rust."),
 dict(part="esc3",level=3,loc=GAR,cam=C("mid",["mech","wife"],8,"in",focus="mech",dist=6.2),
  cams=[["stores",C("mid",["mech","wife"],-8,"in",focus="wife",dist=6.2)]],
  cast=[dict(id="mech",at=[-0.8,-2.6],pose="present",prop="bluecan:SPRAY",then=["proud","home","wave","stores"],face=1),
        dict(id="wife",at=[0.9,-2.6],enter=[7,-1],pose="point",then=["excited","home","cheer","stores"],face=-1)],
  card=dict(big="1958",sub="IN STORES",at="stores",color="mint"),
  say="Then workers took cans home to fix squeaky things, and in nineteen fifty-eight it went on sale in stores."),
 dict(part="payoff",loc=STORE,cam=C("mid",["sci","tech"],10,"in",focus="sci",dist=5.2),
  cams=[["winner",C("close","sci",-10,"in",focus="sci")]],
  cast=[dict(id="sci",at=[-0.8,-2.4],pose="proud",prop="bluecan:SPRAY",then=["cheer","winner"],face=1),
        dict(id="tech",at=[0.9,-2.4],enter=[7,-1],pose="wave",then=["laugh","winner"],face=-1)],
  card=dict(big="40 TRIES",sub="ONE WINNER",at="forty",color="lemon"),
  say="The name is basically a lab diary: forty tries, one winner."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=STORE,cam=C("mid",["sci","tech"],0,"out",dist=6),
  cast=[dict(id="sci",at=[-0.8,-2.4],pose="cheer",prop="bluecan:SPRAY",face=1),dict(id="tech",at=[0.9,-2.4],pose="wave",face=-1)],say="")
]
save('2027-04-20',{"style":"cine","slug":"wd40_fortieth_try","length":"medium",
 "highlight":["forty tries","fifty-three","rust","fortieth","Water Displacement","Atlas missile","nineteen fifty-eight","forty"],
 "caps":[["nineteen fifty-three","1953"],["nineteen fifty-eight","1958"],["W D","WD"]],
 "cast":{"sci":{"preset":"scientist1","hairStyle":"slick","lashes":False,"earrings":False,"hair":"#6b4a2a"},"tech":{"preset":"mechanic1"},
  "mech":{"preset":"mechanic2","shirt":"#ff8a3d"},"wife":{"preset":"builder1"}},
 "beats":beats})
