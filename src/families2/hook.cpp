// Hook lines (WRITEUP.md section 2): B p1 A [inner] w on N = L+3+a0+b0 dots, slots 0..T, T = N-1.
// B-w, p1-w, A-w are the three longest brackets; the inner part (slots 3..T-1) holds p2..pL, a0 x's, b0 y's and must
// use the lengths 1..T-3 once each (x on slot s has length s-2, y on slot s has length s, p1 sits on slot 1).
// Every such line has an A-port (gap T) and a B-port (gap N) that are compatible, so it is a two-port base.
// usage: ./hook L a0 b0 [maxprint]   prints the count of inner fillings and the first few lines
#include <bits/stdc++.h>
using namespace std;
int L,a0,b0,N,T,K; set<int> xs; long cnt=0; int maxp; vector<int> slotOf; vector<char> usedS, usedL;
void report(){ cnt++; if(cnt>maxp) return;
  // fill leaves: remaining inner slots must give remaining lengths
  vector<string> line(N,"?"); line[0]="B"; line[1]="p1"; line[2]="A"; line[T]="w";
  for(int i=2;i<=L;i++) line[slotOf[i]]="p"+to_string(i);
  for(int s=3;s<T;s++) if(line[s]=="?") line[s] = xs.count(s)? "x": "y";
  for(auto&v:line) printf("%s ",v.c_str()); printf("\n"); }
bool leavesOK(){ // remaining slots: assign x (len s-2) or y (len s), counts a0,b0, lengths = remaining
  vector<int> rs; for(int s=3;s<T;s++) if(!usedS[s]) rs.push_back(s);
  vector<int> rl; for(int l=1;l<=T-3;l++) if(!usedL[l]) rl.push_back(l);
  if(rs.size()!=rl.size()) return false;
  // brute force over subsets for small a0+b0
  int r=rs.size(); for(int mask=0;mask<(1<<r);mask++){ if(__builtin_popcount(mask)!=a0) continue; vector<int> ls;
    for(int i=0;i<r;i++) ls.push_back((mask>>i&1)? rs[i]-2: rs[i]); sort(ls.begin(),ls.end()); if(ls==rl){
      // mark for printing: temporarily mark x lengths used
      xs.clear(); for(int i=0;i<r;i++) if(mask>>i&1) xs.insert(rs[i]);
      report(); } }
  return false; }
void dfs(int i){ // place p_i given p_{i-1}
  if(i>L){ leavesOK(); return; }
  int prev=slotOf[i-1];
  for(int l=1;l<=T-3;l++) if(!usedL[l]) for(int dir=-1;dir<=1;dir+=2){ int s=prev+dir*l; if(s<3||s>T-1||usedS[s]) continue;
    usedL[l]=1; usedS[s]=1; slotOf[i]=s; dfs(i+1); usedL[l]=0; usedS[s]=0; } }
int main(int argc,char**argv){ L=atoi(argv[1]); a0=atoi(argv[2]); b0=atoi(argv[3]); maxp=argc>4?atoi(argv[4]):3;
  N=L+3+a0+b0; T=N-1; slotOf.assign(L+1,0); slotOf[1]=1; usedS.assign(N+1,0); usedL.assign(N+1,0);
  dfs(2); fprintf(stderr,"L=%d a0=%d b0=%d: %ld hook lines\n",L,a0,b0,cnt); }
