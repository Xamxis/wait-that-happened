import json, os, sys
def C(shot,on,yaw=0,move='in',**k): return dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
def save(date, story):
    d=f'/home/claude/jobs/{date}-1'; os.makedirs(d,exist_ok=True)
    json.dump(story,open(d+'/story.json','w'),indent=1)
    print(date, story['slug'], sum(len(b['say'].split()) for b in story['beats']), 'words')
