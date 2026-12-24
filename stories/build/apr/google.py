import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
LAB={"type":"lab","board":["BACKRUB"],"props":[{"type":"serverRack","at":[2.6,-3.8]},{"type":"oldComputer","at":[-2.4,-3.6]}]}
LAB2={"type":"lab","board":["1 + 100 ZEROS"],"props":[{"type":"globe","at":[2.4,-3.4]}]}
SCH={"type":"school","board":["GOOGOL?"]}
OFFICE={"type":"startup","sign":"DOMAIN CHECK","board":["google.com ?"]}
HQ={"type":"startup","sign":"SEARCH","board":["GOOGLE"]}
beats=[
 dict(part="hook",loc=OFFICE,cam=C("mid",["sean","larry"],10,"push",focus="sean",dist=5),
  cams=[["mistake",C("close","sean",-10,"in",focus="sean")]],
  cast=[dict(id="sean",at=[-0.8,-2.4],pose="type",prop="laptop",then=["shock","mistake","facepalm"],face=1),
        dict(id="larry",at=[1.0,-2.4],enter=[7,-1],pose="point",then=["laugh","mistake","cheer"],face=-1)],
  card=dict(big="A TYPO!",sub="HOW GOOGLE GOT ITS NAME",at=0,color="berry"),
  say="The name Google is a spelling mistake."),
 dict(part="setup",loc=LAB,cam=C("wide",["larry","sergey"],12,"truckL",focus="larry",dist=6.5),
  cams=[["BackRub",C("mid","sergey",-10,"in",focus="sergey")]],
  cast=[dict(id="larry",at=[-0.9,-2.6],enter=[-7,-1],pose="type",prop="laptop",then=["think","BackRub","nervous"],face=1),
        dict(id="sergey",at=[0.9,-2.6],enter=[7,-1],pose="point",then=["laugh","BackRub","shrug"],face=-1)],
  card=dict(big="1997",sub="TWO STUDENTS AT STANFORD",at="Nineteen",color="lemon"),
  say="Nineteen ninety-seven. Two students at Stanford, Larry Page and Sergey Brin, built a search engine. They called it BackRub."),
 dict(part="mock",level=1,loc=SCH,cam=C("mid",["larry","sean"],-12,"in",focus="sean",dist=5),
  cams=[["googolplex",C("close","sean",10,"in",focus="sean")]],
  cast=[dict(id="larry",at=[-0.8,-3.6],pose="facepalm",then=["think","silly","idea"],face=1),
        dict(id="sean",at=[0.9,-3.6],enter=[7,-1],pose="pitch",then=["point","googolplex","smug"],face=-1)],
  card=dict(big="BACKRUB?",sub="A SILLY NAME",at="silly",color="tang"),
  say="That name was silly, so they needed a new one. Their friend Sean Anderson suggested googolplex, a giant number."),
 dict(part="esc1",level=2,loc=LAB2,cam=C("mid",["larry","sean"],10,"in",focus="larry",dist=5.2),
  cams=[["zeros",C("close","larry",-10,"push",focus="larry")]],
  cast=[dict(id="larry",at=[-0.8,-3.0],pose="present",prop="paper",then=["idea","googol","proud","zeros"],face=1),
        dict(id="sean",at=[0.9,-3.0],pose="surprised",then=["think","googol","shock","zeros"],face=-1)],
  card=dict(big="GOOGOL",sub="A 1 WITH 100 ZEROS",at="googol",color="mint"),
  say="Larry liked the shorter word, googol. That is a one followed by one hundred zeros. A gigantic number."),
 dict(part="esc2",level=3,loc=OFFICE,cam=C("mid",["sean","larry"],12,"in",focus="sean",dist=5),
  cams=[["free",C("close","sean",-10,"in",focus="sean")]],
  cast=[dict(id="sean",at=[-0.8,-2.4],pose="type",prop="laptop",then=["nervous","mistake","shock","free"],face=1),
        dict(id="larry",at=[1.0,-2.4],pose="point",then=["think","mistake","excited","free"],face=-1)],
  card=dict(big="G-O-O-G-L-E",sub="TYPED BY MISTAKE",at="mistake",color="berry"),
  say="Sean checked if that web address was free. But he typed it with a mistake: g, o, o, g, l, e. And that spelling was free."),
 dict(part="payoff",loc=HQ,cam=C("mid",["larry","sergey","sean"],10,"in",focus="larry",dist=5.8),
  cams=[["billions",C("full",["larry","sergey","sean"],-10,"push",focus="sean",dist=7)]],
  cast=[dict(id="larry",at=[-1.2,-1.8],pose="cheer",prop="laptop",then=["proud","billions"],face=1),
        dict(id="sergey",at=[0.2,-1.8],pose="dance",then=["cheer","billions"],face=-1),
        dict(id="sean",at=[1.6,-1.8],enter=[7,0],pose="facepalm",then=["laugh","billions"],face=-1)],
  card=dict(big="REGISTERED",sub="SEPTEMBER 15, 1997",at="registered",color="lemon"),
  say="Larry liked it and registered it within hours. Now billions of people use a spelling mistake every day."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=HQ,cam=C("mid",["larry","sergey","sean"],0,"out",dist=6.4),
  cast=[dict(id="larry",at=[-1.2,-1.8],pose="wave",prop="laptop",face=1),dict(id="sergey",at=[0.2,-1.8],pose="wave",face=-1),dict(id="sean",at=[1.6,-1.8],pose="facepalm",face=-1)],say="")
]
save('2027-04-05',{"style":"cine","slug":"google_name_spelling_mistake","length":"medium",
 "highlight":["spelling mistake","BackRub","googol","hundred zeros","mistake","free","registered","billions"],
 "caps":[["Nineteen ninety-seven","1997"],["one hundred zeros","100 ZEROS"]],
 "cast":{"larry":{"preset":"coder1","hair":"#2a1a10"},"sergey":{"preset":"coder2","skin":"#f2c4a0","hair":"#3a2a1a","hairStyle":"swoop"},"sean":{"preset":"student1","shirt":"#2fd6a3","glasses":True}},
 "beats":beats})
