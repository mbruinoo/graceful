// Checks for note.md, written from the definitions there; shares no code with src/ or tools/meet/referee.
// usage: depth N M      depth sets of all rooted trees to N vertices, graceful label sets of the root to M (M <= N).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <unordered_map>
#include <functional>
#include <algorithm>
#include <cstdint>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static u64 mix(u64 x){x+=0x9E3779B97F4A7C15ull;x=(x^(x>>30))*0xBF58476D1CE4E5B9ull;x=(x^(x>>27))*0x94D049BB133111EBull;return x^(x>>31);}
struct R{vector<int> ch;int n,far,near;};         // far: vertices at even distance from the root (root included)
vector<R> t; vector<int> st; vector<u64> hs; unordered_map<u64,int> id;
vector<u32> D,G;                                  // D: depth set of the root; G: labels of the root over all graceful labellings
void gen(int k,int left,int mx,vector<int>&c){
  if(!left){R r;r.ch=c;r.n=k;r.far=1;r.near=0;u64 s=77;for(int i:c){r.far+=t[i].near;r.near+=t[i].far;s+=hs[i];}
    u64 h=mix(s);if(id.count(h)){puts("hash clash");exit(1);}id[h]=t.size();t.push_back(r);hs.push_back(h);return;}
  for(int i=min(mx,st[left+1]-1);i>=0;i--)if(t[i].n<=left){c.push_back(i);gen(k,left-t[i].n,i,c);c.pop_back();}}
int n,A,B;int par[32],eu[32],ev[32],dg[32];
int fd(int x){while(par[x]!=x)x=par[x];return x;}
void ids(int*out){vector<int> ad[32];for(int i=0;i<n-1;i++){ad[eu[i]].push_back(ev[i]);ad[ev[i]].push_back(eu[i]);}
  int q[32],p[32],c=1;q[0]=0;p[0]=-1;for(int i=0;i<c;i++)for(int y:ad[q[i]])if(y!=p[q[i]]){p[y]=q[i];q[c++]=y;}
  u64 s[32],d[32];for(int i=0;i<n;i++)s[i]=77;for(int i=c-1;i>0;i--){d[q[i]]=mix(s[q[i]]);s[p[q[i]]]+=d[q[i]];}
  for(int i=1;i<c;i++){int v=q[i];s[v]+=mix(s[p[v]]-d[v]);}
  for(int i=0;i<n;i++){auto f=id.find(mix(s[i]));if(f==id.end()){puts("unknown tree");exit(1);}out[i]=f->second;}}
long long lines=0,badbal=0,badwide=0,badpre=0,badlem=0,wide=0;
void alpha_done(){lines++;int o[32];ids(o);                      // vertices 0..A-1: class A by position; A..n-1: class B by position
  for(int i=0;i<n;i++)D[o[i]]|=1u<<(i<A?i:i-A);
  int S=0;for(int i=0;i<n;i++)S+=(dg[i]-1)*(i<A?2*i-A+1:2*(i-A)-B+1);if(S)badbal++;
  int P=0;int dp[32]={0};                                        // prefix form: the s edges of labels 1..s, here sums n-2, n-3, ...
  for(int s=1;s<n;s++){int e=n-1-s;dp[eu[e]]++;dp[ev[e]]++;P=0;for(int i=0;i<n;i++)P+=dp[i]*(i<A?A-1-i:n-1-i);if(P!=s*(s-1)/2)badpre++;}
  for(int c=0;c<n;c++){int a=c<A?A:B,b=n-a,h=0;for(int i=0;i<n-1;i++){int y=eu[i]==c?ev[i]:ev[i]==c?eu[i]:-1;if(y>=0&&dg[y]>1)h++;}
    int k=b-dg[c];wide++;if(h>2+k&&(h-2-k)*(h-2-k)>2*k*(a-1))badwide++;}
  for(int z=0;z<2;z++){int of=z?A:0,sz=z?B:A,oo=z?0:A,k=0;while(k<sz-1&&dg[of+k]==1)k++; // end lemma, longest k < sz
    for(int s=0;s<=k;s++){int x=eu[s],y=ev[s];if(z)swap(x,y);if(x!=of+s||y!=oo)badlem++;}}}
void arec(int s){if(s==n-1){alpha_done();return;}                  // the edge with sum s
  for(int i=max(0,s-B+1);i<A&&i<=s;i++){int x=fd(i),y=fd(A+s-i);if(x==y)continue;par[x]=y;eu[s]=i;ev[s]=A+s-i;dg[i]++;dg[A+s-i]++;
    arec(s+1);dg[i]--;dg[A+s-i]--;par[x]=x;}}
void grec(int l){if(!l){int o[32];ids(o);for(int i=0;i<n;i++)G[o[i]]|=1u<<i;return;}  // the edge of label l
  for(int i=0;i+l<n;i++){int x=fd(i),y=fd(i+l);if(x==y)continue;par[x]=y;eu[l-1]=i;ev[l-1]=i+l;grec(l-1);par[x]=x;}}
int main(int c,char**v){int N=atoi(v[1]),M=atoi(v[2]);st={0,0};
  for(int k=1;k<=N;k++){vector<int>cc;if(k==1){t.push_back({{},1,1,0});hs.push_back(mix(77));id[mix(77)]=0;}else gen(k,k-1,(int)t.size()-1,cc);st.push_back(t.size());}
  D.assign(t.size(),0);G.assign(t.size(),0);D[0]=G[0]=1;
  for(n=2;n<=N;n++){for(A=1;A<n;A++){B=n-A;for(int i=0;i<n;i++)par[i]=i,dg[i]=0;arec(0);}
    if(n<=M){for(int i=0;i<n;i++)par[i]=i;grec(n-1);}}
  printf("alpha-labellings (both roles of the classes) %lld; violations: balance %lld, prefix form %lld, end lemma %lld, wide-node %lld of %lld (labelling, vertex) pairs\n",lines,badbal,badpre,badlem,badwide,wide);
  auto full=[&](int i){return D[i]==(1u<<t[i].far)-1;};
  // for each tree: which corollaries reach it.  X = tree with one child removed.
  long long badsym=0,badtail=0,badjoin=0,badJ=0,badV=0;
  printf(" n  rooted   full  none | full by J, old form / new form | v on 0 | Cor V: full / depth sets / last branch graceful\n");
  for(int k=1;k<=N;k++){long long f=0,z=0,j0=0,j1=0,g0=0,v0=0,v1=0,v2=0,tot=0;
    for(int i=st[k];i<st[k+1];i++){tot++;f+=full(i);z+=!D[i];int F=t[i].far;
      for(int p=0;p<F;p++)if((D[i]>>p&1)!=(D[i]>>(F-1-p)&1))badsym++;
      if(t[i].ch.size()==1&&(D[i]&1)!=(D[t[i].ch[0]]&1))badtail++;
      bool a=0,b=0;
      for(size_t q=0;q<t[i].ch.size();q++){if(q&&t[i].ch[q]==t[i].ch[q-1])continue;u64 s=77;for(size_t r=0;r<t[i].ch.size();r++)if(r!=q)s+=hs[t[i].ch[r]];
        int X=id.at(mix(s)),C=t[i].ch[q],fx=t[X].far,kc=t[C].near;
        for(int d=0;d<fx;d++)if((D[X]>>d&1)&&(D[C]>>d&1))if(!(D[i]>>(fx-1-d)&1)||!(D[i]>>(kc+d)&1))badjoin++;
        if(full(X)&&kc<=fx){bool o=full(C)&&fx<=t[C].far,w=(D[C]&((1u<<fx)-1))==(1u<<fx)-1;if(w&&!full(i))badJ++;if(o&&!w)badJ++;a|=o;b|=w;}}
      j0+=a;j1+=b;
      if(k<=M){bool z0=G[i]&1;g0+=z0;bool h0=0,h1=0,h2=0;
        if(k==1)h0=h1=h2=1;else{vector<int>ch=t[i].ch;sort(ch.begin(),ch.end());int m=ch.size();
          do{int tt=0;bool o0=1,o1=1;for(int q=0;q<m-1;q++){int C=ch[q];if(!(D[C]>>tt&1))o1=0;if(!full(C)||tt>=t[C].far)o0=0;tt+=t[C].near;}
            int C=ch[m-1],nc=t[C].n;if(o0&&full(C)&&(tt<t[C].far||(t[C].near<=tt&&tt<nc)))h0=1;
            if(o1){if((D[C]>>tt&1)||(tt<nc&&(D[C]>>(nc-1-tt)&1)))h1=1;if(tt<nc&&(G[C]>>tt&1))h2=1;}
          }while(next_permutation(ch.begin(),ch.end()));}
        v0+=h0;v1+=h1;v2+=h2;if((h0&&!h1)||(h1&&!h2)||(h2&&!z0))badV++;}}
    printf("%2d %7lld %7lld %5lld | %6lld %6lld | ",k,tot,f,z,j0,j1);if(k<=M)printf("%6lld | %6lld %6lld %6lld\n",g0,v0,v1,v2);else puts("");}
  printf("violations: symmetry %lld, leaf lemma %lld, joining lemma %lld, Theorem J %lld, Corollary V %lld\n",badsym,badtail,badjoin,badJ,badV);
}
