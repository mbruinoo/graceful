// How table.txt was made (not part of the proof: check.py tests the result). Picks rows from a pool until every word outside the allowed list
// is served (rows for the shortest unserved words first), then drops rows as long as the finite graph still closes.
//   pool: refA_t5.gz, refA_t6.gz, refA_tzp.gz, refA_tsub.gz of the scratch store (deg3rows/), unpacked into one file, format of ../../../tools/meet/referee/work_subcubic_alpha_A/rows.cpp
//   allowed: the 11 readings of the five trees and the words with a labelling in refA_wh.gz, one per line; the family is built in
//   g++ -O2 -march=native -o shrink shrink.cpp && ./shrink pool allowed out SEED SECONDS 4 9 0.3 10 [rows to start from]     (exits below 4, words to 9 letters)
// The table kept: seed random, then once more from its own output ("removed 0").
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned u32;
int X=4,KM=9; const int S=14,F=15; // bits
struct Row{int len; u32 code; int a,b; double c;};
vector<Row> P; vector<char> in; map<string,int> dummy;
unordered_map<u64,vector<int>> byw; // len,code -> pool rows
int L(char c){return string("0LPC").find(c);} 
u64 key(int len,u32 code){return (u64)len<<32|code;}
// trie of allowed words + family
vector<array<int,4>> tn; vector<char> tacc;
void initTrie(const char*fn){ tn.push_back({0,0,0,0}); tacc.push_back(0); // node0 = dead
  tn.push_back({0,0,0,0}); tacc.push_back(0); // node1 root
  // family (0P)^k0 k odd: 0 P 0* P 0 P 0* : cycle
  auto nw=[&]{tn.push_back({0,0,0,0});tacc.push_back(0);return (int)tn.size()-1;};
  int a=nw(),b=nw(),c=nw(),d=nw(),e=nw(),f=nw(),g=nw(); tn[1][0]=a; tn[a][2]=b; tn[b][0]=c; tacc[c]=1; tn[c][2]=d; tn[d][0]=e; tn[e][2]=f; tn[f][0]=g; tacc[g]=1; tn[g][2]=d; 
  ifstream i(fn); string w; vector<string> ws; while(i>>w)ws.push_back(w); sort(ws.begin(),ws.end(),[](auto&x,auto&y){return x.size()<y.size();});
  // need tree-like: family nodes a,b,c,d,... may be entered; unroll: copy on branch is not needed since adding a branch at a family node on the cycle would add extra words -> unroll family 5 rounds first
  int cur=g; // unroll: g currently loops to d. Replace by long unrolled path
  for(int r=0;r<4;r++){ int d2=nw(),e2=nw(),f2=nw(),g2=nw(); tn[cur][2]=d2; tn[d2][0]=e2; tn[e2][2]=f2; tn[f2][0]=g2; tacc[g2]=1; cur=g2; }
  { int d2=nw(),e2=nw(),f2=nw(),g2=nw(); tn[cur][2]=d2; tn[d2][0]=e2; tn[e2][2]=f2; tn[f2][0]=g2; tacc[g2]=1; tn[g2][2]=d2; }
  for(auto&w:ws){ int x=1; for(char ch:w){int l=L(ch); if(!tn[x][l]){int y=nw(); tn[x][l]=y;} x=tn[x][l];} tacc[x]=1; } }
struct St{ u64 lo,hi; bool operator==(const St&o)const{return lo==o.lo&&hi==o.hi;} };
struct H{size_t operator()(const St&s)const{u64 x=s.lo*0x9E3779B97F4A7C15ull^(s.hi+0x1234567)*0xC2B2AE3D27D4EB4Full; return x^(x>>29);} };
// state unpacked: n sets, letters code, start flag (set at position0 = S) , trie
struct U{int n; u32 code; bool st; int tr; unsigned char e[12];};
struct Tab{ vector<vector<pair<unsigned short,unsigned short>>> t; }; // by len offset + code
vector<vector<array<int,3>>> act; // idx(len,code) -> (a,b,row)
vector<u32> off; u32 idx(int len,u32 code){return off[len]+code;}
long states; vector<u32> pre; // idx(len,code)-> mask of a with a chosen row having this as proper prefix
void mkpre(){ pre.assign(off[KM+1],0); for(size_t i=0;i<P.size();i++)if(in[i])for(int l=1;l<P[i].len;l++)pre[idx(l,P[i].code>>2*(P[i].len-l))]|=1u<<P[i].a; }

// returns rejected words (up to lim); used rows counted
vector<string> closure(int lim,long cap,bool&full){
  mkpre(); static vector<U> q; q.clear(); vector<pair<int,char>> par; unordered_map<St,int,H> seen; seen.reserve(1<<18); vector<string> rej; full=true;
  auto pack=[&](const U&s){St k; k.lo=s.code|(u64)s.n<<24|(u64)s.st<<28|(u64)s.tr<<32; k.hi=0; for(int i=0;i<s.n;i++)k.hi=k.hi<<X|s.e[i]; return k;};
  U s0; memset(&s0,0,sizeof s0); s0.n=1; s0.st=1; s0.tr=1; q.push_back(s0); par.push_back({-1,0}); seen[pack(s0)]=0;
  for(size_t i=0;i<q.size();i++){ U s=q[i];
    for(int c=0;c<4;c++){ u32 code=s.code<<2|c; int r=0; bool ok=false;
      for(int j=0;j<s.n;j++){ if(!s.e[j]&&!(j==0&&s.st))continue; int len=s.n-j; u32 cd=code&((1u<<2*len)-1); 
        for(auto&t:act[idx(len,cd)]) if(in[t[2]]&&(t[0]==S?(j==0&&s.st):(s.e[j]>>t[0]&1)&&!(j==0&&s.st))){ if(t[1]==F)ok=true; else r|=1<<t[1]; } }
      if(r&1)ok=true; U z; memset(&z,0,sizeof z); z.tr=tn[s.tr][c];
      int n=s.n+1; unsigned char e[14]; memcpy(e,s.e,s.n); e[s.n]=r; bool st=s.st; int j=0; if(n>KM){j=n-KM; if(j>0)st=false;} 
      for(int y=j;y<n-1;y++){ int len=n-1-y; u32 m=pre[idx(len,code&((1u<<2*len)-1))]; if(y==0&&st){ if(!(m>>S&1))st=false; e[0]=0; } else e[y]&=m; }
      if(!(st&&j==0)) while(j<n&&!e[j])j++;
      z.st=st&&j==0; z.n=n-j; memcpy(z.e,e+j,n-j); // letters between sets: n-1 letters
      z.code=(n-j>1)?code&((1u<<2*(n-j-1))-1):0;
      if(!ok&&!tacc[z.tr]){ string w(1,"0LPC"[c]); for(int x=i;par[x].first>=0;x=par[x].first)w+=par[x].second; reverse(w.begin(),w.end()); rej.push_back(w); if((int)rej.size()>=lim){full=false;states=q.size();return rej;} }
      
      St k=pack(z); if(seen.emplace(k,(int)q.size()).second){ q.push_back(z); par.push_back({(int)i,"0LPC"[c]}); if((long)q.size()>cap){full=false;states=q.size();return rej;} } } }
  states=q.size(); return rej; }
bool serve(const string&w,vector<int>&ch,mt19937&rng,double lenw){ int n=w.size(); vector<vector<double>> d(n+1,vector<double>(16,1e9)); vector<vector<array<int,2>>> bk(n+1,vector<array<int,2>>(16,{-1,-1})); d[0][S]=0; vector<int> l; for(char c:w)l.push_back(L(c));
  uniform_real_distribution<double> ud(0,0.3);
  for(int i=0;i<n;i++){ bool any=false; for(int a=0;a<16;a++)any|=d[i][a]<1e8; if(!any)continue; u32 code=0; for(int j=i;j<n&&j-i<KM;j++){ code=code<<2|l[j]; for(auto&t:act[idx(j-i+1,code)]){ if(t[1]==F&&j!=n-1)continue; double c=d[i][t[0]]+(in[t[2]]?0.001:P[t[2]].c+lenw*(j-i+1)+ud(rng)); if(c<d[j+1][t[1]]){d[j+1][t[1]]=c;bk[j+1][t[1]]={i,t[2]};} } } }
  int e=d[n][F]<d[n][0]?F:0; if(d[n][e]>1e8)return false; int i=n; while(i>0){auto x=bk[i][e]; ch.push_back(x[1]); e=P[x[1]].a; i=x[0];} return true; }
int main(int c,char**v){ int seed=atoi(v[4]); double maxs=atof(v[5]); X=atoi(v[6]); KM=atoi(v[7]); double lenw=atof(v[8]); int batch=atoi(v[9]); auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  mt19937 rng(seed); off.assign(KM+2,0); for(int l=1;l<=KM;l++)off[l+1]=off[l]+(1u<<2*l); act.resize(off[KM+1]);
  { ifstream i(v[1]); string line; vector<string> lines; set<string> dup; while(getline(i,line)){ stringstream ss(line); string w,k,a,b; int r; ss>>w>>k>>a>>b>>r; if(r!=1||(int)w.size()>KM)continue; int A=k=="S"||k=="W"?S:stoi(a),B=k=="F"||k=="W"?F:stoi(b); if((A<14&&A>=X)||(B<14&&B>=X))continue; if(!dup.insert(w+" "+a+" "+b).second)continue; u32 cd=0; for(char ch:w)cd=cd<<2|L(ch); act[idx(w.size(),cd)].push_back({A,B,(int)P.size()}); P.push_back({(int)w.size(),cd,A,B,1}); lines.push_back(line);} 
   initTrie(v[2]); in.assign(P.size(),0); bool full;
   if(c>10){ ifstream j(v[10]); set<string> s; string l; while(getline(j,l))s.insert(l); for(size_t x=0;x<P.size();x++)if(s.count(lines[x]))in[x]=1; }
   for(int it=0;;it++){ auto rej=closure(batch,20000000,full); int add=0,bad=0; for(auto&w:rej){ vector<int> ch; if(!serve(w,ch,rng,lenw)){bad++; if(bad<4)fprintf(stderr,"unservable %s\n",w.c_str());continue;} for(int x:ch)if(!in[x]){in[x]=1;add++;} }
     int tot=count(in.begin(),in.end(),1); if(it%20==0||rej.empty())fprintf(stderr,"it %d rej %zu add %d bad %d rows %d states %ld full %d %.0fs\n",it,rej.size(),add,bad,tot,states,full,el()); if(rej.empty()||!add||el()>maxs*0.5)break; }
   // prune
   vector<int> o; for(size_t i=0;i<P.size();i++)if(in[i])o.push_back(i); shuffle(o.begin(),o.end(),rng); stable_sort(o.begin(),o.end(),[&](int a,int b){return P[a].len>P[b].len;}); int rem=0; closure(1,20000000,full);
   if(full) { int k=16; vector<vector<int>> gr; for(size_t i=0;i<o.size();i+=k)gr.push_back(vector<int>(o.begin()+i,o.begin()+min(o.size(),i+k)));
     function<void(vector<int>)> tr=[&](vector<int> g){ if(el()>maxs)return; for(int x:g)in[x]=0; bool f; auto r=closure(1,20000000,f); if(r.empty()&&f){rem+=g.size();return;} for(int x:g)in[x]=1; if(g.size()==1)return; int h=g.size()/2; tr(vector<int>(g.begin(),g.begin()+h)); tr(vector<int>(g.begin()+h,g.end())); };
     for(auto&g:gr)tr(g); }
   auto r=closure(1,20000000,full); int tot=count(in.begin(),in.end(),1); map<int,int> bl; for(size_t i=0;i<P.size();i++)if(in[i])bl[P[i].len]++; fprintf(stderr,"after prune: rows %d removed %d states %ld closed %d %.0fs lens:",tot,rem,states,(int)(r.empty()&&full),el()); for(auto&x:bl)fprintf(stderr," %d:%d",x.first,x.second); fprintf(stderr,"\n");
   ofstream of(v[3]); for(size_t i=0;i<P.size();i++)if(in[i])of<<lines[i]<<"\n"; } }
