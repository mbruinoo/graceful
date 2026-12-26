// reading a word from both ends; pieces table; parity by classes of the unread middle
#pragma once
#include "ra.h"
static vector<u8> slurp(const char*f){FILE*h=fopen(f,"rb");if(!h){perror(f);exit(1);}fseek(h,0,SEEK_END);vector<u8>b(ftell(h));rewind(h);if(fread(b.data(),1,b.size(),h)!=b.size())exit(1);fclose(h);return b;}
// ---- pieces
struct Rec{u64 key;u32 off,n;u32 fm[5];};
struct Pieces{vector<Rec>H;u64 mask=0,used=0;vector<u16>codes;int maxk=0;
 static u64 K(int kx,int ky,u64 rx,u64 ry,int sg){return ((u64)kx<<59)^((u64)ky<<54)^(rx<<29)^(ry<<3)^(u64)sg<<1^1;} // kx,ky<=28, ranks < 2^25
 static u64 h(u64 k){k*=0x9E3779B97F4A7C15ull;return k^(k>>31);}
 Rec*find(u64 k){for(u64 i=h(k)&mask;;i=(i+1)&mask){if(!H[i].key)return nullptr;if(H[i].key==k)return &H[i];}}
 void load(const char*f,int maxK){auto b=slurp(f);vector<pair<u64,vector<u16>>>R;size_t p=0;vector<int>par;while(p+24<=b.size()){u32 z[6];memcpy(z,&b[p],24);p+=24;if(p+2*(size_t)z[5]>b.size())break;vector<u16>c(z[5]);memcpy(c.data(),&b[p],2*z[5]);p+=2*z[5];int k=z[0]+z[1];if(k>maxK)continue;maxk=max(maxk,k);R.push_back({K(z[0],z[1],z[2],z[3],z[4]),c});
   int px=RK.unrank(z[2],z[0]).size(),py=RK.unrank(z[3],z[1]).size();par.push_back((z[4]^px^py)&1);}
  u64 need=(used+R.size())*2;if(need>H.size()){u64 s=1024;while(s<need)s*=2;vector<Rec>o;o.swap(H);H.assign(s,Rec{0,0,0,{0}});mask=s-1;for(auto&r:o)if(r.key){u64 i=h(r.key)&mask;while(H[i].key)i=(i+1)&mask;H[i]=r;}}
  for(size_t j=0;j<R.size();j++){Rec*e=find(R[j].first);Rec r{R[j].first,(u32)codes.size(),0,{0,0,0,0,0}};if(e){vector<u16>m(codes.begin()+e->off,codes.begin()+e->off+e->n);m.insert(m.end(),R[j].second.begin(),R[j].second.end());sort(m.begin(),m.end());m.erase(unique(m.begin(),m.end()),m.end());R[j].second=m;}
   sort(R[j].second.begin(),R[j].second.end(),[](u16 a,u16 b){return make_pair(a&255,a)<make_pair(b&255,b);});
   for(u16 c:R[j].second){int P=c&7,q=c>>3&31,A=c>>8&15,B=c>>12;codes.push_back(c);bool same=!par[j];
     for(int v=0;v<2;v++){int a=A-(v==0),b=B-(v==1);if(inD(a,b,same)&&a<=6&&b<=6)r.fm[P]|=1u<<q;}}
   r.n=codes.size()-r.off;if(e)*e=r;else{used++;u64 i=h(r.key)&mask;while(H[i].key)i=(i+1)&mask;H[i]=r;}}}
};
// cut pieces: for x and p <= 4 the set of d = (highest place) - (place of the last spine node), d <= 7
struct Cuts{unordered_map<string,array<u8,5>>M;int maxn=0;
 void add(const W&x,int p,int e){G g;auto f=g.strand(x,0);int d=g.cnt[g.side[f.second]]-1-e;if(p<=4&&d<=7){M[W2S(x)][p]|=1<<d;maxn=max(maxn,g.n);}}
 void load(const char*f){ifstream i(f);string x;int p,e;while(i>>x>>p>>e)add(S2W(x),p,e);}};
// ---- parity in the form of section 3: first three and last three letters (outside in), kind of the inner letters, side counts mod 4
struct Inner{int kind;/*0: 1s and 3s; 1: 2 and 0 in turn*/int us;/*side with the 2-edge nodes*/};
static bool exclF(const u8*f,const u8*l,int sg,Inner in,int A,int B,int p,int q,bool top){
 int S[2]={A&3,B&3};int uE[2]={0,0},uO[2]={0,0},kE[2]={0,0},kO[2]={0,0};
 for(int e=0;e<2;e++){const u8*w=e?l:f;int s0=e?sg:0,P=e?q:p;bool zero=!(e&&top)&&P==0,tp=e&&top;
  bool ch=(zero||tp)&&w[0]==0;
  for(int i=0;i<3;i++){int s=s0^(i&1),L=w[i];bool ev=(i==0)?L!=0:L==0;bool kn=i==0||(ch&&(i==1||(i==2&&w[1]==0)));
   int pl=i==0?P:(tp?S[s]+3-i/2:i/2);
   if(i==0&&tp)pl=S[s]+3;
   if(kn)(ev?kE:kO)[s]+=pl;else (ev?uE:uO)[s]=1;
   if(L){(L==2?uE:uO)[s^1]=1;if(L>1)uO[s]=1;}}}
 if(in.kind==0)uO[0]=uO[1]=1;else{uE[in.us]=1;uO[in.us^1]=1;}
 int sum=(A+3)*(B+3);
 for(int s=0;s<2;s++){if(uE[s]&&uO[s])return false;if(uE[s])sum+=S[s]*(S[s]+3)/2-kO[s]+(0);else sum+=kE[s];}
 return sum&1;}
// S(S-1)/2 mod 2 depends on S mod 4 only: 0,0,1,3 -> with S in 0..3, S*(S+3)/2 = 0,2,5,9 -> parity 0,0,1,1. ok
