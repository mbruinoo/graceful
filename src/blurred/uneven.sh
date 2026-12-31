# four at a time, about a minute in all: N hubs, m, seed, half group size[, 1 = three loads]
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
printf '%s\n' "200,2,1,20" "200,2,2,20" "400,2,1,20" "400,2,2,20" "400,2,3,20" "400,5,1,20" "400,5,2,20" "400,5,3,20" "400,12,1,20" "400,12,2,20" "400,12,3,20" "400,40,1,20" "400,40,2,20" "400,40,3,20" "1200,2,1,20" "1200,5,1,20" "1200,12,1,20" "3000,5,1,20" "3000,5,1,40" "400,5,1,40" "400,40,1,40" "600,2,1,30,1" "600,5,1,30,1" "600,12,1,30,1" "600,25,1,30,1" "1500,5,1,30,1" | xargs -P 4 -n 1 python3 uneven.py > uneven.tmp 2> uneven.err
rc=$?; sort uneven.tmp > uneven.out; echo "exit code $rc (0 = every numbering one-to-one, every exact step within tolerance)" >> uneven.out; cat uneven.err; rm uneven.tmp uneven.err; exit $rc
