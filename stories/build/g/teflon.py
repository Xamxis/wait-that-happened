from gcm import *
LAB={"type":"lab","board":"FRIDGE GAS"}
LAB2={"type":"lab","props":[{"type":"testTubes","at":[-2.6,-3.6]}]}
KIT={"type":"diner","props":[{"type":"stove","at":[2.8,-3.8]}]}
FAC={"type":"factory","col":"#c98a3a","text":"SECRET"}
CYL="cylinder"
beats=[
 beat("hook",LAB,"A gas tank that seemed empty gave us Teflon.",[dict(id="roy",x=-0.9,pose="shock",prop="cylinder:powder",p2="point"),dict(id="help",x=1.0,pose="surprised",p2="shrug",enter=[7,-1])],cd("TEFLON","BORN BY ACCIDENT",0,"lemon"),yaw=12),
 beat("setup",LAB,"In nineteen thirty-eight, young chemist Roy Plunkett was making a cooling gas for refrigerators.",[dict(id="roy",x=-0.9,pose="write",prop="cylinder",p2="present"),dict(id="help",x=1.0,pose="idle",p2="think",enter=[7,-1])],cd("1938","REFRIGERATOR GAS","nineteen","mint"),yaw=-10),
 beat("mock",LAB,"He opened the valve and nothing came out. Yet the tank still weighed the same.",[dict(id="roy",x=-0.9,pose="confused",prop="cylinder",p2="facepalm"),dict(id="help",x=1.0,pose="shrug",p2="surprised")],cd("NOTHING CAME OUT","BUT SAME WEIGHT","nothing","tang"),yaw=10),
 beat("esc1",LAB2,"So he and his helper cut the tank open, and out fell a slippery white powder.",[dict(id="roy",x=-0.9,pose="present",prop="cylinder:powder",p2="shock"),dict(id="help",x=1.0,pose="scared",p2="point",enter=[7,-1])],cd("WHITE POWDER","SLIPPERY!","powder","berry"),yaw=-10,level=1),
 beat("esc2",LAB2,"Plunkett first thought the experiment had failed. But the powder was heat-proof, and nothing stuck to it.",[dict(id="roy",x=-0.9,pose="sad",prop="cylinder:powder",p2="excited"),dict(id="help",x=1.0,pose="clap",p2="cheer")],cd("NOTHING STICKS","HEAT-PROOF","stuck","mint"),yaw=10,level=2),
 beat("yousee",FAC,"You see, the gas had turned into a strange new plastic. First it coated parts of a secret war project.",[dict(id="roy",x=-0.9,pose="pitch",p2="point"),dict(id="boss",x=1.0,pose="think",prop="contract",p2="write",enter=[7,-1])],cd("NEW PLASTIC","SECRET WAR USE","plastic","lemon"),yaw=-10),
 beat("payoff",KIT,"Then, in nineteen fifty-four, a French engineer coated pans with it, so your fried egg slides right off. All thanks to a tank that looked empty.",[dict(id="chef",x=-0.9,pose="cheer",prop="pan:egg",p2="dance"),dict(id="roy",x=1.0,pose="proud",p2="wave",enter=[7,-1])],cd("1954","THE NONSTICK PAN","fifty-four","lemon"),yaw=10),
 outro(KIT,[dict(id="chef",x=-0.9,pose="cheer",prop="pan:egg"),dict(id="roy",x=1.0,pose="proud")])
]
save('2027-05-27',{"style":"cine","slug":"teflon_empty_gas_tank","length":"medium",
 "highlight":["Teflon","nothing came out","white powder","nothing stuck","egg slides"],
 "caps":[["nineteen thirty-eight","1938"],["nineteen fifty-four","1954"]],
 "cast":{"roy":{"preset":"scientist1"},"help":{"preset":"scientist2"},"boss":{"preset":"ceo1"},"chef":{"preset":"chef1"}},
 "beats":beats})
