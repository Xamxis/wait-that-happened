import json,os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
BEAR=lambda at,**k: dict({"type":"teddyBear","at":at,"s":4.5,"mark":"bear"},**k)
WOODS={"type":"park","props":[BEAR([1.6,-3.2],ry=-0.3),{"type":"stump","at":[1.6,-3.6]},{"type":"log","at":[-2.6,-4]}]}
WOODS0={"type":"park","props":[{"type":"log","at":[-2.6,-4]},{"type":"mountain","at":[8,-34],"s":3}]}
WH={"type":"hq","sign":"WHITE HOUSE"}
NEWS={"type":"newsroom","screen":"DRAWING THE LINE","screenBg":"#3a3356","props":[{"type":"easel","at":[1.2,-2.2],"ry":-0.4}]}
SHOP={"type":"town","sign":"CANDY SHOP","window":"TEDDY'S BEAR","golden":True,"props":[{"type":"teddyBear","at":[1.6,-1.2],"s":1.6}]}
FAC={"type":"factory","text":"TOY COMPANY","props":[{"type":"teddyBear","at":[1.5,-3.4],"s":2},{"type":"teddyBear","at":[2.1,-3.6],"s":2,"col":"#8a5a32"},{"type":"cardboardBox","at":[-1.8,-3.4]}]}
beats=[
 dict(part="hook",loc=WOODS,cam=C("mid","pres",20,"in",focus="pres",dist=4.4),
  cams=[["no",C("close","pres",-10,"push",focus="pres")]],
  cast=[dict(id="pres",at=[-0.4,-2.0],pose="present",prop="teddy",then=["angry","no","cross","said"],face=1)],
  card=dict(big="NO!",sub="SAID THE PRESIDENT",at=0,color="berry"),
  say="The teddy bear exists because a president said no."),
 dict(part="setup",loc=WOODS0,cam=C("wide",["pres","guide"],15,"truckL",focus="pres",dist=6.8),
  cams=[["Mississippi",C("mid",["pres","guide"],-10,"in",focus="pres")]],
  cast=[dict(id="pres",at=[-0.6,-1.8],enter=[-7,-1],pose="excited",prop="paper",then=["point","Mississippi"],face=1),
        dict(id="guide",at=[0.9,-1.9],enter=[7,-1],pose="wave",then=["thumbs","Mississippi"],face=-1)],
  card=dict(big="1902",sub="A BEAR HUNT IN MISSISSIPPI",at="nineteen",color="mint"),
  say="In nineteen oh two, President Theodore Roosevelt went on a bear hunt in Mississippi."),
 dict(part="esc1",level=1,loc=WOODS,cam=C("full",["guide","bear"],10,"push",focus="guide",dist=7),
  cams=[["shoot",C("mid",["pres","guide"],-15,"in",focus="pres")]],
  cast=[dict(id="guide",at=[0.2,-2.0],enter=[-6,-1],run=True,pose="point",then=["present","tied","pitch","shoot"],face=1),
        dict(id="pres",at=[-1.2,-1.8],enter=[-7,-1],enterAt="president",pose="confused",then=["shock","shoot"],face=1)],
  card=dict(big="TIED TO A TREE",sub="JUST SHOOT, MR. PRESIDENT!",at="tied",color="#ff8a3d"),
  say="His helpers caught a bear and tied it to a tree. Now the president just had to shoot."),
 dict(part="esc2",level=2,loc=WOODS,cam=C("mid",["pres","guide"],10,"in",focus="pres",dist=4.8),
  cams=[["unfair",C("close","pres",-10,"in",focus="pres")]],
  cast=[dict(id="pres",at=[-0.6,-1.8],pose="angry",then=["slam","refused","cross","unfair"],face=1),
        dict(id="guide",at=[0.8,-1.9],pose="pitch",then=["shock","refused","sad","unfair"],face=-1)],
  card=dict(big="NOT FAIR!",sub="ROOSEVELT REFUSED",at="refused",color="berry"),
  say="Roosevelt refused. He said that would be totally unfair."),
 dict(part="mock",level=2,loc=NEWS,cam=C("mid","artist",15,"in",focus="artist",dist=4.6),
  cams=[["everywhere",C("mid",["artist","reader"],-10,"orbitL",focus="artist",dist=5)]],
  cast=[dict(id="artist",at=[-0.5,-1.8],pose="write",prop="pen",then=["laugh","fun","present","everywhere"],face=1),
        dict(id="reader",at=[1.0,-1.8],pose="laugh",prop="paper",then=["point","everywhere"],face=-1)],
  card=dict(big="CARTOON!",sub="IN THE NEWSPAPER",at="cartoonist",color="lemon"),
  say="A newspaper cartoonist made fun of the moment, and his drawing went everywhere."),
 dict(part="esc3",level=3,loc=SHOP,cam=C("mid",["morris","rose"],0,"in",focus="morris",dist=5.4),
  cams=[["sewed",C("mid",["rose","morris"],-10,"in",focus="rose",dist=5)]],
  cast=[dict(id="morris",at=[-0.7,-0.6],pose="present",prop="paper",then=["think","sewed"],face=1),
        dict(id="rose",at=[0.7,-0.6],enter=[7,0],pose="excited",prop="teddy",then=["present","sewed","proud","bear"],face=-1)],
  card=dict(big="BROOKLYN",sub="A STUFFED BEAR",at="Brooklyn",color="mint"),
  say="In Brooklyn, candy shop owners Morris and Rose Michtom saw the cartoon. They sewed a stuffed bear."),
 dict(part="esc3",level=3,loc=WH,cam=C("mid",["morris","pres"],10,"in",focus="morris",dist=4.8),
  cams=[["yes",C("close","pres",-10,"in",focus="pres")]],
  cast=[dict(id="morris",at=[3.4,-1.4],enter=[-2,-1],pose="nervous",prop="teddy",then=["pitch","name","cheer","yes"],face=1),
        dict(id="pres",at=[4.8,-1.4],pose="think",prop="paper",then=["thumbs","yes"],face=-1)],
  card=dict(big="YES!",sub="USE MY NAME",at="yes",color="lemon"),
  say="But here's the crazy part: Morris asked the president if he could use his name. And he said yes!"),
 dict(part="payoff",loc=FAC,cam=C("mid",["morris","rose"],10,"in",focus="morris",dist=5),
  cams=[["company",C("full",["morris","rose","kid"],-10,"push",focus="kid",dist=6.5)],["no",C("close","morris",-10,"in",focus="morris")]],
  cast=[dict(id="morris",at=[-0.9,-2.6],pose="count",prop="money",then=["dance","company","proud","no"],face=1),
        dict(id="rose",at=[0.3,-2.6],pose="present",prop="teddy",then=["cheer","company"],face=-1),
        dict(id="kid",at=[1.5,-2.6],enter=[7,-1],enterAt="company",run=True,pose="excited",prop="teddy:#d8a060",then=["dance","president"],face=-1)],
  card=dict(big="TOY COMPANY",sub="BUILT ON ONE BEAR",at="company",color="lemon"),
  say="Teddy's bears sold so fast, the Michtoms started a whole toy company. All because a president said no."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=FAC,cam=C("mid",["morris","rose","kid"],0,"out",dist=6),
  cast=[dict(id="morris",at=[-0.9,-2.6],pose="wave",prop="teddy",face=1),dict(id="rose",at=[0.3,-2.6],pose="wave",face=-1),dict(id="kid",at=[1.5,-2.6],pose="dance",prop="teddy:#d8a060",face=-1)],say="")
]
story={"style":"cine","slug":"teddy_bear_president_said_no","length":"medium",
 "highlight":["teddy bear","said no","Theodore Roosevelt","tied","refused","unfair","cartoonist","Brooklyn","stuffed bear","yes","toy company"],
 "caps":[["nineteen oh two","1902"]],
 "cast":{"pres":{"preset":"explorer1","mustache":True,"glasses":True,"hair":"#6b4630"},
  "guide":{"preset":"cowboy1","shirt":"#3a8a4a"},"artist":{"preset":"artist1"},"reader":{"preset":"grandpa2"},
  "morris":{"preset":"clerk1","outfit":"apron","mustache":True,"hair":"#2a1a10"},"rose":{"preset":"clerk2","outfit":"dress","dress":"#ff4f7b"},
  "kid":{"preset":"student2","shirt":"#ffd23f"}},
 "beats":beats}
os.makedirs('/home/claude/jobs/2027-01-28-1',exist_ok=True)
json.dump(story,open('/home/claude/jobs/2027-01-28-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
