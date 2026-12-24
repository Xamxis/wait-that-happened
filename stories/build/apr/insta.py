import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
STA={"type":"startup","sign":"BURBN","board":["CHECK-INS","GAMES","PLANS"]}
STA2={"type":"startup","sign":"NEW APP","board":["PHOTOS"]}
LIV={"type":"living","tv":False}
PARK={"type":"park","props":[{"type":"flowerBed","at":[2.6,-3.0]},{"type":"sunflower","at":[-2.8,-3.2]}]}
HQ={"type":"startup","sign":"BIG DEAL","board":["\$1 BILLION"]}
beats=[
 dict(part="hook",loc=STA,cam=C("mid",["kevin","mike"],10,"push",focus="kevin",dist=5),
  cams=[["deleted",C("close","kevin",-10,"in",focus="kevin")]],
  cast=[dict(id="kevin",at=[-0.8,-2.4],pose="type",prop="laptop",then=["determined","deleted","slam"],face=1),
        dict(id="mike",at=[1.0,-2.4],enter=[7,-1],pose="shock",prop="phone",then=["nervous","deleted","cheer"],face=-1)],
  card=dict(big="DELETE IT ALL",sub="HOW INSTAGRAM STARTED",at=0,color="berry"),
  say="Instagram started as another app. Then they deleted almost everything."),
 dict(part="setup",loc=STA,cam=C("wide",["kevin","mike"],-12,"truckR",focus="kevin",dist=6.5),
  cams=[["Burbn",C("mid","kevin",12,"in",focus="kevin")]],
  cast=[dict(id="kevin",at=[-0.9,-2.6],enter=[-7,-1],pose="present",prop="phone",then=["proud","Burbn","pitch"],face=1),
        dict(id="mike",at=[1.0,-2.6],enter=[7,-1],pose="type",prop="laptop",then=["think","Burbn"],face=-1)],
  card=dict(big="BURBN",sub="THE FIRST APP, 2010",at="Burbn",color="lemon"),
  say="In twenty ten, Kevin Systrom and Mike Krieger built an app called Burbn. You could check in at places, make plans, and earn points in little games."),
 dict(part="mock",level=1,loc=LIV,cam=C("mid",["user","user2"],-28,"in",focus="user",dist=5),
  cams=[["photos",C("close","user2",28,"in",focus="user2")]],
  cast=[dict(id="user",at=[-0.8,-3.0],pose="bored",prop="phone",then=["sleep","photos","excited"],face=1),
        dict(id="user2",at=[0.9,-3.0],pose="phone",prop="phone",then=["laugh","photos","cheer"],face=-1)],
  card=dict(big="TOO MESSY",sub="PEOPLE ONLY LIKED THE PHOTOS",at="photos",color="tang"),
  say="But it was too messy. People mostly ignored the games, and they only liked one thing: sharing photos."),
 dict(part="esc1",level=2,loc=STA2,cam=C("mid",["kevin","mike"],10,"in",focus="kevin",dist=5.2),
  cams=[["Photos",C("close","mike",-10,"in",focus="mike")]],
  cast=[dict(id="kevin",at=[-0.8,-2.6],pose="type",prop="laptop",then=["slam","Photos","proud"],face=1),
        dict(id="mike",at=[1.0,-2.6],pose="point",then=["think","Photos","cheer"],face=-1)],
  card=dict(big="3 THINGS",sub="PHOTOS, COMMENTS, LIKES",at="Photos",color="mint"),
  say="So they cut everything else. Only photos, comments and likes stayed. They renamed it Instagram."),
 dict(part="esc2",level=3,loc=LIV,cam=C("mid",["user","user2"],25,"in",focus="user",dist=5),
  cams=[["million",C("full",["user","user2","kevin"],-10,"push",focus="user2",dist=7)]],
  cast=[dict(id="user",at=[-1.2,-3.0],pose="excited",prop="phone",then=["dance","million"],face=1),
        dict(id="user2",at=[0.2,-3.0],pose="phone",prop="phone",then=["cheer","million"],face=-1),
        dict(id="kevin",at=[1.6,-3.0],enter=[7,-1],pose="proud",prop="phone",then=["cheer","million"],face=-1)],
  card=dict(big="25,000",sub="USERS ON DAY ONE",at="twenty",color="lemon"),
  say="It launched on October sixth. Twenty-five thousand people signed up on the first day. A million, by December."),
 dict(part="payoff",loc=HQ,cam=C("mid",["kevin","mike","boss"],10,"in",focus="kevin",dist=5.8),
  cams=[["billion",C("close","boss",-10,"push",focus="boss")]],
  cast=[dict(id="kevin",at=[-1.4,-3.4],pose="cheer",prop="laptop",then=["proud","billion"],face=1),
        dict(id="mike",at=[-0.2,-3.4],pose="dance",then=["cheer","billion"],face=1),
        dict(id="boss",at=[1.4,-3.4],enter=[7,-1],pose="present",prop="cheque:$1 BILLION",then=["smug","billion"],face=-1)],
  card=dict(big="$1 BILLION",sub="FACEBOOK BOUGHT IT, 2012",at="billion",color="tang"),
  say="In twenty twelve, Facebook bought Instagram for one billion dollars. Only about a dozen people worked there."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=HQ,cam=C("mid",["kevin","mike","boss"],0,"out",dist=6.4),
  cast=[dict(id="kevin",at=[-1.4,-3.4],pose="wave",prop="laptop",face=1),dict(id="mike",at=[-0.2,-3.4],pose="wave",face=1),dict(id="boss",at=[1.4,-3.4],pose="wave",face=-1)],say="")
]
save('2027-04-10',{"style":"cine","slug":"instagram_began_as_burbn","length":"medium",
 "highlight":["another app","deleted","Burbn","check in","games","photos","cut everything","Instagram","one billion dollars"],
 "caps":[["twenty ten","2010"],["Twenty-five thousand","25,000"],["one billion dollars","$1 BILLION"]],
 "cast":{"kevin":{"preset":"founder1","hair":"#2a1a10"},"mike":{"preset":"coder1","skin":"#f2c4a0","glasses":True},"boss":{"preset":"ceo1","tie":"#6b4de6"},
  "user":{"preset":"student1","shirt":"#ff4f7b"},"user2":{"preset":"student2","shirt":"#2fd6a3"}},
 "beats":beats})
