import sys; sys.path.insert(0,'/home/claude/build'); from common import C, save
GAR={"type":"garage","carCol":"#7fd3ff"}
DESERT={"type":"desert"}
LAB={"type":"lab","board":["GOOGLE","SEARCH"]}
NEWS={"type":"startup","sign":"GOOGLE"}
BOARD={"type":"boardroom","sign":"BRAND RULES","screen":"KEEP THE LOGO"}
HQ={"type":"startup","sign":"DOODLES"}
beats=[
 dict(part="hook",loc=DESERT,cam=C("mid",["larry","sergey"],12,"push",focus="larry",dist=5.2),
  cams=[["office",C("close","larry",-10,"in",focus="larry")]],
  cast=[dict(id="larry",at=[-0.8,-1.2],pose="present",prop="laptop",then=["wave","office","cheer","office"],face=1),
        dict(id="sergey",at=[1.0,-1.2],pose="cheer",prop="sign:GONE FISHIN'",then=["dance","office"],face=-1)],
  card=dict(big="OUT OF OFFICE",sub="THE FIRST GOOGLE DOODLE",at=0,color="mint"),
  say="Google's very first Doodle was an out-of-office sign."),
 dict(part="setup",loc=LAB,cam=C("wide",["larry","sergey"],-10,"truckR",focus="larry",dist=6.2),
  cams=[["festival",C("mid",["larry","sergey"],12,"in",focus="sergey")]],
  cast=[dict(id="larry",at=[-1.0,-1.4],enter=[-6,0.5],pose="type",prop="laptop",then=["point","festival","excited","festival"],face=1),
        dict(id="sergey",at=[1.0,-1.4],enter=[7,0],pose="excited",prop="bag",then=["cheer","festival"],face=-1)],
  card=dict(big="AUGUST 1998",sub="OFF TO BURNING MAN",at="August",color="lemon"),
  say="In August nineteen ninety-eight, Google's founders, Larry Page and Sergey Brin, were heading to Burning Man, a festival in the Nevada desert."),
 dict(part="esc1",level=1,loc=NEWS,cam=C("mid",["larry"],-12,"in",focus="larry",dist=4.6),
  cams=[["stick",C("close","larry",10,"push",focus="larry")]],
  cast=[dict(id="larry",at=[-0.4,-1.4],pose="type",prop="laptop",then=["think","away","wink","stick"],face=1)],
  card=dict(big="STICK FIGURE",sub="INSTEAD OF THE SECOND O",at="second",color="berry"),
  say="They wanted people to know they'd be away. So they swapped the second O in the Google logo for a little stick figure."),
 dict(part="mock",level=2,loc=BOARD,cam=C("mid",["expert","larry"],10,"in",focus="expert",dist=5.0),
  cams=[["fun",C("close","larry",-12,"push",focus="larry")]],
  cast=[dict(id="expert",at=[-0.9,-1.2],pose="angry",prop="sign:NO CHANGES",then=["point","never","slam","fun"],face=1),
        dict(id="larry",at=[1.0,-1.2],enter=[7,0],pose="shrug",then=["smug","never","wink","fun"],face=-1)],
  card=dict(big="WHY NOT?",sub="\"WE SHOULD HAVE FUN\"",at="Why",color="lemon"),
  say="Normally, companies never change their logo. The founders just said, why not? Let's have fun with it."),
 dict(part="esc2",level=2,loc=HQ,cam=C("wide",["hwang","larry"],-10,"orbitR",focus="hwang",dist=6.4),
  cams=[["intern",C("mid","hwang",12,"in",focus="hwang")]],
  cast=[dict(id="hwang",at=[-0.8,-1.4],enter=[-6,0],pose="write",prop="tablet",then=["present","intern","cheer","intern"],face=1),
        dict(id="larry",at=[1.2,-1.4],pose="clap",then=["thumbs","intern"],face=-1)],
  card=dict(big="2000",sub="DOODLE #2 BY AN INTERN",at="two",color="mint"),
  say="Two years later, an intern named Dennis Hwang drew the next one, for Bastille Day in France."),
 dict(part="esc3",level=3,loc=NEWS,cam=C("wide",["hwang","larry","sergey"],10,"push",focus="hwang",dist=6.6),
  cams=[["five",C("mid",["larry","sergey"],-12,"in",focus="larry")]],
  cast=[dict(id="hwang",at=[-1.8,-1.6],pose="type",prop="tablet",then=["cheer","five"],face=1),
        dict(id="larry",at=[0.0,-1.6],pose="clap",then=["dance","five"],face=-1),
        dict(id="sergey",at=[1.8,-1.6],enter=[7,0],pose="cheer",then=["dance","five"],face=-1)],
  card=dict(big="5,000+",sub="DOODLES SO FAR",at="more",color="lemon"),
  say="Since then, Google has made more than five thousand Doodles."),
 dict(part="payoff",loc=DESERT,cam=C("wide",["larry","sergey"],8,"push",focus="larry",dist=6.4),
  cams=[["vacation",C("mid",["larry","sergey"],-12,"in",focus="larry")]],
  cast=[dict(id="larry",at=[-1.0,-1.4],pose="proud",prop="sign:OUT OF OFFICE",then=["laugh","vacation"],face=1),
        dict(id="sergey",at=[1.0,-1.4],pose="dance",then=["cheer","vacation"],face=-1)],
  card=dict(big="ALL FROM A TRIP",sub="OUT OF OFFICE",at="vacation",color="mint"),
  say="All of it started with two founders going on vacation."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=DESERT,cam=C("mid",["larry","sergey"],0,"out"),
  cast=[dict(id="larry",at=[-0.9,-1.4],pose="wave",prop="sign:OUT OF OFFICE",face=1),dict(id="sergey",at=[0.9,-1.4],pose="wave",face=-1)],say="")
]
save('2027-03-19',{"style":"cine","slug":"first_google_doodle_out_of_office","length":"medium",
 "highlight":["out-of-office","Doodle","Burning Man","stick figure","why not","five thousand"],
 "caps":[["nineteen ninety-eight","1998"],["five thousand","5,000"]],
 "cast":{"larry":{"preset":"coder1","shirt":"#6b4de6"},"sergey":{"preset":"founder1","shirt":"#2fd6a3","hairStyle":"curly"},
  "expert":{"preset":"banker1"},"hwang":{"preset":"artist2","hat":None}},
 "beats":beats})
