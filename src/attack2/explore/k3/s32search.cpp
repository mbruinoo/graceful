// All growth placements of S(3,2,M): centre - mid - hub, hub carries M leaves.
// Vertices: 0 = centre, 1..3 = mids, 4..6 = hubs (hub of mid i is i+3), leaves are anonymous (counted per hub).
// Labels 0..m, m = 3M+6. Longest edge first; each new edge has exactly one placed endpoint
// and the new endpoint is a tree-neighbour of the placed one.
// Counted up to tree automorphisms (stems permuted, leaves of a hub permuted).
// Mirror x -> m-x is NOT factored out (both counted); see output.
// Usage: ./s32search M [print]   print: 1 = print every solution
#include <bits/stdc++.h>
using namespace std;
int M, m, PRINT;
int lab[7];             // label of named vertex, -1 if unplaced
int nleaf[3];           // leaves placed per hub
vector<int> leaflab[3];
int owner[64];          // label -> code: -1 free; 0..6 named; 10+h leaf of hub h
long long cnt = 0;
map<string,long long> openings;
bool stemEmpty(int i){ return lab[1+i]<0 && lab[4+i]<0 && nleaf[i]==0; }
string fmt(){
  // canonical description: centre, then stems sorted by mid label
  vector<array<int,2>> st; for(int i=0;i<3;i++) st.push_back({lab[1+i],i});
  sort(st.begin(),st.end());
  ostringstream o; o<<"c="<<lab[0];
  for(auto&s:st){ int i=s[1]; vector<int> L=leaflab[i]; sort(L.begin(),L.end());
    o<<" | mid "<<lab[1+i]<<" hub "<<lab[4+i]<<" leaves"; for(int x:L) o<<" "<<x; }
  return o.str();
}
string vname(int code){ if(code==0) return "centre"; if(code<=3) return "mid"; if(code<=6) return "hub"; return "leaf"; }
string openDesc;
void place(int code,int x){ owner[x]=code; if(code<10) lab[code]=x; else {nleaf[code-10]++; leaflab[code-10].push_back(x);} }
void unplace(int code,int x){ owner[x]=-1; if(code<10) lab[code]=-1; else {nleaf[code-10]--; leaflab[code-10].pop_back();} }
// candidate new neighbours of placed vertex code
void cands(int code, vector<int>& out){
  out.clear();
  if(code==0){ // mids; among empty stems only lowest
    bool seenEmpty=false;
    for(int i=0;i<3;i++) if(lab[1+i]<0){ if(stemEmpty(i)){ if(seenEmpty) continue; seenEmpty=true;} out.push_back(1+i);} }
  else if(code<=3){ int i=code-1; if(lab[0]<0) out.push_back(0); if(lab[4+i]<0) out.push_back(4+i); }
  else if(code<=6){ int i=code-4; if(lab[1+i]<0) out.push_back(1+i); if(nleaf[i]<M) out.push_back(10+i); }
  else { int h=code-10; if(lab[4+h]<0) out.push_back(4+h); }
}
void rec(int L){
  if(L==0){ cnt++; openings[openDesc]++; if(PRINT) printf("%s\n",fmt().c_str()); return; }
  vector<int> cs;
  for(int a=0;a<=m;a++){ if(owner[a]<0) continue;
    for(int s=-1;s<=1;s+=2){ int b=a+s*L; if(b<0||b>m||owner[b]>=0) continue;
      cands(owner[a],cs);
      for(int c:cs){ place(c,b); rec(L-1); unplace(c,b);} } }
}
int main(int argc,char**argv){
  M=atoi(argv[1]); PRINT=argc>2?atoi(argv[2]):0; m=3*M+6;
  memset(lab,-1,sizeof lab); memset(owner,-1,sizeof owner);
  // openings: ordered edge types (x at 0, y at m), stem 0 used
  vector<pair<int,int>> ed={{0,1},{1,0},{1,4},{4,1},{4,10},{10,4}};
  for(auto e:ed){ place(e.first,0); place(e.second,m);
    openDesc=vname(e.first)+"@0,"+vname(e.second)+"@m";
    rec(m-1); unplace(e.second,m); unplace(e.first,0); }
  printf("M=%d m=%d total(up to automorphism, mirror pairs both counted)=%lld\n",M,m,cnt);
  for(auto&p:openings) printf("  %s : %lld\n",p.first.c_str(),p.second);
}
