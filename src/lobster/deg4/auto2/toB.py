"""python3 -I toB.py < rows > more rows.  Every first stretch "T S w q 1 numbers" is also the ordinary row "B f0 e+w q 1 numbers"
(f0 = the cap's number): the same labelling with the cap counted as a bare spine node.  The automaton reads B rows both ways, so
this is what lets a first stretch, read backwards, finish a word at its far end.  check_rows.py tests them like any B row."""
import sys
for l in sys.stdin:
    k,s,w,q,g,*f=l.split()
    if k=="T" and g=="1": print("B",f[0],"e"+w,q,g,*f)
