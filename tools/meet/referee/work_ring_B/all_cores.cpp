// Every core of depth t on m0 nodes (graceful path on slots 0..m0-1, first node on slot t), then the full set
// reachable by leaves at the tip (gap g>t, tested by the definition) and J-steps (first node stays on t, <=J brackets move).
// If the set dies at some size, no endless tower, hence no turn, passes through size m0.   usage: all_cores t m0 J MAXSIZE CAP
#include "gen.h"
using namespace std; typedef string W; // slots as chars
int t,J; 
static bool graceful(const W&w){int m=w.size();unsigned long long u=0,s=0;for(int i=0;i<m;i++){if(w[i]<0||w[i]>=m||s>>w[i]&1)return 0;s|=1ull<<w[i];if(i){int l=abs(w[i]-w[i-1]);if(u>>l&1)return 0;u|=1ull<<l;}}return 1;}
template<class F>void nb(const W&w,int J,F f){ // all rejoinings of the pieces after J cuts
  int m=w.size();vector<int>c(J);
  function<void(int,int)>rec=[&](int k,int s){
    if(k<J){for(int i=s;i<m;i++){c[k]=i;rec(k+1,i+1);}return;}
    vector<W>p;W A=w.substr(0,c[0]);for(int i=0;i<J;i++)p.push_back(w.substr(c[i],(i+1<J?c[i+1]:m)-c[i]));
    vector<int>q(J);iota(q.begin(),q.end(),0);
    unsigned long long need=0;for(int i=0;i<J;i++)need|=1ull<<abs(w[c[i]]-w[c[i]-1]);
    do for(int r=0;r<(1<<J);r++){int e=A.back();unsigned long long g=0;bool ok=true;
        for(int i=0;i<J&&ok;i++){const W&b=p[q[i]];int h=(r>>i&1)?b.back():b[0],z=(r>>i&1)?b[0]:b.back();int l=abs(h-e);if(!(need>>l&1)||(g>>l&1))ok=false;g|=1ull<<l;e=z;}
        if(!ok)continue;W n=A;for(int i=0;i<J;i++){W b=p[q[i]];if(r>>i&1)reverse(b.begin(),b.end());n+=b;}if(n!=w)f(n);
    }while(next_permutation(q.begin(),q.end()));};
  rec(0,1);}
int main(int c,char**v){t=atoi(v[1]);int m0=atoi(v[2]);J=atoi(v[3]);int MX=atoi(v[4]);size_t cap=atoll(v[5]);
  vector<W>cur;Gen G;G.f=[&](const W&w){cur.push_back(w);};G.run(m0,t);printf("t=%d J=%d m0=%d all=%zu :",t,J,m0,cur.size());fflush(stdout);
  for(int m=m0;m<MX&&cur.size();m++){unordered_set<W>S;vector<W>q;
    for(auto&x:cur)for(int g=t+1;g<=m;g++){W y=x;for(char&z:y)if(z>=g)z++;y.push_back(g);if(graceful(y)&&S.insert(y).second)q.push_back(y);}
    size_t ins=q.size();for(size_t i=0;i<q.size()&&q.size()<cap;i++){W x=q[i];nb(x,J,[&](const W&n){if(S.insert(n).second)q.push_back(n);});}
    printf(" %d:%zu/%zu%s",m+1,ins,q.size(),q.size()>=cap?"(CAP)":"");fflush(stdout);if(q.size()>=cap)break;cur=q;}
  puts(cur.empty()?" DEAD":" alive");}
