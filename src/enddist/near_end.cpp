// Near-end tournament (notes/near_end_28dec.md).  ./near_end NMAX [dump]
// For every rooted tree (T,v) to NMAX nodes: the numbers v takes (graceful), and whether (T,v) is reducible:
// an edge xy (x the parent) with A = T minus the subtree of y holding an alpha-labelling in which v is within c of an end
// of the joined line and x has depth d, and B = the subtree of y graceful with y within c of an end, d or |B|-1-d.
// (Kotzig joining, notes/proofs/new_trees_B_26dec.md Lemma 1: A-node keeps its place t = distance from the outer end of
// its side; x depth d = side size - 1 - t(x).)
#include <bits/stdc++.h>
#include "../exhaust/trees.h"
using namespace std;
struct Tree{int n; int par[40]; vector<int> nb[40], kid[40]; int col[40];};
static Tree mk(const signed char*L,int n){Tree T;T.n=n;int last[40];for(int i=0;i<n;i++){T.par[i]=-1;T.col[i]=(L[i]-1)&1;if(i){int p=last[L[i]-1];T.par[i]=p;T.nb[i].push_back(p);T.nb[p].push_back(i);T.kid[p].push_back(i);}last[(int)L[i]]=i;}return T;}
// canonical code of the subtree at u (without the subtree at cut), x marked
static string code(const Tree&T,int u,int x,int cut){vector<string>s;for(int c:T.kid[u])if(c!=cut)s.push_back(code(T,c,x,cut));sort(s.begin(),s.end());string r=u==x?"[":"(";for(auto&a:s)r+=a;return r+")";}
static int sz(const Tree&T,int u){int s=1;for(int c:T.kid[u])s+=sz(T,c);return s;}
// search by edge length, longest first
struct S{const Tree*T;int n;int lab[40];uint64_t used,res;int lo[40],hi[40];int prevtwin[40],nexttwin[40];long cnt,nodes,lim;function<bool()> leaf;
 bool put(int u,int b,uint64_t&nr){if(b<lo[u]||b>hi[u]||(used>>b&1))return false;
  if(prevtwin[u]>=0&&lab[prevtwin[u]]>=0&&lab[prevtwin[u]]>b)return false; if(nexttwin[u]>=0&&lab[nexttwin[u]]>=0&&lab[nexttwin[u]]<b)return false;
  lab[u]=b;used|=1ull<<b;for(int w:T->nb[u])if(lab[w]>=0){int d=abs(lab[w]-b);if(res>>d&1)return false;res|=1ull<<d;nr|=1ull<<d;}return true;}
 void unput(int u,uint64_t nr){res&=~nr; if(lab[u]>=0){used&=~(1ull<<lab[u]);lab[u]=-1;}}
 bool go(int l){while(l&&(res>>l&1))l--; if(!l){cnt++;return leaf();}
  if(++nodes>lim)return true;
  for(int c=1;c<n;c++){int p=T->par[c];int a=lab[p],b=lab[c];if(a>=0&&b>=0)continue;
   if(a<0&&b<0){for(int s=0;s+l<n;s++){if((used>>s&1)||(used>>(s+l)&1))continue;for(int z=0;z<2;z++){uint64_t n1=0,n2=0;int q=z?s:s+l,r=z?s+l:s;bool stop=false;
       if(put(p,q,n1)){ if(put(c,r,n2)){ if((res>>l&1)&&go(l-1))stop=true; } unput(c,n2);} unput(p,n1); if(stop)return true;}}}
   else{int u=a<0?p:c,o=a<0?c:p;for(int z=0;z<2;z++){int q=z?lab[o]-l:lab[o]+l;if(q<0||q>=n)continue;uint64_t nr=0;bool stop=false;if(put(u,q,nr)&&go(l-1))stop=true;unput(u,nr);if(stop)return true;}}}
  return false;}
 void init(const Tree&t){T=&t;n=t.n;used=res=0;cnt=0;nodes=0;lim=LONG_MAX;for(int i=0;i<n;i++){lab[i]=-1;lo[i]=0;hi[i]=n-1;prevtwin[i]=nexttwin[i]=-1;}}
 void twins(){for(int u=0;u<n;u++){map<string,int>last;for(int c:T->kid[u]){string s=code(*T,c,-1,-1);if(last.count(s)){prevtwin[c]=last[s];nexttwin[last[s]]=c;}last[s]=c;}}}
};
// is there a graceful labelling with v on k?
static bool takes(const Tree&T,int v,int k){S s;s.init(T);s.leaf=[]{return true;};uint64_t nr=0; if(T.n==1)return k==0; // v placed, twins only away from v
 if(v==0)s.twins(); s.put(v,k,nr); return s.go(T.n-1);}
typedef bitset<256> M; // bit 16*t(v)+d(x)
static unordered_map<string,M> AT; static unordered_map<string,int> BT; static unordered_map<string,pair<uint32_t,uint32_t>> PL; // numbers of root: graceful, alpha places
static void doA(const Tree&T){ // all alpha labellings, colour 0 low
 int n=T.n; vector<string> key(n);for(int x=0;x<n;x++)key[x]=code(T,0,x,-1); if(AT.count(key[0]))return;
 int s0=0;for(int i=0;i<n;i++)s0+=!T.col[i];
 vector<M> m(n);uint32_t pl=0;
 S s;s.init(T);for(int i=0;i<n;i++){if(T.col[i]){s.lo[i]=s0;}else s.hi[i]=s0-1;}s.twins();
 s.leaf=[&]{int tv=s.lab[0];pl|=1u<<tv;for(int x=0;x<n;x++){int t=T.col[x]?n-1-s.lab[x]:s.lab[x];int sd=T.col[x]?n-s0:s0;m[x].set(16*tv+sd-1-t);}return false;};
 if(n==1){s.lab[0]=0;s.leaf();}else s.go(n-1);
 for(int x=0;x<n;x++)AT[key[x]]|=m[x]; PL[code(T,0,-1,-1)].second=pl;}
static void doB(const Tree&T){string k=code(T,0,-1,-1);if(BT.count(k))return;int n=T.n,mask=0;uint32_t g=0;
 for(int e=0;e<=(n-1)/2;e++)if(takes(T,0,e)){g|=1u<<e; g|=1u<<(n-1-e); if(e<4)mask|=1<<e;} BT[k]=mask;PL[k].first=g;}
int main(int argc,char**argv){int N=atoi(argv[1]);bool dump=argc>2;
 vector<vector<pair<string,int>>> irr(N+1);
 for(int n=1;n<=N;n++){Gen g(n);long tot=0,badS[4]={0},badU[4]={0},badA[4]={0},ub[4][4]={{0}};long end0=0;map<int,long>endh;
  do{Tree T=mk(g.L,n);tot++;
   doB(T); {int m=BT[code(T,0,-1,-1)];int e=0;while(e<4&&!(m>>e&1))e++;endh[e]++;}
   if(n<N) doA(T);
   if(n>1){ // reducibility
    bool red[2][4]={{0}};
    for(int y=1;y<n;y++){int x=T.par[y];
     // A = T minus subtree y, B = subtree y
     Tree&U=T; string ak=code(U,0,x,y); string bk=code(U,y,-1,-1); int b=sz(T,y),a=n-b;
     const M&m=AT.at(ak); int E=BT.at(bk);
     for(int c=0;c<4;c++){
      int okE=0; // e values A serves
      for(int tv=0;tv<a;tv++){if(min(tv,n-1-tv)>c)continue;for(int d=0;d<a&&d<=b-1;d++)if(m[16*tv+d]){int e=min(d,b-1-d);if(e<=c)okE|=1<<e;}}
      int need=0;for(int e=0;e<=min(c,(b-1)/2);e++)need|=1<<e;
      if(okE&E)red[0][c]=1; if((okE&need)==need)red[1][c]=1;}}
    for(int c=0;c<4;c++){if(!red[0][c]){badS[c]++;} if(!red[1][c]){badU[c]++; }
     if(dump&&c==3&&!red[0][3]){bool anyA=false;for(int y=1;y<n;y++){const M&m=AT.at(code(T,0,T.par[y],y));int a=n-sz(T,y);for(int tv=0;tv<a;tv++)if(min(tv,n-1-tv)<=3)for(int d=0;d<a;d++)if(m[16*tv+d])anyA=true;} irr[n].push_back({code(T,0,-1,-1),anyA});}}
   }
  }while(n>2&&g.next());
  if(n==1){AT.clear();Gen g1(1);doA(mk(g1.L,1));}
  printf("n=%d rooted=%ld  end(T,v): ",n,tot);for(auto&p:endh)printf("%d:%ld ",p.first,p.second);
  printf("| not reducible, c=0..3  some:");for(int c=0;c<4;c++)printf(" %ld(%.2f%%)",badS[c],100.0*badS[c]/tot);printf("  every:");for(int c=0;c<4;c++)printf(" %ld(%.2f%%)",badU[c],100.0*badU[c]/tot);printf("\n");fflush(stdout);
  if(dump){FILE*f=fopen(("irrsome_"+to_string(n)+".txt").c_str(),"w");for(auto&p:irr[n])fprintf(f,"%s %d\n",p.first.c_str(),p.second);fclose(f);}
 }
 if(dump){FILE*f=fopen("places.jsonl","w");for(auto&p:PL){int n=p.first.size()/2;fprintf(f,"{\"kind\":\"places\",\"tree\":\"%s\",\"n\":%d,\"data\":{\"graceful\":%u,\"alpha\":%u}}\n",p.first.c_str(),n,p.second.first,p.second.second);}fclose(f);}
}
