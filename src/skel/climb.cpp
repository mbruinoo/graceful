// climb SEC K SEED < trees T' (v outermost, p = [ ]) : the tower "leaf or pair, at most K old arcs re-placed per step, always ready at p", as a beam search from the row with no smaller legal tree.
// Prints per tree: nodes, reached (yes / nodes reached), steps by kind: leaf with 0,1,2,3 arcs re-placed, pair with 0,1,2,3, and steps on the same tree (walks).  "no" means: not found in SEC seconds, not: impossible.
#include "mv.h"
struct Tr{int n,p;vector<int> par;vector<vector<int>> K;};
static bool rd(const string&c,Tr&t){t.n=0;t.p=-1;t.par.clear();t.K.clear();vector<int> S;for(char h:c){if(h=='('||h=='['){int u=t.n++;t.K.push_back({});t.par.push_back(S.empty()?-1:S.back());if(S.size())t.K[S.back()].push_back(u);if(h=='[')t.p=u;S.push_back(u);}else if(h==')'||h==']')S.pop_back();}return t.p>0&&t.n<MXN-4;}
struct Sub{const Tr*t;vector<char> in;int n;string code()const{string s;function<void(int)> f=[&](int u){int l=0;for(int c:t->K[u])if(in[c]){bool leaf=c!=t->p;for(int d:t->K[c])leaf&=!in[d];l+=leaf;}s+=u==t->p?'[':'(';s+=to_string(l);for(int c:t->K[u])if(in[c]){bool leaf=c!=t->p;for(int d:t->K[c])leaf&=!in[d];if(!leaf)f(c);}s+=u==t->p?']':')';};f(0);return s;}};
int main(int c,char**v){double SEC=atof(v[1]);int KM=atoi(v[2]);int seed=atoi(v[3]);vector<string> q;string l;while(getline(cin,l))if(l.size())q.push_back(l);
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t qi=0;qi<q.size();qi++){Tr t;if(!rd(q[qi],t))continue;mt19937_64 R(seed*7919+qi);double t0=omp_get_wtime();Sub S;S.t=&t;S.in.assign(t.n,0);int u=t.p;if(t.K[u].empty())continue;S.in[t.K[u][0]]=1;for(;u>=0;u=t.par[u])S.in[u]=1;int dv=0;for(int x:t.K[0])dv+=S.in[x];for(int x:t.K[0])if(dv<3&&!S.in[x]){S.in[x]=1;dv++;}S.n=count(S.in.begin(),S.in.end(),1);
   Sub S0=S;int bestall=0,tries=0;string fin;again:tries++;S=S0;
   G g;Tgt T;T.parse(S.code());int N=T.N;Arr a(N+1,-1);{int dep=0;for(int x=t.p;x>0;x=t.par[x])dep++;dep++;/*path nodes below v*/ int hi=N,lo=1;a[N]=0;a[N-1]=0;hi=N-2;int cur=0;for(int i=0;i<dep;i++){int nx=(i%2==0)?hi--:lo++;a[abs(nx-cur)]=min(nx,cur);cur=nx;}}
   vector<Arr> B;string msg;if(readyAt(a,T,g))B={a};else msg="start not ready";
   int cnt[2][4]={{0}},walks=0,best=S.n,stuck=0;
   auto score=[&](const Arr&b,int n){set<int> s;readyGaps(b,n,[&](int,int z){s.insert(z);});return (int)s.size();};
   while(B.size()&&S.n<t.n&&stuck<3&&omp_get_wtime()-t0<SEC){vector<int> op;for(int x=0;x<t.n;x++)if(!S.in[x]&&S.in[t.par[x]])op.push_back(x);
     map<u64,pair<vector<int>,Tgt>> O1,O2;for(int x:op){Sub s=S;s.in[x]=1;s.n++;Tgt z;z.parse(s.code());O1.insert({z.h[0],{{x},z}});}
     vector<int> nw;vector<Arr> C;int kd=-1,kk=0;
     {map<u64,vector<Arr>> H;for(auto&b:B)readyGaps(b,T.N,[&](int gp,int w){int n=T.N;Arr d(n+2,-1);for(int l=1;l<=n;l++){int x=b[l],y=x+l;x+=x>=gp;y+=y>=gp;d[y-x]=x;}int W=w>=gp?w+1:w;if(W==0&&gp==0)return;d[abs(W-gp)]=min(W,gp);for(auto&o:O1){int p=0;if(o.second.second.dv!=0)p=readyAt(d,o.second.second,g);if(p){H[o.first].push_back(d);break;}}});
      if(H.size()){vector<pair<double,u64>> z;for(auto&h:H)z.push_back({-(double)min<size_t>(h.second.size(),12)-(R()%1000)/250.0,h.first});sort(z.begin(),z.end());auto&h=H[z[0].second];C=h;nw=O1[z[0].second].first;T=O1[z[0].second].second;kd=0;kk=0;}}
     if(C.empty()){ // pairs, then re-placed arcs, cheap first; random targets and lines
      for(size_t i=0;i<op.size();i++){for(size_t j=0;j<=i;j++){Sub s=S;s.in[op[i]]=1;if(i!=j)s.in[op[j]]=1;else{if(t.K[op[i]].empty())continue;s.in[t.K[op[i]][0]]=1;}s.n+=2;Tgt z;z.parse(s.code());int o2=i!=j?op[j]:t.K[op[i]][0];O2.insert({z.h[0],{{op[i],o2},z}});}}
      vector<pair<vector<int>,Tgt>> L1,L2;for(auto&o:O1)L1.push_back(o.second);for(auto&o:O2)L2.push_back(o.second);
      for(int stage=0;stage<8&&C.empty();stage++){int J=stage%2==0?2:1,k=J==2?stage/2:stage/2+1;if(k>KM)continue;auto&L=J==1?L1:L2;shuffle(L.begin(),L.end(),R);long cap=stage<2?3000000:2000000;int tr=0;for(auto&o:L){if(C.size()||tr++>=(k==0?40:12)||omp_get_wtime()-t0>SEC)break;for(int e=0;e<3&&C.empty();e++){auto&b=B[R()%B.size()];set<Arr> seen;Stepper St(o.second,[&](const Arr&d,int){if(seen.insert(d).second)C.push_back(d);return C.size()>=30;},cap);St.rnd=&R;St.step(b,T.N,J,k);}
         if(C.size()){nw=o.first;T=o.second;kd=J-1;kk=k;}}}}
     if(C.size()){cnt[kd][kk]++;for(int x:nw)S.in[x]=1;S.n+=nw.size();best=max(best,S.n);stuck=0;}
     else{C=B;stuck++;}
     // spread by steps on the same tree
     if(KM>=2&&(C.size()<25||stuck)){set<Arr> have(C.begin(),C.end());int m=C.size();for(int e=0;e<(stuck?6:2);e++){Arr b=C[R()%m];int got=0;Stepper St(T,[&](const Arr&d,int){if(have.insert(d).second){C.push_back(d);got++;}return got>=25;},400000L*(1+stuck));St.rnd=&R;St.step(b,T.N,0,min(KM,2+(int)(R()%2)));}if((int)C.size()>m)walks++;}
     vector<pair<double,int>> z;for(size_t i=0;i<C.size();i++)z.push_back({-score(C[i],T.N)-(R()%1000)/300.0,(int)i});sort(z.begin(),z.end());vector<Arr> D;for(size_t i=0;i<z.size()&&i<40;i++)D.push_back(C[z[i].second]);B.swap(D);}
   bestall=max(bestall,best);if(S.n<t.n&&B.size()&&omp_get_wtime()-t0<SEC)goto again;if(S.n==t.n)fin=fmt(B[0],T,readyAt(B[0],T,g),g);
   #pragma omp critical
   {printf("%3d %s %3d  leaf %d %d %d %d pair %d %d %d %d walks %d  %.0fs try %d %s %s # %s\n",t.n,S.n==t.n?"yes":"no ",bestall,cnt[0][0],cnt[0][1],cnt[0][2],cnt[0][3],cnt[1][0],cnt[1][1],cnt[1][2],cnt[1][3],walks,omp_get_wtime()-t0,tries,msg.c_str(),q[qi].c_str(),fin.c_str());fflush(stdout);}
 }}
