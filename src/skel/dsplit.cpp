// dsplit NMAX : rows (T, v, y) as in vsplit.  Cut rule with sets: at any node w (v too) hang one whole branch B below w, root b, into the throat of the rest L.  L: v on 0, throat, w at depth t (t slots between w and the throat);
// B: b on slot |B|-1-t.  Then arc w-b has length |B|.  y in B must lie before b; y in L must not lie between w and the throat.  We keep the SET of all t (L) and of all slots (B) and ask whether they meet.  G=1: only this rule; else the gluing cut of wsplit counts too.
#include "../ready/lines.h"
static u64 h2(const Tree&t,int x,int par,int m1,int m2,unsigned cut=0){u64 s=x==m1?0x9e3779b97f4a7c15ULL:x==m2?0xabcdef1234567ULL:0x1234567;for(int c:t.adj[x])if(c!=par&&!(cut>>c&1))s+=mix(h2(t,c,x,m1,m2,cut)*3+0x77);return mix(s);}
static int size(const Tree&t,int x,int par){int s=1;for(int c:t.adj[x])if(c!=par)s+=size(t,c,x);return s;}
int main(int c,char**v){int M=atoi(v[1]);unordered_set<u64> H,L;unordered_map<u64,unsigned> D,B;bool G=getenv("G");D[h2(Tree{1},0,-1,0,-1)]=1;B[h2(Tree{1},0,-1,0,-1)]=1;struct Rw{string s;int kids;Line l;int y;};
 auto clean=[](const u8*a,int N,int y,int e){for(int l=1;l<=N;l++)if((a[l]<y&&y<a[l]+l)!=(l>e))return false;return true;};
 for(int n=2;n<=M;n++){int N=n-1;Enum e;e.N=N;e.mindeg=0;Tree t;unordered_map<u64,Rw> rows;
  auto see=[&](const Line&Q){build(Q,N,t);vector<int> ys;for(int x=1;x<=N;x++)if(t.adj[x].size()==1&&clean(Q.a,N,x,abs(x-t.adj[x][0])))ys.push_back(x);
    H.insert(h2(t,0,-1,0,-1));for(int y:ys)H.insert(h2(t,0,-1,0,y));
    int lo=0,hi=N;for(int l=1;l<=N;l++){lo=max(lo,(int)Q.a[l]);hi=min(hi,Q.a[l]+l);}for(int b=0;b<=N;b++){B[h2(t,b,-1,b,-1)]|=1u<<b;for(int y=0;y<b;y++)if(t.adj[y].size()==1&&clean(Q.a,N,y,abs(y-t.adj[y][0])))B[h2(t,b,-1,b,y)]|=1u<<b;}
    if(lo<hi)for(int w=0;w<=N;w++){int d=w<=lo?lo-w:w-hi;D[h2(t,0,-1,w,-1)]|=1u<<d;for(int y:ys)if(y!=w&&!(w<=lo?(w<y&&y<=lo):(hi<=y&&y<w)))D[h2(t,0,-1,w,y)]|=1u<<d;}
    if(lo<hi)for(int w:{lo,hi})if(w){L.insert(h2(t,0,-1,w,-1));for(int y:ys)if(y!=w)L.insert(h2(t,0,-1,w,y));}
    if(n>=6&&t.adj[0].size()>=3)for(int y:ys){int p=t.adj[y][0];if(p==0||t.adj[p].size()<3)continue;u64 h=h2(t,0,-1,-1,y);Rw&r=rows[h];if(r.s.size())continue;r.s=nm(t,0,-1,y);r.kids=0;for(int b:t.adj[0])r.kids+=t.adj[b].size()>1;r.l=Q;r.y=y;}};
  e.f=[&](const Line&Q){see(Q);Line R=Q;for(int l=1;l<=N;l++)R.a[l]=N-Q.a[l]-l;see(R);};
  if(N<4){memset(&e.L,0,16);for(int i=0;i<=N;i++)e.uf[i]=i;e.uf[0]=N;e.deg0=1;e.L.a[N]=0;e.rec(N-1);}else e.run(0,0,1);
  long tot[2]={0,0},ok[2]={0,0};vector<string> bad;for(auto&kv:rows){Rw&r=kv.second;build(r.l,N,t);bool good=false;vector<int> par(n,-1),ord={0};for(size_t i=0;i<ord.size();i++)for(int q:t.adj[ord[i]])if(q!=par[ord[i]]){par[q]=ord[i];ord.push_back(q);}
    for(int w=0;w<=N&&!good;w++)for(int b:t.adj[w])if(b!=par[w]&&!good){bool yin=false;int sz=0;vector<int> st={b};while(st.size()){int x=st.back();st.pop_back();sz++;yin|=x==r.y;for(int q:t.adj[x])if(q!=par[x])st.push_back(q);}
      auto i=D.find(h2(t,0,-1,w,yin?-1:r.y,1u<<b)),j=B.find(h2(t,b,w,b,yin?r.y:-1));if(i==D.end()||j==B.end())continue;for(int d=0;d<sz;d++)good|=(i->second>>d&1)&&(j->second>>(sz-1-d)&1);}
    if(!G)for(int w=1;w<=N&&!good;w++){vector<int> ch;for(int q:t.adj[w])if(q!=par[w])ch.push_back(q);for(int m=1;m<(1<<ch.size())&&!good;m++){unsigned cut=0,rest=0;bool yin=false;for(size_t i=0;i<ch.size();i++)(m>>i&1?cut:rest)|=1u<<ch[i];vector<int> st;for(size_t i=0;i<ch.size();i++)if(m>>i&1)st.push_back(ch[i]);while(st.size()){int x=st.back();st.pop_back();yin|=x==r.y;for(int q:t.adj[x])if(q!=par[x])st.push_back(q);}
       u64 hl=h2(t,0,-1,w,yin?-1:r.y,cut),hh=h2(t,w,par[w],w,yin?r.y:-1,rest);good=L.count(hl)&&H.count(hh);}}
    int k=r.kids>1;tot[k]++;ok[k]+=good;if(!good&&k)bad.push_back(r.s);}
  if(n>5)printf("n=%d v with one inner neighbour: %ld of %ld; two or more: %ld of %ld\n",n,ok[0],tot[0],ok[1],tot[1]);sort(bad.begin(),bad.end());for(size_t i=0;i<bad.size()&&i<4;i++)printf("   not: %s\n",bad[i].c_str());fflush(stdout);}
}
