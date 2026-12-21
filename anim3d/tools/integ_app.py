# integ.py SPEC.json — copy batch videos into the app and add _A56_LIB/_A56_ALT entries; aliases reuse existing videos
import json,re,shutil,os,sys
spec=json.load(open(sys.argv[1])); os.chdir('/home/claude/gym-start'); W='/home/claude/work/an/out/'
uk=json.load(open('i18n/exercises.uk.json'))['items']; ids={e['id'] for e in json.load(open('exercises.json'))}
s=open('index.html').read()
m=re.search(r"_A56_LIB=\{(.*?)\};",s,re.S); libk=dict(re.findall(r"'([^']+)':'([^']+)'",m.group(1)))
ma=re.search(r"_A56_ALT=\{(.*?)\};",s,re.S); altk=dict(re.findall(r"'([^']+)':'([^']+)'",ma.group(1)))
nl=[];na=[];seen=set()
for vid,lid,name in [tuple(x) for x in spec['new']]+[(v,l,None) for v,l in spec.get('alias',[])]:
    assert lid in ids, ('unknown id',lid); assert lid not in libk, ('already mapped',lid)
    if name:
        assert not os.path.exists('anim/%s.mp4'%vid), ('exists',vid); shutil.copy(W+name+'.mp4','anim/%s.mp4'%vid)
    else: assert os.path.exists('anim/%s.mp4'%vid), ('missing',vid)
    nl.append("'%s':'%s'"%(lid,vid))
    for n in [x for x in (name, uk.get(lid,{}).get('n')) if x]:
        n=re.sub(r'\s+',' ',n).strip().lower()
        if n in altk or n in seen: continue
        seen.add(n); na.append("'%s':'%s'"%(n.replace("'","\\'"),vid))
for vid,name in spec.get('replace',[]):
    assert os.path.exists('anim/%s.mp4'%vid); shutil.copy(W+name+'.mp4','anim/%s.mp4'%vid)
i=m.end(1); s=s[:i]+(','+','.join(nl) if nl else '')+s[i:]
ma=re.search(r"_A56_ALT=\{(.*?)\};",s,re.S); j=ma.end(1); s=s[:j]+(','+','.join(na) if na else '')+s[j:]
open('index.html','w').write(s)
sw=open('service-worker.js').read(); v=int(re.search(r"start-u-zali-anim-v(\d+)",sw).group(1)); sw=sw.replace('start-u-zali-anim-v%d'%v,'start-u-zali-anim-v%d'%(v+1)); open('service-worker.js','w').write(sw)
t=open('HANDOFF.md').read(); k=t.index('\n\n---',t.index('партія')); t=t[:k]+'\n'+spec['note'].rstrip('\n')+t[k:]; open('HANDOFF.md','w').write(t)
# checks
s=open('index.html').read()
lib=dict(re.findall(r"'([^']+)':'([^']+)'",re.search(r"_A56_LIB=\{(.*?)\};",s,re.S).group(1)))
alt=dict(re.findall(r"'([^']+)':'([^']+)'",re.search(r"_A56_ALT=\{(.*?)\};",s,re.S).group(1)))
files={f[:-4] for f in os.listdir('anim')}; used=set(lib.values())|set(alt.values())
print('added',len(nl),len(na),'ANIM v%d'%(v+1),'videos',len(files),'missing',sorted(used-files),'unknown',sorted(set(lib)-ids))
