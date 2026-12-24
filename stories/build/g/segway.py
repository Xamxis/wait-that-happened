from gcm import *
LOT={"type":"lot"}
HQ={"type":"hq","sign":"INVENTIONS"}
SHOP={"type":"town","sign":"RECALL"}
PARK={"type":"park","props":[{"type":"fountain","at":[2.8,-4.0]}]}
SEG="segway:#2fd6a3"
beats=[
 beat("hook",LOT,"This scooter was called bigger than the Internet.",[dict(id="inv",x=-0.9,pose="present",prop=SEG,p2="cheer"),dict(id="vc",x=1.0,pose="excited",p2="clap",enter=[7,-1])],cd("BIGGER THAN","THE INTERNET?",0,"lemon"),yaw=12),
 beat("setup",HQ,"In two thousand one, inventor Dean Kamen showed off the Segway, a scooter that balances all by itself.",[dict(id="inv",x=-0.9,pose="pitch",prop=SEG,p2="proud"),dict(id="vc",x=1.0,pose="think",p2="point",enter=[7,-1])],cd("2001","SELF-BALANCING","Segway","mint"),yaw=-10),
 beat("mock",HQ,"Steve Jobs said it was as big a deal as the personal computer. Investor John Doerr said it would be bigger than the Internet.",[dict(id="vc",x=-0.9,pose="pitch",p2="cross"),dict(id="inv",x=1.0,pose="proud",prop=SEG,p2="cheer")],cd("HUGE HYPE","","Investor","tang"),yaw=10),
 beat("esc1",LOT,"It cost about five thousand dollars. That is a lot of allowance.",[dict(id="kid",x=-0.9,pose="shock",p2="facepalm"),dict(id="inv",x=1.0,pose="count",prop="money",p2="shrug",enter=[7,-1])],cd("$5,000","PER SCOOTER","five","berry"),yaw=-10,level=1),
 beat("esc2",SHOP,"Then, in two thousand three, the company recalled the scooters, because riders could fall if they ignored the low battery warnings.",[dict(id="inv",x=-0.9,pose="sad",prop=SEG,p2="facepalm"),dict(id="rider",x=1.0,pose="fall",p2="shock",enter=[7,-1])],cd("RECALL","2003","recalled","mint"),yaw=10,level=2),
 beat("yousee",LAB if False else LOT,"You see, cities never got redesigned around them. Over its whole life, only about one hundred forty thousand Segways were sold.",[dict(id="vc",x=-0.9,pose="shrug",p2="sad"),dict(id="inv",x=1.0,pose="think",prop=SEG,p2="confused",enter=[7,-1])],cd("140,000","SOLD IN TOTAL","thousand","lemon"),yaw=-10),
 beat("payoff",PARK,"Production ended in twenty twenty. Today, Segways mostly carry tourists around town. Not exactly bigger than the Internet.",[dict(id="guide",x=-0.9,pose="present",prop=SEG,p2="wave"),dict(id="tour",x=1.0,pose="excited",p2="laugh",enter=[7,-1])],cd("TOUR TIME","NOT THE INTERNET","tourists","lemon"),yaw=10),
 outro(PARK,[dict(id="guide",x=-0.9,pose="present",prop=SEG),dict(id="tour",x=1.0,pose="laugh")])
]
save('2027-05-28',{"style":"cine","slug":"segway_bigger_than_internet","length":"medium",
 "highlight":["bigger than the Internet","five thousand","recalled","tourists"],
 "caps":[["two thousand one","2001"],["two thousand three","2003"],["twenty twenty","2020"],["five thousand dollars","$5,000"],["one hundred forty thousand","140,000"]],
 "cast":{"inv":{"preset":"inventor2"},"vc":{"preset":"investor1"},"kid":{"preset":"student1"},"rider":{"preset":"student2"},"guide":{"preset":"explorer1"},"tour":{"preset":"tourist1"}},
 "beats":beats})
