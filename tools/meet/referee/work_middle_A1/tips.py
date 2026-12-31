"""Same law; (1) core cut choices; (2) core = whole block (numbers to u=11, places v<20, slopes on the whole block): the upper end has numbers of tiny degree."""
from junction import run
for eps in(.005,.001):
    for lam in(1/16,.3):
        for name,cut,sm in(('cut u<=8.5,v<16',(8.5,16),8),('cut u<=9.5,v<18',(9.5,18),8),('whole block, slopes u<=8',(11.2,20),8),('whole block, slopes on whole block',(11.2,20),11.2)):
            o=run(lam,eps,lam/30,cut=cut,slopemax=sm)
            print('eps=%g lam=%.3f %-36s least after/before %s residual %.0e'%(eps,lam,name,['%.3f'%v for v in o['rat']],o['resid']),flush=True)
