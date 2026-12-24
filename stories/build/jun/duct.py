import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
PLANT={"type":"factory","col":"#d94f3a","text":"BOX PLANT","props":[]}
OFFICE={"type":"hq","sign":"PLANT OFFICE"}
HOME={"type":"living","tv":False}
DC={"type":"hq","sign":"WHITE HOUSE"}
FIELD={"type":"desert"}
beats=[
 dict(part="hook",loc=PLANT,cam=C("mid",["vesta"],10,"push",focus="vesta",dist=4.6),
  cams=[["tape",C("close","vesta",-10,"in",focus="vesta")]],
  cast=[dict(id="vesta",at=[-0.4,-3.0],pose="present",prop="tape:#b8bcc4",then=["proud","tape"],face=1)],
  card=dict(big="WROTE TO FDR",sub="ABOUT TAPE",at=0,color="lemon"),
  say="A factory worker once wrote to the President about tape."),
 dict(part="setup",loc=PLANT,cam=C("mid",["vesta"],-12,"in",focus="vesta",dist=5.4),
  cams=[["paper",C("wide",["vesta"],14,"truckR",focus="vesta",dist=7)]],
  cast=[dict(id="vesta",at=[-0.6,-3.0],enter=[-7,0],pose="write",prop="briefcase",then=["nervous","paper","shock"],face=1)],
  card=dict(big="1943",sub="ILLINOIS",at="Nineteen",color="mint"),
  say="In nineteen forty-three, Vesta Stoudt packed ammunition boxes at a factory in Illinois. The boxes were sealed with thin paper tape, and the pull tabs kept tearing off."),
 dict(part="mock",loc=OFFICE,cam=C("mid",["vesta","boss"],10,"in",focus="boss",dist=5.8),
  cams=[["ignored",C("close","boss",-10,"in",focus="boss")]],
  cast=[dict(id="vesta",at=[-0.9,-2.4],enter=[-7,0],pose="present",prop="tape:#b8bcc4",then=["pitch","cloth"],face=1),
        dict(id="boss",at=[1.0,-2.4],pose="cross",then=["laugh","shrugged","smug"],face=-1)],
  card=dict(big="IGNORED",sub="BY HER BOSSES",at="ignored",color="berry"),
  say="She told her bosses to use strong cloth tape instead. They just shrugged and ignored her."),
 dict(part="esc1",level=1,loc=HOME,cam=C("mid",["vesta"],-28,"in",focus="vesta",dist=5.2),
  cams=[["drawings",C("close","vesta",-20,"in",focus="vesta")]],
  cast=[dict(id="vesta",at=[-0.6,-2.8],pose="write",prop="paper",then=["think","drawings","present"],face=1)],
  card=dict(big="A LETTER",sub="WITH DRAWINGS",at="letter",color="tang"),
  say="So she went home and wrote a letter to the President of the United States, with drawings."),
 dict(part="esc2",level=2,loc=DC,cam=C("mid",["fdr","aide"],8,"in",focus="fdr",dist=5.8),
  cams=[["merit",C("close","fdr",-10,"in",focus="fdr")]],
  cast=[dict(id="aide",at=[1.0,-2.6],enter=[7,-1],pose="present",prop="envelope",then=["point","merit"],face=-1),
        dict(id="fdr",at=[-0.9,-2.6],pose="think",prop="paper",then=["excited","merit","cheer"],face=1)],
  card=dict(big="EXCEPTIONAL",sub="MERIT",at="exceptional",color="lemon"),
  say="Roosevelt passed her idea on, and the army wrote back that it was of exceptional merit."),
 dict(part="esc3",level=3,loc=PLANT,cam=C("mid",["vesta","soldier"],8,"in",focus="soldier",dist=6.2),
  cams=[["ducts",C("wide",["vesta","soldier"],-12,"rise",focus="vesta",dist=8)]],
  cast=[dict(id="soldier",at=[0.9,-2.6],enter=[7,-1],pose="cheer",prop="briefcase",then=["excited","snap","cheer"],face=-1),
        dict(id="vesta",at=[-0.9,-2.6],pose="proud",prop="tape:#b8bcc4",then=["wave","ducts"],face=1)],
  card=dict(big="DUCT TAPE",sub="FROM HEATING DUCTS",at="ducts",color="mint"),
  say="Soon waterproof cloth tape opened boxes in a snap. Later people used it on heating ducts, and that is where the name duct tape comes from."),
 dict(part="payoff",loc=OFFICE,cam=C("mid",["vesta","boss"],10,"in",focus="vesta",dist=5.4),
  cams=[["not",C("close","boss",-10,"in",focus="boss")]],
  cast=[dict(id="vesta",at=[-0.9,-2.0],pose="proud",prop="tape:#b8bcc4",then=["cheer","not"],face=1),
        dict(id="boss",at=[1.0,-2.0],enter=[7,-1],pose="shock",then=["facepalm","not","fall"],face=-1)],
  card=dict(big="PRESIDENT: YES",sub="BOSSES: NO",at="ignored",color="lemon"),
  say="Her bosses ignored her. The President did not."),
 dict(part="outro",endcard="NEW TRUE STORY TOMORROW",loc=OFFICE,cam=C("mid",["vesta","boss"],0,"out",dist=6),
  cast=[dict(id="vesta",at=[-0.9,-2.0],pose="cheer",prop="tape:#b8bcc4",face=1),dict(id="boss",at=[1.0,-2.0],pose="facepalm",face=-1)],say="")
]
save('2027-06-18',{"style":"cine","slug":"duct_tape_letter_to_president","length":"medium",
 "highlight":["President","cloth tape","ignored","exceptional merit","duct tape"],
 "caps":[["nineteen forty-three","1943"]],
 "cast":{"vesta":{"preset":"builder2"},"boss":{"preset":"ceo1"},"fdr":{"preset":"founder1","outfit":"trench"},"aide":{"preset":"clerk2"},"soldier":{"preset":"guard1"}},
 "beats":beats})
