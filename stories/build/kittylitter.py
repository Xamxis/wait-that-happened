import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
SNOW={"type":"snowvillage","sign":"CASSOPOLIS"}
HOME={"type":"living","tv":False,"wall":"#77726b","props":[{"type":"fireplace","at":[-5.2,-5.6],"s":1.5}]}
YARD={"type":"factory","sign":"LOWE","text":"CLAY","props":[{"type":"oilDrum","at":[2.4,-3.0]},{"type":"pallet","at":[-2.6,-3.2]}]}
SHOP={"type":"town","sign":"PET SHOP","window":"PETS"}
HQ={"type":"hq","sign":"KITTY LITTER","props":[{"type":"moneyStack","at":[5.6,-1.2]}]}
beats=[
 dict(part="hook",loc=HQ,cam=C("mid","ed",20,"in",focus="ed",dist=4.2),
  cams=[["million",C("close","ed",-10,"push",focus="ed")]],
  cast=[dict(id="ed",at=[4.2,-0.6],pose="present",prop="litter",then=["count","million"],face=1)],
  card=dict(big="$200 MILLION",sub="FOR A BAG OF DIRT?!",at=0,color="lemon"),
  say="A bag of dirt turned into a two hundred million dollar company."),
 dict(part="setup",loc=SNOW,cam=C("mid","kay",15,"push",focus="kay",dist=4.8),
  cams=[["frozen",C("close","kay",-12,"in",focus="kay")]],
  cast=[dict(id="kay",at=[-0.2,-1.0],enter=[-7,0],pose="nervous",prop="cat",then=["shock","frozen"],face=1)],
  card=dict(big="1947",sub="THE CAT'S SAND IS FROZEN",at="frozen",color="mint"),
  caps=[["nineteen forty-seven","1947"]],
  say="In nineteen forty-seven, Ed Lowe's neighbor had a problem: her cat's sand had frozen solid."),
 dict(part="esc1",level=1,loc=HOME,cam=C("mid","kay",15,"in",focus="kay",dist=4.4),
  cams=[["paw",C("mid","kay",-25,"orbitL",focus="kay",dist=4.0)]],
  cast=[dict(id="kay",at=[-3.0,-3.9],pose="present",prop="cat:#3a3356",then=["disgust","sooty","facepalm","house"],face=1)],
  card=dict(big="SOOTY PAWS!",sub="ASHES ALL OVER THE HOUSE",at="sooty",color="berry"),
  say="So she used ashes, and her cat left sooty paw prints all over the house!"),
 dict(part="esc2",level=2,loc=YARD,cam=C("mid",["ed","kay"],10,"in",focus="ed",dist=5),
  cams=[["bag",C("mid",["kay","ed"],-12,"orbitR",focus="kay")],["more",C("close","kay",10,"in",focus="kay")]],
  cast=[dict(id="ed",at=[-0.7,-1.6],pose="present",prop="litter:CLAY",then=["thumbs","bag"],face=1),
        dict(id="kay",at=[0.8,-1.6],enter=[7,0],pose="talk",prop="cat:#3a3356",then=["excited","worked","cheer","more"],face=-1)],
  card=dict(big="CLAY!",sub="SOAKS UP OIL",at="clay",color="#ff8a3d"),
  say="Ed's family sold a clay that soaks up oil. He gave her a bag. It worked so well, she wanted more!"),
 dict(part="mock",level=2,loc=SHOP,cam=C("mid",["owner","ed"],10,"in",focus="owner",dist=5),
  cams=[["nobody",C("close","owner",-15,"in",focus="owner")]],
  cast=[dict(id="ed",at=[-0.8,-0.6],enter=[-7,0],pose="present",prop="litter",then=["confused","nobody"],face=1),
        dict(id="owner",at=[0.8,-0.6],pose="cross",then=["laugh","cheaper","smug","nobody"],face=-1)],
  card=dict(big="NO THANKS!",sub="SAND IS WAY CHEAPER",at="cheaper",color="berry"),
  say="Ed wrote Kitty Litter on ten bags. But the pet shop owner said: sand is way cheaper. Nobody will pay for this!"),
 dict(part="esc3",level=3,loc=SHOP,cam=C("mid",["ed","owner"],-10,"push",focus="ed",dist=4.6),
  cams=[["free",C("close","ed",10,"in",focus="ed")]],
  cast=[dict(id="ed",at=[-0.8,-0.6],pose="think",prop="litter",then=["wink","free"],face=1),
        dict(id="owner",at=[0.8,-0.6],pose="smug",then=["surprised","free"],face=-1)],
  card=dict(big="FREE!",sub="JUST GIVE IT AWAY",at="free",color="lemon"),
  say="So Ed said: then give it away for free!"),
 dict(part="payoff",loc=HQ,cam=C("mid",["ed","owner"],10,"in",focus="ed",dist=5),
  cams=[["two",C("mid",["owner","ed"],-15,"orbitL",focus="owner")],["dirt",C("close","owner",10,"in",focus="owner")]],
  cast=[dict(id="ed",at=[3.6,-0.6],pose="present",prop="litter",then=["count","nineteen","proud","dirt"],face=1),
        dict(id="kay",at=[2.4,-0.8],pose="cheer",prop="cat",then=["dance","paid"],face=1),
        dict(id="owner",at=[5.2,-0.6],enter=[9,0],pose="shock",then=["facepalm","dirt"],face=-1)],
  card=dict(big="$200 MILLION",sub="SOLD IN 1990",at="two",color="lemon"),
  caps=[["nineteen ninety","1990"]],
  say="Cat owners tried it, came back, and paid. In nineteen ninety, Ed's company sold for about two hundred million dollars. For dirt."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=HQ,cam=C("mid",["kay","ed","owner"],0,"out"),
  cast=[dict(id="kay",at=[2.4,-0.8],pose="wave",prop="cat",face=1),dict(id="ed",at=[3.6,-0.6],pose="wave",prop="litter",face=1),dict(id="owner",at=[5.2,-0.6],pose="cry",face=-1)],say="")
]
caps=[]
for b in beats: caps+=b.pop('caps',[])
story={"style":"cine","slug":"kitty_litter_bag_of_dirt","length":"medium",
 "highlight":["bag of dirt","two hundred million","frozen","ashes","sooty","clay","Kitty Litter","cheaper","free","dirt"],
 "caps":caps+[["two hundred million dollar","$200 MILLION"],["two hundred million dollars","$200 MILLION"],["ten bags","10 BAGS"]],
 "cast":{"ed":{"preset":"delivery1","shirt":"#2fd6a3","hat":None},
  "kay":{"preset":"grandma2","shirt":"#6b4de6"},
  "owner":{"preset":"clerk1","shirt":"#ff8a3d","hairStyle":"bald","mustache":True}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2027-01-19-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
