# lib4.py: v of degree 4 with every multiset of 4 branches from: leaf, legs of 2 and 3, stars of 2 and 3 leaves, u[1,2], u[1,3]
import itertools
B=["()","(())","((()))","(()())","(()()())","((())(()()))","((())(()()()))"]
for q in itertools.combinations_with_replacement(B,4): print('('+''.join(sorted(q,reverse=True))+')')
