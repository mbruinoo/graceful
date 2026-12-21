// walk.cpp: step 2. Walks by single leaf inserts inside a class of lines "graceful or one band", from the 2-dot line.
// Reports per size m: lines reached, graceful lines reached, trees with a graceful line reached (vs all trees on m).
// A band line on m dots: lengths 1..m-1 with D doubled, M missing.  Down band: D < M (rows D+1..M shifted down).
// MODE letters (combine):
//   default: down bands only, any width/position, a band may persist over any number of steps
//   u : allow up bands (D > M) as well          U : up bands only (no down bands)
//   i : no persistence: a band line must be repaired by the next insert (band -> band forbidden)
//   t : band must touch the top: M = m-1        b : band must touch the bottom: D = 1
//   w : band width 1: M = D+1                   e : a band may only be created by an insert at an end gap (0 or m)
//   r : a repair (band -> graceful) must put the new bracket in the top row (e = new m - 1)
//   s : a band may only be created by an insert whose parent is an old end dot (slot 0 or m-1)
//   m : a repair of a down band (D,M) must use the smallest new bracket, e = M+1 (up band (D,M): e = M)
//   o : the repairing leaf must hang on an old dot, not on the leaf that made the band (so a D move adds two leaves of the old tree)
//   n : the new bracket of a band-creating insert is the doubled length (new leaf sits at the bottom of the band)
// usage: ./walk MODE MMAX
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 K;
string MODE; bool fu,fU,fi,ft,fb,fw,fe,fr,fs,fn;
static inline K pack(vector<pair<int,int>>&E){ sort(E.begin(),E.end()); K k=0; for(auto&e:E){k=(k<<8)|(unsigned)(e.first*16+e.second);} return k;}
static inline void unpack(K k,int m,vector<pair<int,int>>&E){E.resize(m-1); for(int i=m-2;i>=0;i--){unsigned b=(unsigned)(k&255); E[i]={b>>4,b&15}; k>>=8;}}
K canonK(vector<pair<int,int>>&E,int m,int st=-1){ vector<pair<int,int>> F=E; K a=pack(E); for(auto&e:F) e={m-1-e.second,m-1-e.first}; K b=pack(F);
  if(st>=0){ a|=((K)(st+1))<<120; b|=((K)(m-1-st+1))<<120; } return min(a,b);} 
string enc(int r,int p,const vector<vector<int>>&A){vector<string> c; for(int y:A[r]) if(y!=p) c.push_back(enc(y,r,A)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")";}
string canon(const vector<vector<int>>&A){ int m=A.size(); vector<int> deg(m); vector<int> cur; vector<char> gone(m,0);
  for(int i=0;i<m;i++){deg[i]=A[i].size(); if(deg[i]<=1) cur.push_back(i);} int rem=m;
  while(rem>2){ vector<int> nx; for(int x:cur){gone[x]=1;rem--; for(int y:A[x]) if(!gone[y]&&--deg[y]==1) nx.push_back(y);} cur=nx; }
  string best; for(int c=0;c<m;c++) if(!gone[c]){string s=enc(c,-1,A); if(best.empty()||s<best) best=s;} return best;}
// class of a line on m dots given length counts: 0 graceful, 1 allowed band, -1 not allowed
int classify(int miss,int mv,int dv,int m){
  if(miss==0) return 0; if(miss>1) return -1;
  bool down = dv<mv; if(down && fU) return -1; if(!down && !(fu||fU)) return -1;
  if(ft && mv!=m-1 && down) return -1; if(ft && !down && dv!=m-1) return -1; // up band touching top: D = m-1
  if(fb && down && dv!=1) return -1; if(fb && !down && mv!=1) return -1;
  if(fw && abs(mv-dv)!=1) return -1; return 1; }
int main(int argc,char**argv){
  MODE=argv[1]; if(MODE=="-") MODE=""; int MMAX=atoi(argv[2]); if(MMAX>16){fprintf(stderr,"MMAX<=16 (slots packed in 4 bits)\n"); return 1;}
  auto has=[&](char c){return MODE.find(c)!=string::npos;}; fu=has('u');fU=has('U');fi=has('i');ft=has('t');fb=has('b');fw=has('w');fe=has('e');fr=has('r');fs=has('s');fn=has('n'); bool fm=has('m'); bool fo=has('o');
  const long NT[]={0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320,48629,123867,317955};
  vector<K> cur; { vector<pair<int,int>> E={{0,1}}; cur.push_back(pack(E)); }
  vector<pair<int,int>> E,F; vector<int> cnt(40);
  for(int m=2;m<=MMAX;m++){
    // trees with a graceful line
    set<string> trees; long ng=0, nb=0;
    vector<K> nxt;
    for(K k:cur){
      int lastSlot = (int)(unsigned)(k>>120) - 1; k &= ((((K)1)<<120)-1);
      unpack(k,m,E);
      // own class
      fill(cnt.begin(),cnt.end(),0); for(auto&e:E) cnt[e.second-e.first]++;
      int miss=0; for(int l=1;l<m;l++) if(!cnt[l]) miss++;
      bool isband = miss>0; int oldM=-1, oldD=-1; for(int l=1;l<m;l++){ if(!cnt[l]) oldM=l; if(cnt[l]>1) oldD=l; }
      if(!isband){ ng++; vector<vector<int>> A(m); for(auto&e:E){A[e.first].push_back(e.second);A[e.second].push_back(e.first);} trees.insert(canon(A)); }
      else nb++;
      if(m==MMAX) continue;
      for(int g=0; g<=m; g++){
        fill(cnt.begin(),cnt.begin()+m+3,0); for(auto&e:E){ int a=e.first+(e.first>=g), b=e.second+(e.second>=g); cnt[b-a]++; }
        // new line has m+1 dots, lengths should be 1..m
        int miss0=0, mvs[3], dv0=-1, dup=0; for(int l=1;l<=m;l++){ if(!cnt[l]){ if(miss0<3) mvs[miss0]=l; miss0++; } if(cnt[l]>1){dup+=cnt[l]-1; dv0=l;} }
        if(miss0>2 || dup>1) continue;
        bool endg = (g==0||g==m);
        for(int p=0;p<m;p++){
          int pp=p+(p>=g); int e=abs(pp-g);
          int miss2, mv2=-1, dv2;
          if(!cnt[e]){ // e fills a hole
            if(miss0==1){ miss2=0; } else { miss2=1; mv2 = (mvs[0]==e?mvs[1]:mvs[0]); } dv2=dv0; if(dup==0 && miss2==1) continue; }
          else { if(dup) continue; miss2=miss0; if(miss2!=1) continue; mv2=mvs[0]; dv2=e; }
          int c2=classify(miss2,mv2,dv2,m+1); if(c2<0) continue;
          if(isband && fo && p==lastSlot) continue;
          if(c2==1){ // band result
            if(isband && fi) continue;
            if(!isband && fe && !endg) continue;
            if(!isband && fs && !(p==0||p==m-1)) continue;
            if(!isband && fn && dv2!=e) continue;
          } else { if(isband && fr && e!=m) continue; if(isband && fm && e!=(oldD<oldM? oldM+1 : oldM)) continue; }
          F.clear(); for(auto&ed:E) F.push_back({ed.first+(ed.first>=g),ed.second+(ed.second>=g)}); F.push_back({min(g,pp),max(g,pp)});
          nxt.push_back(canonK(F,m+1, (fo && c2==1)? g : -1));
        }
      }
    }
    if(getenv("DUMP") && atoi(getenv("DUMP"))==m){ FILE*f=fopen(getenv("DUMPF"),"w"); for(auto&t:trees) fprintf(f,"%s\n",t.c_str()); fclose(f); }
    printf("mode %s m=%d lines(up to mirror) %zu graceful %ld band %ld trees_with_graceful %zu of %ld%s\n", MODE.empty()?"-":MODE.c_str(), m, cur.size(), ng, nb, trees.size(), NT[m], (long)trees.size()==NT[m]?"":"  <-- missing"); fflush(stdout);
    sort(nxt.begin(),nxt.end()); nxt.erase(unique(nxt.begin(),nxt.end()),nxt.end()); cur.swap(nxt);
  }
}
