// all words of n nodes without 000: is every allowed demand (p in {0,1}, q >= 4) met, and is every excluded one impossible?
#include "word.h"
int main(int c,char**v){int n=atoi(v[1]);ll lim=c>2?atoll(v[2]):20000;vector<string>W;string w;
  function<void(int)>g=[&](int r){if(!r){if(w.size()>1)W.push_back(w);return;}
    w+='1';if(r>=2)g(r-2);w.pop_back();if(!(w.size()>1&&w.substr(w.size()-2)=="00")){w+='0';g(r-1);w.pop_back();}};g(n);
  ll met=0,ex=0,imp=0,open=0,exmet=0,exopen=0;
  #pragma omp parallel for schedule(dynamic,8) reduction(+:met,ex,imp,open,exmet,exopen)
  for(size_t i=0;i<W.size();i++){Search s;s.init(W[i]);int L=W[i].size(),A,B;sides(W[i],A,B);int T=((L-1)&1)?B:A;
    for(int p=0;p<2;p++)for(int q=4;q<T;q++){bool a=allowed(W[i],p,q);int r=s.solve(L,p,q,lim);if(r==1&&!s.check()){puts("BAD");exit(1);}
      if(a){if(r==1)met++;else{(r==0?imp:open)++;
        #pragma omp critical
        printf("  %s %s p=%d q=%d of %d\n",r?"open":"IMPOSSIBLE",W[i].c_str(),p,q,T);}}
      else{ex++;if(r==1){exmet++;
        #pragma omp critical
        printf("  EXCLUDED BUT MET %s %d %d\n",W[i].c_str(),p,q);}if(r<0)exopen++;}}}
  printf("n=%d words=%zu met=%lld excluded=%lld (met %lld, not finished %lld) impossible=%lld open=%lld\n",n,W.size(),met,ex,exmet,exopen,imp,open);}
