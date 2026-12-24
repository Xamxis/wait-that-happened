import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
def D(emus,extra=None):
    pr=[{"type":"emu","at":[x,z],"ry":ry,"s":1.6,"run":run} for x,z,ry,run in emus]
    return {"type":"desert","props":pr+(extra or [])}
EM1=D([(-3.2,-5.0,0.4,True),(0.6,-6.0,-0.6,False),(3.4,-5.2,0.9,True),(-1.2,-7.5,0.2,False),(2.0,-8.0,-0.3,True)])
EM2=D([(-3.5,-4.8,3.2,True),(-1.4,-6.2,2.8,True),(1.2,-5.4,3.4,False),(3.6,-6.8,3.0,True)],[{"type":"hayBale","at":[2.8,-3.6]}])
EM3=D([(-3.6,-5.0,0.3,True),(-1.0,-7.5,0.1,True),(3.6,-5.2,0.5,True)],[{"type":"truck","at":[4.0,-11.0],"ry":-0.3}])
WHEAT=D([(-3.0,-5.5,-0.5,False),(2.2,-6.4,0.5,True),(3.8,-4.6,0.0,False)],[{"type":"hayBale","at":[-3.0,-3.4]},{"type":"woodFence","at":[0,-8.5]}])
beats=[
 dict(part="hook",loc=EM1,cam=C("mid",["major","soldier"],10,"push",focus="major",dist=6.2),
  cams=[["birds",C("wide",["major","soldier"],-12,"truckR",focus="major",dist=8)]],
  cast=[dict(id="major",at=[-0.9,-2.4],pose="angry",then=["shock","birds"],face=1),
        dict(id="soldier",at=[1.0,-2.4],pose="scared",then=["facepalm","birds"],face=-1)],
  card=dict(big="ARMY VS EMUS",sub="GUESS WHO LOST",at=0,color="lemon"),
  say="Soldiers with machine guns once lost to birds."),
 dict(part="setup",loc=WHEAT,cam=C("mid",["farmer","farmer2"],-10,"in",focus="farmer",dist=6.2),
  cams=[["desperate",C("close","farmer",12,"in",focus="farmer")]],
  cast=[dict(id="farmer",at=[-0.9,-2.4],pose="angry",then=["cry","desperate"],face=1),
        dict(id="farmer2",at=[1.0,-2.4],enter=[5,0],pose="point",then=["nervous","desperate"],face=-1)],
  card=dict(big="20,000 EMUS",sub="WESTERN AUSTRALIA, 1932",at="twenty",color="mint"),
  say="In nineteen thirty-two, about twenty thousand emus stormed wheat farms in Western Australia, trampling crops and knocking down fences. The farmers were desperate."),
 dict(part="mock",loc=D([(-3.2,-5.6,0.4,False),(3.4,-6.0,0.9,False)]),cam=C("mid",["major","soldier"],12,"in",focus="major",dist=6.2),
  cams=[["bullets",C("close","major",-10,"in",focus="major")]],
  cast=[dict(id="major",at=[-0.9,-2.4],enter=[-5,0],pose="proud",prop="clapper",then=["smug","bullets"],face=1),
        dict(id="soldier",at=[1.0,-2.4],enter=[5,0],pose="cheer",then=["clap","bullets"],face=-1)],
  card=dict(big="2 GUNS",sub="10,000 BULLETS",at="machine",color="berry"),
  say="So the army sent Major Meredith with two machine guns and ten thousand bullets."),
 dict(part="esc1",level=1,loc=EM2,cam=C("wide",["major","soldier"],10,"truckL",focus="major",dist=8),
  cams=[["direction",C("mid",["major","soldier"],-12,"in",focus="soldier",dist=6.2)]],
  cast=[dict(id="major",at=[-0.9,-2.4],pose="point",then=["angry","direction"],face=1),
        dict(id="soldier",at=[1.0,-2.4],pose="run",then=["fall","direction"],face=-1)],
  card=dict(big="TOO FAST",sub="THEY KEPT RUNNING",at="fast",color="lemon"),
  say="But emus are fast, and they kept running off in every direction. The soldiers could barely aim."),
 dict(part="esc2",level=2,loc=EM3,cam=C("mid",["major","soldier"],-10,"in",focus="soldier",dist=6.2),
  cams=[["slow",C("close","soldier",10,"in",focus="soldier")]],
  cast=[dict(id="soldier",at=[0.9,-2.4],pose="scared",then=["dizzy","slow"],face=-1),
        dict(id="major",at=[-0.9,-2.4],pose="confused",then=["facepalm","slow"],face=1)],
  card=dict(big="GUN ON A TRUCK",sub="TOO BUMPY, TOO SLOW",at="truck",color="berry"),
  say="And it got worse. The soldiers even mounted a gun on a truck. But the ground was bumpy, and the truck was too slow to keep up."),
 dict(part="esc3",level=3,loc=EM1,cam=C("mid",["major"],12,"push",focus="major",dist=5),
  cams=[["tanks",C("close","major",-10,"in",focus="major")]],
  cast=[dict(id="major",at=[-0.2,-2.4],pose="present",prop="paper",then=["sad","tanks"],face=1)],
  card=dict(big="LIKE TANKS",sub="SAID THE MAJOR",at="tanks",color="mint"),
  say="Even Major Meredith sounded impressed. He said the emus could face machine guns with the invulnerability of tanks."),
 dict(part="payoff",loc=D([(-3.0,-4.6,0.3,False),(0.2,-6.0,-0.4,False),(3.2,-4.8,0.6,False)]),cam=C("wide",["major","soldier"],-10,"push",focus="major",dist=8),
  cams=[["stayed",C("mid",["major","soldier"],12,"in",focus="soldier",dist=6.2)]],
  cast=[dict(id="major",at=[-0.9,-2.4],pose="cry",then=["facepalm","stayed"],face=1),
        dict(id="soldier",at=[1.0,-2.4],pose="sad",then=["wave","stayed"],face=-1)],
  card=dict(big="EMUS WIN",sub="ARMY GOES HOME",at="home",color="lemon"),
  say="Soon, the army went home. The emus stayed."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=D([(-3.0,-4.6,0.3,False),(0.2,-6.0,-0.4,False),(3.2,-4.8,0.6,False)]),cam=C("mid",["major","soldier"],0,"out",dist=7),
  cast=[dict(id="major",at=[-0.9,-2.4],pose="cry",face=1),dict(id="soldier",at=[1.0,-2.4],pose="facepalm",face=-1)],say="")
]
save('2027-07-09',{"style":"cine","slug":"emu_war_birds_beat_the_army","length":"medium",
 "highlight":["machine guns","birds","emus","bullets","too slow","tanks","stayed"],
 "caps":[["nineteen thirty-two","1932"],["twenty thousand","20,000"],["ten thousand bullets","10,000 BULLETS"]],
 "cast":{"major":{"preset":"guard1","hat":{"type":"helmet","color":"#6b7a4a"},"shirt":"#6b7a4a","pants":"#6b7a4a"},"soldier":{"preset":"guard2","hat":{"type":"helmet","color":"#6b7a4a"},"shirt":"#6b7a4a","pants":"#6b7a4a"},"farmer":{"preset":"farmer1"},"farmer2":{"preset":"farmer2"}},
 "beats":beats})
