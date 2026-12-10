import json,os
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
KNOB={"type":"snowvillage","sign":"PUNXSUTAWNEY","props":[{"type":"stump","at":[1.4,-1.6],"s":1.4},{"type":"snowman","at":[-2.4,-2.6]}]}
DAWN={"type":"snowvillage","sign":"PUNXSUTAWNEY","night":True,"props":[{"type":"stump","at":[1.4,-1.6],"s":1.4},{"type":"balloons","at":[-2.2,-2.6]}]}
TOWN={"type":"town","sign":"PUNXSUTAWNEY","golden":True,"props":[{"type":"flagPole","at":[2.2,-1.4]}]}
NEWS={"type":"newsroom","screen":"SHADOW = 6 MORE WEEKS OF WINTER","screenBg":"#3a3356"}
LAB={"type":"lab","board":["PHIL RIGHT:","3 OUT OF 10"]}
PARTY={"type":"snowvillage","sign":"GROUNDHOG DAY","props":[{"type":"balloons","at":[-2.0,-2.6]},{"type":"balloons","at":[2.2,-2.8]}]}
beats=[
 dict(part="hook",loc=KNOB,cam=C("mid","boss",20,"in",focus="boss",dist=4.2),
  cams=[["weather",C("close","boss",-10,"push",focus="boss")]],
  cast=[dict(id="boss",at=[-0.2,-0.6],pose="present",prop="groundhog:hat",then=["proud","groundhog","point","weather"],face=1)],
  card=dict(big="WEATHER EXPERT?",sub="A GROUNDHOG",at=0,color="lemon"),
  say="Every year, America asks a groundhog about the weather."),
 dict(part="setup",loc=TOWN,cam=C("wide","boss",15,"truckL",focus="boss",dist=6.5),
  cams=[["February",C("mid",["boss","pal"],-10,"in",focus="boss")]],
  cast=[dict(id="boss",at=[-0.6,-0.6],enter=[-7,0],pose="wave",prop="groundhog",then=["present","February"],face=1),
        dict(id="pal",at=[0.9,-0.6],enter=[7,0],enterAt="February",pose="excited",then=["cheer","Pennsylvania"],face=-1)],
  card=dict(big="SINCE 1887",sub="EVERY FEBRUARY 2",at="February",color="mint"),
  say="His name is Punxsutawney Phil. Every February second since eighteen eighty-seven, in a small town in Pennsylvania."),
 dict(part="esc1",level=1,loc=DAWN,cam=C("mid",["fan","fan2"],10,"push",focus="fan",dist=5),
  cams=[["lifts",C("mid",["boss","pal"],-10,"in",focus="boss",dist=5)]],
  cast=[dict(id="fan",at=[-0.9,-0.6],enter=[-7,0],run=True,pose="excited",prop="phone",then=["cheer","lifts"],face=1),
        dict(id="fan2",at=[0.6,-0.6],enter=[7,0],run=True,pose="cheer",prop="coffee",then=["clap","lifts"],face=-1),
        dict(id="boss",at=[-0.6,-1.8],pose="cheer",prop="groundhog:hat",then=["present","lifts"],face=1),
        dict(id="pal",at=[0.8,-1.8],pose="clap",then=["point","everyone"],face=-1)],
  card=dict(big="THOUSANDS",sub="BEFORE SUNRISE",at="Thousands",color="#ff8a3d"),
  say="Thousands of people show up before sunrise. His club lifts him up for everyone to see."),
 dict(part="esc2",level=2,loc=NEWS,cam=C("mid","host",15,"in",focus="host",dist=4.6),
  cams=[["No",C("close","host",-10,"in",focus="host")]],
  cast=[dict(id="host",at=[-0.3,-1.8],pose="point",prop="groundhog",then=["scared","winter","cheer","spring"],face=1)],
  card=dict(big="SHADOW?",sub="WINTER OR SPRING",at="shadow",color="mint"),
  say="If Phil sees his shadow: six more weeks of winter. No shadow: early spring!"),
 dict(part="mock",level=2,loc=KNOB,cam=C("mid",["boss","pal"],10,"in",focus="boss",dist=4.8),
  cams=[["hundred",C("close","boss",-15,"in",focus="boss")]],
  cast=[dict(id="boss",at=[-0.7,-0.6],pose="smug",prop="groundhog:hat",then=["proud","right","laugh","hundred"],face=1),
        dict(id="pal",at=[0.8,-0.6],pose="thumbs",prop="sign:100%",then=["clap","hundred"],face=-1)],
  card=dict(big="100% RIGHT!",sub="SAYS HIS CLUB",at="hundred",color="berry"),
  say="His club says Phil is right one hundred percent of the time."),
 dict(part="esc3",level=3,loc=KNOB,cam=C("mid",["pal","boss"],-10,"push",focus="pal",dist=4.8),
  cams=[["elixir",C("close","pal",10,"in",focus="pal")]],
  cast=[dict(id="pal",at=[0.8,-0.6],pose="present",prop="soda",then=["wink","elixir"],face=-1),
        dict(id="boss",at=[-0.7,-0.6],pose="think",prop="groundhog",then=["dance","elixir"],face=1)],
  card=dict(big="SAME GROUNDHOG?!",sub="THANKS TO AN 'ELIXIR OF LIFE'",at="same",color="lemon"),
  say="They even say it's the same groundhog since the start, thanks to a magic elixir of life."),
 dict(part="yousee",loc=LAB,cam=C("mid",["sci","sci2"],10,"in",focus="sci",dist=5),
  cams=[["three",C("close","sci",-10,"in",focus="sci")]],
  cast=[dict(id="sci",at=[-0.7,-1.2],enter=[-7,0],pose="type",prop="laptop",then=["point","three","laugh","ten."],face=1),
        dict(id="sci2",at=[0.8,-1.2],pose="think",prop="tablet",then=["shock","three"],face=-1)],
  card=dict(big="3 OUT OF 10",sub="PHIL'S REAL SCORE",at="three",color="#ff8a3d"),
  say="You see, weather scientists checked. Over ten years, Phil was right only about three times out of ten."),
 dict(part="payoff",loc=PARTY,cam=C("mid",["boss","sci"],10,"in",focus="sci",dist=5),
  cams=[["party",C("close","boss",-10,"in",focus="boss")]],
  cast=[dict(id="sci",at=[0.8,-0.6],enter=[7,0],pose="present",prop="money",then=["laugh","coin"],face=-1),
        dict(id="boss",at=[-0.7,-0.6],pose="proud",prop="groundhog:hat",then=["shock","coin","dance","party"],face=1)],
  card=dict(big="COIN FLIP: 5/10",sub="PHIL: ABOUT 3/10",at="coin",color="lemon"),
  say="A coin flip would do better. But nobody throws a party for a coin."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=PARTY,cam=C("mid",["boss","sci"],0,"out"),
  cast=[dict(id="boss",at=[-0.7,-0.6],pose="wave",prop="groundhog:hat",face=1),dict(id="sci",at=[0.8,-0.6],pose="facepalm",face=-1)],say="")
]
story={"style":"cine","slug":"groundhog_day_phil_score","length":"medium",
 "highlight":["groundhog","weather","Punxsutawney Phil","Thousands","shadow","winter","spring","one hundred percent","elixir of life","three times out of ten","coin flip","party"],
 "caps":[["eighteen eighty-seven","1887"],["February second","February 2"],["one hundred percent","100%"],["three times out of ten","3 times out of 10"]],
 "cast":{"boss":{"preset":"banker1","hat":{"type":"top","color":"#1d1433"},"jacket":"#1d1433","tie":"#ff4f7b"},
  "pal":{"preset":"grandpa1","hat":{"type":"top","color":"#1d1433"},"jacket":"#3a3356"},
  "fan":{"preset":"tourist2","outfit":"trench","coat":"#ff4f7b","hat":{"type":"beanie","color":"#ffd23f"}},
  "fan2":{"preset":"student1","hat":{"type":"beanie","color":"#2fd6a3"},"shirt":"#6b4de6"},
  "host":{"preset":"reporter1"},"sci":{"preset":"scientist2"},"sci2":{"preset":"scientist1"}},
 "beats":beats}
os.makedirs('/home/claude/jobs/2027-02-02-1',exist_ok=True)
json.dump(story,open('/home/claude/jobs/2027-02-02-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
