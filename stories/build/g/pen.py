from gcm import *
LAUNCH={"type":"launchpad"}
LAB={"type":"lab","board":"SPACE PEN"}
GAR={"type":"garage","props":[{"type":"workbench","at":[-2.4,-2.8]}]}
HQ={"type":"hq","sign":"NASA"}
SCH={"type":"lab","props":[{"type":"globe","at":[2.8,-3.6]}]}
A=dict(id="astro",x=-0.9,pose="present",prop="pen",p2="cheer")
beats=[
 beat("hook",LAUNCH,"NASA did not waste millions on a space pen.",[A,dict(id="rus",x=1.0,pose="laugh",prop="pen",p2="shock",enter=[7,-1])],cd("NO MILLIONS","THE SPACE PEN MYTH",0,"lemon"),yaw=12),
 beat("setup",LAB,"You have heard the joke: NASA spent millions on a pen that writes upside down, while the Russians just used a pencil.",[dict(id="teach",x=-0.9,pose="pitch",prop="pen",p2="laugh"),dict(id="kid",x=1.0,pose="laugh",p2="clap",enter=[7,-1])],cd("THE JOKE","PEN VS PENCIL",3,"mint"),yaw=-10),
 beat("mock",LAB,"Everyone laughed at the silly rocket scientists. But the joke is mostly a myth.",[dict(id="teach",x=-0.9,pose="smug",prop="pencil" if False else "paper",p2="shrug"),dict(id="kid",x=1.0,pose="laugh",p2="shock")],cd("MOSTLY A MYTH","",0,"tang"),yaw=10),
 beat("esc1",GAR,"Here is the twist. A pen maker named Paul Fisher built the pen himself, with about one million dollars of his own money.",[dict(id="fisher",x=-0.9,pose="count",prop="money",p2="proud"),dict(id="astro",x=1.0,pose="think",prop="pen",p2="cheer",enter=[7,-1])],cd("$1 MILLION","HIS OWN MONEY","million","lemon"),yaw=-10,level=1),
 beat("esc2",HQ,"NASA bought about four hundred of his pens only after the pen already worked, and paid a normal price.",[dict(id="boss",x=-0.9,pose="write",prop="contract",p2="point"),dict(id="fisher",x=1.0,pose="present",prop="pen",p2="cheer",enter=[7,-1])],cd("400 PENS","BOUGHT LATER","four","berry"),yaw=10,level=2),
 beat("yousee",LAUNCH,"You see, early astronauts used pencils too. A pen that works upside down was just handy.",[dict(id="astro",x=-0.9,pose="write",prop="paper",p2="present"),dict(id="rus",x=1.0,pose="think",p2="shrug",enter=[7,-1])],cd("PENCILS TOO","EARLY ASTRONAUTS","pencils","mint"),yaw=-10),
 beat("payoff",LAUNCH,"And the biggest twist? The Russians bought the same pens for their own space missions. The pencil joke never really happened.",[dict(id="rus",x=-0.9,pose="cheer",prop="pen",p2="dance"),dict(id="astro",x=1.0,pose="laugh",prop="pen",p2="thumbs",enter=[7,-1])],cd("RUSSIA BOUGHT","THE SAME PEN","Russians","lemon"),yaw=10),
 outro(LAUNCH,[dict(id="rus",x=-0.9,pose="cheer",prop="pen"),dict(id="astro",x=1.0,pose="laugh",prop="pen")])
]
save('2027-05-24',{"style":"cine","slug":"space_pen_myth","length":"medium",
 "highlight":["myth","one million","own money","bought","same pens"],
 "caps":[["one million dollars","$1 MILLION"],["four hundred","400"]],
 "cast":{"astro":{"preset":"astronaut1"},"rus":{"preset":"astronaut2"},"teach":{"preset":"teacher1"},"kid":{"preset":"student1"},"fisher":{"preset":"inventor1","outfit":"vest"},"boss":{"preset":"ceo1"}},
 "beats":beats})
