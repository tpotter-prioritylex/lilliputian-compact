import re,sys,os
src,dst=sys.argv[1],sys.argv[2]
os.makedirs(dst,exist_ok=True)
tot=0
for f in sorted(os.listdir(src)):
    t=open(os.path.join(src,f),encoding='utf-8',errors='replace').read()
    t=re.sub(r'`([^`]{140,})`',lambda m:'`'+m.group(1)[:130]+'…`',t)
    t=re.sub(r'[ \t]+',' ',t)
    open(os.path.join(dst,f),'w').write(t); tot+=len(t)
print(tot)
