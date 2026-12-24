import json,sys,glob
for f in glob.glob('/home/claude/jobs/2027-04-*-1/story.json'):
    st=json.load(open(f)); n=0
    for b in st['beats']:
        for c in b.get('cast',[]):
            t=c.get('then')
            if t and len(t)%2: c['then']=t[:-1]; n+=1
    json.dump(st,open(f,'w'),indent=1); print(f,n)
