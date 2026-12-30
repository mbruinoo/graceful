// Breed tiny labelling programs (the helm's pilot, 30 Dec 2026). g++ -O2 -fopenmp -o breed breed.cpp ; ./breed TREES SEED GENERATIONS [random]
// TREES: one tree per line "n a b a b ...". A program is a formula (postfix) scoring a move: give a free node v beside a numbered node p a free number x with an unused length.
// Builder: number 0 on a start node, then always the best-scoring move, never undone. A tree counts as done if some start node works. Bred on 8 to 10 nodes, read out on 11 to 13.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<float> P; typedef mt19937_64 R;
const char*F[]={"length","number","out","neighbours","leaf","below","depth","placed","central","longest","sameparent","up","parentleft","parentout"}; const int NF=14; // tokens 0..13 features, 20..25 ops, >=100 constants (value+200)
struct T{int n;vector<vector<int>>g;vector<float>cen;vector<vector<int>>sub;};
int subf(T&t,int r,int v,int p){int s=1;for(int w:t.g[v])if(w!=p)s+=subf(t,r,w,v);return t.sub[r][v]=s;}
float ev(const P&p,const float*f){float s[32];int k=0;for(float t:p){if(t<20)s[k++]=f[(int)t];else if(t>=100)s[k++]=t-200;else{float b=s[--k],a=s[k-1];int o=t-20;s[k-1]=o==0?a+b:o==1?a-b:o==2?a*b:o==3?max(a,b):o==4?min(a,b):(a>b?1.f:0.f);}}return s[0];}
int build(const T&t,const P&p,int r,vector<int>*out=0){int n=t.n,N=n-1;vector<int>x(n,-1),par(n,-1),dep(n);uint64_t un=1,ul=0;x[r]=0;int last=-1;
  for(int k=1;k<n;k++){float best=-1e30;int bv=-1,bx=0,bp=0,ml=N;while(ul>>ml&1)ml--;
    for(int q=0;q<n;q++)if(x[q]>=0){int left=0;for(int v:t.g[q])left+=x[v]<0;if(left)for(int v:t.g[q])if(x[v]<0)for(int y=0;y<=N;y++)if(!(un>>y&1)){int l=abs(y-x[q]);if(ul>>l&1)continue;
      float f[NF]={float(l)/N,float(y)/N,abs(2*y-N)/float(N),float(t.g[v].size()),float(t.g[v].size()==1),float(t.sub[r][v])/n,float(dep[q]+1)/n,float(k)/n,t.cen[v],float(l==ml),float(q==last),float(y>x[q]),float(left),abs(2*x[q]-N)/float(N)};
      float s=ev(p,f);if(s>best){best=s;bv=v;bx=y;bp=q;}}}
    if(bv<0)return k;x[bv]=bx;un|=1ull<<bx;ul|=1ull<<abs(bx-x[bp]);dep[bv]=dep[bp]+1;last=bp;}
  if(out)*out=x;return n;}
bool done(const T&t,const P&p,float*part=0){float m=0;for(int r=0;r<t.n;r++){int k=build(t,p,r);m=max(m,float(k)/t.n);if(k==t.n){if(part)*part=1;return 1;}}if(part)*part=m;return 0;}
P rnd(R&g,int d){if(d==0||g()%4==0){if(g()%5==0)return{200.f+(int(g()%17)-8)*.25f};return{float(g()%NF)};}P a=rnd(g,d-1),b=rnd(g,d-1);a.insert(a.end(),b.begin(),b.end());a.push_back(20+g()%6);return a;}
pair<int,int> cut(const P&p,R&g){int e=g()%p.size(),need=1,i=e;for(;;i--){need+=p[i]>=20&&p[i]<100?1:-1;if(!need)break;}return{i,e+1};}
P mix(const P&a,const P&b,R&g){auto c=cut(a,g);P s;if(g()%3==0)s=rnd(g,2);else{auto d=cut(b,g);s.assign(b.begin()+d.first,b.begin()+d.second);}P o(a.begin(),a.begin()+c.first);o.insert(o.end(),s.begin(),s.end());o.insert(o.end(),a.begin()+c.second,a.end());return o;}
string str(const P&p){vector<string>s;for(float t:p){if(t<20)s.push_back(F[(int)t]);else if(t>=100){char b[20];snprintf(b,20,"%g",t-200);s.push_back(b);}else{string b=s.back();s.pop_back();string a=s.back();const char*o[]={" + "," - "," * "," max "," min "," > "};s.back()="("+a+o[int(t)-20]+b+")";}}return s[0];}
int main(int c,char**v){ifstream in(v[1]);string l;map<int,vector<T>>A;while(getline(in,l)){stringstream s(l);T t;s>>t.n;t.g.resize(t.n);int a,b;while(s>>a>>b){t.g[a].push_back(b);t.g[b].push_back(a);}
    t.sub.assign(t.n,vector<int>(t.n));for(int r=0;r<t.n;r++){subf(t,r,r,-1);}for(int r=0;r<t.n;r++){int d=0;for(int w=0;w<t.n;w++)if(w!=r)d+=t.sub[r][w];t.cen.push_back(float(t.n-1)/d);}A[t.n].push_back(t);}
  R g(atoi(v[2]));int G=atoi(v[3]),M=400;bool ro=c>4;vector<const T*>tr;int tn=getenv("TRAIN")?atoi(getenv("TRAIN")):0;for(int n:tn?vector<int>{tn}:vector<int>{8,9,10})for(auto&t:A[n])tr.push_back(&t);
  auto test=[&](const P&p){for(auto&[n,q]:A){int k=0;
    #pragma omp parallel for reduction(+:k)
    for(size_t i=0;i<q.size();i++)k+=done(q[i],p);printf(" %d:%d/%zu",n,k,q.size());}puts("");};
  if(atoi(v[2])==0&&c>4){P p;for(int i=4;i<c;i++)p.push_back(atof(v[i]));printf("%s\n  ",str(p).c_str());test(p);return 0;} // ./breed TREES 0 0 TOKENS: score one formula
  if(atoi(v[2])==0){printf("longest edge first ");test({0});printf("longest, then most neighbours ");test({9,203,22,3,20});return 0;}
  vector<P>X;for(int i=0;i<M;i++)X.push_back(rnd(g,3));P champ;float cb=-1;
  for(int e=0;e<G;e++){vector<float>S(M);
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<M;i++){float s=0,q;for(auto t:tr){s+=done(*t,X[i],&q);s+=.2*q;}S[i]=s/tr.size()/1.2-.0004*X[i].size();}
    int b=max_element(S.begin(),S.end())-S.begin();if(S[b]>cb+1e-6){cb=S[b];champ=X[b];int k=0;for(auto t:tr)k+=done(*t,champ);printf("generation %d: %d of %zu  %s\n",e,k,tr.size(),str(champ).c_str());fflush(stdout);}
    vector<P>Y{champ};while((int)Y.size()<M){auto pick=[&]{int a=g()%M;for(int j=0;j<4;j++){int b=g()%M;if(S[b]>S[a])a=b;}return a;};P q=ro?rnd(g,2+g()%3):mix(X[pick()],X[pick()],g);if(q.size()<=25)Y.push_back(q);}X=Y;}
  printf("CHAMPION %s\n",str(champ).c_str());test(champ);}
