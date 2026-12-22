// Run 10: aimed search. usage: gline SEC SEED < codes with leaf numbers, e.g. (1(5)([1](4))...) as printed by cover.py ; [ ] = p.  y is added on p.
// Prints every new kind of line (kind = which clean sets of 1 or 2 leaves there are, by node): the code, then T as slots: for every skeleton node in order "slot:leaf,leaf,..", y last.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
struct G{int s,N,p;vector<vector<int>>K;vector<int>L,par,x,rem;vector<vector<int>>lf;vector<char>us,ul;int ys,yd;long nodes,lim;mt19937_64 R;set<string> seen;string code;vector<string> out;
 vector<int> st;
 bool okb(int a,int b){int l=abs(a-b);bool o=min(a,b)<ys&&ys<max(a,b);return l>yd?o:!o;}
 void done(){st.assign(N+1,0);for(int u=1;u<s;u++)st[abs(x[u]-x[par[u]])]=min(x[u],x[par[u]]);for(int u=0;u<s;u++)for(int q:lf[u])st[abs(q-x[u])]=min(q,x[u]);st[yd]=min(ys,x[p]);
  vector<pair<int,int>> A;for(int w=1;w<s;w++)if(w!=p)for(int q:lf[w])A.push_back({q,w});
  auto cl=[&](int i,int j){int q=A[i].first,e=abs(q-x[A[i].second]),q2=j<0?-1:A[j].first,e2=j<0?0:abs(q2-x[A[j].second]);for(int l=1;l<=N;l++){int c=(st[l]<q&&q<st[l]+l),r=e<l;if(j>=0){c+=st[l]<q2&&q2<st[l]+l;r+=e2<l;}if(c!=r)return false;}return true;};
  set<string> V;for(int i=0;i<(int)A.size();i++){if(cl(i,-1))V.insert(to_string(A[i].second));for(int j=0;j<i;j++)if(cl(i,j))V.insert(to_string(A[j].second)+"+"+to_string(A[i].second));}
  if(getenv("DM")){int n=A.size();static vector<unsigned long long> W;
   #pragma omp critical(w)
   if(W.empty()){mt19937_64 q(5);vector<unsigned long long> t(300);for(auto&e:t)e=q();W=t;}
   vector<unsigned long long> h(n,0);for(int i=0;i<n;i++){int q=A[i].first,e=abs(q-x[A[i].second]);for(int l=1;l<=N;l++){int c=(st[l]<q&&q<st[l]+l),r=e<l;h[i]+=(unsigned long long)(long long)(c-r)*W[l];}}
   vector<int> d(s,0);auto put=[&]{string r="d";for(int u=1;u<s;u++)r+=to_string(d[u]);V.insert(r);};
   for(int i=0;i<n;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++){unsigned long long t=h[i]+h[j]+h[k];d[A[i].second]++;d[A[j].second]++;d[A[k].second]++;if(!t)put();for(int m=0;m<k;m++)if(t+h[m]==0){d[A[m].second]++;put();d[A[m].second]--;}d[A[i].second]--;d[A[j].second]--;d[A[k].second]--;}}
  string r;for(auto&q:V)r+=q+" ";if(!seen.insert(r).second||out.size()>200)return;r=code+" |";for(int u=0;u<s;u++){r+=" "+to_string(x[u])+":";{auto Q=lf[u];sort(Q.begin(),Q.end());for(size_t i=0;i<Q.size();i++)r+=(i?",":"")+to_string(Q[i]);}}out.push_back(r+" "+to_string(ys));}
 void deal(int d){if(++nodes>lim)return;while(d>0&&ul[d])d--;if(!d){done();return;}int o[40],k=0;for(int u=0;u<s;u++)if(rem[u])for(int z=0;z<2;z++){int q=z?x[u]+d:x[u]-d;if(q>0&&q<=N&&!us[q]&&okb(x[u],q))o[k++]=u*2+z;}
   shuffle(o,o+k,R);for(int i=0;i<k;i++){int u=o[i]/2,q=o[i]%2?x[u]+d:x[u]-d;us[q]=1;rem[u]--;lf[u].push_back(q);deal(d-1);lf[u].pop_back();rem[u]++;us[q]=0;if(nodes>lim)return;}}
 bool parse(const string&c){code=c;vector<int> S;K.clear();L.clear();par.clear();for(size_t i=0;i<c.size();){if(c[i]=='('||c[i]=='['){int u=K.size();K.push_back({});par.push_back(S.empty()?-1:S.back());if(S.size())K[S.back()].push_back(u);if(c[i]=='[')p=u;S.push_back(u);i++;int v=0;while(isdigit(c[i]))v=v*10+c[i++]-'0';L.push_back(v);}else{S.pop_back();i++;}}
   s=K.size();N=s;for(int l:L)N+=l;return true;}  // nodes of T = s + leaves + 1
 void go(double sec){double t0=omp_get_wtime();lim=2000;while(omp_get_wtime()-t0<sec){us.assign(N+1,0);ul.assign(N+1,0);x.assign(s,-1);lf.assign(s,{});rem=L;x[0]=0;us[0]=1;
   auto pick=[&]{int r=R()%10;if(r<4)return (int)(1+R()%6);if(r<8)return (int)(N-R()%6);return (int)(1+R()%N);};
   ys=1+R()%N;yd=1+R()%N;int pp=(R()&1)?ys+yd:ys-yd;if(pp<=0||pp>N)continue;us[ys]=us[pp]=1;ul[yd]=1;x[p]=pp;bool ok=true;
   for(int u=1;u<s&&ok;u++){int t=0;if(u!=p){do{x[u]=pick();}while((x[u]<1||x[u]>N||us[x[u]])&&++t<50);if(t>=50||x[u]<1){ok=false;break;}us[x[u]]=1;}int d=abs(x[u]-x[par[u]]);if(ul[d]||!okb(x[u],x[par[u]])){ok=false;break;}ul[d]=1;}
   if(!ok)continue;nodes=0;deal(N);}}
};
int main(int c,char**v){double sec=atof(v[1]);long seed=atol(v[2]);vector<string> S;string l;while(cin>>l)S.push_back(l);
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<S.size();i++){G g;g.R.seed(seed*1000003+i);g.parse(S[i]);g.go(sec);
  #pragma omp critical
  {for(auto&r:g.out)printf("%s\n",r.c_str());fflush(stdout);}}}
