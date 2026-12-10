import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
FAC={"type":"factory","sign":"HASBRO","text":"TOYS","props":[{"type":"cardboardBox","at":[2.2,-3.2]},{"type":"conveyor","at":[-2.6,-4.4]}]}
SHOP={"type":"supermarket","sign":"TOYS"}
MEET={"type":"startup","sign":"HASBRO","board":["BOYS","+ DOLLS?"]}
LAB={"type":"startup","sign":"HASBRO","board":["ACTION","FIGURE"]}
FAIR={"type":"lot","sign":"TOY FAIR 1964","golden":True,"props":[{"type":"gameBoxStack","at":[2.4,-2.6],"n":4,"text":"TOYS"},{"type":"balloons","at":[-2.6,-2.8]}]}
beats=[
 dict(part="hook",loc=FAC,cam=C("mid","don",20,"in",focus="don",dist=4.2),
  cams=[["doll",C("close","don",-10,"push",focus="don")]],
  cast=[dict(id="don",at=[-0.3,-1.8],pose="present",prop="soldier",then=["angry","doll"],face=1)],
  card=dict(big="NOT A DOLL!",sub="",at=0,color="lemon"),
  say="This toy soldier was never allowed to be called a doll."),
 dict(part="setup",loc=SHOP,cam=C("mid",["girl","don"],15,"push",focus="girl",dist=5),
  cams=[["boys",C("mid",["don","girl"],-12,"orbitR",focus="don")]],
  cast=[dict(id="girl",at=[-0.8,-2.4],enter=[-7,-1],pose="cheer",prop="sign:DOLLS",then=["dance","crazy"],face=1),
        dict(id="don",at=[0.8,-2.4],pose="think",then=["point","boys"],face=-1)],
  card=dict(big="1964",sub="GIRLS LOVE BARBIE",at="nineteen",color="berry"),
  caps=[["nineteen sixty-four","1964"]],
  say="In nineteen sixty-four, toy maker Hasbro saw girls go crazy for Barbie dolls, and wanted a hit for boys."),
 dict(part="mock",loc=MEET,cam=C("mid",["boss","don"],10,"in",focus="boss",dist=5.2),
  cams=[["parents",C("mid",["boss","don"],-12,"push",focus="boss",dist=4.8)]],
  cast=[dict(id="boss",at=[-0.8,-1.4],pose="laugh",then=["smug","parents","cross","buy"],face=1),
        dict(id="don",at=[0.7,-1.4],pose="present",prop="soldier",then=["nervous","never"],face=-1)],
  card=dict(big="NO WAY!",sub="BOYS WON'T PLAY WITH DOLLS",at="never",color="berry"),
  say="But people warned: boys will never play with dolls, and parents won't buy them!"),
 dict(part="esc1",level=1,loc=FAC,cam=C("mid","don",-15,"in",focus="don",dist=4.4),
  cams=[["bend",C("close","don",10,"in",focus="don")]],
  cast=[dict(id="don",at=[0.2,-1.8],enter=[-7,-1],pose="present",prop="soldier",then=["excited","bend","proud","pose"],face=1),
        dict(id="worker",at=[1.6,-2.2],pose="write",prop="pen",then=["clap","pose"],face=-1)],
  card=dict(big="1 FOOT TALL",sub="ARMS + LEGS THAT BEND",at="foot",color="mint"),
  say="So Hasbro built a foot-tall soldier, with arms and legs that could bend into any pose."),
 dict(part="esc2",level=2,loc=LAB,cam=C("mid","don",10,"push",focus="don",dist=4.6),
  cams=[["Action",C("mid",["don","boss"],-10,"in",focus="don")]],
  cast=[dict(id="don",at=[-0.4,-1.6],pose="think",prop="soldier",then=["point","name","cheer","Action"],face=1),
        dict(id="boss",at=[1.0,-1.6],enter=[6,0],pose="confused",then=["surprised","Action"],face=-1)],
  card=dict(big="ACTION FIGURE!",sub="A BRAND NEW WORD",at="Action",color="lemon"),
  say="Here's the trick: they gave it a brand new name. Action figure!"),
 dict(part="esc3",level=3,loc=FAIR,cam=C("mid",["don","seller"],10,"in",focus="don",dist=5),
  cams=[["never",C("mid",["don","seller"],-10,"push",focus="seller")]],
  cast=[dict(id="don",at=[-0.7,-1.2],pose="angry",prop="soldier",then=["slam","never"],face=1),
        dict(id="seller",at=[0.9,-1.2],pose="talk",prop="sign:DOLL",then=["scared","never"],face=-1)],
  card=dict(big="NEVER SAY DOLL",sub="HASBRO'S STRICT RULE",at="told",color="berry"),
  say="And Hasbro told every store: never, ever call it a doll."),
 dict(part="payoff",loc=SHOP,cam=C("mid",["kid","don"],10,"in",focus="kid",dist=5),
  cams=[["first",C("mid",["don","boss"],-15,"orbitL",focus="don")],["doll",C("close","boss",10,"in",focus="boss")]],
  cast=[dict(id="kid",at=[-1.2,-2.4],enter=[-7,-1],run=True,pose="cheer",prop="soldier",then=["dance","loved"],face=1),
        dict(id="don",at=[0.1,-2.4],pose="proud",prop="soldier",then=["present","superhero"],face=1),
        dict(id="boss",at=[1.4,-2.4],pose="shock",then=["facepalm","doll"],face=-1)],
  card=dict(big="ACTION FIGURE",sub="THE WORLD'S FIRST",at="first",color="lemon"),
  say="Boys loved it. It became the world's first action figure, and today every superhero toy is called one. Just never a doll."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=SHOP,cam=C("mid",["kid","don","boss"],0,"out"),
  cast=[dict(id="kid",at=[-1.2,-2.4],pose="wave",prop="soldier",face=1),dict(id="don",at=[0.1,-2.4],pose="wave",prop="soldier",face=1),dict(id="boss",at=[1.4,-2.4],pose="facepalm",face=-1)],say="")
]
caps=[]
for b in beats: caps+=b.pop('caps',[])
story={"style":"cine","slug":"gi_joe_action_figure","length":"medium",
 "highlight":["doll","Barbie","boys","never","foot-tall","Action figure","first action figure","superhero"],
 "caps":caps+[["foot-tall","1-FOOT"]],
 "cast":{"don":{"preset":"founder1","jacket":"#3a5a8a","tie":"#ffd23f"},
  "girl":{"preset":"student2","shirt":"#ff4f7b"},"kid":{"preset":"student1","shirt":"#2fd6a3"},
  "boss":{"preset":"ceo1","jacket":"#5a3a2a","tie":"#ff8a3d"},"worker":{"preset":"builder1"},"seller":{"preset":"clerk1"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2027-01-18-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
