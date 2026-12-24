import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
BAKE={"type":"diner","sign":"BAKERY","props":[{"type":"toaster","at":[2.6,-3.2]},{"type":"cookieJar","at":[-2.4,-3.0]}]}
TOWN={"type":"town","sign":"ALBA BAKERY","window":"BREAD"}
FAC={"type":"factory","text":"SPREAD","col":"#8a5230"}
KIT={"type":"diner","sign":"KITCHEN","props":[{"type":"kitchenTable","at":[0.2,-3.8]},{"type":"stove","at":[3.4,-3.6]}]}
PARK={"type":"park","props":[{"type":"flowerBed","at":[2.6,-3.0]}]}
beats=[
 dict(part="hook",loc=BAKE,cam=C("mid",["pietro","kid"],10,"push",focus="pietro",dist=4.8),
  cams=[["ran",C("close","kid",-10,"in",focus="kid")]],
  cast=[dict(id="pietro",at=[-0.8,-1.4],pose="present",prop="jar:SPREAD",then=["proud","ran"],face=1),
        dict(id="kid",at=[0.9,-1.4],enter=[6,0],pose="excited",prop="cookie",then=["cheer","ran"],face=-1)],
  card=dict(big="NO CHOCOLATE",sub="SO HE INVENTED A SPREAD",at=0,color="tang"),
  say="This famous spread was invented because chocolate ran out."),
 dict(part="setup",loc=TOWN,cam=C("wide",["pietro","kid"],-12,"truckR",focus="pietro",dist=6.5),
  cams=[["hard",C("mid","pietro",12,"in",focus="pietro")]],
  cast=[dict(id="pietro",at=[-0.8,-1.2],enter=[-6,0],pose="shrug",then=["sad","hard"],face=1),
        dict(id="kid",at=[1.0,-1.2],enter=[6,0],pose="sad",prop="sign:NO CHOCOLATE",then=["cry","hard"],face=-1)],
  card=dict(big="1946",sub="ITALY AFTER THE WAR",at="Nineteen",color="lemon"),
  say="Italy, nineteen forty-six. World War Two was over, but chocolate was still very hard to find."),
 dict(part="esc1",level=1,loc=KIT,cam=C("mid",["pietro","helper"],10,"in",focus="pietro",dist=6.4),
  cams=[["hazelnuts",C("close","pietro",-10,"in",focus="pietro")]],
  cast=[dict(id="pietro",at=[-0.8,-3.0],pose="pitch",prop="apple",then=["idea","hazelnuts","proud"],face=1),
        dict(id="helper",at=[0.9,-3.0],enter=[7,-1],pose="type",prop="tablet",then=["think","hazelnuts","cheer"],face=-1)],
  card=dict(big="HAZELNUTS",sub="PIETRO FERRERO, PASTRY MAKER",at="hazelnuts",color="mint"),
  say="So Pietro Ferrero, a pastry maker in the town of Alba, mixed a little chocolate with lots of ground hazelnuts."),
 dict(part="esc2",level=2,loc=FAC,cam=C("mid",["pietro","helper"],-12,"in",focus="helper",dist=5),
  cams=[["block",C("full",["pietro","helper"],10,"push",focus="pietro",dist=6.5)]],
  cast=[dict(id="pietro",at=[-0.8,-1.4],pose="present",prop="jar:SPREAD",then=["point","block","wink"],face=1),
        dict(id="helper",at=[1.0,-1.4],enter=[7,0],pose="count",then=["cheer","block","clap"],face=-1)],
  card=dict(big="300 KG",sub="THE FIRST BATCH, 1946",at="three",color="berry"),
  say="But it came as a solid block. He sold the first three hundred kilograms in nineteen forty-six, and people had to slice it. Then it got creamy."),
 dict(part="esc3",level=3,loc=BAKE,cam=C("mid",["pietro","kid"],10,"in",focus="kid",dist=5),
  cams=[["spread",C("close","kid",-10,"in",focus="kid")]],
  cast=[dict(id="pietro",at=[-0.8,-1.4],pose="present",prop="jar:SPREAD",then=["proud","spread","wave"],face=1),
        dict(id="kid",at=[0.9,-1.4],pose="excited",prop="cookie",then=["dance","spread","cheer"],face=-1)],
  card=dict(big="1951",sub="NOW IT IS SPREADABLE",at="fifty",color="lemon"),
  say="In nineteen fifty-one it became a creamy spread. In nineteen sixty-four, the first jar called Nutella left the factory."),
 dict(part="payoff",loc=PARK,cam=C("mid",["pietro","kid","helper"],10,"in",focus="kid",dist=5.6),
  cams=[["world",C("full",["pietro","kid","helper"],-10,"push",focus="pietro",dist=7)]],
  cast=[dict(id="pietro",at=[-1.2,-1.4],pose="cheer",prop="jar:SPREAD",then=["proud","world"],face=1),
        dict(id="kid",at=[0.2,-1.4],pose="dance",prop="jar:SPREAD",then=["cheer","world"],face=-1),
        dict(id="helper",at=[1.6,-1.4],enter=[7,0],pose="clap",then=["cheer","world"],face=-1)],
  card=dict(big="WORLDWIDE",sub="BORN FROM A SHORTAGE",at="world",color="tang"),
  say="Today it is sold all over the world. And it all began when the chocolate ran out."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=PARK,cam=C("mid",["pietro","kid","helper"],0,"out",dist=6.4),
  cast=[dict(id="pietro",at=[-1.2,-1.4],pose="wave",prop="jar:SPREAD",face=1),dict(id="kid",at=[0.2,-1.4],pose="wave",face=-1),dict(id="helper",at=[1.6,-1.4],pose="wave",face=-1)],say="")
]
save('2027-04-03',{"style":"cine","slug":"nutella_chocolate_ran_out","length":"medium",
 "highlight":["chocolate ran out","hard to find","hazelnuts","solid block","creamy","Nutella","all over the world"],
 "caps":[["nineteen forty-six","1946"],["nineteen fifty-one","1951"],["nineteen sixty-four","1964"],["three hundred kilograms","300 KG"]],
 "cast":{"pietro":{"preset":"chef1","mustache":True,"hat":{"type":"chef","color":"#ffffff"}},"helper":{"preset":"chef2"},"kid":{"preset":"student1","shirt":"#6b4de6"}},
 "beats":beats})
