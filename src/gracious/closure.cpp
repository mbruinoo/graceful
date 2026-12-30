// Closure of "irreducible" rooted trees for k-gracious labellings.  usage: ./closure k P maxsize
// A set = achievable (node residue counts, edge residue counts) of a bundle hanging at a down node labelled 0,
// 4 bits per count, every count <= P.  F = all branches used; U = union over all sub-bundles.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64; typedef vector<u64> Set;
int k,P; u64 HI,ADD,TG[9];
static bool fits(u64 x){return !((x+ADD)&HI);}
Set sumset(const Set&a,const Set&b){unordered_set<u64>h;h.reserve(a.size()*4);for(u64 x:a)for(u64 y:b){u64 z=x+y;if(fits(z))h.insert(z);}Set r(h.begin(),h.end());sort(r.begin(),r.end());return r;}
Set uni(const Set&a,const Set&b){Set r;set_union(a.begin(),a.end(),b.begin(),b.end(),back_inserter(r));return r;}
bool sub(const Set&a,const Set&b){return a.size()<=b.size()&&includes(b.begin(),b.end(),a.begin(),a.end());}
// planted tree: root (0, down) - w (label a, up) - bundle F at w
Set plant(const Set&F){unordered_set<u64>h;for(u64 x:F)for(int a=0;a<k;a++){u64 r=0;int n[9]={0},e[9];
 for(int i=0;i<k;i++){int c=(x>>(4*i))&15; n[(a-i+k)%k]+=c; e[i]=(x>>(4*(k+i)))&15;} n[a]++;e[a]++;bool ok=1;
 for(int i=0;i<k;i++){if(n[i]>P||e[i]>P){ok=0;break;} r|=(u64)n[i]<<(4*i);r|=(u64)e[i]<<(4*(k+i));} if(ok)h.insert(r);}
 Set r(h.begin(),h.end());sort(r.begin(),r.end());return r;}
struct Type{Set S;int size;string code;};
struct State{Set F,U;string code;int last;bool dead=0;};
// insert keeping minimal ones
bool addState(vector<State>&v,State&&s){for(auto&t:v)if(!t.dead&&sub(t.F,s.F)&&sub(t.U,s.U))return 0;
 for(auto&t:v)if(!t.dead&&sub(s.F,t.F)&&sub(s.U,t.U))t.dead=1;v.push_back(move(s));return 1;}
int main(int argc,char**argv){k=atoi(argv[1]);P=atoi(argv[2]);int M=atoi(argv[3]);assert(2*k*4<=64);
 for(int i=0;i<2*k;i++){HI|=(u64)8<<(4*i);ADD|=(u64)(7-P)<<(4*i);}
 for(int p=1;p<=P;p++){u64 t=0;for(int i=0;i<2*k;i++)t|=(u64)p<<(4*i);TG[p]=t;}
 vector<vector<Type>>types(M+2);vector<vector<State>>st(M+1);
 st[0].push_back({Set{0},Set{0},"",0});
 int lastNonEmpty=0;
 for(int s=0;s<=M;s++){
  // states of size s: extend smaller states by one branch of size c
  for(int c=1;c<=s;c++){ int t=s-c; for(size_t ti=0;ti<types[c].size();ti++){Type&ty=types[c][ti];
     for(auto&q:st[t]){ if(q.dead)continue;
       Set N=sumset(q.U,ty.S); bool good=0; for(int p=1;p<=P;p++) if(binary_search(N.begin(),N.end(),TG[p])){good=1;break;}
       if(good)continue;
       State n{sumset(q.F,ty.S),uni(q.U,N),q.code+"("+ty.code+")",0}; addState(st[s],move(n));}}}
  int live=0;size_t mx=0;string ex;for(auto&q:st[s])if(!q.dead){live++;if(ex.empty())ex=q.code;}
  // planted types of size s+1
  vector<Type>&v=types[s+1];
  for(auto&q:st[s]){if(q.dead)continue; Set S=plant(q.F); Set t0=S; bool good=0; // a single branch alone
     for(int p=1;p<=P;p++) if(binary_search(S.begin(),S.end(),TG[p]))good=1;
     if(good)continue; bool dom=0;for(auto&t:v)if(sub(t.S,S)){dom=1;break;} if(dom)continue;
     v.erase(remove_if(v.begin(),v.end(),[&](const Type&t){return sub(S,t.S);}),v.end()); v.push_back({S,s+1,q.code});}
  size_t emp=0;for(auto&t:v){mx=max(mx,t.S.size());if(t.S.empty())emp++;}
  fprintf(stderr,"size %d: states %d, planted types(size %d) %zu, maxset %zu empty %zu  e.g. %s  t=%.0fs\n",s,live,s+1,v.size(),mx,emp,ex.c_str(),(double)clock()/CLOCKS_PER_SEC);
  if(live)lastNonEmpty=s;
  if(s>2*lastNonEmpty+2){printf("CLOSED k=%d P=%d: largest irreducible child bundle has %d edges\n",k,P,lastNonEmpty);return 0;}
 }
 printf("not closed by %d\n",M);}
