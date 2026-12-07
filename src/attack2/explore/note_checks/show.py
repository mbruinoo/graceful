import sys
exec(open('find.py').read().split('n=int')[0])
E=tuple(sorted(eval(sys.argv[1])))
for p in paths(E):
    print(' -> '.join(f"{list(x[0])} rm {x[1]}" if x[1] is not None else f"CORE {list(x[0])}" for x in p))
