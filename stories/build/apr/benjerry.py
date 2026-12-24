import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
DIN={"type":"diner","sign":"ICE CREAM","props":[{"type":"icecream","at":[2.6,-3.2]}]}
SCH={"type":"school","board":["ICE CREAM COURSE"]}
GAS={"type":"town","sign":"ICE CREAM","window":"OPEN","golden":True}
KIT={"type":"diner","sign":"TASTE TEST","props":[{"type":"fridge","at":[3.2,-3.6]},{"type":"kitchenTable","at":[0.2,-3.8]}]}
PARK={"type":"park","props":[{"type":"foodCart","at":[3.0,-3.8]}]}
beats=[
 dict(part="hook",loc=DIN,cam=C("mid",["ben","jerry"],10,"push",focus="ben",dist=5),
  cams=[["smell",C("close","ben",-10,"in",focus="ben")]],
  cast=[dict(id="ben",at=[-0.8,-1.4],pose="present",prop="cone:#8a5230",then=["proud","smell","smug"],face=1),
        dict(id="jerry",at=[0.9,-1.4],enter=[6,0],pose="excited",prop="cone:#ff4f7b",then=["cheer","smell","dance"],face=-1)],
  card=dict(big="NO SMELL!",sub="BUT HE MADE ICE CREAM",at=0,color="mint"),
  say="This famous ice cream was started by a man who cannot smell."),
 dict(part="setup",loc=SCH,cam=C("mid",["ben","jerry"],12,"in",focus="ben",dist=5.4),
  cams=[["mail",C("close","jerry",-10,"in",focus="jerry")]],
  cast=[dict(id="ben",at=[-0.8,-3.4],enter=[-6,-1],pose="write",prop="paper",then=["think","mail","proud"],face=1),
        dict(id="jerry",at=[1.0,-3.4],enter=[6,-1],pose="point",prop="book",then=["wink","mail","clap"],face=-1)],
  card=dict(big="BY MAIL",sub="PENN STATE ICE CREAM COURSE",at="mail",color="lemon"),
  say="Ben Cohen and Jerry Greenfield were friends. They learned to make ice cream from a mail-order course."),
 dict(part="mock",level=1,loc=GAS,cam=C("wide",["ben","jerry"],-12,"truckR",focus="ben",dist=6.5),
  cams=[["gas",C("mid",["ben","jerry"],10,"in",focus="jerry")]],
  cast=[dict(id="ben",at=[-0.8,-1.2],enter=[-6,0],pose="present",prop="sign:OPEN",then=["cheer","gas","wave"],face=1),
        dict(id="jerry",at=[1.0,-1.2],enter=[6,0],pose="excited",prop="cone:#ffd23f",then=["dance","gas","proud"],face=-1)],
  card=dict(big="MAY 5, 1978",sub="AN OLD GAS STATION",at="May",color="tang"),
  say="On May fifth, nineteen seventy-eight, they opened a shop in an old gas station in Burlington. They had twelve thousand dollars."),
 dict(part="esc1",level=2,loc=KIT,cam=C("mid",["ben","jerry"],10,"in",focus="ben",dist=5.6),
  cams=[["taste",C("close","ben",-10,"in",focus="ben")]],
  cast=[dict(id="ben",at=[-0.8,-3.0],pose="think",prop="cone:#8a5230",then=["confused","taste","shrug"],face=1),
        dict(id="jerry",at=[0.9,-3.0],enter=[7,-1],pose="pitch",prop="cone:#ff4f7b",then=["point","taste","laugh"],face=-1)],
  card=dict(big="ANOSMIA",sub="BEN HAS NO SENSE OF SMELL",at="Ben",color="mint"),
  say="But Ben has almost no sense of smell, so he cannot enjoy flavor much. He loves how ice cream feels in his mouth."),
 dict(part="esc2",level=3,loc=KIT,cam=C("mid",["ben","jerry"],-10,"in",focus="ben",dist=5.4),
  cams=[["chunks",C("close","ben",10,"push",focus="ben")]],
  cast=[dict(id="ben",at=[-0.8,-3.0],pose="excited",prop="cookie",then=["idea","chunks","cheer"],face=1),
        dict(id="jerry",at=[0.9,-3.0],pose="surprised",prop="candybar",then=["wink","chunks","dance"],face=-1)],
  card=dict(big="BIG CHUNKS",sub="COOKIES, CANDY, FUDGE",at="chunks",color="berry"),
  say="So he asked for big chunks in every scoop: cookies, candy and fudge. The company says that is where its chunky style comes from."),
 dict(part="payoff",loc=PARK,cam=C("mid",["ben","jerry","kid"],10,"in",focus="ben",dist=7.2),
  cams=[["chunk",C("full",["ben","jerry","kid"],-10,"push",focus="kid",dist=7)]],
  cast=[dict(id="ben",at=[-1.2,-1.6],pose="proud",prop="cone:#8a5230",then=["cheer","chunk"],face=1),
        dict(id="jerry",at=[0.2,-1.6],pose="dance",prop="cone:#ff4f7b",then=["clap","chunk"],face=-1),
        dict(id="kid",at=[1.6,-1.6],enter=[7,0],pose="cheer",prop="cone:#2fd6a3",then=["laugh","chunk"],face=-1)],
  card=dict(big="CHUNKS!",sub="NO SMELL NEEDED",at="chunk",color="lemon"),
  say="He cannot smell the ice cream, but he made it famous for its chunks."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=PARK,cam=C("mid",["ben","jerry","kid"],0,"out",dist=7.4),
  cast=[dict(id="ben",at=[-1.2,-1.6],pose="wave",prop="cone:#8a5230",face=1),dict(id="jerry",at=[0.2,-1.6],pose="wave",face=-1),dict(id="kid",at=[1.6,-1.6],pose="wave",prop="cone:#2fd6a3",face=-1)],say="")
]
save('2027-04-09',{"style":"cine","slug":"ben_jerrys_cannot_smell_chunks","length":"medium",
 "highlight":["cannot smell","mail-order course","gas station","no sense of smell","feels in his mouth","big chunks","chunks"],
 "caps":[["nineteen seventy-eight","1978"],["twelve thousand dollars","$12,000"]],
 "cast":{"ben":{"preset":"founder1","hairStyle":"curly","hair":"#4a3020","beard":True,"shirt":"#2fd6a3"},"jerry":{"preset":"clerk1","hairStyle":"afro","hair":"#4a3020"},"kid":{"preset":"student2","shirt":"#ff8a3d"}},
 "beats":beats})
