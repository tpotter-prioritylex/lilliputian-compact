import json,sys
P='/home/user/work/fb/frontier-baseline/packets/'
data=json.load(open(sys.argv[1],encoding='utf-8'))
bad=0
for r in data:
    lines={}
    for ln in open(P+r['record_id']+'.txt',encoding='utf-8'):
        ln=ln.rstrip('\n')
        if '|' in ln:
            n,t=ln.split('|',1); lines[int(n)]=t
    for f,evs in r.get('evidence',{}).items():
        for e in evs:
            t=lines.get(e['line'],'')
            w=len(e['quote'].split())
            if e['quote'] not in t or not (5<=w<=60):
                bad+=1; print('BAD',r['record_id'],f,e['line'],w,e['quote'][:60])
print(len(data),'records; bad =',bad)
