// Row check (every row, from the definition) and the walk of Machine Lemma A.
// walk rows.txt            check the rows only
// walk rows.txt x          rows, then the walk
// walk rows.txt x OUT CAP  the walk, writing up to CAP refused words to OUT instead of stopping
#include "common.h"
static const int CAP=63;                              // entry "cap"
struct Row{ int h; string w; int q; };
int main(int argc,char**argv){
  ios::sync_with_stdio(false);
  ifstream in(argv[1]); string line; vector<Row> rows; long nrows=0,bad=0; int maxpl=0;
  while(getline(in,line)){
    if(line.empty()) continue; nrows++;
    istringstream ss(line); string tag,w; int p=0,q=0,r=0;
    ss>>tag; if(tag=="B") ss>>p>>w>>q; else if(tag=="T") ss>>w>>q>>r; else { bad++; continue; }
    vector<int> num; int x; while(ss>>x) num.push_back(x);
    vector<pair<int,int>> E; int nn=0,prev=-1,first=-1,last=-1; bool ok=true;
    if(tag=="T") prev=nn++;
    for(char c:w){ int l=lid(c); if(l<0){ok=false;break;} int u=addLetter(l,E,nn); if(prev>=0)E.push_back({prev,u}); if(first<0)first=u; prev=last=u; }
    if(ok && (int)num.size()==nn && w.size()){
      vector<int> col(nn,-1); col[0]=0; vector<vector<int>> A(nn); for(auto&e:E){A[e.first].push_back(e.second);A[e.second].push_back(e.first);}
      vector<int> st{0}; while(st.size()){int a=st.back();st.pop_back(); for(int b:A[a]) if(col[b]<0){col[b]=col[a]^1;st.push_back(b);}}
      int sz[2]={0,0}; for(int i=0;i<nn;i++){ if(col[i]<0) ok=false; else sz[col[i]]++; }
      vector<char> seen[2], sums(nn,0); seen[0].assign(nn,0); seen[1].assign(nn,0);
      for(int i=0;i<nn&&ok;i++){ int c=col[i]; if(num[i]<0||num[i]>=sz[c]||seen[c][num[i]]) ok=false; else seen[c][num[i]]=1; }
      if((int)E.size()!=nn-1) ok=false;
      for(auto&e:E){ if(!ok)break; int s=num[e.first]+num[e.second]; if(s<0||s>=nn-1||sums[s]) ok=false; else sums[s]=1; }
      if(ok){
        if(num[last]!=sz[col[last]]-1-q) ok=false;
        if(tag=="B" && num[first]!=p) ok=false;
        if(tag=="T" && num[0]!=r) ok=false;
      }
    } else ok=false;
    if(!ok){ bad++; if(bad<5) fprintf(stderr,"BAD %s\n",line.c_str()); continue; }
    maxpl=max({maxpl,p,q,r});
    string rv(w.rbegin(),w.rend());
    if(tag=="B"){ rows.push_back({p,w,q}); rows.push_back({q,rv,p}); }
    else { rows.push_back({CAP,w,q}); rows.push_back({q,rv+"e",r}); }
  }
  printf("rows %ld, wrong %ld, largest place %d, blocks after turning %zu\n",nrows,bad,maxpl,rows.size()); fflush(stdout);
  if(bad || maxpl>=62) return 1;
  if(argc<3) return 0;
  const char*coll = argc>3 ? argv[3] : 0; long capr = argc>4?atol(argv[4]):20000; FILE*cf = coll?fopen(coll,"w"):0;
  // trie of the blocks, one root per entry, then equal subtrees merged
  struct TN{ array<int,10> ch; uint64_t out; };
  vector<TN> T; auto mk=[&](){TN t; t.ch.fill(0); t.out=0; T.push_back(t); return (int)T.size()-1;};
  mk(); int root[64]; for(int i=0;i<64;i++) root[i]=mk();
  for(auto&r:rows){ int a=root[r.h]; for(char c:r.w){int l=lid(c); if(!T[a].ch[l]){int b=mk(); T[a].ch[l]=b;} a=T[a].ch[l];} T[a].out|=1ULL<<r.q; }
  vector<Row>().swap(rows);
  vector<int> cls(T.size(),0); vector<TN> C; C.push_back(TN{}); C[0].ch.fill(0); C[0].out=0;
  struct H{ size_t operator()(const array<int,12>&a)const{ size_t h=0; for(int x:a) h=(h^(unsigned)x)*0x9E3779B97F4A7C15ULL; return h^(h>>29);} };
  unordered_map<array<int,12>,int,H> M;
  for(int i=(int)T.size()-1;i>0;i--){           // children have larger indices than parents
    array<int,12> key; for(int l=0;l<10;l++) key[l]=T[i].ch[l]?cls[T[i].ch[l]]:0; key[10]=(int)(T[i].out&0xffffffff); key[11]=(int)(T[i].out>>32);
    bool empty=true; for(int x:key) if(x) empty=false; if(empty){cls[i]=0;continue;}
    auto it=M.find(key); if(it==M.end()){ TN t; for(int l=0;l<10;l++) t.ch[l]=key[l]; t.out=T[i].out; C.push_back(t); it=M.emplace(key,(int)C.size()-1).first; }
    cls[i]=it->second;
  }
  int rc[64]; for(int i=0;i<64;i++) rc[i]=cls[root[i]];
  vector<char> hasKid(C.size(),0); for(size_t i=1;i<C.size();i++) for(int l=0;l<10;l++) if(C[i].ch[l]) hasKid[i]=1;
  printf("trie nodes %zu, classes %zu\n",T.size(),C.size()); fflush(stdout); vector<TN>().swap(T); vector<int>().swap(cls); M.clear();
  // A set is a sorted vector of ids: 0..63 = done q, 64+class = open
  typedef vector<int> Set;
  auto step=[&](const int*s,int len,int l,Set&out){
    out.clear(); uint64_t done=0;
    for(int i=0;i<len;i++){ int c = s[i]<64 ? rc[s[i]] : s[i]-64; if(!c) continue; int d=C[c].ch[l]; if(!d) continue; done|=C[d].out; if(hasKid[d]) out.push_back(64+d); }
    sort(out.begin(),out.end()); out.erase(unique(out.begin(),out.end()),out.end());
    Set r; r.reserve(out.size()+8); for(uint64_t m=done;m;m&=m-1) r.push_back(__builtin_ctzll(m)); r.insert(r.end(),out.begin(),out.end()); out.swap(r);
  };
  // parity state: 0 A0, 1 A1, 2 B0, 3 B1, 4 dead
  auto kstep=[](int k,int l){ if(k==0&&l==0) return 2; if(k==1&&l==0) return 3; if(k==2&&l==lid('b')) return 1; if(k==3&&l==lid('b')) return 0; return 4; };
  struct St{ size_t off; int len; uint8_t k,n; uint64_t sig; };
  vector<St> S; vector<int> pool; unordered_map<int,vector<int>> B; vector<int> freq(64+C.size(),0); vector<int> emptyB;
  auto sigOf=[](const Set&s){ uint64_t g=0; for(int x:s) g|=1ULL<<((x*0x9E3779B1u)>>26); return g; };
  auto covered=[&](const Set&s,int k,int n,uint64_t g,int from){
    auto test=[&](const vector<int>&v){ for(int j=(int)v.size()-1;j>=0;j--){ int id=v[j]; if(id<from) break; const St&t=S[id];
          if((t.sig&~g) || t.n<n || !(t.k==k||t.k==4) || t.len>(int)s.size()) continue;
          if(includes(s.begin(),s.end(),pool.begin()+t.off,pool.begin()+t.off+t.len)) return true; } return false; };
    if(test(emptyB)) return true;
    for(int x:s){ auto it=B.find(x); if(it!=B.end() && test(it->second)) return true; }
    return false; };
  priority_queue<pair<int,int>> Q;                    // (-size, -id): smallest sets first
  long refused=0;
  auto add=[&](const Set&s,int k,int n,uint64_t g){
    St t{pool.size(),(int)s.size(),(uint8_t)k,(uint8_t)n,g}; pool.insert(pool.end(),s.begin(),s.end()); int id=S.size(); S.push_back(t);
    if(s.empty()) emptyB.push_back(id);
    else { int best=s[0]; size_t bs=SIZE_MAX; for(int x:s){ auto it=B.find(x); size_t z=it==B.end()?0:it->second.size(); if(z<bs){bs=z;best=x;} } B[best].push_back(id); }
    Q.push({-(int)s.size(),-id}); };
  { Set s0{0,64+rc[CAP]}; add(s0,0,0,sigOf(s0)); }
  vector<string> nothing;
  vector<int> par(1,-1); vector<char> parl(1,0);      // to print a refused word
  long taken=0; set<string> seenRef; int nth=thread::hardware_concurrency();
  struct Cand{ Set s; int k,n; uint64_t g; int from,l; };
  while(Q.size()){
    vector<int> batch; while(Q.size() && batch.size()<4000){ batch.push_back(-Q.top().second); Q.pop(); }
    vector<vector<Cand>> res(batch.size()); atomic<size_t> nx{0}; atomic<long> bad2{0}; int before=S.size();
    mutex mu;
    auto work=[&](){ Set s,t; for(size_t i;(i=nx++)<batch.size();){ const St x=S[batch[i]]; const int*p=pool.data()+x.off;
        step(p,x.len,0,t); bool acc = t.size() && t[0]<64;
        if(!(acc || x.n<=21 || x.k==3)){ bad2++; lock_guard<mutex> g(mu); string w; for(int a=batch[i];par[a]>=0;a=par[a]) w+=LET[(int)parl[a]]; reverse(w.begin(),w.end()); if(cf) fprintf(cf,"%se\n",w.c_str()); else if(nothing.size()<10) nothing.push_back(w+"e"); }
        for(int l=0;l<10;l++){ step(p,x.len,l,s); int k=kstep(x.k,l); int n=min(22,x.n+nodesOf(l)); uint64_t g=sigOf(s);
          if(cf && !(n<=21 || k==3)){ Set a; step(s.data(),s.size(),0,a); if(!(a.size() && a[0]<64)){          // collecting: a refused word is written down and not followed
              bad2++; lock_guard<mutex> gd(mu); string w(1,LET[l]); for(int y=batch[i];par[y]>=0;y=par[y]) w+=LET[(int)parl[y]]; reverse(w.begin(),w.end()); if(seenRef.insert(w).second) fprintf(cf,"%se\n",w.c_str()); continue; } }
          if(!covered(s,k,n,g,0)) res[i].push_back({s,k,n,g,batch[i],l}); } } };
    vector<thread> th; for(int i=0;i<nth;i++) th.emplace_back(work); for(auto&h:th) h.join();
    refused+=bad2; taken+=batch.size();
    for(auto&v:res) for(auto&c:v) if(!covered(c.s,c.k,c.n,c.g,before)){ add(c.s,c.k,c.n,c.g); par.push_back(c.from); parl.push_back((char)c.l); }
    if(taken%200000<4000 && !cf){ printf("  taken %ld kept %zu queued %zu refused %ld\n",taken,S.size(),Q.size(),refused); fflush(stdout); }
    if(refused && (!cf || refused>=capr)) break;
  }
  printf("states kept %zu, taken %ld, refused %ld\n",S.size(),taken,refused);
  if(cf) fclose(cf);
  for(auto&w:nothing) printf("refused word %s\n",w.c_str());
  return refused?2:0;
}
