// Exact tables by plain search only: for every word without 000 of n nodes, which (place of first, place of last) occur.
// "not found within the limit" is stored as "no". Output: one binary file per n: word code, bits.
#include "../sum_A/word.h"
int main(int c,char**v){int n=atoi(v[1]);ll lim=atoll(v[2]);int tries=atoi(v[3]);vector<string>W;string w;
  function<void(int)>g=[&](int r){if(!r){W.push_back(w);return;}if(r>=2){w+='1';g(r-2);w.pop_back();}if(!(w.size()>1&&w.substr(w.size()-2)=="00")){w+='0';g(r-1);w.pop_back();}};g(n);
  sort(W.begin(),W.end());size_t N=W.size();vector<array<uint32_t,20>>T(N);ll met=0,no=0,open=0;
  #pragma omp parallel for schedule(dynamic,4) reduction(+:met,no,open)
  for(size_t i=0;i<N;i++){auto&t=T[i];t.fill(0);string r(W[i].rbegin(),W[i].rend());if(r<W[i])continue;int L=W[i].size(),A,B;sides(W[i],A,B);int S[2]={A,B},Q=S[(L-1)&1];
    if(L==1){if(n==1||n==2)t[0]=1;continue;}
    Search s;s.init(W[i]);
    for(int p=0;p<A;p++)for(int q=0;q<Q;q++){ if(A-1-p<p||(A-1-p==p&&Q-1-q<q))continue; // inside out
      if(!allowed(W[i],p,q)){no++;continue;}
      s.clear();s.cut=false;s.left=lim;s.rnd=false;int k=0;if(s.put(0,p)&&s.put(L-1,q)){if(s.go())k=1;else if(s.cut){k=-1;s.rnd=true;for(int j=0;j<tries&&k<0;j++){s.clear();s.cut=false;s.left=lim;s.put(0,p);s.put(L-1,q);if(s.go())k=1;else if(!s.cut)k=0;}}}
      if(k==1){if(!s.check())abort();met++;t[p]|=1u<<q;t[A-1-p]|=1u<<(Q-1-q);}else(k?open:no)++;}}
  for(size_t i=0;i<N;i++){string r(W[i].rbegin(),W[i].rend());if(r<W[i]){auto&s=T[lower_bound(W.begin(),W.end(),r)-W.begin()];for(int p=0;p<20;p++)for(int q=0;q<20;q++)if(s[p]>>q&1)T[i][q]|=1u<<p;}}
  FILE*f=fopen(("out/t"+to_string(n)).c_str(),"wb");for(size_t i=0;i<N;i++){uint32_t k=1;for(char ch:W[i])k=2*k+(ch=='1');fwrite(&k,4,1,f);fwrite(T[i].data(),4,20,f);}fclose(f);
  printf("n=%d words=%zu met=%lld no=%lld open=%lld\n",n,N,met,no,open);}
