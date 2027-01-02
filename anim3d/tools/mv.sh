# mv.sh PSFILE EX...: bone speed (deg per frame) over the real frame list, 12 deg limit
cd /home/claude/work/an; ps=$1; shift
for e in "$@"; do timeout 250 python3 -I ex_an.py $PWD/anat.blend /tmp/ck $e "$(cat $ps)" 6 '{"dry":1,"capdbg":1}' > /tmp/mv_$e.log 2>&1
k=$(grep -m1 '^CAP ' /tmp/mv_$e.log | python3 -I -c "import sys,json;a=sys.stdin.read().split(' ',3);print(','.join(x[1:] for x in json.loads(a[3]) if x.startswith('q')))")
echo "## $e"; python3 -I /tmp/spd.py /tmp/mv_$e.log "$k" ${LIM:-12} | grep "[0-9]:" ; grep -i "error" /tmp/mv_$e.log | head -2; done
