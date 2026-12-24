"""all words of class U with n nodes up to mirroring, from the definition (no code shared with wide.h)"""
import sys
from wordlist_lib import cls
def gen(n):
    if n==0: yield ''
    if n>=1:
        for r in gen(n-1): yield '0'+r
    if n>=2:
        for r in gen(n-2): yield '1'+r
for w in gen(int(sys.argv[1])):
    if w<=w[::-1] and cls(w): print(w)
