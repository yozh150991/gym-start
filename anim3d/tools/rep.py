import json,sys,os,subprocess
# rep.py VER "commit title" "note text" EX... : replace-only integration of finished re-renders, then publish
import glob
ver,title,note,ex=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4:]; names={}
for q in sorted(glob.glob('/home/claude/work/an/b[0-9]*.txt'))+list(('/home/claude/work/fix_fxi/fxi.txt','/home/claude/work/fix_fxh/fxh.txt','/home/claude/work/fix_fxf/fxf.txt','/home/claude/work/fix_fxd/fxd.txt','/home/claude/work/fix_fxa/fxa.txt','/home/claude/work/fix_fxb/fxb.txt','/home/claude/work/fix_fxc/fxc.txt')):
    for l in open(q):
        if '|' in l: a=l.split('|'); names[a[0]]=a[1]
R=[]
for e in ex:
    v={'groin_and_back_stretch':'groin-back-stretch','hang_clean_below_knees':'hang-clean-below-the-knees'}.get(e,e.replace('_','-')); p=f'/home/claude/gym-start/anim/{v}.mp4'; print(v,os.path.exists(p),os.path.exists(f'/home/claude/work/an/out/{names[e]}.mp4')); R.append([v,names[e]])
json.dump({"new":[],"alias":[],"replace":R,"note":f"> **v56, виправлення за відгуком (anim-v{ver}):** {note}"},open(f'/tmp/specr{ver}.json','w'),ensure_ascii=False)
