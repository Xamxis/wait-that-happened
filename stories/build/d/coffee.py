import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
LAB={"type":"lab","board":["1991","CAMBRIDGE"],"props":[{"type":"oldComputer","at":[-2.4,-3.2]},{"type":"workbench","at":[2.4,-2.8]}]}
CAFE={"type":"diner","sign":"COFFEE","props":[{"type":"coffeeCup","at":[-2.4,-3.0]},{"type":"waterCooler","at":[2.7,-3.4]}]}
CAFE2={"type":"diner","sign":"COFFEE","props":[{"type":"waterCooler","at":[-2.7,-3.4]},{"type":"coffeeCup","at":[2.6,-3.0]}]}
UNI={"type":"school","board":["CAMBRIDGE"],"props":[]}
NEWS={"type":"newsroom","screen":"COFFEE POT"}
MUS={"type":"museum","paintings":2,"props":[{"type":"podium","at":[2.6,-3.0]}]}
beats=[
 dict(part="hook",loc=CAFE,cam=C("mid",["nerd","pal"],12,"push",focus="nerd",dist=4.8),
  cams=[["webcam",C("close","nerd",-10,"in",focus="nerd")]],
  cast=[dict(id="nerd",at=[0.5,-1.2],pose="present",prop="coffeepot",then=["smug","webcam"],face=-1),
        dict(id="pal",at=[-0.9,-1.2],pose="surprised",then=["laugh","webcam"],face=1)],
  card=dict(big="A COFFEE POT",sub="THE FIRST WEBCAM",at=0,color="lemon"),
  say="The first webcam ever watched a coffee pot."),
 dict(part="setup",loc=UNI,cam=C("wide",["nerd","pal"],-10,"truckR",focus="nerd",dist=6),
  cams=[["hall",C("mid","nerd",12,"in",focus="nerd")]],
  cast=[dict(id="nerd",at=[-0.8,-1.2],enter=[-3,0],pose="type",prop="laptop",then=["point","hall"],face=1),
        dict(id="pal",at=[1.2,-1.2],enter=[3,0],pose="idle",prop="coffee",then=["point","hall"],face=-1)],
  card=dict(big="CAMBRIDGE 1991",sub="COMPUTER SCIENTISTS",at="nineteen",color="mint"),
  say="In nineteen ninety-one, computer scientists at Cambridge University worked far from the coffee pot, down the hall."),
 dict(part="esc1",level=1,loc=CAFE2,cam=C("mid",["nerd","pal"],12,"in",focus="nerd",dist=4.6),
  cams=[["empty",C("close","nerd",-12,"push",focus="nerd")]],
  cast=[dict(id="nerd",at=[-0.7,-1.2],enter=[-3,0],pose="sad",prop="coffeepot:empty",then=["angry","empty"],face=1),
        dict(id="pal",at=[1.0,-1.2],enter=[3,0],pose="shrug",then=["facepalm","empty"],face=-1)],
  card=dict(big="EMPTY AGAIN",sub="A LONG WALK FOR NOTHING",at="empty",color="berry"),
  say="Again and again, they walked all the way there, and the pot was empty."),
 dict(part="esc2",level=2,loc=LAB,cam=C("mid",["nerd","pal"],-12,"in",focus="nerd",dist=4.8),
  cams=[["screen",C("close","nerd",12,"in",focus="nerd")]],
  cast=[dict(id="nerd",at=[-0.8,-1.2],pose="type",prop="laptop",then=["excited","screen"],face=1),
        dict(id="pal",at=[1.0,-1.2],pose="point",prop="coffeepot",then=["cheer","screen"],face=-1)],
  card=dict(big="CAMERA!",sub="POINTED AT THE POT",at="camera",color="lemon"),
  say="So they pointed a camera at the pot and wrote a program. Now the pot showed up on every computer screen in the building."),
 dict(part="esc3",level=3,loc=NEWS,cam=C("wide",["nerd","pal","fan"],10,"push",focus="nerd",dist=7),
  cams=[["strangers",C("mid","fan",-14,"in",focus="fan")]],
  cast=[dict(id="nerd",at=[-1.8,-1.4],pose="proud",prop="coffeepot",then=["wave","strangers"],face=1),
        dict(id="pal",at=[-0.3,-1.4],pose="laugh",then=["clap","strangers"],face=1),
        dict(id="fan",at=[1.6,-1.4],enter=[3,0],pose="excited",prop="laptop",then=["cheer","strangers"],face=-1)],
  card=dict(big="ON THE WEB",sub="NOVEMBER 1993",at="web",color="mint"),
  say="In nineteen ninety-three it went on the web. Strangers all over the world watched a coffee pot, millions of times."),
 dict(part="yousee",loc=LAB,cam=C("mid",["nerd"],-10,"push",focus="nerd",dist=4.4),
  cams=[["tiny",C("close","nerd",12,"in",focus="nerd")]],
  cast=[dict(id="nerd",at=[0.0,-1.2],pose="point",prop="laptop",then=["shrug","tiny"],face=-1)],
  card=dict(big="TINY + GRAY",sub="NOTHING EVER HAPPENED",at="tiny",color="berry"),
  say="You see, the picture was tiny and gray. Most of the time, nothing happened at all."),
 dict(part="payoff",loc=MUS,cam=C("wide",["nerd","pal","fan"],8,"push",focus="nerd",dist=6.6),
  cams=[["pounds",C("mid","pal",-12,"in",focus="pal")]],
  cast=[dict(id="nerd",at=[-1.6,-1.4],pose="cheer",prop="coffeepot",then=["proud","pounds"],face=1),
        dict(id="pal",at=[0.0,-1.4],pose="count",prop="money",then=["laugh","pounds"],face=1),
        dict(id="fan",at=[1.7,-1.4],pose="shock",then=["facepalm","pounds"],face=-1)],
  card=dict(big="3,350 POUNDS",sub="FOR THE LAST COFFEE MACHINE",at="three",until="pounds",color="lemon"),
  say="In two thousand one, the camera was switched off, and the coffee machine sold online for three thousand three hundred fifty pounds."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=MUS,cam=C("mid",["nerd","pal","fan"],0,"out"),
  cast=[dict(id="nerd",at=[-1.6,-1.4],pose="wave",prop="coffeepot",face=1),dict(id="pal",at=[0.0,-1.4],pose="wave",face=1),dict(id="fan",at=[1.7,-1.4],pose="wave",face=-1)],say="")
]
save('2027-05-03',{"style":"cine","slug":"first_webcam_watched_coffee_pot","length":"medium",
 "highlight":["first webcam","coffee pot","Cambridge","empty","camera","web","millions of times","tiny and gray","sold online"],
 "caps":[["nineteen ninety-one","1991"],["nineteen ninety-three","1993"],["two thousand one","2001"],["three thousand three hundred fifty pounds","£3,350"]],
 "cast":{"nerd":{"preset":"scientist1","hair":"#5a3a22","glasses":True},"pal":{"preset":"coder2","shirt":"#2fd6a3"},"fan":{"preset":"student1","shirt":"#ff8a3d"}},
 "beats":beats})
