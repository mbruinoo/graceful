// Referee A's walk over the ten letters eabcdfghij. Usage: walk rows.txt [used.txt]
// A source = a node of the minimised trie of "what a row may still spell and where it ends".
// State = (set of sources, parity state, node count capped at 23). Antichain by inclusion.
#include "lib.h"
const int W=10, LIM=21, CAP=23, MAXPL=16;
struct TN{ int ch[W]; uint16_t ex; TN(){fill(ch,ch+W,-1);ex=0;} };
vector<TN> T;
int child(int x,int l){ if(T[x].ch[l]<0){T[x].ch[l]=T.size(); T.push_back(TN());} return T[x].ch[l]; }
int main(int argc,char**argv){
  T.reserve(1<<22);
  int root[17]; for(int h=0;h<17;h++){root[h]=T.size();T.push_back(TN());}
  { ifstream in(argv[1]); string ln; long used=0;
    auto add=[&](int h,const string&w,int q){ if(h>=MAXPL&&h!=16) return; if(q>=MAXPL) return; int x=root[h]; for(char c:w) x=child(x,letid(c)); T[x].ex|=1u<<q; used++;};
    while(getline(in,ln)){ istringstream ss(ln); string k,w; int p,q,r; ss>>k;
      if(k=="B"){ss>>p>>w>>q; if(w.find('k')!=string::npos)continue; add(p,w,q); add(q,string(w.rbegin(),w.rend()),p);}
      else {ss>>w>>q>>r; if(w.find('k')!=string::npos)continue; add(16,w,q); add(q,string(w.rbegin(),w.rend())+"e",r);} }
    fprintf(stderr,"row entries %ld trie nodes %zu\n",used,T.size()); }
  // minimise (children have larger ids than parents, roots apart)
  vector<int> cls(T.size()); 
  struct Key{array<int,W> c; uint16_t ex; bool operator==(const Key&o)const{return ex==o.ex&&c==o.c;}};
  struct H{size_t operator()(const Key&k)const{size_t h=k.ex; for(int v:k.c) h=h*1000003u^(v+2); return h;}};
  vector<Key> D; { unordered_map<Key,int,H> M; M.reserve(T.size()/2);
    for(long i=(long)T.size()-1;i>=0;i--){ Key k; k.ex=T[i].ex; for(int l=0;l<W;l++) k.c[l]=T[i].ch[l]<0?-1:cls[T[i].ch[l]];
      auto it=M.emplace(k,(int)D.size()); if(it.second) D.push_back(k); cls[i]=it.first->second; } }
  int R[17]; for(int h=0;h<17;h++)R[h]=cls[root[h]];
  vector<TN>().swap(T); vector<int>().swap(cls);
  size_t ND=D.size(); fprintf(stderr,"classes %zu\n",ND);
  vector<char> open_(ND); for(size_t i=0;i<ND;i++){open_[i]=0; for(int l=0;l<W;l++) if(D[i].c[l]>=0) open_[i]=1;}
  // states
  struct St{ uint32_t off,len; uint8_t kap,n; int par; uint8_t let; };
  vector<St> S; vector<int> pool; pool.reserve(1<<28);
  vector<vector<int>> at(ND); vector<int> empties; vector<char> mark(ND,0);
  vector<uint64_t> sig; vector<int> freq(ND,0);
  // kappa: 0=X0 1=Y0 2=X1 3=Y1 4=never
  auto kstep=[&](int k,int l){ if(k==4)return 4; if((k&1)==0) return l==0?k+1:4; return l==2?(k==1?2:0):4; };
  auto covered=[&](const vector<int>&s,int kap,int n,uint64_t sg){
    for(int x:s)mark[x]=1; bool res=false;
    auto test=[&](int j){ const St&t=S[j]; if(t.n<n) return false; if(!(t.kap==kap||t.kap==4)) return false; if(sig[j]&~sg) return false;
      for(uint32_t a=0;a<t.len;a++) if(!mark[pool[t.off+a]]) return false; return true; };
    for(int j:empties) if(test(j)){res=true;break;}
    if(!res) for(int x:s){ for(int j:at[x]) if(test(j)){res=true;break;} if(res)break; }
    for(int x:s)mark[x]=0; return res; };
  auto sigof=[&](const vector<int>&s){uint64_t g=0; for(int x:s) g|=1ull<<((x*0x9E3779B97F4A7C15ull)>>58); return g;};
  priority_queue<pair<int,int>> Q; // smallest sets first
  auto keep=[&](vector<int>&s,int kap,int n,int par,int let,uint64_t sg){
    int id=S.size(); S.push_back({(uint32_t)pool.size(),(uint32_t)s.size(),(uint8_t)kap,(uint8_t)n,par,(uint8_t)let});
    pool.insert(pool.end(),s.begin(),s.end()); sig.push_back(sg);
    if(s.empty()) empties.push_back(id); else { int best=s[0]; for(int x:s) if(at[x].size()<at[best].size()) best=x; at[best].push_back(id); }
    Q.push({-(int)s.size(),id}); };
  { vector<int> s0={R[0],R[16]}; sort(s0.begin(),s0.end()); s0.erase(unique(s0.begin(),s0.end()),s0.end()); keep(s0,0,1,-1,0,sigof(s0)); }
  long popped=0,bad=0; vector<int> s,ns;
  auto word=[&](int id){ string w; while(S[id].par>=0){w+=LET[S[id].let]; id=S[id].par;} reverse(w.begin(),w.end()); return w; };
  while(!Q.empty()){
    int id=Q.top().second; Q.pop(); popped++;
    St t=S[id]; s.assign(pool.begin()+t.off,pool.begin()+t.off+t.len);
    bool done=false; for(int x:s){int c=D[x].c[0]; if(c>=0&&D[c].ex){done=true;break;}}
    if(!(done || t.n<=LIM || (t.kap==3 && !getenv("NOPAR")))){ bad++; if(bad<=2000) printf("REFUSED %s e\n",word(id).c_str()); continue; }
    for(int l=0;l<W;l++){
      ns.clear(); unsigned dm=0;
      for(int x:s){int c=D[x].c[l]; if(c>=0){ dm|=D[c].ex; if(open_[c]) ns.push_back(c);} }
      for(int h=0;h<16;h++) if(dm>>h&1) if(open_[R[h]]) ns.push_back(R[h]);
      sort(ns.begin(),ns.end()); ns.erase(unique(ns.begin(),ns.end()),ns.end());
      int kap=kstep(t.kap,l), n=min(CAP,(int)t.n+lnodes(l)); uint64_t sg=sigof(ns);
      if(!covered(ns,kap,n,sg)) keep(ns,kap,n,id,l,sg);
    }
    if(popped%200000==0) fprintf(stderr,"popped %ld kept %zu queue %zu pool %zu bad %ld\n",popped,S.size(),Q.size(),pool.size(),bad);
    if(bad>2000) break;
  }
  printf("states kept %zu, bad %ld, classes %zu, %s\n",S.size(),bad,ND,Q.empty()?"CLOSED":"stopped");
}
