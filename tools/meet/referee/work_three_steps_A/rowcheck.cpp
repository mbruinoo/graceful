// every row from the definition; also repeats and letter census
#include "lib.h"
int main(int argc,char**argv){
  ifstream in(argv[1]); string ln; long nB=0,nT=0,bad=0,withk=0; int maxlen=0,maxn=0,maxp=0,maxq=0;
  Stretch s; vector<int> f;
  while(getline(in,ln)){
    istringstream ss(ln); string k,w; int p=-1,q,r=-1; ss>>k; if(k=="B") ss>>p>>w>>q; else if(k=="T") ss>>w>>q>>r; else {bad++;continue;}
    f.clear(); int x; while(ss>>x) f.push_back(x);
    build(w,k=="T",s); bool ok=sumlab(s,f);
    if(ok){ int c=s.col[s.last]; ok = q==colsize(s,c)-1-f[s.last]; if(k=="B") ok=ok&&p==f[s.first]; else ok=ok&&r==f[s.cap]; }
    if(!ok){ if(bad<5) fprintf(stderr,"BAD %s\n",ln.c_str()); bad++; }
    (k=="B"?nB:nT)++; if(w.find('k')!=string::npos) withk++;
    maxlen=max(maxlen,(int)w.size()); maxn=max(maxn,s.n); maxp=max(maxp,p); maxq=max(maxq,q);
  }
  printf("B %ld T %ld bad %ld with_k %ld maxletters %d maxnodes %d maxp %d maxq %d\n",nB,nT,bad,withk,maxlen,maxn,maxp,maxq);
}
