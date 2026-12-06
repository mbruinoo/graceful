from zp import *
for k in range(6,80):
    if k%8 in (2,6):
        try:
            e=checkP(k)
        except Exception as ex: e=['EXC '+str(ex)]
        print(k,'v=',(k+2)//8 if k%8==6 else (k-2)//8, 'even-table' if k%8==6 else 'odd-table', e)
