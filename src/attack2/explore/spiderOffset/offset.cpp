// OFFSET DEALS FOR SPIDERS.
// General board: allowed labels A = [lo, hi] (all initially free), "tips" (pos, rem): a leg whose current end is at
// pos and which still needs rem edges.  Hand out t = M, M-1, ..., 1 (M = sum rem = |A|); each t goes to a tip with
// rem > 0, which moves to pos +- t; the landing label must be free and in A.  Success = all numbers dealt.
// An offset-c deal of a spider T (legs L_1..L_k, M edges) is this game with A = [c+1, c+M] and k tips at 0.
// Usage:
//   offset table M            for every spider T on M edges (any number of legs >= 1), the set of c in [0,M] with an offset-c deal
//   offset one c L1 L2 ...    one instance, prints the deal
//   offset peel N             every spider with N edges, >=3 legs: does "peel longest leg in zigzag + offset deal" work?
#include <bits/stdc++.h>
using namespace std;
int lo, hi; int K; int pos_[64], rem_[64], len_[64]; bool used_[512]; long long nodes, LIMIT=2000000000LL;
vector<int> hist_t, hist_leg, hist_lab;
int rec(int t){
  if(t==0) return 1; if(++nodes>LIMIT) return -1;
  // pruning: every tip with rem>0 needs a landing; quick check that some move exists for each tip
  for(int i=0;i<K;i++){ if(!rem_[i]) continue;
    bool dup=false; for(int j=0;j<i;j++) if(rem_[j]==rem_[i]&&pos_[j]==pos_[i]&&len_[j]==len_[i]){dup=true;break;} if(dup) continue;
    for(int s=-1;s<=1;s+=2){ int x=pos_[i]+s*t; if(x<lo||x>hi||used_[x]) continue;
      int op=pos_[i]; pos_[i]=x; rem_[i]--; used_[x]=1; hist_t.push_back(t); hist_leg.push_back(i); hist_lab.push_back(x);
      int r=rec(t-1); if(r==1) return 1;
      hist_t.pop_back(); hist_leg.pop_back(); hist_lab.pop_back(); used_[x]=0; rem_[i]++; pos_[i]=op; if(r<0) return -1; } }
  return 0; }
// solve offset-c deal of spider legs
int solve_offset(const vector<int>& legs, int c){
  int M=0; K=legs.size(); for(int i=0;i<K;i++){ len_[i]=legs[i]; rem_[i]=legs[i]; pos_[i]=0; M+=legs[i]; }
  lo=c+1; hi=c+M; memset(used_,0,sizeof used_); nodes=0; hist_t.clear(); hist_leg.clear(); hist_lab.clear();
  return rec(M); }
void showdeal(const vector<int>& legs){
  int K=legs.size(); vector<vector<int>> L(K), N(K);
  for(size_t j=0;j<hist_t.size();j++){ L[hist_leg[j]].push_back(hist_lab[j]); N[hist_leg[j]].push_back(hist_t[j]); }
  for(int i=0;i<K;i++){ printf("  leg %d: numbers",legs[i]); for(int x:N[i]) printf(" %d",x); printf("  labels"); for(int x:L[i]) printf(" %d",x); printf("\n"); } }
vector<int> part; vector<vector<int>> parts;
int MINLEG=1;
void gen(int rem,int mx,int minlegs){ if(rem==0){ if((int)part.size()>=minlegs) parts.push_back(part); return; }
  for(int x=min(rem,mx);x>=MINLEG;x--){ part.push_back(x); gen(rem-x,x,minlegs); part.pop_back(); } }
int main(int argc,char**argv){
  if(getenv("ZLIMIT")) LIMIT=atoll(getenv("ZLIMIT"));
  string mode=argv[1]; if(getenv("MINLEG")) MINLEG=atoi(getenv("MINLEG"));
  if(mode=="one"){ int c=atoi(argv[2]); vector<int> legs; for(int i=3;i<argc;i++) legs.push_back(atoi(argv[i]));
    int r=solve_offset(legs,c); printf("%s\n", r==1?"found":r==0?"none":"unresolved"); if(r==1) showdeal(legs); return 0; }
  if(mode=="table"){ int M=atoi(argv[2]); parts.clear(); gen(M,M,1);
    for(auto& p:parts){ printf("T="); for(size_t i=0;i<p.size();i++) printf("%s%d",i?",":"",p[i]); printf(" :");
      for(int c=0;c<=M;c++){ int r=solve_offset(p,c); printf("%c", r==1?'+':r==0?'.':'?'); } printf("\n"); fflush(stdout);} return 0; }

  if(mode=="zz"){ // for every spider on N edges with >= minlegs legs, longest leg (or each distinct leg if ALL): feasible r pattern
    int N=atoi(argv[2]); int minlegs=argc>3?atoi(argv[3]):3; bool ALLL=getenv("ALL")!=0; parts.clear(); gen(N,N,minlegs);
    for(auto& p:parts){ printf("S="); for(size_t i=0;i<p.size();i++) printf("%s%d",i?",":"",p[i]); printf(" :");
      for(size_t li=0; li<p.size(); li++){ if(li>0 && (!ALLL || p[li]==p[li-1])) continue; int Ll=p[li];
        printf(" [%d]",Ll);
        for(int r=0;r<=Ll;r++){
          K=p.size(); int M=N; for(int i=0;i<K;i++){ len_[i]=p[i]; rem_[i]=p[i]; pos_[i]=0; }
          len_[li]=1000; // distinguish the peeled leg
          lo=1; hi=N; memset(used_,0,sizeof used_); nodes=0; hist_t.clear(); hist_leg.clear(); hist_lab.clear();
          int a=1,b=N; int t=N; int cur=0; bool ok=true;
          for(int j=0;j<r;j++){ int x = (j%2==0)? cur+t : cur-t; if(x<1||x>N||used_[x]){ok=false;break;} used_[x]=1; cur=x; t--; }
          int res; if(!ok) res=0; else { pos_[li]=cur; rem_[li]=Ll-r; res=rec(t); }
          printf("%c", res==1?'+':res==0?'.':'?'); } }
      printf("\n"); fflush(stdout);} return 0; }

  if(mode=="G"){ // G(c,T,side,d): interval [c+1,c+M], M=|T|+d, legs T from 0, live tip with rem d at c (side L) or c+M+1 (side R)
    // usage: offset G t DMAX CMAX  -> for every T on t edges (>=1 leg), for side L,R: rows c=0..CMAX, columns d=0..DMAX
    int t=atoi(argv[2]); int DMAX=atoi(argv[3]); int CMAX=atoi(argv[4]); parts.clear(); gen(t,t,1);
    for(auto& p:parts){ printf("T="); for(size_t i=0;i<p.size();i++) printf("%s%d",i?",":"",p[i]); printf("\n");
      for(int side=0;side<2;side++) for(int c=0;c<=CMAX;c++){ printf("  %c c=%2d d=0..: ", side?'R':'L', c);
        for(int d=0; d<=DMAX; d++){
          K=p.size(); int M=t+d; for(int i=0;i<K;i++){ len_[i]=p[i]; rem_[i]=p[i]; pos_[i]=0; }
          if(d>0){ len_[K]=1000; rem_[K]=d; pos_[K]= side? c+M+1 : c; K++; }
          lo=c+1; hi=c+M; memset(used_,0,sizeof used_); nodes=0; hist_t.clear(); hist_leg.clear(); hist_lab.clear();
          int res=rec(M); printf("%c", res==1?'+':res==0?'.':'?'); }
        printf("\n"); } fflush(stdout);} return 0; }

  if(mode=="zzT"){ // offset zzT LMAX t1 t2 ... : for L=1..LMAX, spider (L,T): pattern of feasible r for the leg L
    int LMAX=atoi(argv[2]); vector<int> T; for(int i=3;i<argc;i++) T.push_back(atoi(argv[i]));
    for(int L=1; L<=LMAX; L++){ vector<int> p=T; p.insert(p.begin(),L); int N=0; for(int x:p) N+=x; printf("L=%2d :",L);
        for(int r=0;r<=L;r++){
          K=p.size(); for(int i=0;i<K;i++){ len_[i]=p[i]; rem_[i]=p[i]; pos_[i]=0; }
          len_[0]=1000; lo=1; hi=N; memset(used_,0,sizeof used_); nodes=0; hist_t.clear(); hist_leg.clear(); hist_lab.clear();
          int t=N, cur=0; bool ok=true;
          for(int j=0;j<r;j++){ int x = (j%2==0)? cur+t : cur-t; if(x<1||x>N||used_[x]){ok=false;break;} used_[x]=1; cur=x; t--; }
          int res; if(!ok) res=0; else { pos_[0]=cur; rem_[0]=L-r; res=rec(t); }
          printf("%c", res==1?'+':res==0?'.':'?'); }
      printf("\n"); fflush(stdout);} return 0; }

  if(mode=="Gone"){ // offset Gone c side d t1 t2 ...  (side 0=L,1=R)
    int c=atoi(argv[2]), side=atoi(argv[3]), d=atoi(argv[4]); vector<int> p; for(int i=5;i<argc;i++) p.push_back(atoi(argv[i]));
    int t=0; for(int x:p) t+=x; K=p.size(); int M=t+d; for(int i=0;i<K;i++){ len_[i]=p[i]; rem_[i]=p[i]; pos_[i]=0; }
    if(d>0){ len_[K]=1000; rem_[K]=d; pos_[K]= side? c+M+1 : c; K++; }
    lo=c+1; hi=c+M; memset(used_,0,sizeof used_); nodes=0; hist_t.clear(); hist_leg.clear(); hist_lab.clear();
    int res=rec(M); printf("%s interval [%d,%d] live at %d\n", res==1?"found":"none", lo,hi, side? c+M+1:c);
    if(res==1){ for(size_t j=0;j<hist_t.size();j++) printf("  %d->leg%d@%d", hist_t[j], hist_leg[j], hist_lab[j]); printf("\n");
      vector<int> q=p; if(d>0) q.push_back(d); showdeal(q);} return 0; }
  return 0; }
