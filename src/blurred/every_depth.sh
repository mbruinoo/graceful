# four at a time, about two minutes in all, the largest run alone 100 s: hubs; children per layer; nodes in a group per end, per layer; seed
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
printf '%s\n' "160;500-4000,1-3,1-2;15,30,30;1" "100;250-2000,1-4,1-3;15,30,30;1" "100;100-800,2-6,1-3;15,30,30;1" "300;4-8,4-8,4-8;15,15,15;1" "300;4-8,8-16,8-16;15,15,15;1" "300;3-6,3-6,3-6,3-6;15,15,15,15;1" "300;4-8,4-8,4-8;15,15,15;2" "300;4-8,8-16,8-16;15,15,15;2" "300;3-6,3-6,3-6,3-6;15,15,15,15;2" "300;4-8,8-16,40-80;15,15,15;1" "1000;4-8,4-8,4-8;15,15,15;1" "300;4-8,4-8,4-8;30,30,30;1" "300;3-6,3-6,3-6,10-20;15,15,15,15;1" "300;3-6,3-6,3-6,30-60;15,15,15,15;1" "300;2-4,2-4,2-4,2-4,2-4;15,15,15,15,15;1" | xargs -d '\n' -P 4 -n 1 python3 every_depth.py > every_depth.tmp 2> every_depth.err
rc=$?; sort every_depth.tmp > every_depth.out; echo "exit code $rc (0 = every numbering one-to-one, shares exact)" >> every_depth.out; cat every_depth.err; rm every_depth.tmp every_depth.err; exit $rc
