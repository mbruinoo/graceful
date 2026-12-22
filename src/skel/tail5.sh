# the last skeletons of the list from the other end, while chain.sh works from the front; skips what is there
O=src/skel/out; tac $O/all5.txt | while read k; do [ -e "$O/up5/$k.log" ] || BOX=5 bash src/skel/rise.sh 4 $O/pool4d.txt 200 "$k"; done
