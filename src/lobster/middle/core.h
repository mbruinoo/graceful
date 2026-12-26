// Third tool, the core:  w = F M1 M2 E.  M1 takes the lowest places, F and E together (k nodes, mixed) the next ones, M2 the rest.
// Relative to M1 the sums inside F and E lie in 0..k-2 and miss exactly one value h; the three links F-M1, M1-M2, M2-E take the sums -1, h, k-1.
// F or E may be empty (then one link less, and nothing of 0..k-2 is missing).
#pragma once
#include "fast.h"
#include <mutex>
struct CoreSol{int h,U,V;}; // free sum, places of the last spine node of F and of the first one of E
static map<string,vector<CoreSol>> CM;static mutex cmu;
static vector<CoreSol> coresols(const string&F,const string&E,int es,int p,int q,int*sz){ // es = side of the first letter of E; p,q places of w's ends in the core (-1 if that part is empty)
 vector<int> sd;vector<vector<int>> nb;auto add=[&](int s,int par){sd.push_back(s);nb.push_back({});int v=sd.size()-1;if(par>=0){nb[v].push_back(par);nb[par].push_back(v);}return v;};
 int fl=-1,f0=-1,e0=-1,el=-1;auto word=[&](const string&w,int s,int&a,int&b){int pr=-1;for(char c:w){int v=add(s,pr);if(pr<0)a=v;pr=v;if(c>'0'){int m=add(1-s,v);if(c=='2')add(s,m);}s^=1;}b=pr;};word(F,0,f0,fl);word(E,es,e0,el);
 int k=sd.size();sz[0]=sz[1]=0;for(int s:sd)sz[s]++;vector<CoreSol> out;vector<int> at(k,-1);int who[2]={0,0};unsigned us=0;set<array<int,3>> R;
 vector<int> ord;{vector<char> d(k,0);auto push=[&](int v){if(v>=0&&!d[v]){d[v]=1;ord.push_back(v);}};push(f0);push(el);for(size_t i=0;i<ord.size();i++)for(int u:nb[ord[i]])push(u);for(int v=0;v<k;v++){push(v);}}
 int holes=(F.empty()||E.empty())?0:1;function<void(int,int)> rec=[&](int i,int miss){if(i==k){int h=-1;if(holes){for(int s=0;s<=k-2;s++)if(!(us>>s&1))h=s;}R.insert({h,fl<0?-1:at[fl],e0<0?-1:at[e0]});return;}
  int v=ord[i],s=sd[v];for(int x=0;x<sz[s];x++){if(who[s]>>x&1)continue;if(v==f0&&x!=p)continue;if(v==el&&x!=q)continue;unsigned a=0;bool ok=true;for(int u:nb[v])if(at[u]>=0){int t=x+at[u];if(t>k-2||((us|a)>>t&1)){ok=false;break;}a|=1u<<t;}if(!ok)continue;at[v]=x;who[s]|=1<<x;us|=a;rec(i+1,0);us&=~a;who[s]&=~(1<<x);at[v]=-1;}};
 rec(0,0);for(auto&a:R)out.push_back({a[0],a[1],a[2]});return out;}
struct Core{const Fast&Q;Core(const Fast&f):Q(f){}
 string desc;struct Sol{int a,c,b,e1,e2,f1,f2,rp,rq,h,U,V;}last;
 // word W (already in one of the four forms), F of a letters, E of b letters
 bool with(const Word&W,int p,int q,int a,int b){int L=W.L,T=(L-1)&1;if(a+b+2>L)return false;if(!W.cutok(a)||!W.cutok(L-b))return false;string F=W.w.substr(0,a),E=W.w.substr(L-b);int es=(L-b)&1;int ac=W.c(0,0,a)+W.c(0,L-b,L),bc=W.c(1,0,a)+W.c(1,L-b,L),k=ac+bc;int sc[2]={ac,bc};
  for(int c=a+1;c<L-b;c++){int m[2]={W.c(0,a,c),W.c(1,a,c)};int rp=p-m[0],rq=q-m[T];if((a&&rp<0)||(b&&rq<0))break;if((a&&rp>=ac)||(b&&rq>=sc[T]))continue;if(!a&&rp>=0)continue;if(!b&&rq<sc[T])continue;
   string key=F+"|"+E+"|"+char('0'+es)+","+to_string(a?rp:-1)+","+to_string(b?rq:-1);const vector<CoreSol>*S;{lock_guard<mutex> l(cmu);auto it=CM.find(key);if(it==CM.end()){int z[2];it=CM.emplace(key,coresols(F,E,es,a?rp:-1,b?rq:-1,z)).first;}S=&it->second;}
   int sF=a&1,sl=(c-1)&1,sr=1-sl,sE=(L-b-1)&1; // sides of M1's first and last, M2's first and last spine node
   for(auto&t:*S){ // links: M1-M2 gets c2, F-M1 gets c1, M2-E gets c3
    vector<int> v={-1};if(a&&b){v.push_back(t.h);}v.push_back(k-1);sort(v.begin(),v.end());do{int z=0;int c2=v[z++],c1=a?v[z++]:0,c3=b?v[z++]:0;
      int e1=a?t.U-1-c1:m[0]-1-p;             // depth of M1's first node (if F is empty it is w's first node)
      int f2=b?c3-t.V-sc[sE]:q-m[T]-sc[T];     // place of M2's last node
      if(e1<0||f2<0)continue;for(int e2=0;e2<m[sl];e2++){if(W.gaps&&e2>16)break;int f1=c2+1+e2-sc[sr];if(f1<0)continue;if(!W.ok(a,c,m[sF]-1-e1,m[sl]-1-e2))continue;if(!W.ok(c,L-b,f1,f2))continue;
       last={a,c,b,e1,e2,f1,f2,rp,rq,t.h,t.U,t.V};desc=F+" | "+W.w.substr(a,c-a)+"(depths "+to_string(e1)+","+to_string(e2)+") | "+W.w.substr(c,L-b-c)+"(places "+to_string(f1)+","+to_string(f2)+") | "+E+"  core places "+to_string(rp)+","+to_string(rq)+" links "+to_string(c1)+","+to_string(c2)+","+to_string(c3);return true;}
     }while(next_permutation(v.begin(),v.end()));}}
  return false;}
 // smallest core first; K = most nodes in F and E together
 bool run(int p,int q,int K,int*fo=0){for(int s=1;s<=K;s++)for(int f=0;f<4;f++){int P=f&2?Q.A-1-p:p,R=f&2?Q.B-1-q:q;if(f&1)swap(P,R);const Word&W=f&1?Q.R:Q.F;for(int a=0;a<W.L&&W.n(0,a)<=s&&(a==0||W.w[a-1]!='G');a++)for(int b=0;b<W.L&&W.n(0,a)+W.n(W.L-b,W.L)<=s&&(b==0||W.w[W.L-b]!='G');b++){if(W.n(0,a)+W.n(W.L-b,W.L)!=s)continue;if(with(W,P,R,a,b)){if(fo)*fo=f;return true;}}}return false;}
};
