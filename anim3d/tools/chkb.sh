# chkb.sh QUEUE: speed + collisions for a whole batch
cd /home/claude/work/an; while IFS='|' read e n p m; do [ -f "out/$n.mp4" ] && echo EXISTS $n; bash /tmp/mv.sh $p $e; CK='{"check":1}' H=40 bash /tmp/ck.sh $e | grep -v "^COLLIDE\|^##\| bh[LR] .*skin hand\| b[ab][LR] \|PROP" | cut -c1-170 | sort -r | awk '{k=$1$2$3$4; if(c[k]++<2) print}' | head -6; done < $1
