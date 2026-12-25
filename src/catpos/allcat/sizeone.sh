# MU=$1 on $4 nodes; long pieces get the least size at which slope*m-3 is at least 4
r=$(LONGR=$(case $1 in 22) echo 22;; 24) echo 20;; *) echo 18;; esac) MU=$1 P=1 timeout ${LIMIT:-100} python3 certmu.py $2 $3 $4 3 2>&1 | tail -1 | grep -oE '[0-9]+ leaves|ALL CLOSED|[0-9]+ OPEN|[0-9]+ s$' | tr '\n' ' '); echo "slope 0.$1 n>=$4 t $2-$3: ${r:-TIMEOUT}"
