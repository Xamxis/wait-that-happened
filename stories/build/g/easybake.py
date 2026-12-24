from gcm import *
KIT={"type":"diner","props":[{"type":"cake","at":[2.8,-3.6]}]}
FAC={"type":"factory","col":"#ff8a3d","text":"TOYS"}
HQ={"type":"hq","sign":"TOY COMPANY"}
LIV={"type":"living","tv":False,"props":[{"type":"lampFloor","at":[-2.6,-4.2]}]}
TOWN={"type":"town","sign":"PRETZELS"}
OV="ezoven"
beats=[
 beat("hook",KIT,"This toy oven baked cakes with a light bulb.",[dict(id="kid",x=-0.9,pose="cheer",prop=OV,p2="excited"),dict(id="mom",x=1.0,pose="surprised",p2="laugh",enter=[7,-1])],cd("LIGHT BULB","POWERED OVEN",0,"lemon"),yaw=12),
 beat("setup",TOWN,"In nineteen sixty-three, a toy salesman named Norman Shapiro saw pretzel vendors keeping snacks warm in little ovens.",[dict(id="sales",x=-0.9,pose="point",p2="think"),dict(id="vend",x=1.0,pose="present",prop="pizza" if False else "popcorn",p2="wave",enter=[7,-1])],cd("1963","PRETZEL IDEA","pretzel","mint"),yaw=-10),
 beat("mock",HQ,"A toy oven that bakes with a regular light bulb? It sounded odd. But it worked.",[dict(id="sales",x=-0.9,pose="pitch",prop=OV,p2="proud"),dict(id="boss",x=1.0,pose="confused",p2="smug",enter=[7,-1])],cd("A LIGHT BULB?","SOUNDED ODD","light","tang"),yaw=10),
 beat("esc1",KIT,"The bulb heated the little oven to about three hundred fifty degrees.",[dict(id="kid",x=-0.9,pose="present",prop=OV,p2="cheer"),dict(id="mom",x=1.0,pose="shock",p2="clap",enter=[7,-1])],cd("350 DEGREES","FROM ONE BULB","three","berry"),yaw=-10,level=1),
 beat("esc2",LIV,"Kids loved it. Kenner sold five hundred thousand ovens in the very first year.",[dict(id="kid",x=-0.9,pose="dance",prop="cake",p2="cheer"),dict(id="boss",x=1.0,pose="count",prop="money",p2="cheer",enter=[7,-1])],cd("500,000","IN YEAR ONE","five","mint"),yaw=10,level=2),
 beat("yousee",HQ,"You see, by twenty eleven, the old kind of bulbs were being phased out in the United States.",[dict(id="boss",x=-0.9,pose="sad",prop="paper",p2="facepalm"),dict(id="sales",x=1.0,pose="shrug",p2="think",enter=[7,-1])],cd("BULBS GONE","PHASED OUT","bulbs","lemon"),yaw=-10),
 beat("payoff",FAC,"So the company gave the oven a real heating part. The oven that ran on a light bulb lost its light bulb.",[dict(id="boss",x=-0.9,pose="present",prop=OV,p2="shrug"),dict(id="kid",x=1.0,pose="sad",p2="cry",enter=[7,-1])],cd("NO MORE BULB","2011","heating","lemon"),yaw=10),
 outro(FAC,[dict(id="boss",x=-0.9,pose="present",prop=OV),dict(id="kid",x=1.0,pose="sad")])
]
save('2027-05-29',{"style":"cine","slug":"easy_bake_oven_light_bulb","length":"medium",
 "highlight":["light bulb","Easy-Bake","five hundred thousand","phased out"],
 "caps":[["nineteen sixty-three","1963"],["three hundred fifty","350"],["five hundred thousand","500,000"],["twenty eleven","2011"]],
 "cast":{"kid":{"preset":"student1"},"mom":{"preset":"chef2"},"sales":{"preset":"clerk1"},"vend":{"preset":"chef1"},"boss":{"preset":"ceo1"}},
 "beats":beats})
