#!/bin/bash
# ff.sh: keep calling f.sh while there is room in one foreground call (~590 s); prints finished files
t0=$(date +%s); S=${1:-10}
while :; do l=$(( $(date +%s) - t0 )); [ $l -gt 330 ] && break; o=$(timeout $((588-l)) /tmp/f.sh $S); echo "$o"; echo "$o" | grep -q ALLDONE && break; done
