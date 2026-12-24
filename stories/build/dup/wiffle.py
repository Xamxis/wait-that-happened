import sys; sys.path.insert(0,'/home/claude/build'); from common import C, save
PARK={"type":"park"}
GAR={"type":"garage","carCol":"#2f6fd8"}
STADIUM={"type":"stadium","score":"WIFFLE 8"}
LAB={"type":"lab","board":["EIGHT","HOLES"]}
STORE={"type":"supermarket"}
FAC={"type":"factory","text":"WIFFLE BALLS","col":"#ffd23f"}
beats=[
 dict(part="hook",loc=PARK,cam=C("mid",["dave","pitcher"],12,"push",focus="dave",dist=5.2),
  cams=[["curves",C("close","pitcher",-10,"in",focus="pitcher")]],
  cast=[dict(id="dave",at=[-0.8,-1.2],pose="present",prop="wiffle",then=["point","holes","excited","curves"],face=1),
        dict(id="pitcher",at=[1.0,-1.2],pose="point",prop="wiffle",then=["cheer","holes","dance","curves"],face=-1)],
  card=dict(big="HOLES = CURVES",sub="THE WIFFLE BALL",at=0,color="mint"),
  say="A plastic ball with holes in it can curve like magic."),
 dict(part="setup",loc=PARK,cam=C("wide",["dave","kid1","kid2"],-10,"truckR",focus="dave",dist=6.6),
  cams=[["broomstick",C("mid",["kid1","kid2"],12,"in",focus="kid1")]],
  cast=[dict(id="dave",at=[-1.8,-1.4],enter=[-7,0],pose="think",prop="coffee",then=["point","broomstick","surprised","broomstick"],face=1),
        dict(id="kid1",at=[0.0,-1.4],pose="slam",prop="wiffle",then=["run","broomstick"],face=-1),
        dict(id="kid2",at=[1.8,-1.4],enter=[7,0],run=True,pose="excited",then=["cheer","broomstick"],face=-1)],
  card=dict(big="1953",sub="FAIRFIELD, CONNECTICUT",at="nineteen",color="lemon"),
  say="In nineteen fifty-three, David Mullany watched kids in Connecticut play baseball with a plastic golf ball and a broomstick."),
 dict(part="esc1",level=1,loc=PARK,cam=C("mid",["pitcher","dave"],10,"in",focus="pitcher",dist=5.0),
  cams=[["hard",C("close","pitcher",-12,"push",focus="pitcher")]],
  cast=[dict(id="pitcher",at=[-0.9,-1.2],pose="nervous",prop="wiffle",then=["sad","curve","shrug","hard"],face=1),
        dict(id="dave",at=[1.0,-1.2],pose="think",then=["confused","curve","think","hard"],face=-1)],
  card=dict(big="HARD TO CURVE",sub="THE SMALL BALL",at="Throwing",color="berry"),
  say="But throwing a curveball with that little ball was really hard. Mullany wanted something better."),
 dict(part="esc2",level=2,loc=GAR,cam=C("mid",["dave"],-12,"in",focus="dave",dist=4.6),
  cams=[["eight",C("close","dave",10,"push",focus="dave")]],
  cast=[dict(id="dave",at=[-0.3,-1.5],enter=[-6,0],pose="write",prop="wiffle",then=["present","eight","cheer","eight"],face=1)],
  card=dict(big="8 HOLES",sub="ON ONE HALF",at="eight",color="lemon"),
  say="After lots of tries, he made a hollow plastic ball with eight long holes on one half. And it swerved almost by itself."),
 dict(part="esc3",level=3,loc=PARK,cam=C("wide",["dave","kid1","kid2"],-10,"orbitR",focus="dave",dist=6.6),
  cams=[["trunk",C("mid","dave",12,"in",focus="dave")]],
  cast=[dict(id="dave",at=[-1.6,-1.4],pose="present",prop="sign:WIFFLE 49¢",then=["laugh","trunk"],face=1),
        dict(id="kid1",at=[0.2,-1.4],enter=[6,0],run=True,pose="excited",prop="money",then=["cheer","trunk"],face=-1),
        dict(id="kid2",at=[1.9,-1.4],enter=[7,0],pose="cheer",then=["dance","trunk"],face=-1)],
  card=dict(big="WHIFF",sub="ALMOST SWING AND MISS",at="whiff",color="mint"),
  say="He named it after whiff, baseball slang for swinging and missing. Then he sold the balls from the trunk of his car, and they sold out within days."),
 dict(part="payoff",loc=FAC,cam=C("wide",["dave","clerk"],8,"push",focus="dave",dist=6.4),
  cams=[["missing",C("mid",["dave","clerk"],-12,"in",focus="dave")]],
  cast=[dict(id="dave",at=[-0.9,-1.4],pose="proud",prop="wiffle",then=["laugh","missing"],face=1),
        dict(id="clerk",at=[1.0,-1.4],enter=[7,0],pose="count",prop="money",then=["cheer","missing"],face=-1)],
  card=dict(big="MILLIONS SOLD",sub="A FACTORY IN 1959",at="Woolworth",color="lemon"),
  say="A big store, Woolworth, ordered tons of them in nineteen fifty-nine, and he opened a factory. All thanks to some holes, and a lot of swinging and missing."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=STADIUM,cam=C("mid",["dave","pitcher"],0,"out"),
  cast=[dict(id="dave",at=[-0.9,-1.4],pose="cheer",prop="wiffle",face=1),dict(id="pitcher",at=[0.9,-1.4],pose="wave",face=-1)],say="")
]
save('2027-03-25',{"style":"cine","slug":"wiffle_ball_holes_curve","length":"medium",
 "highlight":["plastic ball","eight long holes","whiff","swinging and missing","trunk of his car","Woolworth"],
 "caps":[["nineteen fifty-three","1953"],["nineteen fifty-nine","1959"],["eight","8"]],
 "cast":{"dave":{"preset":"inventor2","shirt":"#ff8a3d"},"pitcher":{"preset":"coach1"},"kid1":{"preset":"student1","shirt":"#ff4f7b"},"kid2":{"preset":"student2"},"clerk":{"preset":"clerk1"}},
 "beats":beats})
