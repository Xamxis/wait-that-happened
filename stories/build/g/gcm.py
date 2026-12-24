import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from common import *
def words(say): return [re.sub(r'[^A-Za-z]','',w) for w in say.split()]
def beat(part, loc, say, chars, card, yaw=10, dist=5.8, level=None, shot="mid"):
    """chars: dicts(id,x,pose,p2,prop,enter,face). Auto then/cams on words of `say`."""
    cand=[w for i,w in enumerate(words(say)) if len(w)>=4 and i>=1]
    cast=[]
    for i,c in enumerate(chars):
        d=dict(id=c['id'],at=[c['x'],c.get('z',-2.8)],pose=c['pose'],face=c.get('face',1 if c['x']<0.1 else -1))
        if c.get('prop'): d['prop']=c['prop']
        if c.get('enter'): d['enter']=c['enter']
        if c.get('p2') and cand:
            w=cand[min(len(cand)-1,int(len(cand)*(0.25+0.3*i)))]; d['then']=[c['p2'],w]
        cast.append(d)
    ids=[c['id'] for c in chars]; f=ids[0]
    b=dict(part=part,loc=loc,cam=C(shot,ids,yaw,"in",focus=f,dist=dist),cast=cast,say=say)
    if cand: b['cams']=[[cand[min(len(cand)-1,int(len(cand)*0.6))],C("close",f,-yaw,"in",focus=f)]]
    if card: b['card']=card
    if level: b['level']=level
    return b
def outro(loc,chars,endcard="NEW TRUE STORY TOMORROW"):
    return dict(part="outro",endcard=endcard,loc=loc,cam=C("mid",[c['id'] for c in chars],0,"out",dist=6.4),
      cast=[dict(id=c['id'],at=[c['x'],c.get('z',-2.8)],pose=c['pose'],face=c.get('face',1 if c['x']<0.1 else -1),**({'prop':c['prop']} if c.get('prop') else {})) for c in chars],say="")
def cd(big,sub,at,color="lemon"): return dict(big=big,sub=sub,at=at,color=color)
