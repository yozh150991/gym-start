#!/bin/bash
A="${AN_DIR:-$(dirname "$(readlink -f "$0")")}"
# prev.sh EX "p1,p2,.." [samples] [opt-json] -> b1/EX_prev.png (composited, side by side)
EX=$1; PS=$2; SM=${3:-10}; OPT=${4:-{\}}
D=$A/b1/$EX; rm -rf $D; mkdir -p $D
python3 -I $A/ex_an.py $A/anat.blend $D $EX $PS $SM "$OPT" 2>&1 | grep -i "error\|Traceback" -A6 | head -10
cd $D && for f in ${EX}_*.png; do convert $A/bg.png -resize 640x420! $f -composite o_$f; done; convert o_*.png +append -resize 1700x ../${EX}_prev.png
