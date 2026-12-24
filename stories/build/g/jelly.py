from gcm import *
HQ={"type":"hq","sign":"WASHINGTON","props":[]}
FAC={"type":"factory","col":"#3a6fd8","text":"CANDY"}
LOT={"type":"lot"}
LAUNCH={"type":"launchpad"}
OFF={"type":"startup","sign":"THE PRESIDENT","props":[]}
J="beanjar"
beats=[
 beat("hook",OFF,"This president ordered seven hundred twenty bags of jelly beans every month.",[dict(id="pres",x=-0.9,pose="cheer",prop=J,p2="laugh"),dict(id="aide",x=1.0,pose="shock",p2="count",enter=[7,-1])],cd("720 BAGS","EVERY MONTH",0,"lemon"),yaw=12),
 beat("setup",OFF,"Ronald Reagan loved jelly beans so much that he kept a jar close by. It started back when he was governor of California.",[dict(id="pres",x=-0.9,pose="present",prop=J,p2="smug"),dict(id="aide",x=1.0,pose="laugh",p2="wave",enter=[7,-1])],cd("JELLY BEAN FAN","","jelly","mint"),yaw=-10),
 beat("mock",OFF,"Even then, his office went through about two dozen bags a month. But that was only the start.",[dict(id="pres",x=-0.9,pose="laugh",prop=J,p2="cheer"),dict(id="aide",x=1.0,pose="surprised",p2="count")],cd("24 BAGS","A MONTH, BEFORE","dozen","tang"),yaw=10),
 beat("esc1",FAC,"In nineteen eighty, the candy company invented a blueberry bean, so it could make red, white, and blue for his big inauguration party.",[dict(id="chef",x=-0.9,pose="present",prop=J,p2="proud"),dict(id="pres",x=1.0,pose="excited",p2="clap",enter=[7,-1])],cd("RED WHITE BLUE","NEW BLUEBERRY BEAN","blueberry","berry"),yaw=-10,level=1),
 beat("esc2",LOT,"Three and a half tons of jelly beans were shipped to Washington for the party.",[dict(id="aide",x=-0.9,pose="shock",prop=J,p2="fall"),dict(id="pres",x=1.0,pose="cheer",p2="dance",enter=[7,-1])],cd("3.5 TONS","OF JELLY BEANS","tons","mint"),yaw=10,level=2),
 beat("yousee",LAUNCH,"You see, in nineteen eighty-three, jelly beans even flew on a space shuttle, which surprised the astronauts.",[dict(id="astro",x=-0.9,pose="surprised",prop=J,p2="cheer"),dict(id="pres",x=1.0,pose="wink",p2="thumbs",enter=[7,-1])],cd("IN SPACE","1983","shuttle","lemon"),yaw=-10),
 beat("payoff",OFF,"So the blueberry bean you love was made for a president. And seven hundred twenty bags a month made sure there was enough.",[dict(id="pres",x=-0.9,pose="proud",prop=J,p2="laugh"),dict(id="aide",x=1.0,pose="facepalm",p2="cheer",enter=[7,-1])],cd("ENOUGH BEANS","720 BAGS","enough","lemon"),yaw=10),
 outro(OFF,[dict(id="pres",x=-0.9,pose="proud",prop=J),dict(id="aide",x=1.0,pose="cheer")])
]
save('2027-05-31',{"style":"cine","slug":"jelly_bean_president","length":"medium",
 "highlight":["jelly beans","blueberry","tons","space shuttle"],
 "caps":[["seven hundred twenty","720"],["nineteen eighty","1980"],["nineteen eighty-three","1983"]],
 "cast":{"pres":{"preset":"ceo1"},"aide":{"preset":"clerk2"},"chef":{"preset":"chef2"},"astro":{"preset":"astronaut1"}},
 "beats":beats})
