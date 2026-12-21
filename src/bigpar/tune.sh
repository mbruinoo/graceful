#!/bin/bash
# tune.sh TREES CAP "ENV settings"...: served dots summed over the trees, one line per setting
f=$1; c=$2; shift 2
for s in "$@"; do env $s ${BIN:-./par} $c < $f | awk -v s="$s" '{for(i=1;i<=NF;i++){if($i=="served"){a+=$(i+1);b+=$(i+3)} if($i=="reach")r+=$(i+1); if($i=="graceful")g+=$(i+1); if($i=="finals")z+=$(i+1); if($i=="FOUND")f++; if($i=="rounds")q+=$(i+1)}} END{print s, "| found", f+0, "served", a, "graceful", g, "of", b, "reach", r/NR, "finals", z}'; done
