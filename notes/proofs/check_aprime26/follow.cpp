// Follows sections 4 and 5 of aprime26_25dec.md literally: which cut, which d; tests every size, kind, inequality and parity.
// follow few LO HI | rnd N LO HI SEED | ends LO HI | mid LO HI (one inner pattern of at most 5 letters at every place) | midbuild LO HI | build N LO HI SEED (carry it out down to pieces below 85 nodes, search those, join, test the whole)
#include "base.h"
#include <map>
#include <functional>
#include <random>
static bool leafed(const string&s){ return s.find('0')==string::npos; }
static bool C(const string&w){ return leafed(w); }
static bool Z(const string&w){ return w[0]=='0'&&w.size()>1&&leafed(w.substr(1)); }
static bool E_(const string&w){ int L=w.size(); return L>=3&&w[L-1]=='1'&&w[L-2]=='0'&&leafed(w.substr(0,L-2)); }
static int theta(const string&w){ return mu(nodes(w))-((C(w)||Z(w))?1:0); }
static int sideOfLast(const string&w){ Tree t(w); return t.sz[(w.size()-1)&1]; }
static bool inI(const string&w,int p,int q){ // the demand belongs to I(n)
  if(nodes(w)<27||q>=sideOfLast(w)) return false; bool k= (p<=1&&q>=mu(nodes(w))) || (C(w)&&p<=2&&q>=mu(nodes(w))-1) || (Z(w)&&p<=1&&q>=mu(nodes(w))-1) || (E_(w)&&p==2&&q>=mu(nodes(w))); return k&&allowed(w,p,q); }
static bool T1(const string&x,int p){ int L=x.size(); return p==1&&L>1&&x[L-1]=='0'&&leafed(x.substr(0,L-1)); }
static bool T2(const string&y,int t){ return Z(y)&&(t&1); }
static bool T3(const string&x,int p,const string&y,int t){ int L=y.size(); if(!(t==0&&L>2&&y.substr(L-2)=="00"&&leafed(y.substr(0,L-2)))) return false;
  return C(x)||Z(x)||(p==0&&x.size()>2&&x.substr(0,2)=="00"&&leafed(x.substr(2))); }
#define NEED(e) do{ if(!(e)){ printf("FAIL %s | %s p=%d q=%d n=%d branch %s\n",#e,w.c_str(),p,q,nodes(w),tag.c_str()); exit(1);} }while(0)
struct Cut{ int k; vector<int> ds; string tag; };
static int cnt(const string&w,int k,int s){ int a=0; for(int i=0;i<k;i++) a+= (i&1)==s?1:(w[i]=='1'); return a; }
static Cut cut(const string&w,int p,int q){ string tag="start"; int L=w.size(),n=nodes(w),g=(L-1)&1; NEED(n>=85); NEED(inI(w,p,q)); int G=cnt(w,L,g); int k=0;
  for(int i=1;i<=L;i++) if(((i-1)&1)==g&&cnt(w,i,g)<=q) k=i; NEED(k>=1&&k<L); int c=q-cnt(w,k,g); NEED(c==0||c==1); if(c==1) NEED(w[k]=='1');
  auto x=[&]{return w.substr(0,k);}; auto y=[&]{return w.substr(k);}; auto P=[&]{return cnt(w,k,(k-1)&1);}; auto Q=[&]{return cnt(w,L,k&1)-cnt(w,k,k&1);}; auto Gx=[&]{return cnt(w,k,g);};
  auto rv=[&]{ string r=y(); std::reverse(r.begin(),r.end()); return r; };
  if(nodes(y())>=29){ tag="1 main"; NEED(nodes(x())>=27); NEED(!T2(y(),c));
    if(T1(x(),p)){ if(c==1){ k++; tag="1 T1 later"; NEED(q-Gx()==0); } else { k--; tag="1 T1 earlier"; NEED(q-Gx()==1); if(Z(y())){ k--; tag="1 F"; NEED(q-Gx()==2); NEED(E_(rv())); NEED(C(x())); } } }
    else if(T3(x(),p,y(),c)){ k--; tag="1 T3"; NEED(q-Gx()==1); }
    NEED(nodes(x())>=27&&nodes(y())>=27); int d0=theta(rv()); Cut r{k,{},tag}; NEED(P()-theta(x())-theta(rv())>=2);
    for(int d=d0;d<=d0+1;d++){ NEED(d>=3&&d<=Q()-2&&P()-1-d>=3&&d>=3); NEED(P()-1-d>=theta(x()));
      if(allowed(x(),p,P()-1-d)&&allowed(rv(),q-Gx(),d)){ NEED(inI(x(),p,P()-1-d)&&inI(rv(),q-Gx(),d)); r.ds.push_back(d); } }
    NEED(!r.ds.empty()); return r; }
  tag="2"; int h=G-1-q; k=0; for(int i=1;i<L;i++) if(n-nodes(w.substr(0,i))>=28) k=i; tag= 2*P()>=nodes(x())?"2 k":"2 k-1"; if(2*P()<nodes(x())) k--; NEED(2*P()>=nodes(x())); NEED(nodes(y())>=28&&nodes(y())<=31);
  auto t=[&]{ return q-Gx(); }; NEED(cnt(w,L,g)-Gx()-1-h==t()); NEED(t()>=0);
  if(T1(x(),p)){ k--; tag="2 T1"; NEED(nodes(y())<=32); if(T2(y(),t())){ k--; tag="2 T1 twice"; NEED(nodes(y())<=33); } }
  else if(T2(y(),t())){ k-=2; tag="2 T2"; NEED(nodes(y())<=35); if(T1(x(),p)){ k++; tag="2 T2 then T1"; NEED(nodes(y())<=33); } }
  else if(T3(x(),p,y(),t())){ k-=2; tag="2 T3"; NEED(t()==2); NEED(nodes(y())<=34); }
  int Y=nodes(y()),X=nodes(x()); NEED(X>=50); NEED(Y>=28&&Y<=35); if(Y>=33){ string s=y(); for(int i=4;i<(int)s.size()-2;i++) NEED(s[i]=='1'); } NEED(2*P()>=X-1); NEED(P()-7>=mu(X)); NEED(Q()>=9);
  Cut r{k,{},tag}; for(int par=0;par<2;par++){ bool ok=true; for(int d=1;d<=6;d++) if(d%2==par) ok&= allowed(x(),p,P()-1-d)&&(allowed(rv(),t(),d)||(((L-k)&1)&&d==t())); 
     if(ok) for(int d=1;d<=6;d++) if(d%2==par){ NEED(inI(x(),p,P()-1-d)); r.ds.push_back(d); } }
  NEED(!r.ds.empty()); return r; }
static bool build(const string&w,int p,int q,vector<int>&pl,Search&S,int tries){ // places: steps, then leaves in order of their steps
  if(nodes(w)<85){ if(!S.find(w,p,q,tries,300)) return false; pl=S.pl; return true; }
  Cut c=cut(w,p,q); string x=w.substr(0,c.k),y=w.substr(c.k),r=y; std::reverse(r.begin(),r.end()); int g=(w.size()-1)&1; int P=cnt(w,c.k,(c.k-1)&1); int add[2]={cnt(w,c.k,0),cnt(w,c.k,1)};
  for(int d:c.ds){ vector<int> a,b; int t=q-add[g]; if((y.size()&1)&&d==t) continue; bool shrt=c.tag[0]=='2'; if(!build(r,t,d,b,S,shrt?30:tries)) continue; if(!build(x,p,P-1-d,a,S,tries)) return false;
    int Lx=x.size(),Ly=y.size(),L=w.size(); vector<int> leaf(L,-1); pl.assign(nodes(w),-1); int j=Lx; for(int i=0;i<Lx;i++){ pl[i]=a[i]; if(x[i]=='1') leaf[i]=a[j++]; }
    j=Ly; for(int i=0;i<Ly;i++){ int s=Lx+Ly-1-i; pl[s]=b[i]+add[s&1]; if(r[i]=='1') leaf[s]=b[j++]+add[!(s&1)]; } j=L; for(int i=0;i<L;i++) if(w[i]=='1') pl[j++]=leaf[i]; return true; } return false; }
int main(int c,char**v){ string m=v[1]; std::map<string,long> st; long D=0,B=0,wrong=0,nb=0; 
  auto demands=[&](const string&w,int step,int off,bool bd,Search&S,std::map<string,long>&s,long&D,long&B,long&nb,long&wr){ int n=nodes(w),G=sideOfLast(w); for(int p=0;p<3;p++) for(int q=mu(n)-1+off;q<G;q+=step) if(inI(w,p,q)){ D++; Cut r=cut(w,p,q); s[r.tag]++;
      if(bd){ vector<int> pl; if(!build(w,p,q,pl,S,60)) { nb++; continue; } B++; if(!verify(w,p,q,pl)) wr++; } } };
  vector<string> W; int lo,hi; std::mt19937 R(1); auto fill=[&](int n,double pr){ string w; int k=0; while(k<n){ bool z=(R()%1000)<pr*1000; int L=w.size(); if(k==n-1) z=true; if(z&&L>1&&w[L-1]=='0'&&w[L-2]=='0'){ if(k==n-1){ w.clear(); k=0; continue; } z=false; } w+= z?'0':'1'; k+=z?1:2; } return w; };
  int step=1; bool bd=false; 
  if(m=="few"){ lo=atoi(v[2]); hi=atoi(v[3]); for(int n=lo;n<=hi;n++) for(int z=n%2;z<=3;z+=2){ int L=(n+z)/2; if(z==0) W.push_back(string(L,'1')); for(int a=0;z&&a<L;a++){ string w(L,'1'); w[a]='0'; if(z==1){ W.push_back(w); continue; } for(int b=a+1;b<L;b++){ w[b]='0'; if(z==2) W.push_back(w); else for(int e=b+1;e<L;e++) if((a<3||a>L-4)+(b<3||b>L-4)+(e<3||e>L-4)>=2&&!(e==a+2)){ w[e]='0'; W.push_back(w); w[e]='1'; } w[b]='1'; } } } }
  else if(m=="ends"){ lo=atoi(v[2]); hi=atoi(v[3]); vector<string> e; for(int l=0;l<=5;l++) for(int i=0;i<(1<<l);i++){ string s; for(int j=0;j<l;j++) s+=(i>>j&1)?'1':'0'; if(s.find("000")==string::npos) e.push_back(s); }
    for(int n=lo;n<=hi;n++) for(auto&a:e) for(auto&b:e){ int r=n-nodes(a)-nodes(b); if(r%2) continue; string w=a+string(r/2,'1')+b; W.push_back(w); } std::sort(W.begin(),W.end()); W.erase(std::unique(W.begin(),W.end()),W.end()); }
  else if(m=="mid"||m=="midbuild"){ lo=atoi(v[2]); hi=atoi(v[3]); bd=m=="midbuild"; if(bd) step=5; vector<string> e; for(int l=1;l<=5;l++) for(int i=0;i<(1<<l);i++){ string s; for(int j=0;j<l;j++) s+=(i>>j&1)?'1':'0'; if(s[0]=='0'&&s[l-1]=='0'&&s.find("000")==string::npos) e.push_back(s); }
    for(int n=lo;n<=hi;n++) for(string a:{"","0","00"}) for(string b:{"","0","00","01"}) for(auto&s:e){ int r=n-nodes(a)-nodes(b)-nodes(s); if(r%2) continue; for(int i=1;i<r/2;i++) if(!bd||i%4==n%4||i>r/2-18) W.push_back(a+string(i,'1')+s+string(r/2-i,'1')+b); } }
  else { int N=atoi(v[2]); lo=atoi(v[3]); hi=atoi(v[4]); R.seed(atoi(v[5])); step=m=="build"?17:7; bd=m=="build"; double pr[]={0.05,0.2,0.4,0.6}; for(int i=0;i<N;i++) W.push_back(fill(lo+R()%(hi-lo+1),pr[i%4])); 
    if(bd) for(int n=85;n<=100;n++) for(string a:{"","0","00"}) for(string b:{"","0","00","01","101"}) for(string mid:{"","0"}) { int r=n-nodes(a)-nodes(b)-nodes(mid); if(r<0||r%2) continue; for(int i: {14,15,18,19,20,24,30,31}) if(i<r/2) W.push_back(a+string(i,'1')+mid+string(r/2-i,'1')+b); } }
  #pragma omp parallel
  { Search S; std::map<string,long> s; long d=0,b=0,nn=0,wr=0;
    #pragma omp for schedule(dynamic)
    for(size_t i=0;i<W.size();i++) if(W[i].find("000")==string::npos){ S.rng+=i*977+1; demands(W[i],step,step>1?i%step:0,bd,S,s,d,b,nn,wr); }
    #pragma omp critical
    { D+=d; B+=b; nb+=nn; wrong+=wr; for(auto&e:s) st[e.first]+=e.second; } }
  printf("%s %d..%d: %zu words, %ld demands, 0 failures",m.c_str(),lo,hi,W.size(),D); if(bd) printf("; built and tested %ld, wrong %ld, not built %ld",B,wrong,nb); printf("\n"); for(auto&e:st) printf("   %-14s %ld\n",e.first.c_str(),e.second); }
