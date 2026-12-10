import json, os, sys
C=lambda shot,on,yaw=0,move='in',**k: dict(shot=shot,on=on if isinstance(on,list) else [on],yaw=yaw,move=move,**k)
def save(date, story):
    J=f'/home/claude/jobs/{date}-1'; os.makedirs(J,exist_ok=True)
    json.dump(story,open(J+'/story.json','w'),indent=1)
    print(story['slug'], sum(len(b['say'].split()) for b in story['beats']), 'words')
