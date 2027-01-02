cd /home/claude/work/an
for e in "$@"; do timeout 200 env OPTJ="${OPTJ:-{\}}" bash /tmp/pv6.sh /tmp/p_$e.png $e "${PS:-0,0.5,1}"; grep -i "error\|Traceback" -A3 /tmp/pv/$e.log | head -5; done
