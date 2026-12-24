import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
SHOP={"type":"town","sign":"BARBER","window":"UNO"}
LIV={"type":"living","tv":False,"props":[{"type":"armchair","at":[-2.8,-3.4]},{"type":"lampFloor","at":[2.6,-4.2]}]}
LIV2={"type":"living","tv":False,"props":[{"type":"lampFloor","at":[-2.6,-4.2]},{"type":"armchair","at":[2.8,-3.4]}]}
SCH={"type":"school","board":["CRAZY 8"],"props":[]}
OFF={"type":"hq","sign":"GAMES"}
PARK={"type":"park","props":[{"type":"flowerBed","at":[2.6,-3.0]},{"type":"sunflower","at":[-2.8,-3.2]}]}
beats=[
 dict(part="hook",loc=SHOP,cam=C("mid",["merle","son"],12,"push",focus="merle",dist=4.8),
  cams=[["fight",C("close","merle",-10,"in",focus="merle")]],
  cast=[dict(id="merle",at=[0.5,-1.2],pose="present",prop="cards:uno",then=["angry","fight"],face=-1),
        dict(id="son",at=[-0.9,-1.2],pose="angry",prop="cards",then=["cross","fight"],face=1)],
  card=dict(big="A BARBER'S GAME",sub="UNO",at=0,color="lemon"),
  say="A barber invented UNO because of a fight over rules."),
 dict(part="setup",loc=LIV,cam=C("wide",["merle","son"],-10,"truckR",focus="merle",dist=6),
  cams=[["Crazy",C("mid","merle",12,"in",focus="merle")]],
  cast=[dict(id="merle",at=[-0.8,-1.2],enter=[-3,0],pose="point",prop="cards",then=["angry","Crazy"],face=1),
        dict(id="son",at=[1.2,-1.2],enter=[3,0],pose="slam",prop="cards",then=["shrug","Crazy"],face=-1)],
  card=dict(big="OHIO 1971",sub="CRAZY EIGHTS RULES",at="nineteen",color="mint"),
  say="Merle Robbins cut hair in Ohio. In nineteen seventy-one, he argued with his son about the rules of Crazy Eights."),
 dict(part="esc1",level=1,loc=LIV2,cam=C("mid",["merle","son"],12,"in",focus="merle",dist=4.6),
  cams=[["Spanish",C("close","merle",-12,"push",focus="merle")]],
  cast=[dict(id="merle",at=[-0.7,-1.2],pose="think",prop="paper",then=["write","game","excited","Spanish"],face=1),
        dict(id="son",at=[1.0,-1.2],pose="confused",then=["think","Spanish"],face=-1)],
  card=dict(big="NEW GAME",sub="UNO = \"ONE\" IN SPANISH",at="UNO",color="berry"),
  say="So Merle made up a new card game to end the fight. He named it UNO, which is Spanish for one."),
 dict(part="esc2",level=2,loc=SHOP,cam=C("mid",["merle","kid"],-12,"in",focus="merle",dist=4.8),
  cams=[["barbershop",C("close","kid",12,"in",focus="kid")]],
  cast=[dict(id="merle",at=[-0.8,-1.2],pose="present",prop="cards:uno",then=["pitch","barbershop"],face=1),
        dict(id="kid",at=[1.0,-1.2],enter=[3,0],pose="excited",prop="cards:uno",then=["cheer","barbershop"],face=-1)],
  card=dict(big="IN HIS SHOP",sub="THE FIRST DECKS",at="barbershop",color="lemon"),
  say="He sold the first decks right from his barbershop."),
 dict(part="esc3",level=3,loc=OFF,cam=C("mid",["merle","boss"],10,"push",focus="merle",dist=4.4),
  cams=[["fifty",C("close","merle",-14,"in",focus="merle")]],
  cast=[dict(id="merle",at=[-0.7,-1.2],pose="write",prop="contract",then=["proud","fifty"],face=1),
        dict(id="boss",at=[1.0,-1.2],pose="count",prop="money",then=["cheer","fifty"],face=-1)],
  card=dict(big="$50,000",sub="+ 10 CENTS PER GAME",at="fifty",color="mint"),
  say="Soon a company wanted it. In nineteen seventy-two, Merle sold UNO for fifty thousand dollars, plus ten cents for every game."),
 dict(part="yousee",loc=PARK,cam=C("mid",["kid","son"],-12,"in",focus="kid",dist=4.6),
  cams=[["million",C("close","kid",14,"push",focus="kid")]],
  cast=[dict(id="kid",at=[-0.4,-1.2],pose="cheer",prop="cards:uno",then=["laugh","million"],face=1),
        dict(id="son",at=[1.2,-1.2],pose="excited",prop="cards:uno",then=["dance","million"],face=-1)],
  card=dict(big="100 MILLION+",sub="DECKS SOLD",at="hundred",color="lemon"),
  say="Today, more than one hundred million decks have been sold, and families still argue while they play it."),
 dict(part="payoff",loc=LIV,cam=C("wide",["merle","son","kid"],8,"push",focus="merle",dist=6.6),
  cams=[["rules",C("mid","merle",-12,"in",focus="merle")]],
  cast=[dict(id="merle",at=[-1.6,-1.4],pose="laugh",prop="cards:uno",then=["proud","rules"],face=1),
        dict(id="son",at=[0.0,-1.4],pose="laugh",prop="cards:uno",then=["smug","rules"],face=1),
        dict(id="kid",at=[1.7,-1.4],pose="cheer",prop="cards:uno",then=["dance","rules"],face=-1)],
  card=dict(big="ONE FIGHT",sub="ONE HUGE GAME",at="fight",until="rules",color="mint"),
  say="All because a barber and his son could not agree on the rules."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=LIV,cam=C("mid",["merle","son","kid"],0,"out"),
  cast=[dict(id="merle",at=[-1.6,-1.4],pose="wave",prop="cards:uno",face=1),dict(id="son",at=[0.0,-1.4],pose="wave",face=1),dict(id="kid",at=[1.7,-1.4],pose="wave",prop="cards:uno",face=-1)],say="")
]
save('2027-05-04',{"style":"cine","slug":"uno_barber_sold_for_50000","length":"medium",
 "highlight":["barber","UNO","fight","Crazy Eights","Spanish for one","barbershop","fifty thousand dollars","ten cents","rules"],
 "caps":[["nineteen seventy-one","1971"],["nineteen seventy-two","1972"],["fifty thousand dollars","$50,000"],["one hundred million","100 MILLION"]],
 "cast":{"merle":{"preset":"grandpa1","outfit":"apron","hair":"#8a8a8a","mustache":True},"son":{"preset":"teacher1","shirt":"#2f6ad6"},"kid":{"preset":"student1","shirt":"#ff8a3d"},"boss":{"preset":"ceo1","jacket":"#3a3356"}},
 "beats":beats})
