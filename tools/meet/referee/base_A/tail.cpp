// Tail Lemma of aprime_24dec.md section 3, by plain search only (no tables, no joins). tail n0 n1
#include "../sum_A/word.h"
int main(int c,char**v){ll tw=0,ta=0;for(int n=atoi(v[1]);n<=atoi(v[2]);n++){vector<string>W;string w;
  function<void(int)>g=[&](int r){if(!r){int L=w.size();if(n>=30)for(int i=5;i<=L-2;i++)if(w[i-1]!='1')return;W.push_back(w);return;}
    int L=w.size();if(r>=2){w+='1';g(r-2);w.pop_back();}if(!(L>1&&w[L-1]=='0'&&w[L-2]=='0')&&!(n>=30&&L>=5&&r>3)){w+='0';g(r-1);w.pop_back();}};g(n);
  ll a=0,x=0,o=0,b=0;int far=0;
  #pragma omp parallel for schedule(dynamic,16) reduction(+:a,x,o,b) reduction(max:far)
  for(size_t i=0;i<W.size();i++){Search s;s.init(W[i]);int L=W[i].size(),A,B;sides(W[i],A,B);int T=((L-1)&1)?B:A;
    for(int t=0;t<T;t++)for(int pi=0;pi<2;pi++){int d0=pi?1:2;if(!allowed(W[i],d0,t)){x++;continue;}a++;bool ok=false;
      for(int tr=0;tr<4000&&!ok;tr++){ll lim=tr<1?200:tr<40?400:tr<400?2000:20000;for(int d=d0;d<=6&&!ok;d+=2){if((L&1)&&d==t)continue;s.clear();s.cut=false;s.left=lim;s.rnd=tr>0;if(s.put(0,d)&&s.put(L-1,t)&&s.go()){if(!s.check()||s.pl[0]!=d||s.pl[L-1]!=t)b++;ok=true;far=max(far,d);}}}
      if(!ok){o++;
        #pragma omp critical
        printf("NOT MET %s t=%d parity %d\n",W[i].c_str(),t,pi);}}}
  tw+=W.size();ta+=a;printf("n=%d words=%zu allowed=%lld excluded=%lld not met=%lld wrong=%lld largest d used=%d\n",n,W.size(),a,x,o,b,far);fflush(stdout);}
  printf("words %lld allowed %lld\n",tw,ta);}
