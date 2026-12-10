import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
GAR={"type":"garage","carCol":"#2fd6a3","props":[{"type":"toolbox","at":[2.4,-3.0]},{"type":"workbench","at":[-2.4,-3.6]}]}
DOOR={"type":"town","sign":"HOME","window":"DING DONG?"}
TV={"type":"newsroom","sign":"INVESTOR SHOW","screen":"PITCH TIME","props":[{"type":"moneyStack","at":[2.6,-2.2]}]}
HQ={"type":"hq","sign":"AMAZON","props":[{"type":"moneyBag","at":[5.6,-1.0]}]}
beats=[
 dict(part="hook",loc=TV,cam=C("mid",["rich1","jamie"],15,"in",focus="rich1",dist=5),
  cams=[["mistake",C("close","jamie",-10,"push",focus="jamie")]],
  cast=[dict(id="rich1",at=[-0.8,-1.0],pose="cross",then=["laugh","no"],face=1),
        dict(id="jamie",at=[0.8,-1.0],pose="present",prop="doorbell",then=["wink","mistake"],face=-1)],
  card=dict(big="NO THANKS!",sub="TO THIS DOORBELL",at=0,color="berry"),
  say="TV millionaires said no to this doorbell. Big mistake."),
 dict(part="setup",loc=DOOR,cam=C("full",["mail","jamie"],10,"push",focus="mail",dist=6.5),
  cams=[["never",C("mid","jamie",-15,"orbitR",focus="jamie",dist=4.2)]],
  cast=[dict(id="mail",at=[-1.0,-0.4],pose="phone",prop="bag",then=["angry","never","slam","doorbell"],face=1),
        dict(id="jamie",at=[1.2,-0.6],pose="type",prop="laptop",then=["sleep","never"],face=-1)],
  card=dict(big="DING DONG?",sub="HE NEVER HEARD IT",at="never",color="lemon"),
  say="Jamie Siminoff worked in his garage, and he could never hear his doorbell."),
 dict(part="esc1",level=1,loc=GAR,cam=C("mid","jamie",15,"in",focus="jamie",dist=4.4),
  cams=[["phone",C("close","jamie",-10,"in",focus="jamie")]],
  cast=[dict(id="jamie",at=[-0.2,-1.4],enter=[-7,0],pose="present",prop="doorbell",then=["excited","camera","phone","phone"],face=1)],
  card=dict(big="SMART DOORBELL",sub="WITH A CAMERA",at="camera",color="mint"),
  say="So he built a doorbell with a camera that rings your phone instead, so you can answer the door from anywhere!"),
 dict(part="mock",level=2,loc=TV,cam=C("full",["jamie","rich1","rich2"],5,"in",focus="jamie",dist=7.5),
  cams=[["said",C("mid",["rich1","rich2"],-15,"push",focus="rich2")],["one",C("close","jamie",10,"in",focus="jamie")]],
  cast=[dict(id="jamie",at=[-1.4,-1.0],enter=[-7,0],pose="pitch",prop="doorbell",then=["nervous","said","shrug","turned"],face=1),
        dict(id="rich1",at=[0.2,-1.2],pose="think",then=["laugh","said"],face=-1),
        dict(id="rich2",at=[1.6,-1.2],pose="cross",then=["smug","said","present","one"],prop="contract",face=-1)],
  card=dict(big="2013",sub="RICH INVESTORS SAY NO",at="said",color="berry"),
  caps=[["twenty thirteen","2013"]],
  say="In twenty thirteen, he showed it on a TV show where rich investors buy into inventions. They said no. Only one made an offer, and Jamie turned it down."),
 dict(part="esc2",level=2,loc=DOOR,cam=C("mid",["mail","jamie"],-10,"in",focus="jamie",dist=5),
  cams=[["loved",C("mid",["jamie","mail"],10,"orbitL",focus="mail")]],
  cast=[dict(id="jamie",at=[1.0,-0.6],pose="present",prop="doorbell",then=["proud","Ring"],face=-1),
        dict(id="mail",at=[-0.8,-0.4],enter=[-7,0],pose="phone",prop="phone",then=["cheer","loved"],face=1)],
  card=dict(big="RING!",sub="A NEW NAME",at="Ring",color="lemon"),
  say="But it gets better. He renamed it Ring, and people loved it."),
 dict(part="esc3",level=3,loc=HQ,cam=C("mid",["boss","jamie"],5,"in",focus="boss",dist=6),
  cams=[["billion",C("close","jamie",-10,"in",focus="jamie")]],
  cast=[dict(id="boss",at=[3.2,-0.6],pose="present",prop="cheque:$1 BILLION",then=["thumbs","billion"],face=1),
        dict(id="jamie",at=[4.6,-0.6],pose="present",prop="doorbell",then=["dance","billion"],face=-1)],
  card=dict(big="$1 BILLION",sub="AMAZON BUYS RING",at="billion",color="lemon"),
  caps=[["twenty eighteen","2018"]],
  say="In twenty eighteen, Amazon bought Ring for about one billion dollars."),
 dict(part="payoff",loc=TV,cam=C("full",["jamie","rich1","rich2"],5,"in",focus="jamie",dist=7.5),
  cams=[["back",C("mid",["rich1","rich2"],-15,"push",focus="rich1")],["investors",C("close","jamie",10,"in",focus="jamie")]],
  cast=[dict(id="jamie",at=[-1.4,-1.0],enter=[-7,0],pose="wave",prop="doorbell",then=["proud","investors","smug","rich"],face=1),
        dict(id="rich1",at=[0.2,-1.2],pose="shock",then=["facepalm","back"],face=-1),
        dict(id="rich2",at=[1.6,-1.2],pose="surprised",then=["cry","investors"],face=-1)],
  card=dict(big="WELCOME BACK!",sub="NOW HE'S AN INVESTOR",at="invited",color="mint"),
  say="And that TV show? That same year, it invited Jamie back, as one of the rich investors."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=TV,cam=C("mid",["jamie","rich1","rich2"],0,"out"),
  cast=[dict(id="jamie",at=[-1.4,-1.0],pose="wave",prop="doorbell",face=1),dict(id="rich1",at=[0.2,-1.2],pose="facepalm",face=-1),dict(id="rich2",at=[1.6,-1.2],pose="cry",face=-1)],say="")
]
caps=[]
for b in beats: caps+=b.pop('caps',[])
story={"style":"cine","slug":"ring_doorbell_tv_investors_said_no","length":"medium",
 "highlight":["said no","doorbell","Big mistake","garage","camera","your phone","turned it down","Ring","billion","rich investors"],
 "caps":caps+[["one billion dollars","$1 BILLION"]],
 "cast":{"jamie":{"preset":"coder1","shirt":"#2f6fd8","hoodie":None},
  "rich1":{"preset":"investor2"},"rich2":{"preset":"banker1","vest":"#6b4de6"},
  "mail":{"preset":"mail1"},"boss":{"preset":"ceo1","jacket":"#ff8a3d","tie":"#3a3356","hairStyle":"bald","beard":False}},
 "beats":beats}
def clean(o):
  if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
  if isinstance(o,list): return [clean(v) for v in o]
  return o
json.dump(clean(story),open('/home/claude/jobs/2027-01-21-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
