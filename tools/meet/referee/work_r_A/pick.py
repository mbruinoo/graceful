# pick.py K SEED : K random lines of stdin (all if fewer)
import sys,random
L=sys.stdin.read().split(); random.Random(int(sys.argv[2])).shuffle(L); print('\n'.join(L[:int(sys.argv[1])]))
