// Whole paths with legs a,b, v on slot 0, b fixed, only leg a grows; J-steps may move ANY J brackets (v stays on 0, tree stays the same).
// Start: every graceful line of legs a0,b. If the set dies, no endless tower with leg b fixed passes legs (a0,b).  usage: unconf b a0 J MAXN CAP
#include "gen.h"
using namespace std; typedef string W; int b,J; typedef unsigned long long U;
static bool graceful(const W&w){int m=w.size();U u=0;for(int i=1;i<m;i++){int l=abs(w[i]-w[i-1]);if(u>>l&1)return 0;u|=1ull<<l;}return 1;}
template<class F>void nb(const W&w,F f){int m=w.size();vector<int>c(J);
  function<void(int,int)>rec=[&](int k,int s){if(k<J){for(int i=s;i<m;i++){c[k]=i;rec(k+1,i+1);}return;}
    vector<W>p;p.push_back(w.substr(0,c[0]));for(int i=0;i<J;i++)p.push_back(w.substr(c[i],(i+1<J?c[i+1]:m)-c[i]));
    U need=0;for(int i=0;i<J;i++)need|=1ull<<abs(w[c[i]]-w[c[i]-1]);vector<int>q(J+1);iota(q.begin(),q.end(),0);
    do for(int r=0;r<(2<<J);r++){int e=-1;U g=0;bool ok=true;for(int i=0;i<=J&&ok;i++){const W&B=p[q[i]];int h=(r>>i&1)?B.back():B[0],z=(r>>i&1)?B[0]:B.back();if(i){int l=abs(h-e);if(!(need>>l&1)||(g>>l&1))ok=false;g|=1ull<<l;}e=z;}
      if(!ok)continue;W n;for(int i=0;i<=J;i++){W B=p[q[i]];if(r>>i&1)reverse(B.begin(),B.end());n+=B;}
      if(n[b]==0&&n!=w)f(n);}while(next_permutation(q.begin(),q.end()));};rec(0,0+1);}
int main(int c,char**v){b=atoi(v[1]);int a0=atoi(v[2]);J=atoi(v[3]);int MX=atoi(v[4]);size_t cap=atoll(v[5]);vector<W>cur;int n0=a0+b+1;Gen G;G.f=[&](const W&w){if(w[b]==0)cur.push_back(w);if(w[n0-1-b]==0){W r(w.rbegin(),w.rend());cur.push_back(r);}};G.all(n0);
  printf("b=%d J=%d a0=%d all=%zu :",b,J,a0,cur.size());for(auto&x:cur)if(!graceful(x))abort();
  for(int m=a0+b+1;m<MX&&cur.size();m++){unordered_set<W>S;vector<W>q;for(auto&x:cur)for(int g=1;g<=m;g++){W y=x;for(char&z:y)if(z>=g)z++;y.push_back(g);if(graceful(y)&&S.insert(y).second)q.push_back(y);}
    size_t ins=q.size();for(size_t i=0;i<q.size()&&q.size()<cap;i++){W x=q[i];nb(x,[&](const W&n){if(S.insert(n).second)q.push_back(n);});}
    printf(" %d:%zu/%zu%s",m+1-b-1,ins,q.size(),q.size()>=cap?"(CAP)":"");fflush(stdout);if(q.size()>=cap)break;cur=q;}puts(cur.empty()?" DEAD":" alive");}
