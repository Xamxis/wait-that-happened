import json,sys
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
FAIR={"type":"lot","sign":"TOY FAIR 1959","golden":True,"props":[{"type":"gameBoxStack","at":[2.4,-2.6],"n":4,"text":"TOYS"},{"type":"balloons","at":[-2.6,-2.8]}]}
LABR={"type":"factory","sign":"PARIS","text":"MAGIC","props":[{"type":"workbench","at":[2.4,-3.4]},{"type":"toolbox","at":[-2.6,-3.0]}]}
OFF={"type":"startup","sign":"OHIO ART","board":["NO","THANKS"]}
OFF2={"type":"startup","sign":"OHIO ART","board":["$25,000","YES!"],"props":[{"type":"moneyStack","at":[2.6,-2.4]}]}
FACT={"type":"factory","sign":"ETCH A SKETCH","text":"TOYS","props":[{"type":"cardboardBox","at":[2.2,-3.2]},{"type":"conveyor","at":[-2.6,-4.4]}]}
SHOP={"type":"supermarket","sign":"TOYS"}
beats=[
 dict(part="hook",loc=FAIR,cam=C("mid",["andre","boss"],15,"in",focus="andre",dist=5),
  cams=[["sold",C("close","andre",-10,"push",focus="andre")]],
  cast=[dict(id="andre",at=[-0.6,-1.2],pose="present",prop="etch",then=["sad","rejected","cheer","sold"],face=1),
        dict(id="boss",at=[1.0,-1.2],pose="cross",then=["shrug","rejected"],face=-1)],
  card=dict(big="REJECTED!",sub="",at=0,color="berry"),
  say="This toy was rejected. Then it sold six hundred thousand."),
 dict(part="setup",loc=LABR,cam=C("mid","andre",-15,"in",focus="andre",dist=4.4),
  cams=[["fair",C("close","andre",10,"push",focus="andre")]],
  cast=[dict(id="andre",at=[-0.2,-1.6],enter=[-7,0],pose="present",prop="etch",then=["excited","magic","point","fair"],face=1)],
  card=dict(big="1959",sub="THE MAGIC SCREEN",at="nineteen",color="lemon"),
  caps=[["nineteen fifty-nine","1959"]],
  say="In nineteen fifty-nine, French inventor Andre Cassagnes showed his magic drawing screen at a toy fair."),
 dict(part="mock",level=1,loc=OFF,cam=C("mid",["boss","andre"],10,"in",focus="boss",dist=5.2),
  cams=[["Their",C("close","boss",-10,"in",focus="boss")]],
  cast=[dict(id="boss",at=[-0.8,-1.4],pose="point",then=["cross","Their","no","answer"],face=1),
        dict(id="andre",at=[0.9,-1.4],enter=[7,0],pose="present",prop="etch",then=["sad","Their"],face=-1)],
  card=dict(big="NO THANKS",sub="OHIO ART SAYS NO",at="answer",color="berry"),
  say="A toy company called Ohio Art saw it. Their answer? No thanks."),
 dict(part="esc1",level=1,loc=FAIR,cam=C("mid",["boss","andre"],-10,"in",focus="boss",dist=5),
  cams=[["changed",C("close","boss",10,"push",focus="boss")]],
  cast=[dict(id="boss",at=[-0.7,-1.2],pose="think",then=["surprised","second","excited","changed"],face=1),
        dict(id="andre",at=[0.9,-1.2],pose="wave",prop="etch:shake",then=["wink","second"],face=-1)],
  card=dict(big="SECOND LOOK",sub="THEY CHANGED THEIR MIND",at="second",color="mint"),
  say="Then they saw it a second time. And changed their minds."),
 dict(part="esc2",level=2,loc=OFF2,cam=C("mid",["boss","andre"],10,"in",focus="boss",dist=5.2),
  cams=[["twenty-five",C("mid",["boss","andre"],-15,"orbitL",focus="andre")],["rights",C("close","andre",10,"in",focus="andre")]],
  cast=[dict(id="boss",at=[-0.8,-1.4],pose="present",prop="cheque:$25,000",then=["thumbs","twenty-five","proud","rights"],face=1),
        dict(id="andre",at=[0.9,-1.4],pose="shock",prop="etch",then=["cheer","twenty-five","dance","rights"],face=-1)],
  card=dict(big="$25,000",sub="THEIR BIGGEST TOY DEAL EVER",at="twenty-five",color="lemon"),
  caps=[["twenty-five thousand dollars","$25,000"]],
  say="Here's the crazy part: they paid twenty-five thousand dollars, more than they had ever paid for a toy's rights."),
 dict(part="esc3",level=3,loc=FACT,cam=C("mid",["boss","worker"],10,"in",focus="boss",dist=5),
  cams=[["sixty",C("mid","worker",-10,"push",focus="worker")]],
  cast=[dict(id="boss",at=[-0.8,-1.6],pose="present",prop="etch",then=["point","renamed","proud","sixty"],face=1),
        dict(id="worker",at=[1.0,-1.6],enter=[7,0],pose="cheer",prop="gamebox",then=["dance","sixty"],face=-1)],
  card=dict(big="$2.99",sub="ETCH A SKETCH, 1960",at="sixty",color="mint"),
  caps=[["two dollars and ninety-nine cents","$2.99"],["nineteen sixty","1960"]],
  say="They renamed it Etch A Sketch, and in nineteen sixty it hit stores for just two dollars and ninety-nine cents."),
 dict(part="payoff",loc=SHOP,cam=C("full",["kid","girl","boss"],8,"in",focus="kid",dist=7.2),
  cams=[["thanks",C("mid",["girl","boss"],-12,"push",focus="boss",dist=5.2)]],
  cast=[dict(id="kid",at=[-1.4,-2.4],enter=[-7,-1],run=True,pose="cheer",prop="etch",then=["dance","wanted"],face=1),
        dict(id="girl",at=[-0.2,-2.4],enter=[7,-1],run=True,pose="excited",prop="etch",then=["cheer","company"],face=1),
        dict(id="boss",at=[1.0,-2.4],pose="shock",then=["facepalm","thanks"],face=-1)],
  card=dict(big="600,000",sub="SOLD IN ONE YEAR",at="six",color="lemon"),
  say="Everyone wanted one, and the company sold about six hundred thousand in a year. So much for no thanks."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=SHOP,cam=C("mid",["kid","girl","boss"],0,"out"),
  cast=[dict(id="kid",at=[-1.6,-2.4],pose="wave",prop="etch",face=1),dict(id="girl",at=[-0.2,-2.4],pose="wave",prop="etch",face=1),dict(id="boss",at=[1.4,-2.4],pose="facepalm",face=-1)],say="")
]
caps=[]
for b in beats: caps+=b.pop('caps',[])
story={"style":"cine","slug":"etch_a_sketch_rejected_then_hit","length":"medium",
 "highlight":["rejected","six hundred thousand","magic drawing screen","No thanks","second time","twenty-five thousand","Etch A Sketch","two dollars"],
 "caps":caps,
 "cast":{"andre":{"preset":"mechanic1","hat":{"type":"beret","color":"#2b2f6b"},"mustache":True},
  "boss":{"preset":"ceo1","jacket":"#c0392b","tie":"#ffd23f"},
  "worker":{"preset":"builder2"},"kid":{"preset":"student1"},"girl":{"preset":"tourist2"}},
 "beats":beats}
def clean(o):
  if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
  if isinstance(o,list): return [clean(v) for v in o]
  return o
json.dump(clean(story),open('/home/claude/jobs/2027-01-23-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
