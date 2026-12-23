from b5_common import *
FIELD={"type":"park","props":[{"type":"hayBale","at":[2.4,-3.4]},{"type":"woodFence","at":[-3,-4.6]}]}
SKY={"type":"park","golden":True,"props":[{"type":"kite","at":[-2.0,-6.0]},{"type":"flagPole","at":[3,-5]}]}
DIN={"type":"diner","props":[{"type":"jukebox","at":[2.8,-4.4]}]}
OFF={"type":"startup","sign":"FACTS","board":["WHO IS FASTEST?","BIGGEST? TALLEST?"],"props":[{"type":"bookStack","at":[2.4,-3.6]}]}
FACT={"type":"factory","text":"BREWERY","props":[{"type":"pallet","at":[2.2,-3.4]}]}
SHOP={"type":"diner","props":[{"type":"coffeeCup","at":[-2.4,-3.4]},{"type":"jukebox","at":[2.8,-4.4]}]}
STORE={"type":"supermarket","sign":"BOOKS","props":[{"type":"bookStack","at":[-2.2,-3.4]},{"type":"cardboardBox","at":[2.3,-3.6]}]}
beats=[
 dict(part="hook",loc=FIELD,cam=C("mid",["hugh","pal"],10,"push",focus="hugh",dist=5.2),
  cams=[["bird",C("close","hugh",-10,"in",focus="hugh")]],
  cast=[dict(id="hugh",at=[-0.8,-2.4],pose="point",prop="bird:#c9a24a",then=["angry","bird"],face=1),
        dict(id="pal",at=[0.9,-2.4],enter=[7,-1],pose="cross",then=["laugh","bird"],face=-1)],
  card=dict(big="A BIRD?!",sub="THE START OF GUINNESS RECORDS",at=0,color="lemon"),
  say="A fight about one fast bird created the Guinness World Records."),
 dict(part="setup",loc=SKY,cam=C("mid",["hugh","pal"],-10,"truckR",focus="hugh",dist=5.4),
  cams=[["missed",C("mid",["hugh","pal"],10,"in",focus="hugh")]],
  cast=[dict(id="hugh",at=[-0.8,-2.4],enter=[-7,-1],pose="point",prop="bird:#c9a24a",then=["shock","missed","sad"],face=1),
        dict(id="pal",at=[0.9,-2.4],enter=[7,-1],pose="shrug",then=["think","missed"],face=-1)],
  card=dict(big="1951",sub="HUNTING TRIP IN IRELAND",at="Nineteen",color="mint"),
  say="Nineteen fifty-one, Ireland. Hugh Beaver, boss of the Guinness brewery, missed a shot at a fast bird. Everyone wondered: which bird is the fastest?"),
 dict(part="mock",level=1,loc=DIN,cam=C("mid",["hugh","pal","pal2"],10,"in",focus="hugh",dist=5.4),
  cams=[["book",C("mid",["pal","pal2"],-10,"in",focus="pal")]],
  cast=[dict(id="hugh",at=[-1.2,-2.6],pose="slam",then=["angry","answer","think","book"],face=1),
        dict(id="pal",at=[0.3,-2.6],pose="point",then=["laugh","answer","shrug","book"],face=-1),
        dict(id="pal2",at=[1.7,-2.6],enter=[8,-1],pose="cross",then=["smug","answer"],face=-1)],
  card=dict(big="WHO IS RIGHT?",sub="NO BOOK HAD THE ANSWER",at="answer",color="berry"),
  say="They argued all night, but no book had the answer."),
 dict(part="esc1",level=1,loc=FACT,cam=C("mid",["hugh","pal"],10,"in",focus="hugh",dist=4.8),
  cams=[["facts",C("close","hugh",-10,"in",focus="hugh")]],
  cast=[dict(id="hugh",at=[-0.8,-2.6],pose="think",prop="book:#2a5bd8",then=["idea","pubs","pitch","facts"],face=1),
        dict(id="pal",at=[0.9,-2.6],enter=[7,-1],pose="clap",then=["cheer","facts"],face=-1)],
  card=dict(big="GREAT IDEA",sub="A BOOK OF FACTS",at="pubs",color="lemon"),
  say="Beaver had an idea. Guests in pubs argue about things like this every night. He wanted a book that settles it."),
 dict(part="esc2",level=2,loc=OFF,cam=C("mid",["tw1","tw2"],10,"in",focus="tw1",dist=5),
  cams=[["hours",C("mid",["tw1","tw2"],-10,"in",focus="tw2")]],
  cast=[dict(id="tw1",at=[-0.8,-3.8],pose="type",prop="laptop",then=["write","twins","excited","hours"],face=1),
        dict(id="tw2",at=[0.9,-3.8],enter=[7,-1],pose="write",prop="pen",then=["think","twins","dizzy","hours"],face=-1)],
  card=dict(big="TWIN BROTHERS",sub="NORRIS + ROSS McWHIRTER",at="twins",color="mint"),
  say="He hired twin brothers, Norris and Ross McWhirter, to collect the facts. They worked super long hours."),
 dict(part="esc3",level=3,loc=DIN,cam=C("mid",["tw1","pal"],10,"in",focus="tw1",dist=5.2),
  cams=[["waterproof",C("close","pal",-10,"in",focus="pal")]],
  cast=[dict(id="tw1",at=[-0.8,-2.6],pose="present",prop="book:#d8302a",then=["proud","free","cheer","waterproof"],face=1),
        dict(id="pal",at=[0.9,-2.6],enter=[7,-1],pose="excited",prop="coffee",then=["wink","waterproof","laugh"],face=-1)],
  card=dict(big="FREE!",sub="WATERPROOF COVERS",at="free",color="sky"),
  say="The first books were given away free in pubs, with waterproof covers in case somebody spilled a drink."),
 dict(part="payoff",loc=STORE,cam=C("mid",["hugh","pal","kid"],10,"in",focus="hugh",dist=5.6),
  cams=[["bird",C("full",["hugh","pal","kid"],-10,"push",focus="kid",dist=7)]],
  cast=[dict(id="hugh",at=[-1.2,-2.6],pose="present",prop="book:#d8302a",then=["proud","Christmas","cheer"],face=1),
        dict(id="pal",at=[0.2,-2.6],pose="excited",prop="money",then=["count","bird"],face=-1),
        dict(id="kid",at=[1.6,-2.6],enter=[8,-1],run=True,pose="cheer",prop="bird:#c9a24a",then=["dance","bird"],face=-1)],
  card=dict(big="100M+ SOLD",sub="A BESTSELLER BY CHRISTMAS 1955",at="Christmas",color="lemon"),
  say="By Christmas nineteen fifty-five, it was a bestseller. More than one hundred million copies have been sold. All because of one speedy bird."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=STORE,cam=C("mid",["hugh","pal","kid"],0,"out",dist=6.4),
  cast=[dict(id="hugh",at=[-1.2,-2.6],pose="wave",prop="book:#d8302a",face=1),dict(id="pal",at=[0.2,-2.6],pose="cheer",face=-1),dict(id="kid",at=[1.6,-2.6],pose="wave",prop="bird:#c9a24a",face=-1)],say="")
]
story={"style":"cine","slug":"guinness_records_bird_argument","length":"medium",
 "highlight":["fast bird","Guinness","Hugh Beaver","fastest","twin brothers","free","waterproof","bestseller","one hundred million"],
 "caps":[["Nineteen fifty-one","1951"],["Nineteen fifty-five","1955"],["one hundred million","100M+"]],
 "cast":{"hugh":{"preset":"ceo1","jacket":"#2f6a4a","mustache":True,"hair":"#cfcfd8"},"pal":{"preset":"grandpa1"},"pal2":{"preset":"farmer1"},
  "tw1":{"preset":"reporter1","shirt":"#ffd23f"},"tw2":{"preset":"reporter1","shirt":"#ff8a3d","hair":"#2a1a10"},"kid":{"preset":"student1","shirt":"#6b4de6"}},
 "beats":beats}
save('2027-04-01',story)
