// dclass.cpp: step 3. Objects = lines of trees (dots on slots 0..m-1) whose edge lengths are 1..m-1 except that
// at most DMAX values are missing (each missing value is matched by a doubled one): DMAX=0 graceful, 1 = one defect.
// Optional W: for one-defect objects require missing - doubled in [1, W] (a band of W rows shifted down one).
// Step = insert one new leaf at any gap, joined to any old dot; allowed if the result is in the class.
// R = closure from the 2-dot line. Reports per size m:
//   H1  trees with a graceful line in R
//   H2  pairs (T, vertex orbit v), T on m dots: some X in R(T) has an insert on v landing in the class
//   H2g same with the result graceful
// usage: ./dclass MMAX DMAX [W]
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 K;
int MM, DMAX, W;
static inline K pack(vector<pair<int,int>>&E){ sort(E.begin(),E.end()); K k=0; for(auto&e:E){k=(k<<8)|(unsigned)(e.first*16+e.second);} return k;}
static inline void unpack(K k,int m,vector<pair<int,int>>&E){E.resize(m-1); for(int i=m-2;i>=0;i--){unsigned b=(unsigned)(k&255); E[i]={b>>4,b&15}; k>>=8;}}
// class test on edges with m dots; returns -1 if not in class, else number of missing values
int cls(const vector<pair<int,int>>&E,int m){ int cnt[18]={0}; for(auto&e:E){int l=e.second-e.first; if(l>=m) return -1; cnt[l]++;}
  int miss=0,mv=0,dv=0; for(int l=1;l<m;l++){ if(!cnt[l]){miss++;mv=l;} if(cnt[l]>1) dv=l; }
  if(miss>DMAX) return -1; if(miss==1 && W>0){ int w=mv-dv; if(w<1||w>W) return -1; } return miss;}
string enc(int r,int p,const vector<vector<int>>&A){vector<string> c; for(int y:A[r]) if(y!=p) c.push_back(enc(y,r,A)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")";}
string canon(const vector<vector<int>>&A){ int m=A.size(); vector<int> deg(m); vector<int> cur; vector<char> gone(m,0);
  for(int i=0;i<m;i++){deg[i]=A[i].size(); if(deg[i]<=1) cur.push_back(i);} int rem=m;
  while(rem>2){ vector<int> nx; for(int x:cur){gone[x]=1;rem--; for(int y:A[x]) if(!gone[y]&&--deg[y]==1) nx.push_back(y);} cur=nx; }
  string best; for(int c=0;c<m;c++) if(!gone[c]){string s=enc(c,-1,A); if(best.empty()||s<best) best=s;} return best;}
int main(int argc,char**argv){
  MM=atoi(argv[1]); DMAX=atoi(argv[2]); W=argc>3?atoi(argv[3]):0;
  vector<K> cur; { vector<pair<int,int>> E={{0,1}}; cur.push_back(pack(E)); }
  for(int m=2;m<=MM;m++){
    // tree bookkeeping for objects at size m
    map<string,int> tmap; vector<char> hasG; map<string,int> orb; // orbit key = tree canon + "|" + rooted enc
    set<string> orbAll, orbH2, orbH2g; vector<K> nxt; long ng=0, xv=0, xvbad=0, xvbadG=0, Xbad=0; string exbad, exG;
    vector<pair<int,int>> E,F;
    for(K k:cur){
      unpack(k,m,E); vector<vector<int>> A(m); for(auto&e:E){A[e.first].push_back(e.second);A[e.second].push_back(e.first);}
      string tc=canon(A); auto it=tmap.find(tc); int t; if(it==tmap.end()){t=tmap.size(); tmap[tc]=t; hasG.push_back(0); for(int v=0;v<m;v++) orbAll.insert(tc+"|"+enc(v,-1,A));} else t=it->second;
      int c=cls(E,m); if(c==0){hasG[t]=1; ng++;}
      if(m==MM) continue; // H2 tested up to MM-1
      vector<char> okv(m,0), okg(m,0);
      for(int g=0;g<=m;g++) for(int p=0;p<m;p++){
        F.clear(); for(auto&e:E) F.push_back({e.first+(e.first>=g),e.second+(e.second>=g)}); int pp=p+(p>=g); F.push_back({min(g,pp),max(g,pp)});
        int cc=cls(F,m+1); if(cc<0) continue; okv[p]=1; if(cc==0) okg[p]=1; if(m+1<MM) nxt.push_back(pack(F)); }
      { bool any=false; for(int v=0;v<m;v++){ xv++; if(!okv[v]){ xvbad++; any=true; if(c==0){ xvbadG++; if(exG.empty()){ exG="edges"; for(auto&e:E) exG+=" "+to_string(e.first)+"-"+to_string(e.second); exG+=" vertex slot "+to_string(v);} } if(exbad.empty()){ exbad="edges"; for(auto&e:E) exbad+=" "+to_string(e.first)+"-"+to_string(e.second); exbad+=" vertex slot "+to_string(v);} } } Xbad+=any; }
      for(int v=0;v<m;v++){ if(!okv[v]) continue; string o=tc+"|"+enc(v,-1,A); orbH2.insert(o); if(okg[v]) orbH2g.insert(o);} 
    }
    int nG=0; for(char c:hasG) nG+=c;
    printf("m=%d objects=%zu graceful=%ld trees_in_R=%zu trees_with_graceful_in_R=%d",m,cur.size(),ng,tmap.size(),nG);
    if(m<MM){ printf(" | (T,v) orbits=%zu H2=%zu H2g=%zu",orbAll.size(),orbH2.size(),orbH2g.size());
      printf("\n   H3 (every object, every vertex): (X,v) pairs %ld, with no insert on v staying in class %ld (X graceful: %ld), objects with a blocked vertex %ld; first: %s; first graceful: %s",xv,xvbad,xvbadG,Xbad,exbad.c_str(),exG.c_str());
      int shown=0; for(auto&o:orbAll) if(!orbH2.count(o)&&shown<2){printf("\n   H2 fails: %s",o.c_str());shown++;}
      shown=0; for(auto&o:orbAll) if(!orbH2g.count(o)&&shown<2){printf("\n   H2g fails: %s",o.c_str());shown++;} }
    printf("\n"); fflush(stdout);
    sort(nxt.begin(),nxt.end()); nxt.erase(unique(nxt.begin(),nxt.end()),nxt.end()); cur.swap(nxt);
  }
}
