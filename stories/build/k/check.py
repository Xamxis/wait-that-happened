import json,sys,re
for d in sys.argv[1:]:
    s=json.load(open(f'/home/claude/jobs/{d}-1/story.json')); bad=0
    words=sum(len(b['say'].split()) for b in s['beats'])
    for i,b in enumerate(s['beats']):
        low=re.sub(r"[^a-z0-9' -]","",b['say'].lower()).replace('-',' ').split()
        for c in b['cast']:
            t=c.get('then',[])
            if len(t)%2: print(d,i,'odd then',t); bad=1
            for w in t[1::2]:
                if w.lower() not in ' '.join(low): print(d,i,'word not in say:',w); bad=1
        cd=b.get('card')
        if cd:
            if len(cd['big'])>14: print(d,i,'card big long',cd['big']); bad=1
            if cd.get('at')!=0 and str(cd['at']).lower() not in ' '.join(low): print(d,i,'card at not in say',cd['at']); bad=1
    print(d,s['slug'],words,'words','OK' if not bad else 'FIX')
