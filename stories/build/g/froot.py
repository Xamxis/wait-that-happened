from gcm import *
KIT={"type":"diner","props":[{"type":"cerealBox","at":[2.8,-3.6]}]}
SCH={"type":"school","props":[]}
LAB={"type":"lab","board":"FLAVOR TEST"}
HQ={"type":"hq","sign":"KELLOGGS"}
LIV={"type":"living","tv":False,"props":[{"type":"lampFloor","at":[-2.6,-4.2]}]}
BOX="cbox:#ff4f7b:LOOPS"
beats=[
 beat("hook",KIT,"Froot Loops are all the same flavor.",[dict(id="kid",x=-0.9,pose="shock",prop=BOX,p2="point"),dict(id="mom",x=1.0,pose="smug",prop=BOX,p2="shrug",enter=[7,-1])],cd("ONE FLAVOR","ALL THE COLORS",0,"lemon"),yaw=12),
 beat("setup",KIT,"Kids swear the red ones taste like cherry, and the green ones taste like lime. Every breakfast has this fight.",[dict(id="kid",x=-0.9,pose="angry",prop=BOX,p2="slam"),dict(id="mom",x=1.0,pose="laugh",p2="shake" if False else "shrug")],cd("RED = CHERRY?","GREEN = LIME?","cherry","berry"),yaw=-10),
 beat("mock",LIV,"Brothers argued, friends bet snacks, and everyone felt completely sure they could taste the difference.",[dict(id="kid",x=-0.9,pose="cross",prop=BOX,p2="smug"),dict(id="bro",x=1.0,pose="angry",p2="point",enter=[7,-1])],cd("SURE THEY CAN","TASTE THE DIFFERENCE","argued","tang"),yaw=10),
 beat("esc1",HQ,"But according to Kellogg's, every single loop is flavored the same.",[dict(id="boss",x=-0.9,pose="present",prop=BOX,p2="smug"),dict(id="kid",x=1.0,pose="shock",p2="scared",enter=[7,-1])],cd("SAME FLAVOR","SAYS KELLOGG'S","Kelloggs" if False else "single","mint"),yaw=-10,level=1),
 beat("esc2",KIT,"That flavor is simply called Froot, a blend of fruity tastes, and no color gets its own special flavor.",[dict(id="kid",x=-0.9,pose="confused",prop=BOX,p2="think"),dict(id="mom",x=1.0,pose="point",p2="wink")],cd("ONE FLAVOR","IT'S CALLED FROOT","Froot","lemon"),yaw=10,level=2),
 beat("yousee",LAB,"You see, in one blind taste test, people found almost no difference between the colors. Their eyes did the tricking.",[dict(id="sci",x=-0.9,pose="present",prop=BOX,p2="think"),dict(id="kid",x=1.0,pose="shock",p2="facepalm",enter=[7,-1])],cd("BLIND TEST","NO BIG DIFFERENCE","blind","berry"),yaw=-10),
 beat("payoff",KIT,"So next time you swear the green one is lime, remember: it is all just Froot, in different colors.",[dict(id="kid",x=-0.9,pose="facepalm",prop=BOX,p2="sad"),dict(id="mom",x=1.0,pose="laugh",p2="dance",enter=[7,-1])],cd("ALL JUST FROOT","","Froot","lemon"),yaw=10),
 outro(KIT,[dict(id="kid",x=-0.9,pose="facepalm",prop=BOX),dict(id="mom",x=1.0,pose="laugh")])
]
save('2027-05-25',{"style":"cine","slug":"froot_loops_same_flavor","length":"medium",
 "highlight":["same flavor","cherry","lime","Froot","blind taste test"],
 "caps":[],
 "cast":{"kid":{"preset":"student1"},"mom":{"preset":"chef2"},"bro":{"preset":"student2"},"boss":{"preset":"ceo1"},"sci":{"preset":"scientist1"}},
 "beats":beats})
