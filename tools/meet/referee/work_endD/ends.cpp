// Referee end_D. Works on bare lines (sets of brackets), so one table covers every tree on m dots at once.
// A line on m slots = a start p[d] for each length d = 1..m-1 with the brackets (p[d], p[d]+d) forming a tree.
// free[X]  : some chain of class X from some 2-dot line ends in this line.
// fixed[X] : same, but the start edge is the edge on the two end slots and no later leaf ever lands on an end slot
//            (dots are never uncovered, so the two dots are the same on every line, halfway lines included).
// Classes from classify/classOK of src/endgame/eg.cpp: T, N, B, A = bits 0..3.
// usage: ./ends MMAX
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef unsigned char u8; typedef long long ll;
static ll F[20]; static vector<u8> tab[20]; static int m; static bool keep;
struct Cnt { ll lines=0, fr[4]={}, fx[4]={}, diff[4]={}, pairs[4]={}, newend=0, newendBad=0, unjoined=0, pairsNB=0, nopair=0; };
static void add(Cnt&a,const Cnt&b){a.lines+=b.lines;a.newend+=b.newend;a.newendBad+=b.newendBad;a.unjoined+=b.unjoined;
  for(int i=0;i<4;i++){a.fr[i]+=b.fr[i];a.fx[i]+=b.fx[i];a.diff[i]+=b.diff[i];a.pairs[i]+=b.pairs[i];}}
// lengths/starts after removing slots; returns index of the smaller line or -1 if not graceful
static ll indexOf(const int*s,const int*l,int k,int mm){ // k brackets on mm slots
  unsigned seen=0; ll id=0; for(int i=0;i<k;i++){ if(seen>>l[i]&1) return -1; seen|=1u<<l[i]; id+=s[i]*F[mm-1-l[i]]; } return id; }
// halfway line: remove slot y only (x stays). cnt of lengths on m-1 slots, mm=m-2 allowed top length.
static int half(const int*p,int x,int y,bool&joined){ // returns 4 graceful, 2 one-band, 3 near miss, 0 other
  int c[20]={},lx=-1,ly=-1; for(int d=1;d<m;d++){int a=p[d],b=a+d; if(a==y||b==y){ly=d;continue;} int L=d-(a<y&&y<b); c[L]++; if(a==x||b==x)lx=L;}
  int dup=-1,mis=-1,bad=0; for(int L=1;L<=m-2;L++){ if(c[L]==1)continue; if(c[L]==0&&mis<0)mis=L; else if(c[L]==2&&dup<0)dup=L; else bad=1; }
  joined=c[m-2]==1; if(bad) return 0; if(dup<0&&mis<0) return 4; if(dup<0||mis<0) return 0;
  return (mis==dup+1&&lx==dup&&ly==dup+2)?3:2; }
static void leaf(const int*p,Cnt&C){
  int deg[20]={},nb[20]; for(int d=1;d<m;d++){deg[p[d]]++;deg[p[d]+d]++;nb[p[d]]=p[d]+d;nb[p[d]+d]=p[d];}
  int lv[20],nl=0; for(int i=0;i<m;i++) if(deg[i]==1) lv[nl++]=i;
  u8 r=0; int s[20],l[20];
  auto red=[&](int x,int y){int k=0;for(int d=1;d<m;d++){int a=p[d],b=a+d; if(a==x||b==x||a==y||b==y)continue;
      s[k]=a-(a>x)-(y>=0&&a>y); l[k]=d-(a<x&&x<b)-(y>=0&&a<y&&y<b); k++;} return k;};
  for(int i=0;i<nl;i++){int x=lv[i]; int k=red(x,-1); ll id=indexOf(s,l,k,m-1); if(id<0)continue; u8 t=tab[m-1][id];
    r|=t&15; if(x!=0&&x!=m-1) r|=t&0xf0; }
  if(m>=4) for(int i=0;i<nl;i++)for(int j=i+1;j<nl;j++){int x=lv[i],y=lv[j]; if(nb[x]==y)continue;
    int k=red(x,y); ll id=indexOf(s,l,k,m-2); if(id<0)continue; u8 t=tab[m-2][id];
    bool j1,j2; int h1=half(p,x,y,j1),h2=half(p,y,x,j2); bool B=(h1&2)||(h2&2),N=h1==3||h2==3;
    int cls=8|(B?4:0)|(N?2:0); for(int c=1;c<4;c++) if(cls>>c&1) C.pairs[c]++;
    bool ne=(x==0||y==m-1); if(ne){C.newend++; if(h1!=4||h2!=4)C.newendBad++;} if(!j1||!j2)C.unjoined++;
    r|=t&cls; if(!ne) r|=t&(cls<<4); }
  C.lines++; for(int c=0;c<4;c++){bool a=r>>c&1,b=r>>(c+4)&1; C.fr[c]+=a;C.fx[c]+=b;C.diff[c]+=a!=b;}
  if(keep){ll id=0;for(int d=1;d<m;d++)id+=p[d]*F[m-1-d]; tab[m][id]=r;} }
static void rec(int d,int*p,const array<u8,20>&c,Cnt&C){ if(d==0){leaf(p,C);return;}
  for(int a=0;a+d<m;a++){ if(c[a]==c[a+d])continue; array<u8,20> e=c; u8 o=c[a+d],n=c[a]; for(int i=0;i<m;i++)if(e[i]==o)e[i]=n; p[d]=a; rec(d-1,p,e,C);} }
int main(int ac,char**av){int M=atoi(av[1]);F[0]=1;for(int i=1;i<20;i++)F[i]=F[i-1]*i;
  tab[2].assign(1,0xff);
  puts("m lines | free T N B A | fixed T N B A | disagree T N B A | pairs(L graceful, L minus pair graceful) N B A | new-end pairs, of those with a non-graceful half | pairs with a half whose ends are not joined");
  for(m=3;m<=M;m++){ keep=m<M; if(keep) tab[m].assign(F[m-1],0);
    vector<array<int,20>> st; array<int,20> q{}; int depth=min(m-1,5);
    function<void(int)> g=[&](int d){ if(d==m-1-depth){st.push_back(q);return;} for(int a=0;a+d<m;a++){q[d]=a;g(d-1);} }; g(m-1);
    Cnt T;
    #pragma omp parallel
    { Cnt C;
      #pragma omp for schedule(dynamic)
      for(size_t i=0;i<st.size();i++){ int p[20]; for(int d=0;d<20;d++)p[d]=st[i][d]; array<u8,20> c; for(int k=0;k<20;k++)c[k]=k; bool ok=true;
        for(int d=m-1;d>m-1-depth&&ok;d--){ u8 a=c[p[d]],b=c[p[d]+d]; if(a==b)ok=false; for(int k=0;k<m;k++)if(c[k]==b)c[k]=a; }
        if(ok) rec(m-1-depth,p,c,C); }
      #pragma omp critical
      add(T,C); }
    printf("%d %lld |",m,T.lines);for(ll v:T.fr)printf(" %lld",v);printf(" |");for(ll v:T.fx)printf(" %lld",v);printf(" |");for(ll v:T.diff)printf(" %lld",v);
    printf(" | %lld %lld %lld | %lld %lld | %lld\n",T.pairs[1],T.pairs[2],T.pairs[3],T.newend,T.newendBad,T.unjoined);fflush(stdout);
    if(m>3) vector<u8>().swap(tab[m-2]); } }
