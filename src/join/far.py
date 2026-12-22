# far.py < trees T with y marked: keeps those where y is the end of a leg (its node has degree 2) and at distance 4 or more from v
import sys
for l in sys.stdin:
    s=l.strip(); i=s.index('[]'); d=0
    for c in s[:i]: d+=1 if c=='(' else -1
    if d>=4 and s[i-1]=='(' and s[i+2]==')': print(s)
