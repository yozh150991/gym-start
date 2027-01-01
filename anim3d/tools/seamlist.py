# which looped exercises still have the old seam: frames older than 31.12 10:20 in the last 18 percent
import glob,os,datetime
cut=datetime.datetime(2026,12,31,10,20).timestamp(); R=[];bad=[]
seen=set()
for f in sorted(glob.glob('b[0-9]*.txt'),key=lambda x:int(''.join(c for c in x if c.isdigit()))):
    for l in open(f):
        a=l.strip().split('|')
        if len(a)<4 or 'cycle' not in a[3] or a[0] in seen: continue
        seen.add(a[0]); ps=[float(x) for x in open(a[2]).read().split(',')]; n=len(ps); fr=[i for i in range(n) if ps[i]>=0.82]; d='prod/%s/%s_%%03d.png'%(a[0],a[0])
        have=sum(os.path.exists(d%i) for i in range(n))
        if have<n: bad.append((a[0],have,n)); continue
        old=[i for i in fr if os.path.getmtime(d%i)<cut]
        if old: R.append((a[0],len(old),n,a[2],max(ps)))
print('looped',len(seen),'to redo',len(R),'frames',sum(r[1] for r in R)); print('no full frames',len(bad),bad[:30])
open('/tmp/seam.txt','w').write('\n'.join('%s %d %d %s %.3f'%r for r in R))
