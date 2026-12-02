import json
B=[]
def b(part,set_,say,cast,shot='wide',card=None,**kw):
    d={'part':part,'set':set_,'shot':shot,'cast':cast,'say':say}
    if card: d['card']=card
    d.update(kw); B.append(d)
def c(id,x,pose='idle',then=None,**kw):
    d={'id':id,'x':x,'pose':pose}
    if then: d['then']=then
    d.update(kw); return d
BOARD_M={'type':'boardroom','sign':'MARVEL'}
BOARD_S={'type':'boardroom','sign':'SONY PICTURES','wall':'#e2f0ff'}
SHOP={'type':'store','sign':'COMIC SHOP','poster':'SUPER SALE'}
BANK={'type':'startup','sign':'BIG BANK LOAN DEPT.'}
STAGE={'type':'stage','sign':'PREMIERE','crowd':True}
STREET={'type':'street','sign':'CINEMA','window':'SOLD OUT','night':True}
LIV={'type':'living','screen':'BOX OFFICE'}
STUDIO={'type':'studio','sign':'ON SET'}
# ---------------- HOOK
b('hook',BOARD_S,"In nineteen ninety-eight, one movie studio could have bought almost every Marvel superhero.",
  [c('exec',0,'smug',['laugh','marvel'])],shot='mid',card={'big':'1998','sub':'ALMOST EVERY HERO FOR SALE','at':'nineteen'})
b('hook',BOARD_S,"Iron Man. Thor. Black Panther. The Avengers. The whole team, for twenty-five million dollars. They said no. And the reason they said no is the best part.",
  [c('boss',-1.6,'pitch',['shock','said']),c('exec',1.5,'smug',['laugh','said'])],card={'big':'$25 MILLION','sub':'FOR ALL OF THEM','at':'twenty'},cuts=[['said','close:exec']])
b('hook',STAGE,"This is the story of how Marvel went from bankrupt, to selling its heroes for pocket change, to making the biggest movie on the planet. And of the one sentence that made it all so much funnier.",
  [c('boss',-1.6,'sad',['cheer','biggest']),c('hero',0,'idle',['cheer','biggest']),c('exec',1.6,'smug',['nervous','sentence'])])
# ---------------- SETUP
b('setup',SHOP,"Let's go back a few years. In the early nineties, comic books are a giant business. Collectors buy them by the box, and Marvel is the king of the shelf.",
  [c('fan',-1.4,'cheer'),c('clerk',1.4,'talk')],move_note=None)
b('setup',SHOP,"Some collectors buy two copies of everything. One to read, and one to seal in plastic, because one day it will surely be worth a fortune. Spoiler: for most of them, it won't.",
  [c('fan',-1.4,'cheer',['smug','plastic','sad','spoiler']),c('clerk',1.4,'laugh')],cuts=[['spoiler','close:fan']])
b('setup',SHOP,"Marvel even buys a stake in a toy company, Toy Biz, and gives it the right to make Marvel toys. Royalty free. Forever. Remember that toy company. It comes back.",
  [c('arad',0,'cheer',['smug','forever'])],shot='mid',card={'big':'TOY BIZ','sub':'FREE TOY RIGHTS. FOREVER.','at':'royalty','color':'lemon'})
b('setup',SHOP,"Then the bubble pops. Collectors stop buying, shops close, and the money simply stops coming in.",
  [c('fan',-1.4,'idle',['sad','shops'],move=[['shops',-3.2]]),c('clerk',1.4,'nervous')],cuts=[['money','close:clerk']])
b('setup',SHOP,"Sales fall off a cliff. Comic shops go out of business. And Marvel, the biggest name in comics, is suddenly the biggest name in trouble.",
  [c('clerk',0,'sad')],shot='close:clerk',fx='shake')
b('setup',BOARD_M,"In December nineteen ninety-six, Marvel files for bankruptcy. The company that owns Spider-Man and the X-Men can't pay its bills.",
  [c('boss',0,'nervous',['sad','bills'])],shot='mid',card={'big':'BANKRUPT','sub':'DECEMBER 1996','at':'bankruptcy','color':'berry'},fx='shake')
b('setup',BOARD_M,"What follows is a two-year fight between billionaires over who gets to own the pieces.",
  [c('rich1',-1.6,'point'),c('rich2',1.6,'point',face=-1),c('boss',0,'nervous')],card={'big':'2 YEARS','sub':'OF FIGHTING','at':'two'})
b('setup',BOARD_M,"Investors like Ron Perelman and Carl Icahn battle in court. Lawyers get rich. Comic book heroes, for once, can't save anybody.",
  [c('rich1',-1.6,'laugh',['point','lawyers']),c('rich2',1.6,'point',['laugh','lawyers'],face=-1),c('boss',0,'facepalm')],cuts=[['heroes','close:boss']])
b('setup',BOARD_M,"The winner is a toy company called Toy Biz, run by Ike Perlmutter and Avi Arad. In nineteen ninety-eight, the toy company and Marvel merge.",
  [c('boss',-1.0,'talk',['cheer','merge']),c('arad',1.0,'talk',['cheer','merge'])],card={'big':'TOY BIZ + MARVEL','sub':'1998','at':'merge','color':'mint'})
b('setup',BOARD_M,"But the new Marvel is broke. So it does the one thing it can do fast. It sells its heroes to Hollywood, one at a time.",
  [c('boss',0,'think',['pitch','sells'])],shot='mid',cuts=[['sells','wide']])
b('setup',STUDIO,"And to be honest, Marvel's luck with movies so far has been, let's say, special.",
  [c('boss',0,'nervous')],shot='mid',card={'big':'MARVEL MOVIES','sub':'BEFORE 1998','at':'luck'})
b('setup',STAGE,"Exhibit A. Nineteen eighty-six. Howard the Duck. A movie about a talking duck from outer space, with George Lucas as executive producer.",
  [c('director',-1.5,'pitch'),c('fan',1.5,'think')],card={'big':'HOWARD THE DUCK','sub':'1986','at':'howard','color':'lemon'})
b('setup',STAGE,"Critics hate it. Audiences stay away. And it wins four Golden Raspberry Awards, including Worst Picture.",
  [c('director',-1.5,'idle',['sad','critics','facepalm','worst']),c('fan',1.5,'laugh')],card={'big':'WORST PICTURE','sub':'4 RAZZIES','at':'worst','color':'berry'},fx='shake')
b('setup',STREET,"Exhibit B. Captain America, nineteen ninety. In the United States, it doesn't even make it to cinemas. It goes straight to video.",
  [c('cap',0,'cheer',['sad','straight'])],shot='mid',card={'big':'STRAIGHT TO VIDEO','sub':'CAPTAIN AMERICA, 1990','at':'straight'})
b('setup',STUDIO,"Exhibit C, the best one. The Fantastic Four, made in the early nineties for about one million dollars. Why so cheap? Because the producers' rights to the characters were about to run out, and making any movie, fast, kept them alive.",
  [c('director',-1.4,'talk',['smug','cheap']),c('boss',1.4,'think',['shock','run'])],card={'big':'$1 MILLION','sub':'THE FANTASTIC FOUR','at':'one','color':'mint'},cuts=[['cheap','close:director']])
b('setup',STUDIO,"The movie gets a trailer and a premiere date. Then, suddenly, it's pulled. According to Avi Arad, he bought the film for a couple of million dollars in cash and had the prints destroyed. Without ever watching it.",
  [c('arad',0,'smug',['cheer','destroyed'])],shot='mid',card={'big':'NEVER RELEASED','sub':'ACCORDING TO AVI ARAD','at':'pulled','color':'berry'})
b('setup',STUDIO,"Paying millions so that a movie about your own heroes is never seen. That's the state of Marvel in Hollywood.",
  [c('boss',0,'facepalm')],shot='close:boss')
b('setup',STUDIO,"Here is how that works. A studio pays Marvel for the right to make a movie about a character. If the movie is a hit, the studio keeps most of the money. Marvel gets a small slice, sometimes barely a crumb.",
  [c('director',-1.4,'smug',['laugh','studio']),c('boss',1.4,'talk',['sad','crumb'])],card={'big':'MOVIE RIGHTS','sub':'STUDIO GETS THE HIT','at':'right'})
b('setup',STUDIO,"The X-Men go to Fox. And Spider-Man? His story is a soap opera of its own.",
  [c('boss',-1.5,'talk'),c('director',1.5,'smug')],card={'big':'X-MEN','sub':'SOLD TO FOX','at':'x'})
b('setup',LIV,"Back in nineteen eighty-five, a low-budget studio called Cannon Films bought the Spider-Man movie rights for just two hundred twenty-five thousand dollars.",
  [c('director',-1.2,'smug'),c('boss',1.3,'talk')],card={'big':'$225,000','sub':'SPIDER-MAN, 1985','at':'two','color':'lemon'})
b('setup',LIV,"Then the rights get passed around like a hot potato. At one point James Cameron, the director of Terminator, is set to make the movie. It falls apart.",
  [c('director',0,'cheer',['sad','falls'])],shot='mid')
b('setup',LIV,"Studios go bankrupt. Lawyers sue each other. For more than ten years, nobody manages to make a Spider-Man movie. Not one.",
  [c('rich1',-1.5,'point'),c('rich2',1.5,'point',face=-1)],card={'big':'0 MOVIES','sub':'IN 10+ YEARS','at':'nobody','color':'berry'},fx='shake')
b('setup',LIV,"Only in the late nineties does a court send the rights back to Marvel. And now Marvel is ready to sell.",
  [c('boss',0,'cheer')],shot='mid')
b('setup',STREET,"Take Blade, the vampire hunter. His nineteen ninety-eight movie makes about seventy million dollars at the box office. Marvel's share? Twenty-five thousand dollars.",
  [c('fan',-1.5,'cheer'),c('boss',1.4,'idle',['shock','share'])],card={'big':'$25,000','sub':'MARVEL\'S SHARE OF BLADE','at':'twenty','color':'lemon'},cuts=[['share','close:boss']])
b('setup',STREET,"That's not a movie deal. That's a used car.",
  [c('boss',0,'facepalm')],shot='close:boss')
b('setup',STREET,"So by the late nineties, Marvel owns a closet full of heroes, almost no money, and a reputation for selling them cheap. Which is exactly when the phone rings.",
  [c('boss',-0.4,'think',['nervous','cheap','shock','phone'])],shot='mid')
# ---------------- MOCK
b('mock',BOARD_S,"Then a big studio comes knocking. Sony Pictures wants Spider-Man. Marvel's new boss, Ike Perlmutter, makes a counter-offer.",
  [c('exec',1.5,'smug'),c('boss',-3.5,'talk',enter=-1,move=[['ike',-1.4]])],shot='wide')
b('mock',BOARD_S,"Why stop at one hero? For twenty-five million dollars, Sony can have almost the whole Marvel roster.",
  [c('boss',-1.2,'pitch'),c('exec',1.4,'think')],card={'big':'$25 MILLION','sub':'ALMOST ALL OF MARVEL','at':'twenty','color':'mint'})
b('mock',BOARD_S,"Iron Man. Thor. Black Panther. Captain America. The Avengers. All on the table.",
  [c('boss',-1.2,'pitch',['point','captain','cheer','avengers']),c('exec',1.4,'think')],cuts=[['captain','close:boss']])
b('mock',BOARD_S,"According to Wall Street Journal reporter Ben Fritz, a Sony executive, Yair Landau, had a very clear answer.",
  [c('exec',0,'smug')],shot='mid',card={'big':'THE ANSWER','sub':'ACCORDING TO THE WSJ','at':'answer'})
b('mock',BOARD_S,"Nobody cares about any of the other Marvel characters. Go back and do a deal for only Spider-Man. That's the polite version. The real quote has a swear word in it.",
  [c('exec',1.2,'laugh',['point','go','smug','polite']),c('boss',-1.3,'idle',['sad','nobody'])],card={'big':'"NOBODY CARES"','sub':'ABOUT THE OTHER CHARACTERS','at':'nobody','color':'berry'},cuts=[['nobody','close:exec'],['polite','wide']])
b('mock',BOARD_S,"Let that sink in. The Avengers, turned down in one sentence. Somewhere, a comic book collector just dropped his coffee.",
  [c('fan',0,'shock')],shot='close:fan')
b('mock',BOARD_S,"So Sony takes only Spider-Man. The price? Reports say somewhere between seven and ten million dollars, plus a cut of the movies and a share of the toy money.",
  [c('exec',1.2,'cheer'),c('boss',-1.3,'talk')],card={'big':'$7–10 MILLION','sub':'SPIDER-MAN ONLY','at':'price'})
b('mock',BOARD_S,"Sony walks away happy. It got the one hero everybody knows. And it didn't waste a cent on the rest.",
  [c('exec',0,'smug',['laugh','waste'])],shot='close:exec')
b('mock',BOARD_S,"Think about it from Sony's side. In nineteen ninety-eight, Spider-Man is the famous one. Kids know him, toys sell, cartoons are on TV. Iron Man? Thor? To most people back then, those are just names on a comic rack.",
  [c('exec',0,'talk',['smug','iron'])],shot='mid',card={'big':'"WHO?"','sub':'IRON MAN? THOR?','at':'iron','color':'lemon'})
# ---------------- ESC 1
b('esc1',BOARD_M,"Now Marvel is stuck with a pile of heroes nobody wanted. So it has a slightly crazy idea.",
  [c('boss',-0.8,'think',['cheer','crazy']),c('arad',0.9,'nervous')],level=1,card={'big':'LEVEL 1','sub':'THE CRAZY IDEA','at':'crazy','color':'lemon'})
b('esc1',BOARD_M,"Instead of selling its heroes to other studios, it will make the movies itself.",
  [c('boss',0,'pitch')],shot='mid',level=1)
b('esc1',BOARD_M,"Hollywood thinks this is a joke. A comic company with a history of bankruptcy wants to run its own movie studio? With heroes that nobody wanted? Sure. Good luck.",
  [c('boss',-1.2,'pitch'),c('director',1.4,'laugh')],level=1)
b('esc1',BANK,"There is just one problem. Movies cost a fortune, and Marvel doesn't have one. So in two thousand five, it goes to the bank.",
  [c('boss',-3.5,'nervous',enter=-1,move=[['problem',-1.3]]),c('banker',1.4,'smug')],level=1)
b('esc1',BANK,"The investment bank Merrill Lynch agrees to a deal worth five hundred twenty-five million dollars to make Marvel movies.",
  [c('boss',-1.3,'cheer'),c('banker',1.4,'talk')],level=1,card={'big':'$525 MILLION','sub':'MERRILL LYNCH, 2005','at':'five'})
b('esc1',BANK,"The money is meant for movies about ten Marvel characters. The bank isn't getting Spider-Man or the X-Men. Those are already gone. It's getting the leftovers.",
  [c('banker',1.3,'think'),c('boss',-1.3,'pitch')],level=1,card={'big':'10 HEROES','sub':'THE LEFTOVERS','at':'ten','color':'mint'})
b('esc1',BANK,"But look at the collateral. If the movies flop, Marvel puts the film rights to its own heroes on the line. Characters like Captain America.",
  [c('banker',1.2,'point',['smug','captain']),c('boss',-1.3,'nervous',['shock','captain'])],level=1,cuts=[['captain','close:boss']],card={'big':'COLLATERAL','sub':'THE HEROES THEMSELVES','at':'collateral','color':'berry'})
b('esc1',BANK,"In other words, if this goes wrong, a bank owns Captain America.",
  [c('banker',0,'laugh')],shot='close:banker',level=1)
b('esc1',BANK,"Marvel signs anyway. It is betting its own heroes on its own heroes. No pressure.",
  [c('boss',0,'nervous',['cheer','anyway','nervous','pressure'])],shot='close:boss',level=1)
b('esc1',STUDIO,"Marvel's first movie under the new plan is about a hero that was never exactly at the top of the list. Iron Man. Starring Robert Downey Junior.",
  [c('director',-1.6,'talk'),c('hero',1.0,'idle',['cheer','starring'])],level=1,card={'big':'IRON MAN','sub':'2008','at':'iron'})
b('esc1',STUDIO,"A hero most people don't know. A star with a complicated past. And a studio that has never made a movie on its own before. What could possibly go wrong?",
  [c('director',-1.4,'nervous'),c('hero',1.2,'smug',['cheer','wrong'])],level=1,cuts=[['wrong','close:hero']])
b('esc1',STAGE,"Two thousand eight. Iron Man opens. And it makes about five hundred eighty-five million dollars worldwide.",
  [c('hero',0,'cheer'),c('boss',-1.8,'cheer'),c('arad',1.8,'cheer')],level=1,card={'big':'$585 MILLION','sub':'WORLDWIDE','at':'five','color':'mint'},fx='shake')
b('esc1',BOARD_S,"Somewhere at Sony, someone remembers the price list from ten years earlier.",
  [c('exec',0,'idle',['nervous','price'])],shot='close:exec',level=1)
b('esc1',BOARD_S,"Iron Man. The guy who, ten years earlier, was part of a bulk deal Sony didn't want. Like buying a whole box of comics and throwing out everything except the cover.",
  [c('exec',0,'nervous',['facepalm','throwing'])],shot='mid',level=1)
# ---------------- ESC 2
b('esc2',BOARD_M,"And Marvel doesn't stop. Next comes The Incredible Hulk. Then Iron Man Two. Then Thor. Then Captain America. One after another.",
  [c('boss',-1.4,'cheer'),c('hero',0.2,'cheer'),c('arad',1.7,'talk')],level=2,card={'big':'LEVEL 2','sub':'ONE HIT AFTER ANOTHER','at':'stop','color':'lemon'})
b('esc2',BOARD_M,"And the movies are connected. A character from one film pops up in the next. Every movie sells a ticket for the one after it.",
  [c('hero',-1.2,'point'),c('arad',1.2,'pitch')],level=2,shot='mid')
b('esc2',STAGE,"Audiences start staying in their seats until the very end of the credits, just to see a secret scene with the next hero. People sitting through five minutes of names on purpose. That's how you know something has changed.",
  [c('fan',-1.6,'cheer',['shock','secret']),c('fan2',1.6,'cheer',['shock','secret'])],level=2)
b('esc2',BOARD_M,"Then, in two thousand nine, Disney comes knocking.",
  [c('boss',-1.4,'idle',['shock','knocking']),c('mouse',3.5,'smug',enter=1,move=[['knocking',1.4]])],level=2)
b('esc2',BOARD_M,"Disney buys Marvel for about four billion dollars.",
  [c('boss',-1.4,'cheer'),c('mouse',1.4,'pitch')],level=2,card={'big':'$4 BILLION','sub':'DISNEY BUYS MARVEL, 2009','at':'four','color':'mint'},fx='shake')
b('esc2',BOARD_S,"Four billion. That's one hundred sixty times the twenty-five million dollars Sony said no to.",
  [c('exec',0,'shock')],shot='close:exec',level=2,card={'big':'160×','sub':'THE PRICE SONY TURNED DOWN','at':'hundred','color':'berry'})
b('esc2',BOARD_S,"Put differently: if Sony had said yes, it would have paid twenty-five million dollars for a box of heroes that, eleven years later, was a big part of a four billion dollar company.",
  [c('exec',0,'nervous')],shot='mid',level=2)
b('esc2',BOARD_S,"And remember, these are the characters nobody cared about.",
  [c('exec',0,'sad')],shot='mid',level=2)
# ---------------- ESC 3
b('esc3',STAGE,"Then the movies get even bigger. In twenty twelve, the Avengers team up on the big screen for the first time.",
  [c('hero',-1.6,'cheer'),c('cap',0,'cheer'),c('thor',1.6,'cheer')],level=3,card={'big':'LEVEL 3','sub':'THE TEAM-UP','at':'bigger','color':'lemon'})
b('esc3',STAGE,"Iron Man, Thor, Captain America and the Hulk, side by side. The exact group of characters that once sat in a twenty-five million dollar bundle nobody wanted.",
  [c('hero',-1.6,'point'),c('cap',0,'cheer'),c('thor',1.6,'smug')],level=3,shot='mid')
b('esc3',STREET,"Black Panther. Doctor Strange. Captain Marvel. Heroes most people had never heard of become household names.",
  [c('fan',-1.6,'cheer'),c('fan2',1.6,'cheer')],level=3)
b('esc3',LIV,"By twenty eighteen, about ten years in, Marvel Studios' movies have made more than thirteen billion dollars around the world.",
  [c('boss',-1.3,'cheer'),c('arad',1.3,'cheer')],level=3,card={'big':'$13 BILLION+','sub':'BY 2018','at':'thirteen','color':'mint'})
b('esc3',STREET,"And then comes the big one. Avengers: Endgame. April twenty nineteen.",
  [c('fan',-2.6,'cheer',enter=-1,move=[['endgame',-1.2]]),c('fan2',2.6,'cheer',enter=1,move=[['endgame',1.2]])],level=3,card={'big':'ENDGAME','sub':'APRIL 2019','at':'endgame'})
b('esc3',STREET,"Fans line up for midnight showings. Cinemas run it around the clock. Some people go twice, three times, more.",
  [c('fan',-1.6,'cheer'),c('fan2',1.6,'cheer'),c('clerk',0,'talk')],level=3)
b('esc3',STAGE,"It makes about two point seven nine billion dollars worldwide. In July twenty nineteen, it passes Avatar and becomes, for a while, the biggest movie of all time.",
  [c('hero',-1.6,'cheer'),c('cap',0,'cheer'),c('thor',1.6,'cheer')],level=3,card={'big':'$2.79 BILLION','sub':'#1 OF ALL TIME (FOR A WHILE)','at':'two','color':'lemon'},fx='shake')
b('esc3',STAGE,"Think about that. A movie built from characters that once sat in a bargain bundle just out-earned every film ever made.",
  [c('hero',-1.6,'cheer'),c('cap',0,'cheer'),c('thor',1.6,'cheer')],level=3,shot='mid')
b('esc3',BOARD_S,"Back at Sony, nobody is laughing anymore.",
  [c('exec',0,'idle',['facepalm','laughing'])],shot='close:exec',level=3)
# ---------------- YOU SEE
b('yousee',BOARD_S,"You see, in nineteen ninety-eight Sony thought it was buying a hero. One famous face that sells tickets.",
  [c('exec',0,'think')],shot='mid')
b('yousee',BOARD_S,"Sony looked at the shelf and saw one bestseller. Marvel looked at the very same shelf and saw a series that would never end.",
  [c('exec',-1.2,'think'),c('boss',1.2,'smug')])
b('yousee',BOARD_S,"And to be fair, Sony did fine with Spider-Man. The Spider-Man movies made billions. It was a good deal. It just wasn't the best deal in the room.",
  [c('exec',0,'smug',['sad','best'])],shot='mid')
b('yousee',BOARD_M,"But the thing Marvel was offering wasn't a hero. It was a whole universe. Dozens of characters who could meet, team up, and fill movie after movie for decades.",
  [c('boss',-1.5,'pitch'),c('hero',0,'cheer'),c('cap',1.5,'cheer')],card={'big':'A UNIVERSE','sub':'NOT JUST ONE HERO','at':'universe','color':'mint'})
b('yousee',BOARD_M,"The other characters nobody cared about? They weren't the leftovers. They were the whole plan.",
  [c('boss',0,'smug')],shot='close:boss')
# ---------------- PAYOFF
b('payoff',BOARD_S,"And the package Sony turned down for twenty-five million dollars?",
  [c('exec',0,'nervous')],shot='mid')
b('payoff',BOARD_S,"One single movie made from those other characters brought in more than a hundred times that.",
  [c('exec',0,'shock',['facepalm','hundred'])],shot='close:exec',card={'big':'100×+','sub':'FROM ONE MOVIE','at':'hundred','color':'berry'},fx='shake')
for x in B: x.pop('move_note',None)
story={
 'slug':'sony_turned_down_marvel','format':'landscape',
 'highlight':['marvel','sony','no','bankruptcy','nobody','collateral','iron','disney','endgame','universe','billion','million','hundred'],
 'caps':[['nineteen ninety-eight','1998'],['nineteen ninety-six','1996'],['twenty-five million dollars','$25 MILLION'],['twenty-five thousand dollars','$25,000'],
   ['seventy million dollars','$70 MILLION'],['seven and ten million dollars','$7–10 MILLION'],['nineteen eighty-six','1986'],['nineteen eighty-five','1985'],['nineteen ninety','1990'],['one million dollars','$1 MILLION'],['two hundred twenty-five thousand dollars','$225,000'],['five percent','5%'],['two thousand five','2005'],
   ['five hundred twenty-five million dollars','$525 MILLION'],['two thousand eight','2008'],['five hundred eighty-five million dollars','$585 MILLION'],
   ['two thousand nine','2009'],['four billion dollars','$4 BILLION'],['one hundred sixty times','160×'],['twenty twelve','2012'],['twenty eighteen','2018'],
   ['thirteen billion dollars','$13 BILLION'],['twenty nineteen','2019'],['two point seven nine billion dollars','$2.79 BILLION'],['Iron Man Two','IRON MAN 2']],
 'cast':{
  'boss':{'skin':'#f2c4a0','hair':'#9a9a9a','hairStyle':'bald','shirt':'#fff4e0','jacket':'#6b4de6','tie':'#ffd23f','pants':'#2b2545','glasses':True},
  'arad':{'skin':'#e8b48f','hair':'#2b1d14','hairStyle':'curly','shirt':'#2fd6a3','pants':'#3a3356','beard':True,'build':'round'},
  'exec':{'skin':'#f3c9a6','hair':'#3b2416','hairStyle':'slick','shirt':'#fff4e0','jacket':'#3a3356','tie':'#ff4f7b','pants':'#2b2545'},
  'banker':{'skin':'#d9a27a','hair':'#1d1433','hairStyle':'slick','shirt':'#fff4e0','jacket':'#2b2545','tie':'#2fd6a3','pants':'#2b2545','mustache':True,'build':'round'},
  'rich1':{'skin':'#f1c29c','hair':'#cfcfcf','hairStyle':'swoop','shirt':'#fff4e0','jacket':'#ff8a3d','tie':'#3a3356','pants':'#3a3356'},
  'rich2':{'skin':'#f5cfae','hair':'#5a3b2a','hairStyle':'slick','shirt':'#fff4e0','jacket':'#2fd6a3','tie':'#ff4f7b','pants':'#3a3356','glasses':True},
  'fan':{'skin':'#8d5a3b','hair':'#1d1433','hairStyle':'curly','shirt':'#ffd23f','pants':'#3a3356','build':'slim'},
  'fan2':{'skin':'#f5d2b5','hair':'#ff8a3d','hairStyle':'long','shirt':'#ff4f7b','pants':'#2b2545','glasses':True},
  'clerk':{'skin':'#eab894','hair':'#6b4630','hairStyle':'spiky','shirt':'#7fd3ff','pants':'#2b2545','beard':True},
  'director':{'skin':'#f2c4a0','hair':'#3b2416','hairStyle':'swoop','shirt':'#ff8a3d','pants':'#3a3356','glasses':True,'build':'round'},
  'hero':{'skin':'#f3c9a6','hair':'#2b1d14','hairStyle':'slick','shirt':'#ff4f7b','jacket':'#ffd23f','pants':'#ff4f7b','mustache':True},
  'cap':{'skin':'#f5d2b5','hair':'#ffd23f','hairStyle':'swoop','shirt':'#6b4de6','pants':'#6b4de6'},
  'thor':{'skin':'#f1c29c','hair':'#ffd23f','hairStyle':'long','shirt':'#3a3356','pants':'#3a3356','beard':True},
  'mouse':{'skin':'#f3c9a6','hair':'#9a9a9a','hairStyle':'swoop','shirt':'#fff4e0','jacket':'#7fd3ff','tie':'#6b4de6','pants':'#2b2545'},
 },
 'thumb':{'top': 'SONY SAID NO TO', 'big': '$25 MILLION', 'pill': 'Almost every Marvel hero', 'stamp': 'NO THANKS', 'tx': 780, 'tw': 900, 'cast': [{'id': 'exec', 'pose': 'laugh', 'face': 1, 'x': 190, 'h': 560, 'dy': 60}]},
 'beats':B}
json.dump(story,open('/home/claude/jobs/2026-12-02-1/story.json','w'),indent=1)
words=sum(len(x['say'].split()) for x in B); print(len(B),'beats',words,'words')
