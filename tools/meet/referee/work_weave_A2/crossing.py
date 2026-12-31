"""How far must a row move, against '3K apart'? Two equal legs + long third, upper part with s rows of type 3.3; every one of them is preceded by at least K stages in the proof.
Upper part alone: least number of stages from the last branch row to the end of the part, in units of K, as a function of s."""
from build8 import *
L=Lines(3)
S=[(0,1,1001),(0,2,1001),(0,3,99999)]
side,ad=colours(S)
for s in(0,2,5,13,26):
    b,i=upper(L,{0,1,2},S,side,2,s,random.Random(1));print('s',s,'rows of the upper part',b.row,'route used at most',b.maxroute,i)
