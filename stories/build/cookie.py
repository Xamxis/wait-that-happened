import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
INN={"type":"diner","sign":"TOLL HOUSE INN","props":[{"type":"cookieJar","at":[1.4,-4.2],"y":1.13,"s":1.6}]}
KIT={"type":"diner","sign":"TOLL HOUSE INN","props":[{"type":"stove","at":[1.6,-3.6]},{"type":"kitchenTable","at":[0.2,-3.4]}]}
NEWS={"type":"town","sign":"NEWSSTAND","golden":True,"props":[{"type":"newspaperStack","at":[1.6,-0.8]}]}
NHQ={"type":"startup","sign":"NESTLE","board":["COOKIE","DEAL"]}
SHOP={"type":"supermarket","sign":"BAKING"}
beats=[
 dict(part="hook",loc=INN,cam=C("mid","ruth",20,"in",focus="ruth",dist=4.2),
  cams=[["dollar",C("close","ruth",-10,"push",focus="ruth")]],
  cast=[dict(id="ruth",at=[-0.2,-2.0],pose="present",prop="cookie:plate",then=["shock","sold","sad","dollar"],face=1)],
  card=dict(big="$1?!",sub="FOR THE COOKIE RECIPE",at=0,color="lemon"),
  say="The chocolate chip cookie recipe was sold for one dollar."),
 dict(part="setup",loc=INN,cam=C("wide",["ruth","guest"],15,"push",focus="ruth",dist=6.5),
  cams=[["Toll",C("mid",["ruth","guest"],-10,"orbitR",focus="ruth")]],
  cast=[dict(id="ruth",at=[-0.6,-1.8],enter=[-7,-1],pose="wave",prop="coffee",then=["proud","Toll"],face=1),
        dict(id="guest",at=[0.9,-2.0],pose="talk",prop="burger",then=["thumbs","Toll"],face=-1)],
  card=dict(big="1930s",sub="THE TOLL HOUSE INN",at="nineteen",color="mint"),
  say="In the nineteen thirties, Ruth Wakefield ran a busy inn called the Toll House."),
 dict(part="setup",loc=KIT,cam=C("mid","ruth",15,"in",focus="ruth",dist=4.4),
  cams=[["bits",C("close","ruth",-10,"in",focus="ruth")],["baked",C("mid","ruth",10,"in",focus="ruth")]],
  cast=[dict(id="ruth",at=[-0.4,-2.0],pose="present",prop="candybar",then=["slam","chopped","excited","baked"],face=1)],
  card=dict(big="CHOP CHOP!",sub="CHOCOLATE BITS IN THE DOUGH",at="chopped",color="#ff8a3d"),
  say="In nineteen thirty-eight, she chopped a chocolate bar into tiny bits and baked them into her cookies."),
 dict(part="esc1",level=1,loc=NEWS,cam=C("mid",["guest","ruth"],10,"in",focus="guest"),
  cams=[["sales",C("full",["guest","ruth","fan"],-10,"push",focus="fan")]],
  cast=[dict(id="guest",at=[-1.0,-0.6],pose="present",prop="cookie",then=["laugh","loved"],face=1),
        dict(id="ruth",at=[0.3,-0.6],pose="proud",prop="paper",then=["cheer","newspapers"],face=-1),
        dict(id="fan",at=[1.6,-0.6],enter=[7,0],enterAt="sales",run=True,pose="excited",prop="candybar",then=["cheer","up"],face=-1)],
  card=dict(big="SALES UP!",sub="CHOCOLATE BARS SELL OUT",at="sales",color="lemon"),
  say="Her guests loved them, newspapers printed the recipe, and chocolate bar sales shot up!"),
 dict(part="mock",level=2,loc=NHQ,cam=C("mid",["boss","ruth"],10,"in",focus="boss",dist=4.6),
  cams=[["dollar",C("close","boss",-15,"in",focus="boss")]],
  cast=[dict(id="boss",at=[-0.8,-1.4],pose="pitch",prop="contract",then=["smug","gets","present","dollar"],face=1),
        dict(id="ruth",at=[0.7,-1.4],enter=[7,0],pose="excited",prop="cookie",then=["confused","dollar"],face=-1)],
  card=dict(big="$1",sub="FOR THE RECIPE",at="dollar",color="berry"),
  say="So the chocolate company Nestlé made her a deal: they print her recipe on their chocolate, and she gets one dollar."),
 dict(part="esc2",level=2,loc=NHQ,cam=C("mid",["ruth","boss"],-10,"in",focus="ruth",dist=4.6),
  cams=[["life",C("close","ruth",10,"in",focus="ruth")]],
  cast=[dict(id="boss",at=[-0.8,-1.4],pose="present",prop="candybar",then=["wink","life"],face=1),
        dict(id="ruth",at=[0.7,-1.4],pose="shock",prop="candybar",then=["dance","life"],face=-1)],
  card=dict(big="FREE CHOCOLATE",sub="FOR THE REST OF HER LIFE",at="chocolate",color="mint"),
  say="Plus all the chocolate she could use, for the rest of her life!"),
 dict(part="esc3",level=3,loc=SHOP,cam=C("mid",["kid","ruth"],10,"in",focus="kid"),
  cams=[["cookies",C("mid",["ruth","kid"],-10,"orbitL",focus="ruth")]],
  cast=[dict(id="kid",at=[-0.9,-2.6],enter=[-7,-1],pose="present",prop="bag",then=["cheer","chips"],face=1),
        dict(id="ruth",at=[0.6,-2.6],pose="present",prop="cookie:plate",then=["proud","cookies"],face=-1)],
  card=dict(big="CHOCOLATE CHIPS",sub="MADE FOR HER COOKIES",at="chips",color="lemon"),
  say="Soon Nestlé even started selling tiny chocolate chips, made just for her cookies."),
 dict(part="payoff",loc=INN,cam=C("mid",["ruth","guest"],10,"in",focus="ruth",dist=5),
  cams=[["dollar",C("close","ruth",-10,"in",focus="ruth")]],
  cast=[dict(id="ruth",at=[-0.6,-1.8],pose="present",prop="cookie:plate",then=["proud","treats","count","dollar"],face=1),
        dict(id="guest",at=[0.9,-2.0],enter=[7,-1],pose="excited",prop="cookie",then=["laugh","dollar"],face=-1)],
  card=dict(big="$1",sub="+ A LIFETIME OF CHOCOLATE",at="dollar",color="lemon"),
  say="Chocolate chip cookies became one of America's favorite treats. And Ruth got one dollar, and a lot of chocolate."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=INN,cam=C("mid",["ruth","guest"],0,"out"),
  cast=[dict(id="ruth",at=[-0.6,-1.8],pose="wave",prop="cookie:plate",face=1),dict(id="guest",at=[0.9,-2.0],pose="wave",prop="cookie",face=-1)],say="")
]
story={"style":"cine","slug":"chocolate_chip_cookie_one_dollar","length":"medium",
 "highlight":["chocolate chip cookie","one dollar","Toll House","chopped","loved","sales","Nestlé","rest of her life","chocolate chips","favorite"],
 "caps":[["nineteen thirties","1930s"],["nineteen thirty-eight","1938"],["one dollar","$1"]],
 "cast":{"ruth":{"preset":"chef2","outfit":"apron","hairStyle":"bun","hair":"#6b4630"},
  "guest":{"preset":"tourist1","shirt":"#6b4de6"},"fan":{"preset":"grandpa1"},
  "boss":{"preset":"ceo1","jacket":"#7a4a2a","tie":"#ffd23f"},"kid":{"preset":"student2","shirt":"#ff4f7b"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2026-12-21-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
