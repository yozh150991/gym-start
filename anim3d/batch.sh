#!/bin/bash
A="${AN_DIR:-$(dirname "$(readlink -f "$0")")}"
# batch.sh EX "Ukrainian name" [psfile] [mode] — renders all frames (resumable) and assembles
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")}"; PSF=${3:-$A/ps41.txt}; N=$(python3 -c "print(len(open('$PSF').read().strip().split(',')))")
for i in $(seq 1 12); do python3 -I prod.py $1 8 $PSF; [ $(ls prod/$1/$1_*.png 2>/dev/null | wc -l) -ge $N ] && break; done
python3 -I assemble.py prod/$1 $1 $(basename $PSF) "out/$2" $4
echo BATCH_DONE $1
