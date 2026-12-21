// goodP.cpp (referee path_B, job 3): one-dot reduction and stars on v, from every graceful tree line on N dots with v on slot 0, class A.
//   ./goodP N 0   stars: v with any number of stars (and spares); also v on ANY slot with exactly two stars
//   ./goodP N 1   f-good: every buildable line, every f; add twins of y (1..3) and spares (0..2) and test: f-good again, and universal
//   ./goodP N 2   count (T,f) with exactly two spares that have an f-good line, by the number of leaves on f
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef long long ll;
struct L{int n;vector<pair<int,int>>e;V nb;unordered_map<int,char>G,B;
 void fin(){nb.assign(n,0);for(auto&x:e)nb[x.first]|=1<<x.second,nb[x.second]|=1<<x.first;G.clear();B.clear();}
 bool gr(int S){auto it=G.find(S);if(it!=G.end())return it->second;unsigned M=0;bool ok=true;for(auto&x:e)if((S>>x.first&1)&&(S>>x.second&1)){int d=__builtin_popcount(S>>x.first&((1<<(x.second-x.first))-1));if(M>>d&1){ok=false;break;}M|=1u<<d;}return G[S]=ok;}
 V lv(int S,int from=1){V r;for(int x=from;x<n;x++)if((S>>x&1)&&__builtin_popcount(nb[x]&S)==1)r.push_back(x);return r;}
 bool bu(int S){if(__builtin_popcount(S)<=2)return true;auto it=B.find(S);if(it!=B.end())return it->second;V l=lv(S);bool r=false;for(int x:l)if(!r&&gr(S&~(1<<x))&&bu(S&~(1<<x)))r=true;
   if(__builtin_popcount(S)>3)for(size_t i=0;i<l.size()&&!r;i++)for(size_t j=0;j<i&&!r;j++){int P=S&~(1<<l[i])&~(1<<l[j]);if(gr(P)&&bu(P))r=true;}return B[S]=r;}
 bool alone(int S,int x){return gr(S&~(1<<x))&&bu(S&~(1<<x));}
 string can(int u,int p,int f,int g){vector<string>k;for(int w=0;w<n;w++)if((nb[u]>>w&1)&&w!=p)k.push_back(can(w,u,f,g));sort(k.begin(),k.end());string s="(";if(u==f)s+="f";if(u==g)s+="g";for(auto&x:k)s+=x;return s+")";}
 int hang(int w,int at){for(auto&x:e){x.first+=x.first>=at;x.second+=x.second>=at;}w+=w>=at;e.push_back({min(w,at),max(w,at)});n++;fin();return at;}
};
static bool good(L&l,int f,int y){int S=(1<<l.n)-1;if(!l.alone(S,y))return false;V lf=l.lv(S);int bear=0;for(int x:lf)if(!(l.nb[x]&1))bear|=l.nb[x];bear&=~(1<<f);set<string>ok;V rest;
  for(int g=1;g<l.n;g++)if(bear>>g&1){bool o=false;for(int x:lf)if((l.nb[x]>>g&1)&&!o){if(l.alone(S,x))o=true;else for(int q:lf)if(q!=x&&q!=y&&!o&&!l.gr(S&~(1<<q))){int P=S&~(1<<x)&~(1<<q);if(l.gr(P)&&l.bu(P)&&l.alone(P,y))o=true;}}
    if(o)ok.insert(l.can(0,-1,f,g));else rest.push_back(g);}
  for(int g:rest)if(!ok.count(l.can(0,-1,f,g)))return false;return true;}
static bool uni(L&l){int S=(1<<l.n)-1;V lf=l.lv(S);set<string>ok;V rest;for(int x:lf)if(!(l.nb[x]&1)){bool o=l.alone(S,x);for(int q:lf)if(q!=x&&!o){int P=S&~(1<<x)&~(1<<q);if(!l.gr(S&~(1<<q))&&!l.gr(S&~(1<<x))&&l.gr(P)&&l.bu(P))o=true;}if(o)ok.insert(l.can(0,-1,x,-1));else rest.push_back(x);}
  for(int x:rest)if(!ok.count(l.can(0,-1,x,-1)))return false;return true;}
static int md;static ll nl=0,ng=0,st=0,b1=0,b2=0,S0[16],S1[16],bs[16],two=0,tb=0;static map<string,pair<int,bool>>T;
static void line(L&l){int S=(1<<l.n)-1;
 if(!md){V all=l.lv(S,0);V pe;for(int x:all)if(l.gr(S&~(1<<x)))pe.push_back(x);
   for(int v=0;v<l.n;v++){int k=0;bool ok=true;for(int u=0;u<l.n&&ok;u++)if(l.nb[v]>>u&1){int r=l.nb[u]&~(1<<v);if(r)k++;for(int w=0;w<l.n;w++)if((r>>w&1)&&__builtin_popcount(l.nb[w])>1)ok=false;}if(!ok||k<2)continue;if(v&&k!=2)continue;
     int hit=0;for(int x:pe)if(!(l.nb[x]>>v&1)&&x!=v)hit|=l.nb[x];bool b=__builtin_popcount(hit)>=2;if(!v){S0[k]++;if(b){S1[k]++;bs[k]+=l.bu(S);if(bs[k]&&l.bu(S)){printf("  %d stars, buildable:",k);for(auto&x:l.e)printf(" %d-%d",x.first,x.second);puts("");}}}else if(v!=l.n-1){two++;if(b&&!tb++){printf("  v inside, on slot %d:",v);for(auto&x:l.e)printf(" %d-%d",x.first,x.second);puts("");}}}
   return;}
 V lf=l.lv(S);int sp=0;for(int x:lf)sp+=l.nb[x]&1;if(md==2&&sp!=2)return;int fs=0;for(int x:lf)if(!(l.nb[x]&1))fs|=l.nb[x];if(!fs)return;nl++;
 for(int f=1;f<l.n;f++)if(fs>>f&1){string key;if(md==2){key=l.can(0,-1,f,-1);auto it=T.find(key);if(it==T.end()){int c=0;for(int x:lf)c+=l.nb[x]>>f&1;it=T.insert({key,{c,false}}).first;}if(it->second.second)continue;}
   for(int y:lf)if((l.nb[y]>>f&1)&&good(l,f,y)){ng++;if(md==2){T[key].second=true;break;}
     L a=l;int ff=f,yy=y;for(int t=0;t<=3;t++){L s=a;int f2=ff;for(int j=0;j<=2;j++){if(t||j){st++;if(!good(s,f2,yy))b1++;if(!uni(s))b2++;}else if(!uni(s))b2++;s.hang(0,s.n);}
       int at=yy>ff?yy+1:yy;a.hang(ff,at);ff+=ff>=at;yy+=yy>=at;}}}}
static void rec(L&l,int d,array<signed char,16>c){if(!d){auto e=l.e;l.fin();line(l);l.e=e;return;}for(int i=0;i+d<l.n;i++){int x=c[i],y=c[i+d];if(x==y)continue;auto k=c;for(int t=0;t<l.n;t++)if(k[t]==x)k[t]=y;l.e.push_back({i,i+d});rec(l,d-1,k);l.e.pop_back();}}
int main(int c,char**v){L l;l.n=atoi(v[1]);md=atoi(v[2]);array<signed char,16>k;for(int i=0;i<16;i++)k[i]=i;rec(l,l.n-1,k);
 if(!md){printf("%d dots, v on slot 0, lines (with leaves of two different stars both peeling alone):",l.n);for(int i=2;i<8;i++)printf(" %d stars %lld (%lld, buildable %lld)",i,S0[i],S1[i],bs[i]);printf(" | v inside, two stars: %lld (%lld)\n",two,tb);}
 if(md==1)printf("%d dots: lines %lld f-good (line,f,y) %lld larger lines %lld not f-good %lld not universal %lld\n",l.n,nl,ng,st,b1,b2);
 if(md==2){map<int,array<int,2>>H;for(auto&x:T){H[x.second.first][0]+=x.second.second;H[x.second.first][1]++;}printf("%d dots, two spares:",l.n);for(auto&h:H)printf(" | %d leaves on f: %d of %d",h.first,h.second[0],h.second[1]);puts("");}}
