import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
GAR={"type":"garage","props":[{"type":"cardboardBox","at":[2.6,-3.8]},{"type":"bookStack","at":[-2.6,-3.6]}]}
OFF={"type":"startup","sign":"CADABRA","board":["NAME?"]}
LAW={"type":"boardroom","sign":"LAW OFFICE"}
LIB={"type":"museum","paintings":2,"props":[{"type":"bookStack","at":[2.6,-3.0]},{"type":"globe","at":[-2.6,-3.2]}]}
RIV={"type":"park","props":[{"type":"pond","at":[0,-9],"s":1.6}]}
HQ={"type":"startup","sign":"AMAZON","board":["BOOKS"]}
beats=[
 dict(part="hook",loc=OFF,cam=C("mid",["jeff","lawyer"],10,"push",focus="jeff",dist=5),
  cams=[["cadaver",C("close","lawyer",-10,"in",focus="lawyer")]],
  cast=[dict(id="jeff",at=[-0.8,-2.4],pose="present",prop="sign:CADABRA",then=["proud","cadaver","shock"],face=1),
        dict(id="lawyer",at=[1.0,-2.4],enter=[7,-1],pose="phone",then=["scared","cadaver","facepalm"],face=-1)],
  card=dict(big="CADABRA?!",sub="AMAZON'S FIRST NAME",at=0,color="berry"),
  say="Amazon was almost named Cadabra. Then a lawyer heard cadaver."),
 dict(part="setup",loc=GAR,cam=C("wide",["jeff"],12,"truckL",focus="jeff",dist=6),
  cams=[["magic",C("mid","jeff",-10,"in",focus="jeff")]],
  cast=[dict(id="jeff",at=[-0.4,-3.2],enter=[-6,-1],pose="type",prop="laptop",then=["idea","magic","pitch"],face=1)],
  card=dict(big="AN ONLINE BOOKSTORE",sub="JEFF BEZOS, MID-1990s",at="Jeff",color="lemon"),
  say="In the nineteen nineties, Jeff Bezos wanted to start a giant online bookstore. He picked a magic word from abracadabra, and registered his company as Cadabra."),
 dict(part="mock",level=1,loc=LAW,cam=C("mid",["jeff","lawyer"],-12,"in",focus="lawyer",dist=5.2),
  cams=[["phone",C("close","lawyer",10,"in",focus="lawyer")]],
  cast=[dict(id="jeff",at=[-1.0,-3.4],pose="nervous",then=["confused","phone","sad"],face=1),
        dict(id="lawyer",at=[1.0,-3.4],enter=[7,-1],pose="phone",then=["disgust","phone","shrug"],face=-1)],
  card=dict(big="CAD-A-VER?",sub="THE LAWYER'S WORRY",at="phone",color="tang"),
  say="But his lawyer had a problem. On the phone, Cadabra sounded just like cadaver. That means a dead body."),
 dict(part="esc1",level=2,loc=LIB,cam=C("mid",["jeff","mac"],10,"in",focus="jeff",dist=5.2),
  cams=[["dictionary",C("close","jeff",-10,"push",focus="jeff")]],
  cast=[dict(id="jeff",at=[-0.8,-3.0],pose="think",prop="book",then=["idea","dictionary","excited"],face=1),
        dict(id="mac",at=[0.9,-3.0],enter=[7,-1],pose="point",prop="paper",then=["wink","dictionary","clap"],face=-1)],
  card=dict(big="NEW NAME",sub="SEARCHING THE DICTIONARY",at="dictionary",color="mint"),
  say="So Jeff and his wife went looking for a new name. Jeff browsed the dictionary, all the way through the letter A."),
 dict(part="esc2",level=3,loc=RIV,cam=C("mid",["jeff","mac"],-10,"in",focus="jeff",dist=5.4),
  cams=[["river",C("wide",["jeff","mac"],12,"push",focus="jeff",dist=7)]],
  cast=[dict(id="jeff",at=[-0.8,-2.2],pose="point",prop="globe",then=["cheer","river","proud"],face=1),
        dict(id="mac",at=[0.9,-2.2],pose="cheer",then=["dance","river","clap"],face=-1)],
  card=dict(big="AMAZON",sub="THE BIGGEST RIVER ON EARTH",at="Amazon",color="mint"),
  say="He chose Amazon, the biggest river on Earth, for the biggest bookstore."),
 dict(part="payoff",loc=HQ,cam=C("mid",["jeff","lawyer"],10,"in",focus="jeff",dist=5.6),
  cams=[["relentless",C("close","jeff",-10,"push",focus="jeff")]],
  cast=[dict(id="jeff",at=[-0.9,-1.8],pose="cheer",prop="laptop",then=["wink","relentless","smug"],face=1),
        dict(id="lawyer",at=[1.0,-1.8],enter=[7,0],pose="clap",then=["laugh","relentless","thumbs"],face=-1)],
  card=dict(big="RELENTLESS.COM",sub="STILL GOES TO AMAZON",at="relentless",color="lemon"),
  say="He even bought another name, relentless dot com. Type it in, and it still takes you to Amazon today."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=HQ,cam=C("mid",["jeff","lawyer"],0,"out",dist=6.2),
  cast=[dict(id="jeff",at=[-0.9,-1.8],pose="wave",prop="laptop",face=1),dict(id="lawyer",at=[1.0,-1.8],pose="wave",face=-1)],say="")
]
save('2027-04-08',{"style":"cine","slug":"amazon_almost_cadabra","length":"medium",
 "highlight":["Cadabra","cadaver","new name","Amazon","biggest river","relentless dot com"],
 "caps":[["relentless dot com","RELENTLESS.COM"]],
 "cast":{"jeff":{"preset":"founder1","hair":"#2a1a10","hairStyle":"bald","skin":"#f2c4a0"},"lawyer":{"preset":"lawyer1"},"mac":{"preset":"founder2"}},
 "beats":beats})
