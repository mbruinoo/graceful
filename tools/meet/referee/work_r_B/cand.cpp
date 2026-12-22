// cand.cpp NMAX DIR : candidates for a closed statement S.  Rows from r.cpp (DIR/t<n>).  For every T' and every p (not v, not the R* exception): is there ONE line of T', v on 0,
// ready at p, that also has the property X?   Only single lines are looked at; everything from the definitions (T1: a leaf comes off alone iff exactly the longer brackets pass over it).
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
static inline U mx(U x){x^=x>>31;x*=0x7fb5d329728ea185ULL;x^=x>>27;x*=0x81dadef4bc2dd44dULL;return x^(x>>33);}
struct L{int N,lo[20];};
static void nb(const L&t,int a[20][20],int*d){memset(d,0,80);for(int l=1;l<=t.N;l++){int i=t.lo[l];a[i][d[i]++]=i+l;a[i+l][d[i+l]++]=i;}}
static void order(int n,int a[20][20],int*d,int*ord,int*par){int z=0;ord[z++]=0;par[0]=-1;for(int i=0;i<z;i++){int u=ord[i];for(int j=0;j<d[u];j++)if(a[u][j]!=par[u]){par[a[u][j]]=u;ord[z++]=a[u][j];}}}
static U hs(int n,const int*ord,const int*par,int p,int q){U h[20];for(int i=0;i<n;i++)h[i]=i==p?0x999:i==q?0x777777:0x51ed27;for(int i=n-1;i>=0;i--){int u=ord[i];h[u]=mx(h[u]+0x1234567890abcdULL);if(i)h[par[u]]+=mx(h[u]^0x5555);}return h[0];}
// gaps that serve x: list of g; also whether via the throat
static int gaps(const L&t,int g){int k=0,N=t.N;while(k<N&&t.lo[N-k]<g&&g<=t.lo[N-k]+N-k)k++;for(int l=N-k-1;l>=1;l--)if(t.lo[l]<g&&g<=t.lo[l]+l)return -1;return k;}
static bool off(const L&t,int y,int w){int D=abs(y-w);for(int l=1;l<=t.N;l++)if(l!=D&&((t.lo[l]<y&&y<t.lo[l]+l)!=(l>D)))return false;return true;}
static L ins(const L&t,int g,int k){L r;r.N=t.N+1;int D=t.N-k+1;for(int l=1;l<=t.N;l++)r.lo[l<D?l:l+1]=t.lo[l]+(t.lo[l]>=g);return r;} // caller sets lo[D]
static L del(const L&t,int y,int w){L r;r.N=t.N-1;int D=abs(y-w);for(int l=1;l<=t.N;l++)if(l!=D)r.lo[l<D?l:l-1]=t.lo[l]-(t.lo[l]>y);return r;}
static U kc(const L&t){U k=0;for(int l=1;l<=t.N;l++)k|=(U)t.lo[l]<<(4*(l-1));return k;}
static unsigned rdy(const L&t,bool*thr=0,unsigned*tr=0){unsigned m=0;int N=t.N;for(int g=1;g<=N;g++){int k=gaps(t,g);if(k<0)continue;unsigned b=0;int x=g-(N-k+1);if(x>0)b|=1u<<x;x=g+N-k;if(x<=N)b|=1u<<x;m|=b;if(k==N){if(thr)*thr=true;if(tr)*tr|=b;}}return m;}
const char*NM[]={"R* itself","+ throat","ready AT the throat","+ a leaf not on v (not p) comes off alone","+ some leaf (any) comes off alone","+ a second ready node (inner, not v)","+ built from one edge by single leaves","+ built from a star at v, deg v>=3 all along","+ some leaf or some pair of leaves comes off","+ built from one edge by leaves and pairs"};
const int F=10; struct R{string s;bool leaf,oth;unsigned f=0;};
vector<U> B[2],B3[2]; int n,N;
unordered_map<U,R> M; struct P{string s;unsigned f=0;}; unordered_map<U,P> Q; struct T1{string s;bool u=false;}; unordered_map<U,T1> TR;
int pp[20]; L cur; vector<U> nb1,nb3,nb2,B2[2]; bool PAIR;
static int ff(int x){while(pp[x]!=x)x=pp[x];return x;}
static bool in(const vector<U>&v,U k){return binary_search(v.begin(),v.end(),k);}
static void line(){int a[20][20],d[20],ord[20],par[20];nb(cur,a,d);order(n,a,d,ord,par);bool b=n<=2,b3=(d[0]>=3&&d[0]==n-1);unsigned A=0;
  for(int y=1;y<n;y++)if(d[y]==1&&off(cur,y,par[y])){A|=1u<<y;U k=kc(del(cur,y,par[y]));if(!b)b=in(B[0],k);if(!b3)b3=in(B3[0],k);}
  bool pr=false,b2=n<=2;for(int y=1;y<n&&!b2;y++)if(A>>y&1)b2=in(B2[0],kc(del(cur,y,par[y])));
  for(int y=1;y<n;y++)if(d[y]==1)for(int z=y+1;z<n;z++)if(d[z]==1&&(par[y]!=z)&&!(pr&&b2)){L r;r.N=N-2;unsigned m=0;for(int l=1;l<=N;l++){int e=cur.lo[l],f=e+l;if(e==y||e==z||f==y||f==z)continue;int e2=e-(e>y)-(e>z),f2=f-(f>y)-(f>z);m|=1u<<(f2-e2);r.lo[f2-e2]=e2;}
    if(m==(1u<<(N-1))-2){pr=true;if(!b2)b2=in(B2[1],kc(r));}}
  if(b2)nb2.push_back(kc(cur));
  U k=kc(cur);if(b)nb1.push_back(k);if(b3)nb3.push_back(k);if(d[0]<3)return;
  bool th=false;unsigned tr=0,m=rdy(cur,&th,&tr);unsigned inner=0,al=0;for(int x=1;x<n;x++){if(d[x]>1)inner|=1u<<x;if((A>>x&1)&&par[x])al|=1u<<x;}
  auto&t=TR[hs(n,ord,par,-1,-1)];if((m&inner)==inner)t.u=true;
  for(int p=1;p<n;p++)if(m>>p&1){auto i=M.find(hs(n,ord,par,p,-1));if(i==M.end())continue;unsigned f=1;if(th)f|=2;if(tr>>p&1)f|=4;if(al&~(1u<<p))f|=8;if(A&~(1u<<p))f|=16;if(m&inner&~(1u<<p))f|=32;if(b)f|=64;if(b3)f|=128;if(pr||(A&~(1u<<p)))f|=256;if(b2)f|=512;i->second.f|=f;}
  if(PAIR)for(int p=1;p<n;p++)if((m&inner)>>p&1){for(int q=1;q<n;q++)if(q!=p&&(m&inner)>>q&1)Q[hs(n,ord,par,p,q)].f|=1;
    for(int g=1;g<=N;g++){int k=gaps(cur,g);if(k<0)continue;int D=N-k+1;bool l=(p==g-D),r=(p==g+N-k);for(int z=0;z<2;z++)if(z?r:l){L w=ins(cur,g,k);int np=p+(p>=g);w.lo[D]=min(np,g);
      for(int h=1;h<=N+1;h++){int kk=gaps(w,h);if(kk<0)continue;for(int e=0;e<2;e++){int x=e?h+N+1-kk:h-(N+1-kk+1);if(x<1||x>N+1||x==g||x==np)continue;int q=x-(x>g);if(!(inner>>q&1))continue;U key=hs(n,ord,par,p,q);unsigned f=2;
        L w2=ins(w,h,kk);int DD=N+1-kk+1;w2.lo[DD]=min(x+(x>=h),h);int ny=g+(g>=h),n2=np+(np>=h);if(off(w2,ny,n2))f|=4;Q[key].f|=f;}}}}}
}
static void rec(int l){if(!l){line();return;}for(int i=0;i+l<=N;i++){int x=ff(i),y=ff(i+l);if(x==y)continue;pp[x]=y;cur.lo[l]=i;rec(l-1);pp[x]=x;}}
static void parse(const string&s,vector<int>&par,int&p){par.clear();vector<int>st;p=-1;for(char c:s){if(c=='('||c=='['){int u=par.size();par.push_back(st.empty()?-1:st.back());st.push_back(u);if(c=='[')p=u;}else st.pop_back();}}
int main(int c,char**v){int nm=atoi(v[1]);for(n=2;n<=nm;n++){N=n-1;cur.N=N;PAIR=n<=12;M.clear();Q.clear();TR.clear();nb1.clear();nb3.clear();nb2.clear();unordered_map<U,string> PN;
  if(n>=4){ifstream f(string(v[2])+"/t"+to_string(n));string s;int dv,lf,mo;U I;while(f>>s>>dv>>lf>>mo>>I){vector<int>par;int p;parse(s,par,p);int ord[20];iota(ord,ord+n,0);vector<int>d(n);for(int i=1;i<n;i++)d[par[i]]++;
    string t=s;for(char&c:t)c=c=='['?'(':c==']'?')':c;TR[hs(n,ord,par.data(),-1,-1)].s=t;
    bool o=false;for(int q=1;q<n;q++)if(q!=p&&d[q]){o=true;if(!lf&&PAIR){string z;int id=0;vector<int>st;for(char c:s){if(c=='('||c=='['){bool h=id==q;st.push_back(h);z+=h?'{':c;id++;}else{z+=st.back()?'}':c;st.pop_back();}}auto&e=PN[hs(n,ord,par.data(),p,q)];if(e.empty()||z<e)e=z;}}
    if(lf&&mo>=2)continue;R r;r.s=s;r.leaf=lf;r.oth=o;M[hs(n,ord,par.data(),p,-1)]=r;}}
  iota(pp,pp+n,0);rec(N);sort(nb1.begin(),nb1.end());sort(nb3.begin(),nb3.end());B[0]=nb1;B3[0]=nb3;sort(nb2.begin(),nb2.end());B2[1]=B2[0];B2[0]=nb2;if(n<4)continue;
  printf("== T' on %d nodes; built lines %zu / %zu\n",n,nb1.size(),nb3.size());
  for(int j=0;j<F;j++){int r[2]={0},bad[2]={0};string e[2];for(auto&x:M){auto&q=x.second;if(j==5&&!q.oth)continue;r[q.leaf]++;if(!(q.f>>j&1)){bad[q.leaf]++;if(e[q.leaf].empty()||q.s<e[q.leaf])e[q.leaf]=q.s;}}
    printf("  %-48s p inner: %d of %d fail %s | p leaf: %d of %d fail %s\n",NM[j],bad[0],r[0],e[0].c_str(),bad[1],r[1],e[1].c_str());}
  int u=0;string e;for(auto&x:TR)if(!x.second.u){u++;if(e.empty()||x.second.s<e)e=x.second.s;}printf("  %-48s trees: %d of %zu fail %s\n","one line ready at every inner node",u,TR.size(),e.c_str());
  if(PAIR){const char*nq[]={"ready at p and at q (both inner), every pair","takes y at p, then another at q, every pair","both new leaves come off alone at the end"};for(int j=0;j<3;j++){int b=0;string e;for(auto&x:PN){auto i=Q.find(x.first);if(i==Q.end()||!(i->second.f>>j&1)){b++;if(e.empty()||x.second<e)e=x.second;}}printf("  %-48s ordered pairs: %d of %zu fail %s\n",nq[j],b,PN.size(),e.c_str());}}
  fflush(stdout);}}
