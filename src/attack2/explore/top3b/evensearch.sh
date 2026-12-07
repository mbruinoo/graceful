export DIRS=1 SLOPES=-2,1,2
for seed in 1 2 3; do
for sh in "3 3 m,m+1,2" "3 2 m-1,m+2,3" "3 2 m+1,m,3" "3 3 m,m,3" "3 2 m,m+1,3"; do
  set -- $sh; echo "== t=3 shape $sh seed $seed"
  timeout 280 python3 extend.py 2 6 $1 $2 7 9 130 $seed "$3" | grep -v "^{"
done; done
