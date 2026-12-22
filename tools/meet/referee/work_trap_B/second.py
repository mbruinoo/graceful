# the same formulas, second solver: python3 second.py DIR  MS (DIR filled by DUMP=DIR python3 proof.py ...)
import sys,glob,cvc5,multiprocessing as mp
def one(f):
    t=open(f).read(); want=t.split('\n')[0][2:]; tm=cvc5.TermManager(); s=cvc5.Solver(tm); s.setOption('tlimit-per',sys.argv[2]); p=cvc5.InputParser(s)
    p.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,t.replace('(set-info :status','; (set-info :status'),'x'); sm=p.getSymbolManager(); r=''
    while True:
        c=p.nextCommand()
        if c.isNull(): break
        o=c.invoke(s,sm); r+=o
    return f,want,r.strip().split('\n')[-1]
if __name__=='__main__':
    with mp.Pool(4) as p: R=list(p.imap_unordered(one,sorted(glob.glob(sys.argv[1]+'/*.smt2'),key=len)))
    import collections; print(collections.Counter((a,b) for _,a,b in R)); [print(x) for x in R if x[1]!=x[2]]
