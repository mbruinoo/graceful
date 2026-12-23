// Cold-reader tests of notes/note_root_positions/note.md, written from the note's wording only.
//   g++ -O2 -std=c++17 -o cold cold.cpp && ./cold 14 12
// Enumerates all alpha-labellings (pairs of bijections, def. (1)) to NA vertices and all graceful labellings to NG.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static u64 mixh(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static u64 rh(const vector<int>*g,int v,int p){vector<u64>c;for(int w:g[v])if(w!=p)c.push_back(rh(g,w,v));sort(c.begin(),c.end());u64 h=12345;for(u64 x:c)h=mixh(h*31+x);return mixh(h+c.size()+7);}
unordered_map<u64,u32> D,G; // rooted tree -> positions / graceful labels
long long nalpha=0,p2bad=0,p3bad=0,l4bad=0,l6bad=0,p3tight=0;
int uf[32]; int fnd(int x){while(uf[x]!=x)x=uf[x];return x;}
vector<int> adj[32]; int N,a,b;
void leafA(){ nalpha++;
  long long s=0; for(int v=0;v<N;v++){int f=v<a?a:b,p=v<a?v:v-a; s+=((int)adj[v].size()-1)*(2*p-(f-1));} if(s)p2bad++;
  for(int v=0;v<N;v++){int f=v<a?a:b,o=N-f,k=o-adj[v].size(),h=0;for(int w:adj[v])h+=adj[w].size()>1; double B=2+k+sqrt(2.0*k*(f-1)); if(h>B+1e-9)p3bad++; if(h+1>B+1e-9)p3tight++;}
  for(int c=0;c<2;c++){int f=c?b:a,o=c?a:0,z=c?0:a;int k=0;while(k<f&&adj[o+k].size()==1)k++; if(k>=f)k=f-1; for(int i=0;i<=k;i++)if(find(adj[z].begin(),adj[z].end(),o+i)==adj[z].end()){l6bad++;break;}}
  for(int v=0;v<N;v++)D[rh(adj,v,-1)]|=1u<<(v<a?v:v-a);
}
void recA(int s){ if(s==N-1){leafA();return;}
  for(int i=max(0,s-b+1);i<=min(a-1,s);i++){int u=i,w=a+s-i,x=fnd(u),y=fnd(w);if(x==y)continue;uf[x]=y;adj[u].push_back(w);adj[w].push_back(u);recA(s+1);adj[u].pop_back();adj[w].pop_back();uf[x]=x;}}
void recG(int d){ if(d==0){for(int v=0;v<N;v++)G[rh(adj,v,-1)]|=1u<<v;return;}
  for(int i=0;i+d<N;i++){int x=fnd(i),y=fnd(i+d);if(x==y)continue;uf[x]=y;adj[i].push_back(i+d);adj[i+d].push_back(i);recG(d-1);adj[i].pop_back();adj[i+d].pop_back();uf[x]=x;}}
struct R{u64 h;int n,far;vector<int>ch;}; // rooted trees, children as ids
vector<R> rt; vector<vector<int>> byn; unordered_map<u64,int> id;
void gen(int n,int left,int maxid,vector<int>&c){ if(!left){vector<u64>s;int far=1;for(int x:c){s.push_back(rt[x].h);far+=rt[x].n-rt[x].far;}sort(s.begin(),s.end());u64 h=12345;for(u64 x:s)h=mixh(h*31+x);h=mixh(h+s.size()+7);assert(!id.count(h));id[h]=rt.size();byn[n].push_back(rt.size());rt.push_back({h,n,far,c});return;}
  for(int i=min<int>(maxid,rt.size()-1);i>=0;i--)if(rt[i].n<=left){c.push_back(i);gen(n,left-rt[i].n,i,c);c.pop_back();}}
u32 get(unordered_map<u64,u32>&M,u64 h){auto i=M.find(h);return i==M.end()?0:i->second;}
u64 hashch(vector<int>c){vector<u64>s;for(int x:c)s.push_back(rt[x].h);sort(s.begin(),s.end());u64 h=12345;for(u64 x:s)h=mixh(h*31+x);return mixh(h+s.size()+7);}
int build(int i,vector<int>*g,int&n,int par){int me=n++;if(par>=0){g[me].push_back(par);g[par].push_back(me);}for(int c:rt[i].ch)build(c,g,n,me);return me;}
// can some order of the branches satisfy (i) with DI and (ii) with predicate last?
template<class F1,class F2> bool corV(const vector<int>&c,F1 ok,F2 last){int m=c.size();if(!m)return true;vector<char>r(1<<m,0);r[0]=1;for(int S=0;S<(1<<m);S++)if(r[S]){int t=0;for(int i=0;i<m;i++)if(S>>i&1)t+=rt[c[i]].n-rt[c[i]].far;for(int i=0;i<m;i++)if(!(S>>i&1)){int T=S|1<<i;if(T==(1<<m)-1){if(last(c[i],t))return true;}else if(ok(c[i],t))r[T]=1;}}return false;}
int main(int c,char**v){int NA=atoi(v[1]),NG=atoi(v[2]);
  D[mixh(12345+7)]=1;G[mixh(12345+7)]=1;
  for(N=2;N<=NA;N++)for(a=1;a<N;a++){b=N-a;for(int i=0;i<N;i++){uf[i]=i;adj[i].clear();}recA(0);}
  for(N=2;N<=NG;N++){for(int i=0;i<N;i++){uf[i]=i;adj[i].clear();}recG(N-1);}
  printf("alpha-labellings, 2..%d vertices: %lld\nProp 2 failures %lld, Prop 3 failures %lld (h within 1 of the bound %lld times), Lemma 6 failures %lld\n",NA,nalpha,p2bad,p3bad,p3tight,l6bad);
  byn.resize(NA+1); for(int n=1;n<=NA;n++){vector<int>q;gen(n,n-1,INT_MAX,q);}
  long long c1bad=0,jbad=0,vbad=0,vbad2=0,l4=0,revbad=0,jblind=0;
  for(int n=1;n<=NA;n++){long long full=0,J=0,Jf=0,g0=0,V=0,Vd=0,Vd2=0,Vf=0,Vff=0,parbad=0,noalpha=0;
    for(int i:byn[n]){R&t=rt[i];u32 d=get(D,t.h),all=(1u<<t.far)-1;bool fu=d==all;full+=fu;
      for(int k=0;k<t.far;k++)if((d>>k&1)!=(d>>(t.far-1-k)&1))revbad++;
      bool j=0,jf=0;set<int>seen;
      for(size_t q=0;q<t.ch.size();q++){int C=t.ch[q];if(!seen.insert(C).second)continue;vector<int>x=t.ch;x.erase(x.begin()+q);u64 hx=hashch(x);int xi=id[hx];int f=rt[xi].far,nc=rt[C].n-rt[C].far;u32 dx=get(D,hx),dc=get(D,rt[C].h);
        for(int k=0;k<f;k++)if((dx>>k&1)&&(dc>>k&1)&&(!(d>>(f-1-k)&1)||!(d>>(nc+k)&1)))c1bad++;
        u32 lf=(1u<<f)-1; if(dx==lf&&(dc&lf)==lf&&nc<=f){j=1;if(!fu)jbad++;if(dc==(1u<<rt[C].far)-1)jf=1;}
        if(rt[xi].n==1){ // t.root is a leaf with neighbour = root of C
          if((d&1)!=(dc&1))l4++; } }
      J+=j;Jf+=jf;
      auto inD=[&](int C,int t){return t<32&&(get(D,rt[C].h)>>t&1);};auto inG=[&](int C,int t){return t<32&&(get(G,rt[C].h)>>t&1);};
      auto inD2=[&](int C,int t){int u=rt[C].n-1-t;return inD(C,t)||(u>=0&&inD(C,u));};
      auto isf=[&](int C){return get(D,rt[C].h)==(1u<<rt[C].far)-1;};
      if(n<=NG){bool g=get(G,t.h)&1;g0+=g;bool r=corV(t.ch,inD,inG);V+=r;if(r&&!g)vbad++;
        bool r1=corV(t.ch,inD,inD);if(r1&&!(d&1))vbad2++;Vd+=r1;bool r2=corV(t.ch,inD,inD2);Vd2+=r2;if(r2&&!g)vbad++;
        bool af=1;for(int C:t.ch)af&=isf(C);Vff+=af&&r2; }
      // parity property (root the tree at i: far class / near class)
      vector<int> g[32];int nn=0;build(i,g,nn,-1);vector<int>col(n,-1);col[0]=0;for(int x=1;x<n;x++)col[x]=1-col[g[x][0]]; // g[x][0] is the parent
      int m=0;bool po=1;for(int x=0;x<n;x++){if((g[x].size()&1)==(unsigned)(col[x]==0)){}else po=0;m+=col[x]==0;}
      bool P=po&&((m*(m-1)/2)&1)!=((n*(n-1)/2)&1); if(P&&d)parbad++; noalpha+=!d;
    }
    printf("n=%d rooted %zu full %lld | Thm J last step %lld (C full %lld) | v on 0: %lld, Cor V exact %lld, D only [(ii) as t_m in D] %lld, [Proved form] %lld, all branches full %lld | parity property with alpha %lld\n",n,byn[n].size(),full,J,Jf,g0,V,Vd,Vd2,Vff,parbad);fflush(stdout);}
  printf("failures: reversal %lld, Cor 1 %lld, Thm J %lld, Cor V graceful %lld, Cor V alpha %lld, Lemma 4 %lld\n",revbad,c1bad,jbad,vbad,vbad2,l4);
  // paths
  auto hashg=[&](vector<int>*g,int r){return rh(g,r,-1);};
  for(int n=1;n<=NA;n++){vector<int>g[32];for(int i=0;i+1<n;i++){g[i].push_back(i+1);g[i+1].push_back(i);}for(int r=0;2*r<n;r++){int f=0;for(int i=r&1;i<n;i+=2)f++;u32 d=get(D,hashg(g,r));if(d!=(1u<<f)-1){printf("path %d vertex %d: D={",n,r+1);for(int k=0;k<f;k++)if(d>>k&1)printf(" %d",k);printf(" } of 0..%d\n",f-1);}}}
  // family with L leaves
  for(int L=1;L+5<=NA;L++){vector<int>g[32];auto e=[&](int x,int y){g[x].push_back(y);g[y].push_back(x);};e(0,1);e(0,2);e(2,3);e(3,4);for(int i=0;i<L;i++)e(2,5+i);u32 d=get(D,hashg(g,0));printf("L=%d: D(v) mask %x, two ends would be %x\n",L,d,1|1<<(L+1));}
  // p legs of two vertices and one of three
  for(int p=1;2*p+4<=NA;p++){vector<int>g[32];int n=1;auto e=[&](int x,int y){g[x].push_back(y);g[y].push_back(x);};for(int i=0;i<p;i++){e(0,n);e(n,n+1);n+=2;}e(0,n);e(n,n+1);e(n+1,n+2);printf("p=%d legs of 2 + one of 3: alpha %s\n",p,get(D,hashg(g,0))?"yes":"none");}
}
