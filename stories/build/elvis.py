import json
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
STREET={"type":"town","sign":"MEMPHIS","golden":True,"props":[{"type":"truck","at":[-2.6,-0.6],"ry":0.0,"s":0.8,"col":"#2fd6a3","mark":"truck"}]}
OPRY={"type":"concert","screen":"GRAND OLE OPRY"}
BACK={"type":"town","sign":"STAGE DOOR","night":True}
RADIO={"type":"newsroom","screen":"LIVE ON THE RADIO","screenBg":"#6b4de6","props":[{"type":"micStand","at":[0.8,-1.9]}]}
KING={"type":"concert","screen":"KING OF ROCK AND ROLL"}
beats=[
 dict(part="hook",loc=BACK,cam=C("mid",["elvis","boss"],15,"in",focus="boss",dist=4.6),
  cams=[["truck",C("close","elvis",-10,"push",focus="elvis")]],
  cast=[dict(id="elvis",at=[-0.7,-1.0],pose="shock",prop="guitar",then=["sad","truck"],face=1),
        dict(id="boss",at=[0.7,-1.0],pose="point",then=["laugh","truck"],face=-1)],
  card=dict(big="DRIVE A TRUCK?!",sub="",at=0,color="berry"),
  say="Elvis says he was told: go back to driving a truck."),
 dict(part="setup",loc=STREET,cam=C("wide",["elvis","truck"],-15,"truckR",focus="elvis",dist=8),
  cams=[["electric",C("mid","elvis",-30,"in",focus="elvis")]],
  cast=[dict(id="elvis",at=[0.0,0.4],enter=[-4,2.2],enterAt="Elvis",pose="wave",prop="bag",then=["proud","electric"],face=1)],
  card=dict(big="1954",sub="ELVIS, AGE 19, DELIVERY DRIVER",at="nineteen",color="mint"),
  say="In nineteen fifty-four, nineteen year old Elvis was a delivery driver for an electric company."),
 dict(part="setup",loc=OPRY,cam=C("wide",["elvis"],10,"push",focus="elvis",dist=7),
  cams=[["famous",C("mid","elvis",-10,"in",focus="elvis")]],
  cast=[dict(id="elvis",at=[0.0,-2.0],enter=[-7,-2],pose="nervous",prop="guitar",then=["excited","Opry","cheer","famous"],face=1)],
  card=dict(big="ONE SONG",sub="ON THE GRAND OLE OPRY",at="one",color="lemon"),
  say="Then he got to sing one song on the Grand Ole Opry, the most famous country music show."),
 dict(part="mock",level=1,loc=OPRY,cam=C("mid","elvis",-15,"in",focus="elvis"),
  cams=[["crowd",C("mid",["fan","fan2"],10,"in",focus="fan")]],
  cast=[dict(id="elvis",at=[-0.4,-2.0],pose="dance",prop="guitar",then=["nervous","crowd"],face=1),
        dict(id="fan",at=[1.0,0.6],pose="bored",then=["clap","politely"],face=-1),
        dict(id="fan2",at=[2.2,0.8],pose="clap",then=["bored","politely"],face=-1)],
  card=dict(big="*CLAP CLAP*",sub="JUST POLITE APPLAUSE",at="politely",color="berry"),
  say="He sang it fast and wild. The crowd only clapped politely."),
 dict(part="esc1",level=2,loc=BACK,cam=C("mid",["boss","elvis"],10,"in",focus="boss"),
  cams=[["Memphis",C("close","boss",-10,"in",focus="boss")],["truck",C("close","elvis",10,"in",focus="elvis")]],
  cast=[dict(id="boss",at=[0.7,-1.0],enter=[6,0],pose="smug",then=["point","Memphis","laugh","truck"],face=-1),
        dict(id="elvis",at=[-0.7,-1.0],pose="sad",prop="guitar",then=["shock","truck"],face=1)],
  card=dict(big="GO DRIVE A TRUCK",sub="ACCORDING TO ELVIS",at="go",color="#ff8a3d"),
  say="And according to Elvis, the show's manager told him: go back to Memphis and drive a truck!"),
 dict(part="esc2",level=2,loc=BACK,cam=C("mid",["elvis","boss"],-10,"in",focus="elvis"),
  cams=[["hurt",C("close","elvis",-15,"in",focus="elvis")]],
  cast=[dict(id="boss",at=[0.7,-1.0],pose="shrug",then=["cross","hurt"],face=-1),
        dict(id="elvis",at=[-0.7,-1.0],pose="sad",prop="guitar",then=["cry","hurt"],move=[["never",[-5,-0.6]]],face=1)],
  card=dict(big="NEVER AGAIN",sub="HE NEVER SANG THERE AGAIN",at="never",color="#6b4de6"),
  say="The manager later denied it. But Elvis was so hurt, he never sang there again."),
 dict(part="esc3",level=3,loc=RADIO,cam=C("mid","elvis",15,"in",focus="elvis",dist=4.6),
  cams=[["album",C("mid",["elvis","fan"],-10,"orbitR",focus="elvis")]],
  cast=[dict(id="elvis",at=[0.0,-1.6],enter=[-7,-1],pose="dance",prop="guitar",then=["cheer","album"],face=1),
        dict(id="fan",at=[1.5,-1.8],enter=[7,-1],enterAt="album",pose="excited",prop="disc",then=["cheer","TV"],face=-1)],
  card=dict(big="2 WEEKS LATER",sub="A NEW RADIO SHOW",at="Two",until="album",color="mint"),
  say="Two weeks later, he sang on a different radio show. Then came his first album, and TV."),
 dict(part="payoff",loc=KING,cam=C("mid",["elvis","fan2"],10,"push",focus="elvis",dist=6),
  cams=[["Good",C("mid","boss",-10,"in",focus="boss")]],
  cast=[dict(id="elvis",at=[-0.8,-1.0],pose="dance",prop="guitar",then=["proud","King"],face=1),
        dict(id="fan2",at=[0.6,-1.2],pose="cheer",prop="sign:THE KING",face=-1),
        dict(id="boss",at=[1.8,-1.0],enter=[7,-1],pose="shock",then=["fall","trucks"],face=-1)],
  card=dict(big="THE KING",sub="OF ROCK AND ROLL",at="King",until="Good",color="lemon"),
  say="Elvis became the King of Rock and Roll. Good thing he didn't go back to driving trucks."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=KING,cam=C("mid",["elvis","fan2","boss"],0,"out"),
  cast=[dict(id="elvis",at=[-0.8,-1.0],pose="wave",prop="guitar",face=1),dict(id="fan2",at=[0.6,-1.2],pose="wave",prop="sign:THE KING",face=-1),dict(id="boss",at=[1.8,-1.0],pose="facepalm",face=-1)],say="")
]
story={"style":"cine","slug":"elvis_drive_a_truck","length":"medium",
 "highlight":["Elvis","truck","delivery driver","one song","Grand Ole Opry","politely","Memphis","denied","never","album","King"],
 "caps":[["nineteen fifty-four","1954"],["nineteen year old","19-year-old"],["Two weeks","2 weeks"]],
 "cast":{"elvis":{"preset":"rockstar1","hairStyle":"swoop","hair":"#1d1433","jacket":"#ff4f7b"},
  "boss":{"preset":"ceo1","jacket":"#7a5236","hat":{"type":"cowboy","color":"#e8e2d0"}},
  "fan":{"preset":"cowboy2"},"fan2":{"preset":"grandma2"}},
 "beats":beats}
json.dump(story,open('/home/claude/jobs/2026-12-19-1/story.json','w'),indent=1)
print(sum(len(b['say'].split()) for b in beats))
