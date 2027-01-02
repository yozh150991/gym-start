cd /home/claude/work/an
for e in "$@"; do echo "## $e"; timeout 200 python3 -I ex_an.py $PWD/anat.blend /tmp/ck $e "0,0.25,0.5,0.75,1" 6 "${CK:-{\"check\":1\}}" 2>&1 | grep -v "Blender\|^$\|blend  \|use_nodes\|BARFIT\|grip err" | cut -c1-260 | head -${H:-16}; done
