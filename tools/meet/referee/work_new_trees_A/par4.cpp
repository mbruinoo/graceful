// Referee A, Theorem 4: for which lobster words and places q of the last spine node x does the count mod 2 (README 43.1, proof file section 2)
// exclude EVERY place p of the first spine node?  For all others Statement T gives x on q.
// usage: par4 all N      every word with N nodes
//        par4 stretch N1 N2   words a R e (a, e of 3 letters, R a stretch) of N1..N2 nodes
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <set>
using namespace std;
int n,sz[2],col[200],deg[200],nb[200][3],sp[200],L,kn[200]; long long nw,nbad,npairs,odd;
static void build(const vector<int>&w){ n=0; L=w.size(); sz[0]=sz[1]=0; auto add=[&](int p){ int v=n++; deg[v]=0; col[v]=p<0?0:1-col[p]; sz[col[v]]++; if(p>=0){nb[v][deg[v]++]=p; nb[p][deg[p]++]=v;} return v; };
  int last=-1; for(int i=0;i<L;i++){ int s=add(last); sp[i]=s; last=s; int u=s; for(int j=0;j<w[i];j++) u=add(u); } }
static bool force(int v,int p){ if(p<0||p>=sz[col[v]]) return false; if(kn[v]>=0) return kn[v]==p; for(int u=0;u<n;u++) if(kn[u]==p&&col[u]==col[v]) return false; kn[v]=p; return true; }
// true if the pair (p of first, q of last) is excluded (or forced places clash)
static bool excl(int p,int q){ int a=sp[0],b=sp[L-1]; memset(kn,-1,sizeof(int)*n); if(col[a]==col[b]&&p==q) return true; kn[a]=p; kn[b]=q; 
  int e[2]={a,b},pq[2]={p,q};
  for(int i=0;i<2;i++) if(deg[e[i]]==1) for(int top=0;top<2;top++) if(pq[i]==(top?sz[col[e[i]]]-1:0)){ int u=nb[e[i]][0]; if(!force(u,top?sz[col[u]]-1:0)) return true;
      if(deg[u]==2){ int w=nb[u][0]==e[i]?nb[u][1]:nb[u][0]; if(!force(w,top?sz[col[w]]-2:1)) return true; } }
  int tot=0; for(int s=0;s<2;s++){ bool t=true,o=true; int st=0,so=0; for(int v=0;v<n;v++) if(col[v]==s){ if(deg[v]==2){ if(kn[v]<0)t=false; else st+=kn[v]; } else { if(kn[v]<0)o=false; else so+=kn[v]; } }
    if(t) tot+=st; else if(o) tot+=sz[s]*(sz[s]-1)/2-so; else return false; }
  return (tot-(sz[0]-1)*(sz[1]-1))%2!=0; }
static bool isT(int p,int q){ int P=sz[col[sp[0]]]-1-p,Q=sz[col[sp[L-1]]]-1-q; if(col[sp[0]]==col[sp[L-1]]&&p==q) return false;
  auto g=[](int a,int b){ int lo=min(a,b),hi=max(a,b); return lo<=4&&(lo>0||hi>=5); }; return g(p,q)||g(P,Q); }
static void test(const vector<int>&w){ build(w); nw++; string miss; bool real=true; int A=sz[col[sp[0]]],B=sz[col[sp[L-1]]];
  for(int q=0;q<B;q++){ npairs++; bool ok=false; for(int p=0;p<A&&!ok;p++) if(isT(p,q)&&!excl(p,q)) ok=true; if(ok) continue;
    bool any=false; for(int p=0;p<A&&!any;p++) if(!(col[sp[0]]==col[sp[L-1]]&&p==q)&&!excl(p,q)) any=true; if(any) real=false; miss+=to_string(q)+" "; }
  if(miss.size()){ nbad++; string s; for(int c:w) s+=char('0'+c); printf("n=%d %s of %d places missed: %s%s\n",n,s.c_str(),B,miss.c_str(),real?"(impossible)":"(ONLY NOT PROMISED)"); } }
int main(int c,char**v){ if(!strcmp(v[1],"all")){ int N=atoi(v[2]); vector<int> w; auto rec=[&](auto&&f,int m)->void{ if(m==N){test(w);return;} int k=w.size(); for(int x=0;x<3;x++) if(m+x+1<=N&&!(x==0&&k>1&&!w[k-1]&&!w[k-2])){ w.push_back(x); f(f,m+x+1); w.pop_back(); } }; rec(rec,0); }
  else { int N1=atoi(v[2]),N2=atoi(v[3]); for(int a=0;a<27;a++)for(int e=0;e<27;e++)for(int t=0;t<3;t++)for(int r=3;r<=N2;r++){ vector<int>w={a/9,a/3%3,a%3}; for(int i=0;i<r;i++) w.push_back(t==0?1:(i+t)%2?2:0); w.push_back(e/9);w.push_back(e/3%3);w.push_back(e%3);
      int m=0; bool z=true; for(size_t i=0;i<w.size();i++){ m+=w[i]+1; if(i>1&&!w[i]&&!w[i-1]&&!w[i-2]) z=false; } if(z&&m>=N1&&m<=N2) test(w); } }
  printf("words %lld, (word, q) %lld, words with a missed place %lld\n",nw,npairs,nbad); }
