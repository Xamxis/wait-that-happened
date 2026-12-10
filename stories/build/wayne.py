import json, os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
J='/home/claude/jobs/2027-02-16-1'; os.makedirs(J,exist_ok=True)
GAR={"type":"garage","sign":"APPLE COMPUTER","props":[{"type":"workbench","at":[0.2,-4.4]},{"type":"oldComputer","at":[2.6,-3.4]},{"type":"cardboardBox","at":[-2.6,-3.4]}]}
OFF={"type":"startup","sign":"APPLE","board":["JOBS 45%","WOZ 45%","WAYNE 10%"],"props":[{"type":"oldComputer","at":[-2.8,-3.2]}]}
BANK={"type":"hq","sign":"BANK","props":[{"type":"moneyStack","at":[3.4,-2.8]},{"type":"atm","at":[-3.6,-3.6]}]}
HOME={"type":"living","tv":False,"props":[{"type":"piggyBank","at":[2.2,-4.0]}]}
TOWER={"type":"hq","sign":"APPLE","props":[{"type":"goldBars","at":[3.6,-2.8]},{"type":"moneyBag","at":[5.4,-3.0]}]}
beats=[
 dict(part="hook",loc=HOME,cam=C("mid",["wayne"],-25,"push",focus="wayne",dist=4.6),
  cams=[["eight hundred",C("close","wayne",-30,"in",focus="wayne")]],
  cast=[dict(id="wayne",at=[-0.6,-2.8],pose="count",prop="money",then=["proud","eight hundred"],face=1)],
  card=dict(big="10% = $800",sub="OF APPLE?!",at=0,color="lemon"),
  say="This man sold ten percent of Apple for eight hundred dollars."),
 dict(part="setup",loc=GAR,cam=C("wide",["jobs","woz","wayne"],10,"truckL",focus="jobs",dist=7),
  cams=[["third",C("mid",["wayne","jobs"],-10,"in",focus="wayne")]],
  cast=[dict(id="jobs",at=[-0.4,-2.2],pose="pitch",then=["point","third"],face=1),
        dict(id="woz",at=[-1.6,-2.4],pose="type",prop="laptop",then=["wave","third"],face=1),
        dict(id="wayne",at=[1.0,-2.4],enter=[7,-1],enterAt="third",pose="wave",prop="briefcase",face=-1)],
  card=dict(big="APRIL 1976",sub="3 FOUNDERS",at="April",color="mint"),
  say="April nineteen seventy-six. Steve Jobs and Steve Wozniak started Apple with a third partner: Ronald Wayne."),
 dict(part="esc1",level=1,loc=OFF,cam=C("mid",["wayne","jobs"],10,"in",focus="wayne"),
  cams=[["forty-five",C("mid",["jobs","woz"],-15,"orbitL",focus="jobs")]],
  cast=[dict(id="wayne",at=[-0.6,-2.0],pose="type",prop="contract",then=["present","ten"],face=1),
        dict(id="jobs",at=[0.7,-2.2],pose="write",prop="pen",then=["cheer","forty-five"],face=-1),
        dict(id="woz",at=[1.8,-2.6],enter=[8,-1],pose="excited",then=["thumbs","forty-five"],face=-1)],
  card=dict(big="WAYNE: 10%",sub="JOBS + WOZ: 45% EACH",at="ten",color="lemon"),
  say="Wayne typed up the contract and got ten percent. Jobs and Wozniak got forty-five each."),
 dict(part="mock",loc=BANK,cam=C("mid",["jobs","banker"],10,"in",focus="jobs"),
  cams=[["scared",C("close","wayne",-10,"push",focus="wayne")]],
  cast=[dict(id="jobs",at=[3.0,-1.6],enter=[-3,0],pose="count",prop="money",then=["excited","order"],face=1),
        dict(id="banker",at=[4.3,-1.8],pose="smug",prop="contract",then=["point","borrowed"],face=-1),
        dict(id="wayne",at=[1.9,-1.4],enter=[-4,0],enterAt="scared",pose="scared",then=["nervous","own"],face=1)],
  card=dict(big="$15,000",sub="BORROWED",at="fifteen",color="berry"),
  say="But Jobs borrowed fifteen thousand dollars for a big computer order. Wayne got scared: if Apple failed, he could lose his own money."),
 dict(part="esc2",level=2,loc=GAR,cam=C("mid",["wayne","jobs"],-10,"in",focus="wayne"),
  cams=[["eight hundred",C("mid",["wayne"],10,"push",focus="wayne")]],
  cast=[dict(id="wayne",at=[-0.5,-2.2],pose="present",prop="contract",move=[["sold",[-3.5,-1.5]]],then=["wave","sold","run","eight hundred"],face=1),
        dict(id="jobs",at=[0.8,-2.4],pose="shock",then=["shrug","sold"],face=-1)],
  card=dict(big="12 DAYS",sub="THEN HE QUIT",at="twelve",color="#ff8a3d"),
  say="So just twelve days later, he quit and sold his share for eight hundred dollars."),
 dict(part="esc3",level=3,loc=HOME,cam=C("mid",["wayne"],-25,"in",focus="wayne",dist=4.6),
  cams=[["Apple",C("close","wayne",-30,"in",focus="wayne")]],
  cast=[dict(id="wayne",at=[-0.6,-2.8],enter=[-5,-2],pose="write",prop="cheque:$1,500",then=["present","fifteen","thumbs","Apple"],face=1)],
  card=dict(big="+ $1,500",sub="TO GIVE UP ANY CLAIM",at="fifteen",color="mint"),
  say="Later he got fifteen hundred more to give up any claim on Apple. And then Apple grew, and grew."),
 dict(part="payoff",loc=TOWER,cam=C("wide",["jobs","woz"],10,"push",focus="jobs",dist=7),
  cams=[["billions",C("mid",["jobs","woz"],0,"in",focus="jobs")],["regrets",C("mid",["wayne"],-10,"in",focus="wayne")]],
  cast=[dict(id="jobs",at=[3.6,-1.4],pose="cheer",prop="money",then=["count","billions"],face=1),
        dict(id="woz",at=[4.9,-1.6],pose="dance",then=["cheer","billions"],face=-1),
        dict(id="wayne",at=[2.3,-1.2],enter=[-3,0],enterAt="And",pose="shrug",prop="money",then=["wink","regrets"],face=1)],
  card=dict(big="$100s OF BILLIONS",sub="WHAT 10% COULD BE WORTH",at="hundreds",until="regrets",color="lemon"),
  say="Today, that ten percent could be worth hundreds of billions of dollars. And Wayne says he has no regrets."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=TOWER,cam=C("mid",["wayne","jobs","woz"],0,"in",dist=5.5),
  cast=[dict(id="wayne",at=[2.2,-1.2],pose="wave",prop="money",face=1),dict(id="jobs",at=[3.6,-1.4],pose="wave",face=1),dict(id="woz",at=[4.9,-1.6],pose="wave",face=-1)],say="")
]
story={"style":"cine","slug":"apple_founder_sold_800","length":"medium",
 "highlight":["ten percent","Apple","eight hundred dollars","Ronald Wayne","contract","forty-five","fifteen thousand","scared","twelve days","hundreds of billions","no regrets"],
 "caps":[["nineteen seventy-six","1976"],["ten percent","10%"],["eight hundred dollars","$800"],["forty-five","45%"],["fifteen thousand dollars","$15,000"],["twelve days","12 days"],["fifteen hundred","$1,500"]],
 "cast":{"wayne":{"preset":"grandpa1","build":"slim","hairStyle":"slick","hair":"#b8b8c0","beard":False,"mustache":True,"glasses":True,"shirt":"#fff4e0","jacket":"#6b4630","tie":"#2b2545"},
  "jobs":{"preset":"founder1","glasses":False,"hairStyle":"swoop","hair":"#2e211b","beard":True,"shirt":"#ffffff","jacket":None,"outfit":None},
  "woz":{"preset":"coder1","hairStyle":"curly","hair":"#3a2a20","beard":True,"build":"round","shirt":"#2fd6a3"},
  "banker":{"preset":"banker1"}},
 "beats":beats}
def clean(o):
  if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
  if isinstance(o,list): return [clean(v) for v in o]
  return o
json.dump(clean(story),open(J+'/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
