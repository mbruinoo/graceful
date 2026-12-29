cd /tmp/claude-0/s/794089221495/scratchpad/rb
W=/home/user/graceful/tools/meet/referee/work_three_steps_B
: > chosen.txt; i=0
while [ $i -lt 400 ]; do i=$((i+1))
  timeout 900 $W/walk chosen.txt x ref.txt ${CAP:-3000} > walk.log
  n=$(wc -l < ref.txt); echo "round $i: rows $(wc -l < chosen.txt), refused $n; $(grep '^states' walk.log)"
  [ $n -eq 0 ] && grep -q 'refused 0' walk.log && break
  $W/grow rows.txt chosen.txt ref.txt $i 2>>grow.log
done
