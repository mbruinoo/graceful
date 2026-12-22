// front.cpp : two bare legs on v by narrow fronts.  Slots 1..M, two paths starting at c = M-t and d = q-t (first arcs from v have lengths M and q),
// lengths 1..M-1 without q, each once, longest first; the arc of length L joins a slot within W of the left front to one within W of the right front.
// For given M, t, all q: which a (= nodes in leg 0) are possible?   front M W t [q|0] [a: print one filling]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <unordered_map>
#include <bitset>
#include <algorithm>
using namespace std; const int NB=520; typedef bitset<NB> Bs; const int V=30000,TT=30001;
struct En{short p,l,q;}; bool operator<(const En&a,const En&b){return a.p<b.p;}
struct St{short l,r,done;vector<short> f;vector<En> e; string key()const{string s((char*)&l,6);short n=f.size();s.append((char*)&n,2);s.append((char*)f.data(),2*f.size());s.append((char*)e.data(),6*e.size());return s;}};
struct Pr{int first,second,p;};
struct Node{St s;Bs b;vector<Pr> pre;}; // pre: (index before, nodes added to leg 0, left slot of the arc)
int M,W,t,EMAX=5; size_t cap=400000,peak; int P_;
En*fe(St&s,int p){for(auto&x:s.e)if(x.p==p)return &x;return 0;}
bool filled(const St&s,int p){if(p<s.l||p>s.r)return true;return binary_search(s.f.begin(),s.f.end(),(short)p);}
void put(St&s,int p){s.f.insert(lower_bound(s.f.begin(),s.f.end(),(short)p),p);}
void rm(St&s,int p){for(size_t i=0;i<s.e.size();i++)if(s.e[i].p==p){s.e.erase(s.e.begin()+i);return;}}
void ins(St&s,En x){s.e.insert(lower_bound(s.e.begin(),s.e.end(),x),x);}
void setq(St&s,int p,int q){fe(s,p)->q=q;}
bool hasT(const St&s,int l){for(auto&x:s.e)if(x.l==l&&x.q==TT)return true;return false;}
bool any(const St&s,int l){for(auto&x:s.e)if(x.l==l)return true;return false;}
struct Lev{vector<Node> v;unordered_map<string,int> ix;};
void norm(St&s){while(s.f.size()&&s.f[0]==s.l){s.f.erase(s.f.begin());s.l++;}while(s.f.size()&&s.f.back()==s.r){s.f.pop_back();s.r--;} }
void emit(Lev&N,St s,int from,const Bs&b,int da){norm(s); if((int)s.e.size()>EMAX)return; for(auto&x:s.e)if(x.p<s.l-W-1||x.p>s.r+W+1)return;
 string k=s.key();auto it=N.ix.find(k);int i;if(it==N.ix.end()){i=N.v.size();N.ix[k]=i;N.v.push_back({s,Bs(),{}});}else i=it->second;N.v[i].b|=b<<da;N.v[i].pre.push_back({from,da,P_});}
void step(Lev&C,Lev&N,int L){ for(int i=0;i<(int)C.v.size();i++){const St S=C.v[i].s;const Bs b=C.v[i].b; if(!b.any())continue;
  for(int p=S.l-W;p<=S.l+W;p++){int y=p+L;if(p<1||y>M||abs(y-S.r)>W)continue; P_=p; St s=S;En*a=fe(s,p),*z=fe(s,y);bool fa=filled(s,p),fz=filled(s,y);if((fa&&!a)||(fz&&!z))continue;
   if(a&&z){if(a->l!=z->l||a->q==y)continue;int pa=a->q,pz=z->q,l=a->l;if(pa==TT&&pz==TT)continue; if(pa>=V&&pz>=V){rm(s,p);rm(s,y);if(any(s,l))continue;s.done|=1<<l;}
     else{rm(s,p);rm(s,y);if(pa<V)setq(s,pa,pz);if(pz<V)setq(s,pz,pa);}emit(N,s,i,b,0);continue;}
   if(a||z){En x=a?*a:*z;int nw=a?y:p;rm(s,x.p);put(s,nw);int da=x.l==0;
     {St u=s;if(x.q<V)setq(u,x.q,nw);ins(u,{(short)nw,x.l,x.q});emit(N,u,i,b,da);}
     if(x.q!=TT&&!hasT(s,x.l)){St u=s;if(x.q==V){if(any(u,x.l))continue;u.done|=1<<x.l;}else setq(u,x.q,TT);emit(N,u,i,b,da);}continue;}
   put(s,p);put(s,y);for(int l=0;l<2;l++)if(!(s.done>>l&1)){int da=l==0?2:0;{St u=s;ins(u,{(short)p,(short)l,(short)y});ins(u,{(short)y,(short)l,(short)p});emit(N,u,i,b,da);}
     if(!hasT(s,l)){St u=s;ins(u,{(short)p,(short)l,(short)TT});emit(N,u,i,b,da);u=s;ins(u,{(short)y,(short)l,(short)TT});emit(N,u,i,b,da);}}
  }}}
Bs run(int q,int a){ int c=M-t,d=q-t; vector<Lev> lv(M+1); St s;s.l=1;s.r=M;s.done=0;s.f={(short)min(c,d),(short)max(c,d)};s.e={{(short)c,0,V},{(short)d,1,V}};sort(s.e.begin(),s.e.end());
 // no expiry test at the start: c and d may lie deep inside
 Bs one;one[1]=1; emit(lv[M-1],s,-1,one,0); if(lv[M-1].v.empty())return Bs(); lv[M-1].v[0].b=one;
 for(int L=M-1;L>=1;L--){ if(L==q)lv[L-1]=lv[L],[&]{for(size_t i=0;i<lv[L-1].v.size();i++)lv[L-1].v[i].pre={{(int)i,0,0}};}(); else step(lv[L],lv[L-1],L); if(a<0){lv[L]=Lev();} peak=max(peak,lv[L-1].v.size()); if(lv[L-1].v.size()>cap){fprintf(stderr,"cap\n");return Bs();}}
 Bs res;int fi=-1;for(int i=0;i<(int)lv[0].v.size();i++)if(lv[0].v[i].s.done==3){res|=lv[0].v[i].b;if(a>0&&lv[0].v[i].b[a])fi=i;}
 if(a>0&&fi>=0){ printf("ARCS %d %d %d %d",M,t,q,a); int i=fi,x=a;for(int L=1;L<=M-1;L++){auto&n=lv[L-1].v[i];
   for(auto&p:n.pre)if(x-p.second>=0&&lv[L].v[p.first].b[x-p.second]){printf(" %d:%d",L,p.p);i=p.first;x-=p.second;break;}}puts("");}
 return res;}
int main(int n,char**v){if(getenv("EM"))EMAX=atoi(getenv("EM"));M=atoi(v[1]);W=atoi(v[2]);int t0=atoi(v[3]),t1=t0;if(t0<0)t0=0,t1=M-2;int q0=n>4?atoi(v[4]):0;int a=n>5?atoi(v[5]):-1;
 for(t=t0;t<=t1;t++){Bs R;int qs=0;for(int q=t+1;q<M;q++){if(q0&&q!=q0)continue;R|=run(q,a);qs++;Bs X=R;for(int i=1;i<M;i++)X[i]=R[i]||R[M-i];int c=0;for(int i=2;i<=M-2;i++)c+=X[i];if(c==M-3)break;}
  for(int i=1;i<M;i++)if(R[M-i])R[i]=1;string s;for(int i=2;i<=M/2;i++)s+=R[i]?'#':'.';printf("M %d t %3d q tried %3d peak %zu a=2..: %s\n",M,t,qs,peak,s.c_str());fflush(stdout);}
}
