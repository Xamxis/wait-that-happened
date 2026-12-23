from b5_common import *
SCH={"type":"school","board":["LOGO WANTED","$35?"],"props":[{"type":"easel","at":[2.4,-3.4]}]}
OFF={"type":"startup","sign":"BLUE RIBBON","board":["NEED A LOGO!"],"props":[{"type":"workbench","at":[2.2,-3.6]}]}
DESK={"type":"startup","sign":"5 IDEAS","board":["STRIPE?","$35"]}
SHOP={"type":"supermarket","sign":"SHOES","props":[{"type":"cardboardBox","at":[-2.0,-3.4]},{"type":"giftBox","at":[2.3,-3.6]}]}
HQ={"type":"startup","sign":"RING + SHARES","board":["THANK YOU!"]}
STAD={"type":"stadium","score":"RUN!","props":[{"type":"podium","at":[0.2,-3.8]}]}
beats=[
 dict(part="hook",loc=DESK,cam=C("mid",["car","phil"],10,"push",focus="car",dist=5),
  cams=[["dollars",C("close","car",-10,"in",focus="car")]],
  cast=[dict(id="car",at=[-0.8,-2.4],pose="present",prop="cheque:$35",then=["proud","dollars"],face=1),
        dict(id="phil",at=[0.9,-2.4],enter=[7,-1],pose="shock",prop="sneaker:#ff8a3d",then=["surprised","dollars"],face=-1)],
  card=dict(big="ONLY $35!",sub="THE FAMOUS SWOOSH",at=0,color="lemon"),
  say="Nike's famous logo cost just thirty-five dollars."),
 dict(part="setup",loc=OFF,cam=C("mid",["phil","car"],-10,"truckR",focus="phil",dist=5.2),
  cams=[["Carolyn",C("mid",["phil","car"],10,"in",focus="car")]],
  cast=[dict(id="phil",at=[-0.8,-2.8],enter=[-7,-1],pose="pitch",prop="sneaker:#ff8a3d",then=["point","needed","wave","Carolyn"],face=1),
        dict(id="car",at=[0.8,-2.8],enter=[7,-1],pose="wave",prop="book:#6b4de6",then=["excited","Carolyn"],face=-1)],
  card=dict(big="1971",sub="NEEDED A LOGO FOR SHOES",at="Nineteen",color="mint"),
  say="Nineteen seventy-one. Phil Knight sold running shoes and needed a logo, so he hired a design student, Carolyn Davidson."),
 dict(part="esc1",level=1,loc=SCH,cam=C("mid",["car","kid"],10,"in",focus="car",dist=4.8),
  cams=[["shoe",C("close","car",-10,"in",focus="car")]],
  cast=[dict(id="car",at=[-0.8,-3.8],pose="write",prop="pen",then=["present","tissue","think","shoe"],face=1),
        dict(id="kid",at=[0.9,-3.6],enter=[7,-1],pose="point",prop="sneaker:#2fd6a3",then=["excited","shoe"],face=-1)],
  card=dict(big="5 IDEAS",sub="DRAWN ON TISSUE PAPER",at="five",color="lemon"),
  say="She drew five ideas on tissue paper and held them up to a shoe to see how they looked."),
 dict(part="mock",level=2,loc=DESK,cam=C("mid",["phil","car"],10,"in",focus="phil",dist=4.8),
  cams=[["grow",C("close","phil",-10,"in",focus="phil")]],
  cast=[dict(id="car",at=[-0.8,-2.4],pose="present",prop="paper",then=["nervous","love"],face=1),
        dict(id="phil",at=[0.9,-2.4],pose="think",prop="sneaker:#ff8a3d",then=["cross","don't","shrug","grow"],face=-1)],
  card=dict(big="NOT LOVED",sub="\"IT WILL GROW ON ME\"",at="don't",color="berry"),
  say="Knight looked at the stripe and said, I don't love it, but maybe it will grow on me."),
 dict(part="esc2",level=2,loc=DESK,cam=C("mid",["car","phil"],-10,"in",focus="car",dist=4.8),
  cams=[["thirty",C("close","car",10,"in",focus="car")]],
  cast=[dict(id="car",at=[-0.8,-2.4],pose="write",prop="cheque:$35",then=["present","bill","cheer","thirty"],face=1),
        dict(id="phil",at=[0.9,-2.4],pose="count",prop="money",then=["thumbs","thirty"],face=-1)],
  card=dict(big="$35",sub="HER BILL",at="Her",color="mint"),
  say="Her bill was thirty-five dollars. Knight paid it, and the stripe went onto the shoes."),
 dict(part="esc3",level=3,loc=STAD,cam=C("full",["run","run2"],15,"truckL",focus="run",dist=7),
  cams=[["Swoosh",C("mid",["run","run2"],-10,"in",focus="run")]],
  cast=[dict(id="run",at=[-0.8,-2.2],enter=[-7,-1],run=True,pose="excited",prop="sneaker:#ff8a3d",then=["run","Swoosh","cheer"],face=1),
        dict(id="run2",at=[1.2,-2.4],enter=[-8,-1],run=True,pose="run",prop="sneaker:#2fd6a3",then=["dance","Swoosh"],face=1)],
  card=dict(big="SWOOSH",sub="THE STRIPE GOT FAMOUS",at="Swoosh",color="lemon"),
  say="That little stripe became the Swoosh, and runners everywhere wore it."),
 dict(part="payoff",loc=HQ,cam=C("mid",["car","phil"],10,"in",focus="car",dist=5),
  cams=[["famous",C("full",["car","phil","clerk"],-10,"push",focus="car",dist=6.8)]],
  cast=[dict(id="car",at=[-0.9,-2.6],pose="present",prop="trophy",then=["proud","Later","cheer","famous"],face=1),
        dict(id="phil",at=[0.4,-2.6],pose="clap",prop="giftBox",then=["cheer","famous"],face=-1),
        dict(id="clerk",at=[1.8,-2.6],enter=[8,-1],pose="shock",then=["clap","famous"],face=-1)],
  card=dict(big="RING + SHARES",sub="GIFT YEARS LATER",at="Later",color="mint"),
  say="Years later, Nike gave her a gold Swoosh ring and some company shares. A thirty-five dollar bill, for one of the most famous logos on Earth."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=HQ,cam=C("mid",["car","phil","clerk"],0,"out",dist=6.2),
  cast=[dict(id="car",at=[-0.9,-2.6],pose="wave",prop="trophy",face=1),dict(id="phil",at=[0.4,-2.6],pose="wave",prop="sneaker:#ff8a3d",face=-1),dict(id="clerk",at=[1.8,-2.6],pose="cheer",face=-1)],say="")
]
story={"style":"cine","slug":"nike_swoosh_35_dollars","length":"medium",
 "highlight":["thirty-five dollars","logo","Carolyn Davidson","tissue paper","don't love it","grow on me","Swoosh","gold"],
 "caps":[["thirty-five dollars","$35"],["thirty-five dollar","$35"],["Nineteen seventy-one","1971"]],
 "cast":{"car":{"preset":"student2","lashes":True,"hairStyle":"long","hair":"#5a3a22","shirt":"#ff4f7b"},
  "phil":{"preset":"coach2","hat":None,"lashes":False,"earrings":False,"glasses":False,"hairStyle":"slick","hair":"#c9b27a","jacket":"#2fd6a3"},
  "kid":{"preset":"student1","shirt":"#6b4de6"},"clerk":{"preset":"ceo1","jacket":"#3a3356"},
  "run":{"preset":"soccer1"},"run2":{"preset":"basketball1"}},
 "beats":beats}
save('2027-03-29',story)
