// closure.cpp N : for every true request (root r on place t, u at the outer end) on N nodes, does some move give it from
// smaller true requests that again carry at most two marked nodes, one of them at an end?  Uses out/s4..sN (exact).
// Moves: E eat a leaf at the outer end (u itself, or a leaf opposite u); I a leaf of r at the inner end;
// R cut a piece off at r; U cut a piece off at u; P cut on the way from u to r.
#include "core.h"
#include <unordered_map>
typedef unsigned long long M; unordered_map<string,M> tab; unordered_map<string,M> one;
static vector<char> comp(const Tree&T,int x,int c,int n){ // side of x after cutting x-c
  vector<char> in(n,0); vector<int> st={x}; in[x]=1; while(!st.empty()){int v=st.back();st.pop_back(); for(int w:T.ad[v]) if(!in[w]&&!(v==x&&w==c)){in[w]=1;st.push_back(w);} } return in; }
M get(const string&s){auto it=tab.find(s);return it==tab.end()?0:it->second;}
M rev(M m,int f){M r=0;for(int i=0;i<f;i++) if(m>>i&1) r|=1ull<<(f-1-i);return r;}
int main(int argc,char**argv){ int N=atoi(argv[1]); bool list=argc>2; vector<string> big; 
  tab["([])"]=1; for(int n=3;n<=N;n++){ char fn[64];sprintf(fn,"out/s%d",n); FILE*fp=fopen(fn,"r"); if(!fp){ if(n==3){ // path of 3, by hand: r end,u mid; r mid,u end; r end,u end
        tab["([()])"]=3; tab["(()[])"]=1; tab["(([]))"]=2; continue;} fprintf(stderr,"no %s\n",fn);return 1;} char nm[8192];int d,f;M b,s; while(fscanf(fp,"%8191s %d %d %llx %llx",nm,&d,&f,&b,&s)==5){ if(n==N) {big.push_back(nm);} tab[nm]=s; } fclose(fp);}
  one["()"]=1; auto slots=[&](const Tree&T,const vector<char>&in,int c)->M{ // slot set of c in the piece `in`
    Tree Q; vector<int> id(T.n,-1),ord={c}; id[c]=0; for(size_t i=0;i<ord.size();i++) for(int w:T.ad[ord[i]]) if(in[w]&&id[w]<0){id[w]=ord.size();ord.push_back(w);} if(ord.size()==1) return 1;
    Q.n=ord.size();Q.ad.resize(Q.n);Q.side.assign(Q.n,0); for(int i=0;i<Q.n;i++)for(int w:T.ad[ord[i]]) if(in[w]) Q.ad[i].push_back(id[w]);
    string k=Q.code(0,-1,-1); auto it=one.find(k); if(it!=one.end()) return it->second; M m=0; for(int u=1;u<Q.n;u++) m|=get(Q.code(0,-1,u)); return one[k]=m; };
  auto two=[&](const Tree&T,const vector<char>&in,int r,int u)->M{ // places of r with u at the outer end, in the piece
    if(r==u) return slots(T,in,r)&1; Tree Q; vector<int> id(T.n,-1),ord={r}; id[r]=0; for(size_t i=0;i<ord.size();i++) for(int w:T.ad[ord[i]]) if(in[w]&&id[w]<0){id[w]=ord.size();ord.push_back(w);} Q.n=ord.size();Q.ad.resize(Q.n); for(int i=0;i<Q.n;i++)for(int w:T.ad[ord[i]]) if(in[w]) Q.ad[i].push_back(id[w]); return get(Q.code(0,-1,id[u])); };
  map<string,pair<long long,long long>> C; long long mv[5]={0},onlyn=0; for(auto&nm:big){ int u=-1; Tree T=Tree::parse(nm,&u); if(T.ad[0].size()>2) continue; int n=T.n; M s=tab[nm]; int f=T.f(0); vector<char> all(n,1); M E=0,I=0,R=0,U=0,P=0;
    for(int w:T.ad[u]){ for(int e:{u,w}) if(T.ad[e].size()==1){ int o=e==u?w:u; vector<char> in=all; in[e]=0; if(e==0){ if(slots(T,in,o)&1) E|=1; continue;} M m=two(T,in,0,o); if(T.side[e]==T.side[0]) m<<=1; E|=m; } }
    for(int w:T.ad[0]) if(w!=u&&T.ad[w].size()==1){ vector<char> in=all; in[w]=0; if(two(T,in,0,u)>>(f-1)&1) I|=1ull<<(f-1); }
    for(int x=0;x<n;x++) for(int c:T.ad[x]){ vector<char> X=comp(T,x,c,n); if(!X[u]) continue; vector<char> K(n); int xs[2]={0,0}; for(int v=0;v<n;v++){K[v]=!X[v]; if(X[v]) xs[T.side[v]]++;} int fx=xs[T.side[x]], fc=T.f(c)-xs[T.side[c]];
      if(X[0]){ if(x!=0&&x!=u) continue; M sc=slots(T,K,c); M a=two(T,X,0,u); if(x==0) { for(int t=0;t<fx;t++) if(a>>t&1){int q=fx-1-t; if(q<fc&&(sc>>q&1)) R|=1ull<<t;} } else { int q=fx-1; if(q<fc&&(sc>>q&1)) U|=a; } }
      else { M a=two(T,X,x,u); int off=xs[T.side[0]], f0=f-off; if(!a) continue; if(c==0){ M sc=slots(T,K,0); for(int q=0;q<f0&&q<fx;q++) if((sc>>q&1)&&(a>>(fx-1-q)&1)) P|=1ull<<(q+off); }
        else { M m=two(T,K,0,c); if(a>>(fx-1)&1) P|=m<<off; if(fc-1<fx&&(a>>(fx-fc)&1)) P|=rev(m,f0)<<off; M z=two(T,K,c,0); for(int q=0;q<fc&&q<fx;q++) if(a>>(fx-1-q)&1){ if(z>>q&1) P|=1ull<<off; if(z>>(fc-1-q)&1) P|=1ull<<(off+f0-1);} } } }
    M un=E|I|R|U|P; if(un&~s){printf("WRONG %s %llx %llx\n",nm.c_str(),un,s);return 1;}
    bool L=false; for(int w:T.ad[u]) if(T.ad[w].size()==1) L=true; string k=T.ad[u].size()==1?"leaf":L?"beside":"stalled"; auto&c=C[k]; c.first+=__builtin_popcountll(s); c.second+=__builtin_popcountll(un);
    if(k=="stalled"){ M z[5]={E,I,R,U,P}; for(int i=0;i<5;i++) mv[i]+=__builtin_popcountll(z[i]); if(list) for(int t=0;t<f;t++) if((s&~un)>>t&1) printf("MISS %s %d %d\n",nm.c_str(),f,t);} }
  printf("n=%d",N); for(auto&[k,c]:C) printf("  %s %lld/%lld=%.2f%%",k.c_str(),c.second,c.first,100.0*c.second/c.first); printf("  stalled by move E %lld I %lld R %lld U %lld P %lld\n",mv[0],mv[1],mv[2],mv[3],mv[4]); }
