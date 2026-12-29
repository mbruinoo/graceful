// ../small/grow.cpp for all 15 letters.
// Grow a small table out of the big one: for each word, a chain (reader B's joins, proof file
// notes/proofs/lobster_deg4_one_file_B.md section 4-5) that uses as few rows not yet chosen as possible.
// Usage: grow big.txt chosen.txt [-w words.txt] [-r N minnodes maxnodes seed] [-a alpha] [-p beta] [-P preferred.txt]... [-E (only indep.cpp's joins: no bare shared node, no cap row turned round)]
// chosen.txt is read (if present) and rewritten.  words.txt: one word (ending in e) per line.
#include <bits/stdc++.h>
using namespace std;
static const char LET[16]="edabc0123456789"; static const int WT[15]={1,2,3,4,5,3,4,5,6,5,6,7,7,8,9};
static int lid(char c){ const char*p=strchr(LET,c); return p&&c?p-LET:-1; }
static int MERGE[15][15]; static bool SUB[15][15];                       // SUB[m][l]: m + something = l
static void mk(){ const vector<int> B[15]={{},{0},{1},{2},{3},{0,0},{0,1},{0,2},{0,3},{1,1},{1,2},{1,3},{2,2},{2,3},{3,3}};
  for(int i=0;i<15;i++) for(int j=0;j<15;j++){ auto v=B[i]; v.insert(v.end(),B[j].begin(),B[j].end()); sort(v.begin(),v.end()); MERGE[i][j]=-1;
    for(int k=0;k<15;k++) if(B[k]==v) MERGE[i][j]=k; if(MERGE[i][j]>=0) SUB[i][MERGE[i][j]]=true; } }
struct Tn{ int ch[15]; int head=-1; Tn(){ memset(ch,-1,sizeof ch);} };
static vector<Tn> T; struct En{ int row, q, next; }; static vector<En> E;
static void ins(int t,const string&w,int q,int row){ for(char c:w){ int l=lid(c); if(T[t].ch[l]<0){ T[t].ch[l]=T.size(); T.emplace_back(); } t=T[t].ch[l]; } E.push_back({row,q,T[t].head}); T[t].head=E.size()-1; }
static vector<string> line; static vector<char> chosen; static vector<float> cost; static vector<uint8_t> rlen;
struct Bk{ int pi=-1; short pk=-1; int row=-1; };                     // pk: 0..31 done place, 32..39 partial letter
int main(int argc,char**argv){
  mk(); double alpha=0.05,beta=0; vector<string> pf; bool noe=false; string wf; long nr=0; int mn=28,mx=40; unsigned seed=1;
  for(int i=3;i<argc;i++){ string a=argv[i]; if(a=="-w") wf=argv[++i]; else if(a=="-a") alpha=atof(argv[++i]); else if(a=="-p") beta=atof(argv[++i]); else if(a=="-P") pf.push_back(argv[++i]); else if(a=="-E") noe=true;
    else if(a=="-r"){ nr=atol(argv[++i]); mn=atoi(argv[++i]); mx=atoi(argv[++i]); seed=atoi(argv[++i]); } }
  if(noe) for(int i=0;i<15;i++) MERGE[0][i]=MERGE[i][0]=-1;
  int root[34]; for(int p=0;p<33;p++){ root[p]=T.size(); T.emplace_back(); }        // 32 = cap
  unordered_map<string,int> key;
  { ifstream f(argv[1]); string s; while(getline(f,s)){ istringstream in(s); string k,a,w; int q,flag,x; in>>k>>a>>w>>q>>flag>>x; int r=line.size(); line.push_back(s); rlen.push_back(w.size());
      key[k+" "+a+" "+w+" "+to_string(q)]=r; string rv(w.rbegin(),w.rend());
      if(k=="B"){ int p=stoi(a); if(p<32&&q<32){ ins(root[p],w,q,r); ins(root[q],rv,p,r); } } else { if(q<32) ins(root[32],w,q,r); if(!noe && q<32 && x<32) ins(root[q],rv+'e',x,r); } } }
  size_t R=line.size(); chosen.assign(R,0); cost.resize(R);
  mt19937 rng(seed); uniform_real_distribution<float> U(0,0.02);
  for(size_t r=0;r<R;r++) cost[r]=1+alpha*rlen[r]+U(rng);
  for(auto&p:pf){ ifstream f(p); string s; while(getline(f,s)){ istringstream in(s); string k,a,w,q; in>>k>>a>>w>>q; auto it=key.find(k+" "+a+" "+w+" "+q); if(it!=key.end()) cost[it->second]-=0.6/pf.size(); } }
  long n0=0; { ifstream f(argv[2]); string s; while(getline(f,s)){ istringstream in(s); string k,a,w,q; in>>k>>a>>w>>q; auto it=key.find(k+" "+a+" "+w+" "+q); if(it!=key.end()){ chosen[it->second]=1; cost[it->second]=0; n0++; } } }
  key.clear();
  long nw=0,fail=0,added=0,lastadd=0;
  static vector<unsigned> use; bool counting=false; static float D[128][48]; static Bk bk[128][48];
  auto solve=[&](const string&w){
    int L=w.size(); nw++; if(L>126) return;
    for(int i=0;i<=L;i++) for(int k=0;k<48;k++) D[i][k]=1e9;
    D[0][0]=0; bk[0][0]=Bk();
    auto relax=[&](int j,int k,float d,int pi,int pk,int row){ if(d<D[j][k]){ D[j][k]=d; bk[j][k]={pi,(short)pk,row}; } };
    // walk the trie from node t, whose next letter is at position pos (letters before are consumed)
    int l[128]; for(int i=0;i<L;i++) l[i]=lid(w[i]);
    auto run=[&](int t,int pos,float base,int si,int sk){
      while(pos<L){
        for(int m=0;m<15;m++) if(SUB[m][l[pos]]){ int c=T[t].ch[m]; if(c<0) continue;
          for(int e=T[c].head;e>=0;e=E[e].next) if(E[e].q==0) relax(pos,32+m,base+cost[E[e].row],si,sk,E[e].row); }
        t=T[t].ch[l[pos]]; if(t<0) return; pos++;
        for(int e=T[t].head;e>=0;e=E[e].next) relax(pos,E[e].q,base+cost[E[e].row],si,sk,E[e].row);
      } };
    auto first=[&](int entry,int i,int m,float base,int sk){           // block whose first letter m completes node i
      int t=T[root[entry]].ch[m]; if(t<0) return;
      for(int e=T[t].head;e>=0;e=E[e].next) relax(i+1,E[e].q,base+cost[E[e].row],i,sk,E[e].row);
      run(t,i+1,base,i,sk); };
    for(int i=0;i<L;i++){
      for(int q=0;q<32;q++) if(D[i][q]<1e8) run(root[q],i,D[i][q],i,q);
      if(i==0) run(root[32],0,0,0,0);                                  // cap blocks
      static const int order[15]={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14};                    // partial letters, fewer branches first
      for(int oi=0;oi<15;oi++){ int m1=order[oi]; float d=D[i][32+m1]; if(d>=1e8) continue;
        for(int m2=0;m2<15;m2++){ int s=MERGE[m1][m2]; if(s<0) continue;
          if(s==l[i]) first(0,i,m2,d,32+m1);
          if(SUB[s][l[i]] && s>m1){ int c=T[root[0]].ch[m2]; if(c>=0) for(int e=T[c].head;e>=0;e=E[e].next) if(E[e].q==0) relax(i,32+s,d+cost[E[e].row],i,32+m1,E[e].row); } } }
    }
    int best=-1; for(int q=0;q<32;q++) if(D[L][q]<1e8 && (best<0||D[L][q]<D[L][best])) best=q;
    if(best<0){ fail++; static FILE*ff=getenv("FAILED")?fopen(getenv("FAILED"),"a"):0; if(ff){ fprintf(ff,"%s\n",w.c_str()); fflush(ff);} if(fail<=10) fprintf(stderr,"no chain in big table: %s\n",w.c_str()); return; }
    int i=L,k=best; while(bk[i][k].row>=0){ Bk b=bk[i][k]; if(counting){ if(!chosen[b.row]) use[b.row]++; } else if(!chosen[b.row]){ chosen[b.row]=1; cost[b.row]=0; added++; } i=b.pi; k=b.pk; }
  };
  if(!wf.empty()){ ifstream f(wf); string s; vector<string> ws; while(f>>s){ ws.push_back(s); string rest; getline(f,rest); } shuffle(ws.begin(),ws.end(),rng);
    if(beta>0){ // first pass: count the new rows each word would take, then make shared ones cheaper
      use.assign(R,0); counting=true; for(auto&w:ws) solve(w); counting=false; nw=0; fail=0; unsigned mx=1; for(auto u:use) mx=max(mx,u);
      for(size_t r=0;r<R;r++) if(!chosen[r] && use[r]) cost[r]-=beta*log(1.0+use[r])/log(1.0+mx); }
    for(auto&w:ws) solve(w); }
  for(long n=0;n<nr;n++){ int target=mn+rng()%(mx-mn+1); string w; int nodes=2; while(nodes<target){ int c=rng()%15; w+=LET[c]; nodes+=WT[c]; } w+='e'; solve(w);
    if((n+1)%(nr/10?nr/10:1)==0){ fprintf(stderr,"  %ld words, rows %ld (+%ld)\n",n+1,n0+added,added-lastadd); lastadd=added; } }
  FILE*f=fopen(argv[2],"w"); long c=0; for(size_t r=0;r<R;r++) if(chosen[r]){ fprintf(f,"%s\n",line[r].c_str()); c++; } fclose(f);
  fprintf(stderr,"words %ld, failed %ld, rows %ld -> %ld\n",nw,fail,n0,c);
}
