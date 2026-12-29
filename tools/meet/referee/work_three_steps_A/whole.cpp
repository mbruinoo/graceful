// Referee A: the joins on random instances, and whole trees of 23 to 1000 nodes built from the rows, all tested from the definition.
#include "lib.h"
struct Row{ int h,q; string w; vector<uint8_t> f; bool cap; int r; };
vector<Row> rows; unordered_map<string,vector<int>> M;   // key: entry char + word; turned rows are made on the fly
struct Ref{int row; bool turned;};
unordered_map<string,vector<pair<int,int>>> K; // key -> (row*2+turned, exit q)
static string key(int h,const string&w){ return string(1,char('A'+h))+w; }
// numbers of a row as a block (cap=false) or cap stretch, turned or not
static vector<int> numbers(int code){
  const Row&r=rows[code/2]; vector<int> f(r.f.begin(),r.f.end()); if(!(code&1)) return f;
  Stretch s; build(r.w,r.cap,s); int sz[2]={colsize(s,0),colsize(s,1)}; for(int i=0;i<s.n;i++) f[i]=sz[s.col[i]]-1-f[i];
  vector<int> out; int off=r.cap?1:0; vector<pair<int,int>> seg; for(char c:r.w){int L=lnodes(letid(c)); seg.push_back({off,L}); off+=L;}
  for(int i=(int)seg.size()-1;i>=0;i--) for(int j=0;j<seg[i].second;j++) out.push_back(f[seg[i].first+j]);
  if(r.cap) out.push_back(f[0]); return out; }
// ring join exactly as written in the page: S ends on place q, block starts with p=q
static bool ringjoin(const string&wS,vector<int>&fS,const string&wB,const vector<int>&fB){
  Stretch S,B,T; build(wS,true,S); build(wB,false,B); build(wS+wB,true,T);
  int E=S.col[S.last]; int szS[2]={colsize(S,0),colsize(S,1)};
  for(int i=0;i<B.n;i++) fS.push_back(fB[i]+((B.col[i]==B.col[B.first])?szS[1-E]:szS[E]));
  return sumlab(T,fS); }
static bool alpha(const Stretch&s,const vector<int>&f){ // graceful with a threshold, from the definition
  int m=s.n-1; int k=-1; int A=s.col[0]; k=colsize(s,A)-1; vector<int>g(s.n); for(int i=0;i<s.n;i++) g[i]= s.col[i]==A? k-f[i] : f[i]+k+1;
  vector<char>u(m+1,0),d(m+1,0); for(int x:g){ if(x<0||x>m||u[x])return false; u[x]=1; }
  for(auto&e:s.ed){ int a=g[e.first],b=g[e.second]; int t=abs(a-b); if(t<1||t>m||d[t])return false; d[t]=1; if(min(a,b)>k||max(a,b)<=k)return false; } return true; }
int main(int argc,char**argv){
  ifstream in(argv[1]); string ln; mt19937_64 rng(12345);
  while(getline(in,ln)){ istringstream ss(ln); string k,w; Row r; ss>>k; r.cap=k=="T"; r.r=-1; if(!r.cap){ss>>r.h>>r.w>>r.q;} else {ss>>r.w>>r.q>>r.r; r.h=16;}
    int x; while(ss>>x) r.f.push_back(x); if(r.w.find('k')!=string::npos)continue; rows.push_back(r); }
  for(int i=0;i<(int)rows.size();i++){ const Row&r=rows[i]; string rv(r.w.rbegin(),r.w.rend());
    K[key(r.h,r.w)].push_back({2*i,r.q});
    if(r.cap) K[key(r.q,rv+"e")].push_back({2*i+1,r.r}); else K[key(r.q,rv)].push_back({2*i+1,r.h}); }
  fprintf(stderr,"rows %zu keys %zu\n",rows.size(),K.size());
  // turning round: 1000 rows of each kind
  long okT=0,okC=0,nt=0,nc=0; while(nt<1000||nc<1000){ int i=rng()%rows.size(); const Row&r=rows[i]; string rv(r.w.rbegin(),r.w.rend());
    vector<int>f=numbers(2*i+1); Stretch s;
    if(!r.cap){ if(nt>=1000)continue; nt++; build(rv,false,s); okT+= sumlab(s,f) && f[s.first]==r.q && colsize(s,s.col[s.last])-1-f[s.last]==r.h; }
    else { if(nc>=1000)continue; nc++; build(rv+"e",false,s); okC+= sumlab(s,f) && f[s.first]==r.q && colsize(s,s.col[s.last])-1-f[s.last]==r.r; } }
  printf("turned block rows ok %ld/1000; turned cap rows ok %ld/1000\n",okT,okC);
  // whole words
  auto spell=[&](const string&w,string&done,vector<int>&f,long&joins,long&jbad,long&nturn,int&firstkind){
    int L=w.size(); vector<array<vector<pair<int,int>>,16>> back(L+1); // back[j][q] = (i, code)
    back[0][0].push_back({-1,-1});
    for(int j=1;j<=min(L,22);j++){ auto it=K.find(key(16,w.substr(0,j))); if(it!=K.end()) for(auto&c:it->second) if(c.second<16) back[j][c.second].push_back({-1,c.first}); }
    for(int i=0;i<L;i++) for(int p=0;p<16;p++) if(!back[i][p].empty()) for(int j=i+1;j<=min(L,i+22);j++){ auto it=K.find(key(p,w.substr(i,j-i))); if(it!=K.end()) for(auto&c:it->second) if(c.second<16) back[j][c.second].push_back({i*16+p,c.first}); }
    vector<int> ends; for(int q=0;q<16;q++) if(!back[L][q].empty()) ends.push_back(q); if(ends.empty()) return false;
    int q=ends[rng()%ends.size()]; int j=L; vector<pair<int,int>> ch; // (start, code)
    while(true){ auto&v=back[j][q]; if(v.empty()) return false; auto pr=v[rng()%v.size()]; if(pr.first==-1){ if(pr.second>=0) ch.push_back({-1,pr.second}); else ch.push_back({-2,-1}); break; } ch.push_back({pr.first/16,pr.second}); j=pr.first/16; q=pr.first%16; }
    reverse(ch.begin(),ch.end()); size_t a; int pos=0;
    if(ch[0].first==-2){ done=""; f={0}; firstkind=0; }
    else { f=numbers(ch[0].second); firstkind=1; int code=ch[0].second; const Row&r=rows[code/2]; // a cap stretch (turned rows never start with the cap)
      done=r.w; pos=done.size(); }
    for(a=1;a<ch.size();a++){ int code=ch[a].second; const Row&r=rows[code/2]; string wb=r.w; if(code&1){ reverse(wb.begin(),wb.end()); if(r.cap)wb+="e"; nturn++; }
      joins++; if(!ringjoin(done,f,wb,numbers(code))) jbad++; done+=wb; }
    return done==w; };
  long built=0,bad=0,fail=0,joins=0,jbad=0,nturn=0,capfirst=0,mn=1e9,mx=0;
  for(int t=0;t<1000;t++){ int target=23+(t<20?0:rng()%978); if(t==999)target=1000;
    string v; int nodes=1; while(nodes+1<target){ int l=rng()%10; if(nodes+lnodes(l)+1>target) l=0; v+=LET[l]; nodes+=lnodes(l); } string w=v+"e"; int n=nodes+1;
    string done; vector<int>f; int fk=0; if(!spell(w,done,f,joins,jbad,nturn,fk)){fail++; printf("NOT SPELLED %s\n",w.c_str()); continue;}
    Stretch s; build(w,true,s); if(s.n!=n||!sumlab(s,f)||!alpha(s,f)) bad++; else built++; capfirst+=fk; mn=min(mn,(long)n); mx=max(mx,(long)n); }
  printf("whole trees: built %ld, wrong %ld, not spelled %ld; nodes %ld to %ld\n",built,bad,fail,mn,mx);
  printf("ring joins made %ld, wrong %ld, of them with a turned row %ld; chains beginning with a cap row %ld\n",joins,jbad,nturn,capfirst);
}
