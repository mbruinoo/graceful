// referee A's own walk. usage: walk rows letters maxlen [maxstates]
#include <bits/stdc++.h>
using namespace std;
typedef uint32_t u32; typedef uint64_t u64;
static const char AL[]="012abcde"; enum{A0,A1,A2,Aa,Ab,Ac,Ad,Ae,NL};
static int lid(char c){return strchr(AL,c)-AL;}
static const int SZ[NL]={3,4,5,3,4,5,2,1};
struct TN{u32 ch[NL];u64 term;};
int main(int argc,char**argv){
  string letters=argv[2]; int maxlen=atoi(argv[3]); size_t maxst=argc>4?atoll(argv[4]):20000000;
  bool use[NL]={0}; for(char c:letters) use[lid(c)]=1;
  vector<TN> T(1,TN{}); // 0 = null
  auto nn=[&](){T.push_back(TN{});return (u32)T.size()-1;};
  u32 root[64]; for(int i=0;i<64;i++)root[i]=nn(); u32 troot=nn(), capn=nn(); T[capn].term=1;
  auto add=[&](u32 r,const string&w,int q){u32 n=r; for(char c:w){int l=lid(c); if(!T[n].ch[l]){u32 m=nn();T[n].ch[l]=m;} n=T[n].ch[l];} T[n].term|=1ull<<q;};
  { ifstream f(argv[1]); string k,w; int a,b; long used=0;
    while(f>>k>>w>>a>>b){ if((int)w.size()>maxlen) continue; bool ok=1; for(char c:w) if(!use[lid(c)]) ok=0; if(!ok) continue; used++;
      string r(w.rbegin(),w.rend());
      if(k=="B"){ add(root[a],w,b); add(root[b],r,a); }
      else { add(troot,w,a); if(use[Ae]) add(root[a],r+"e",b); } }
    fprintf(stderr,"rows used %ld trie %zu\n",used,T.size()); }
  // minimise the trie bottom-up (children always have larger index than parents)
  vector<u32> cls(T.size(),0); vector<TN> D(1,TN{});
  { struct H{size_t operator()(const array<u64,NL+1>&a)const{u64 h=1469598103934665603ull; for(u32 x:a){h^=x;h*=1099511628211ull;} return h;}};
    unordered_map<array<u64,NL+1>,u32,H> M; M.reserve(T.size()/4);
    for(size_t n=T.size()-1;n>0;n--){ array<u64,NL+1> k; bool any=T[n].term; for(int l=0;l<NL;l++){k[l]=T[n].ch[l]?cls[T[n].ch[l]]:0; if(k[l])any=1;} k[NL]=T[n].term;
      if(!any){cls[n]=0;continue;}
      auto it=M.find(k); if(it==M.end()){TN t; for(int l=0;l<NL;l++)t.ch[l]=k[l]; t.term=k[NL]; D.push_back(t); it=M.emplace(k,D.size()-1).first;} cls[n]=it->second; } }
  u32 R[64]; for(int i=0;i<64;i++)R[i]=cls[root[i]]; u32 TR=cls[troot], CAP=cls[capn];
  fprintf(stderr,"dawg %zu\n",D.size()); T.clear(); T.shrink_to_fit(); cls.clear(); cls.shrink_to_fit();

  auto par=[&](int ph,int l){ bool x=(l==Ae||l==A0), y=(l==Aa||l==Ac); if(ph==0) return x?1:5; if(ph==1) return y?2:5; if(ph==2) return x?3:5; if(ph==3) return y?4:5; if(ph==4) return x?1:5; return 5;};
  static u32 mark[1<<24]; u32 stamp=0; long words[29]={0}, miss=0, parw=0, parmiss=0; string w;
  function<void(const vector<u32>&,u64,int,int)> go=[&](const vector<u32>&cur,u64 F,int nodes,int ph){
    u64 Fl[NL]={0}; for(int l=0;l<NL;l++){ for(u32 n:cur) Fl[l]|=D[D[n].ch[l]].term; for(u64 m=F;m;m&=m-1) Fl[l]|=D[D[R[__builtin_ctzll(m)]].ch[l]].term; }
    vector<u32> nx;
    for(int c=0;c<NL;c++){ int nn_=nodes+SZ[c]; if(nn_>27) continue;
      ++stamp; nx.clear(); auto put=[&](u32 m){ if(m && mark[m]!=stamp){mark[m]=stamp;nx.push_back(m);} };
      for(u32 n:cur) put(D[n].ch[c]);
      for(u64 m=F;m;m&=m-1) put(D[R[__builtin_ctzll(m)]].ch[c]);
      auto sh=[&](int y,int z){ if(Fl[y]&1) put(D[R[0]].ch[z]); };
      if(c==A0) sh(Ad,Ad); if(c==A1){sh(Ad,Aa);sh(Aa,Ad);} if(c==A2){sh(Ad,Ab);sh(Ab,Ad);}
      int p=par(ph,c); u64 G=0; for(u32 n:nx) G|=D[n].term;
      u64 acc=0; for(u32 n:nx) acc|=D[D[n].ch[Ae]].term; for(u64 m=G;m;m&=m-1) acc|=D[D[R[__builtin_ctzll(m)]].ch[Ae]].term;
      w.push_back(AL[c]); words[nn_]++;
      if(p==3){parw++; if(!acc)parmiss++; else printf("PARITY-LABELLED %s\n",w.c_str());}
      else if(!acc){miss++; printf("%s %d\n",w.c_str(),nn_);}
      go(nx,G,nn_,p);
      w.pop_back(); }
  };
  vector<u32> s0={CAP,TR}; go(s0,1,2,0);
  long tot=0; for(int i=3;i<=27;i++){fprintf(stderr,"%d:%ld ",i,words[i]);tot+=words[i];}
  fprintf(stderr,"\nwords %ld missed %ld parity words %ld (refused %ld)\n",tot,miss,parw,parmiss);
}
