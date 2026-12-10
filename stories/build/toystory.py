import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
PIX={"type":"startup","sign":"PIXAR","board":["TOY STORY","SCENE 12"]}
DIS={"type":"hq","sign":"DISNEY"}
REC={"type":"newsroom","screen":"VOICE RECORDING","screenBg":"#3a3356","props":[{"type":"micStand","at":[0.9,-2.2],"s":1.1}]}
SCR={"type":"concert","screen":"TOY STORY - TEST SCREENING"}
CINE={"type":"town","sign":"CINEMA","window":"TOY STORY","golden":True}
beats=[
 dict(part="hook",loc=SCR,cam=C("mid",["cowboy"],20,"in",focus="cowboy",dist=4.2),
  cams=[["jerk",C("close","cowboy",-10,"push",focus="cowboy")]],
  cast=[dict(id="cowboy",at=[-0.2,-1.4],pose="angry",then=["smug","Woody","slam","jerk"],face=1)],
  card=dict(big="CANCELLED?!",sub="",at=0,color="berry"),fx="shake",
  say="Toy Story almost got cancelled because Woody was a jerk."),
 dict(part="setup",loc=PIX,cam=C("wide",["john","nerd"],20,"push",focus="john",dist=6.5),
  cams=[["first",C("mid",["john","nerd"],-10,"orbitR",focus="john")]],
  cast=[dict(id="john",at=[-0.6,-1.6],enter=[-7,0],pose="present",prop="laptop",then=["excited","first"],face=1),
        dict(id="nerd",at=[0.9,-1.8],pose="type",prop="laptop",then=["thumbs","computers"],face=-1)],
  card=dict(big="1993",sub="FIRST MOVIE MADE ON COMPUTERS",at="nineteen",color="mint"),
  say="In nineteen ninety-three, a small studio called Pixar was making the first full-length movie animated completely on computers."),
 dict(part="mock",loc=DIS,cam=C("mid",["boss","john"],15,"in",focus="boss"),
  cams=[["mean",C("mid",["cowboy","john"],-10,"in",focus="cowboy")]],
  cast=[dict(id="boss",at=[3.4,-2.5],pose="point",prop="contract",then=["smug","edgy"],face=1),
        dict(id="john",at=[4.7,-2.6],pose="nervous",prop="laptop",then=["shock","mean"],face=-1),
        dict(id="cowboy",at=[5.9,-2.4],enter=[11,-1],enterAt="edgy",pose="smug",then=["angry","bossy"],face=-1)],
  card=dict(big="MAKE IT EDGY",sub="DISNEY'S ORDERS",at="edgy",color="berry"),level=1,
  say="But Disney's bosses wanted Woody to be edgy. So he got mean and bossy."),
 dict(part="esc1",level=1,loc=REC,cam=C("mid",["actor"],15,"in",focus="actor",dist=4.6),
  cams=[["jerk",C("close","actor",-10,"in",focus="actor")]],
  cast=[dict(id="actor",at=[0.2,-1.6],pose="talk",prop="paper",then=["confused","Hanks","facepalm","jerk"],face=1)],
  card=dict(big="\"A REAL JERK\"",sub="SAID WOODY'S OWN VOICE",at="jerk",color="#ff8a3d"),
  say="Even Woody's own voice, Tom Hanks, said he sounded like a real jerk."),
 dict(part="esc2",level=2,loc=SCR,cam=C("wide",["boss2","john"],10,"push",focus="boss2",dist=6.5),
  cams=[["disaster",C("mid",["boss2"],-10,"in",focus="boss2")],["stopped",C("mid",["boss2","john"],15,"in",focus="john")]],
  cast=[dict(id="boss2",at=[-0.9,-1.5],pose="cross",then=["disgust","disaster","slam","stopped"],face=1),
        dict(id="john",at=[0.7,-1.6],enter=[7,-1],pose="present",prop="clapper",then=["scared","disaster","cry","stopped"],face=-1)],
  card=dict(big="BLACK FRIDAY",sub="NOVEMBER 19, 1993",at="November",color="berry"),fx="shake",
  say="On November nineteenth, Pixar showed Disney the first half. A disaster! Disney's animation boss stopped the movie."),
 dict(part="esc3",level=3,loc=PIX,cam=C("mid",["john","nerd"],10,"in",focus="john"),
  cams=[["likable",C("full",["john","nerd","cowboy"],-10,"orbitL",focus="cowboy")]],
  cast=[dict(id="john",at=[-1.2,-1.8],pose="type",prop="laptop",then=["determined","rewrote","cheer","likable"],face=1),
        dict(id="nerd",at=[0.1,-1.8],pose="write",prop="paper",then=["thumbs","likable"],face=-1),
        dict(id="cowboy",at=[1.3,-1.6],enter=[7,0],enterAt="rewrote",pose="wave",then=["wink","likable"],face=-1)],
  card=dict(big="2 WEEKS",sub="TO FIX THE STORY",at="two",color="lemon"),
  say="Pixar got two weeks to fix it. They rewrote the story and made Woody likable."),
 dict(part="payoff",loc=CINE,cam=C("mid",["john","cowboy"],10,"in",focus="john"),
  cams=[["Not",C("mid",["boss2"],-10,"in",focus="boss2")]],
  cast=[dict(id="john",at=[-1.0,-0.8],pose="count",prop="money",then=["dance","America"],face=1),
        dict(id="cowboy",at=[0.3,-0.9],pose="cheer",prop="popcorn",face=-1),
        dict(id="boss2",at=[1.6,-0.6],enter=[7,0],pose="shock",prop="popcorn",then=["fall","cancelled"],face=-1)],
  card=dict(big="#1 MOVIE",sub="OF 1995 IN THE USA",at="biggest",until="Not",color="lemon"),
  say="In nineteen ninety-five, Toy Story became the biggest movie of the year in America. Not bad for a movie that almost got cancelled."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=CINE,cam=C("mid",["john","cowboy","boss2"],0,"out"),
  cast=[dict(id="john",at=[-1.0,-0.8],pose="wave",prop="money",face=1),dict(id="cowboy",at=[0.3,-0.9],pose="wave",face=-1),dict(id="boss2",at=[1.6,-0.6],pose="facepalm",prop="popcorn",face=-1)],say="")
]
story={"style":"cine","slug":"toy_story_black_friday","length":"medium",
 "highlight":["Toy Story","cancelled","jerk","computers","edgy","mean","Tom Hanks","disaster","stopped","two weeks","biggest"],
 "caps":[["nineteen ninety-three","1993"],["nineteen ninety-five","1995"],["November nineteenth","NOV 19"],["two weeks","2 WEEKS"]],
 "cast":{"cowboy":{"preset":"cowboy1","shirt":"#ffd23f","vest":"#3a3356"},
  "john":{"preset":"founder1","shirt":"#ff4f7b","glasses":True,"build":"round"},
  "nerd":{"preset":"coder2"},"boss":{"preset":"ceo1","jacket":"#3a3356"},"boss2":{"preset":"ceo1","jacket":"#6b4de6","glasses":True,"beard":False,"mustache":True,"hairStyle":"bald","hair":"#8a7a6a"},
  "actor":{"preset":"host1","jacket":"#2fd6a3"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2026-12-17-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
