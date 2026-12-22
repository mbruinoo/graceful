# grid.py AMAX BMAX : the thinnest families with a second hub, all (A,B) with A >= B >= 1 where T has 17..60 nodes; to be counted exactly with find count
import sys
A,B=int(sys.argv[1]),int(sys.argv[2])
F=['((%s)(%s)(()[]))','((%s)(%s[])(()))','(((%s)[])(%s)(()))','(((%s)(%s)[])(())(()))','(((%s))(%s)(()[]))','((%s)(%s)((())[]))','(((%s)[])((%s))(()))','((%s)(%s)((()[])))','(((%s)(%s))(())(()[]))','(((%s)[])(%s)(()()))','((%s)((%s)[])(()()()))']
for f in F:
    for a in range(2,A+1):
        for b in range(1,min(a,B)+1):
            for x,y in {(a,b),(b,a)}:
                s=f%('()'*x,'()'*y)
                if 17<=len(s)//2<=60: print(s)
