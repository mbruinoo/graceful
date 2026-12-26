// Referee A, weak place 2: do overlapping readings do harm on short words?  Concrete words with sides of about 2C+1 nodes, p,q at distance >= C, W the window of H or L.
// Letters are read at the five spots in RANDOM order, up to all of F from both ends and most of W, until my program accepts a layout; then every claim of the layout is looked up in the real word:
// cuts in order, piece sizes, read letters, ends on p and q, every sum 0..n-2 once, long pieces >= 20 nodes with a low or high pair that exists, small pieces and cores by a labelling.
// usage: short C words seed
#define main main_endown
#include "endown.cpp"
#undef main
mt19937_64 rg;
static vector<int> word(int L){vector<int> v;double x[2][3];for(auto&t:x)for(double&y:t){y=(rg()%1000+1)/1000.0;y*=y;}while((int)v.size()<L){int s=v.size()&1;double r=(rg()%10000)/10000.0*(x[s][0]+x[s][1]+x[s][2]);v.push_back(r<x[s][0]?0:r<x[s][0]+x[s][1]?1:2);string t;for(size_t i=v.size()-min<size_t>(6,v.size());i<v.size();i++)t+=char('0'+v[i]);if(!Engine::legal(t)){v.pop_back();for(int k=0;k<2&&!v.empty();k++)if(rg()%8==0)v.pop_back();v.push_back(rg()%3);t="";for(size_t i=v.size()-min<size_t>(6,v.size());i<v.size();i++)t+=char('0'+v[i]);if(!Engine::legal(t))v.pop_back();}}return v;}
int main(int c,char**av){int C=atoi(av[1]),N=atoi(av[2]);rg.seed(atoi(av[3]));CC=C;map<string,long> R;auto t0=time(0);
  auto bad=[&](const char*s){R[string("BAD ")+s]++;};
  for(int t=0;t<N&&time(0)-t0<45;t++){int n=(2*C+2)*4/7+rg()%(C/2+6);n+=n&1;auto l=word(n);string ws;for(int x:l)ws+=char('0'+x);if(!Engine::legal(ws))continue;vector<int>a{0},b{0};for(int i=0;i<n;i++){a.push_back(a[i]+cnt(l[i],i&1,0));b.push_back(b[i]+cnt(l[i],i&1,1));}
    int A=a[n],Bn=b[n];if(A<2*C+1||Bn<2*C+1||A>2*C+12||Bn>2*C+12)continue;R["words"]++;
    for(int p=C;p<=A-1-C;p++)for(int q=C;q<=Bn-1-C;q++)for(int I=1;I<n;I++){int j=-1;for(int x=I+1;x<=n;x++)if(a[x]-a[I]>p){j=x;break;}if(j<0)break;Case k;k.aR=A-a[j];k.bR=Bn-b[j];k.nR=k.aR+k.bR;k.da=a[j]-a[I]-p;k.db=b[j]-b[I]-q;k.H=k.db>0;k.sF=I&1;k.sL=(j-1)&1;
      if(k.H?k.nR>25:(k.nR>18||k.db+k.bR<1))continue;bool ok=true;for(int s=I+1;s<n&&ok;s++)for(int e=s+1;e<=n&&a[e-1]-a[s]<=p;e++)if(b[e]-b[s]>q){ok=false;break;}if(!ok)continue;
      if(k.H&&(k.db>2||cnt(l[I],I&1,1)<k.db)){bad("H first letter");continue;}
      if(rg()%12)continue;
      Engine e;e.init(k);for(int z=0;z<4;z++){int v[4]={a[I],b[I],p,q};if(v[z]<e.lb[z])bad("least size");}
      int mx[6]={I,I,j-I-1,j-I-1,n-j,0};bool done=false;
      // read f0 letters from the beginning of F and f1 before W, together often more than F has; 3 to 7 letters at both ends of W; all of R or its beginning
      int rd[6]={(int)(rg()%min(I+1,16)),0,(int)(3+rg()%5),(int)(3+rg()%5),(int)(rg()%2?n-j:rg()%(n-j+1)),0};if(rd[4]<n-j){rd[5]=rg()%(n-j-rd[4]+1);mx[5]=n-j-rd[4];}rd[1]=rg()%2?min(I,max(0,I-rd[0]+(int)(rg()%5))):rg()%min(I+1,8);if(rd[1]>14)rd[1]=14;
      for(int s=0;s<6;s++)for(int m=0;m<min(rd[s],mx[s]);m++){int at=s==0?m:s==1?I-1-m:s==2?I+m:s==3?j-1-m:s==4?j+m:n-1-m;e.st.s[s].push_back('0'+l[at]);}
      if(!e.possible()){bad("true word refused");continue;}e.kmax=4+rg()%2;done=e.layout(-1);
      if(!done){R["no layout from these letters"]++;continue;}
      R["layouts looked up"]++;if(e.st.s[5].size())R["of these: read from the end of w too"]++;int f0=e.st.s[0].size(),f1=e.st.s[1].size();if(f0+f1>I)R["of these: readings overlap in F"]++;if((int)(e.st.s[2].size()+e.st.s[3].size())>j-I)R["of these: readings overlap in W"]++;
      // positions of the cuts in the word
      int v[5]={a[I],b[I],p,q,1};auto E=[&](const Fm&f){int s=0;for(int i=0;i<5;i++)s+=f.v[i]*v[i];return s;};vector<int> ct;for(int i=0;i<e.k;i++){auto&B=e.B[e.cuts[i]];int at=B.seg==0?B.k:B.seg==1?I-B.k:B.seg==2?I+B.k:B.seg==3?j-B.k:B.seg==4?j+B.k:B.seg==5?n-B.k:-1;if(at<0||E(B.a)!=a[at]||E(B.b)!=b[at])bad("cut position");ct.push_back(at);}ct.push_back(n);
      bool order=true;for(int i=0;i<e.k;i++)if(ct[i]>=ct[i+1])order=false;if(!order){bad("cuts not in order");continue;}
      vector<int> used(A+Bn-1,0);vector<array<int,2>> of(e.NL+1,{0,0});for(int L=0;L<e.NL;L++){of[L+1]=of[L];for(int i=0;i<e.k;i++)if(e.lay[i]==L){of[L+1][0]+=a[ct[i+1]]-a[ct[i]];of[L+1][1]+=b[ct[i+1]]-b[ct[i]];}}
      auto put=[&](int s){if(s<0||s>=A+Bn-1||used[s]++)bad("sum twice");};
      for(int L=0;L<e.NL;L++){int o=of[L][0]+of[L][1],m=of[L+1][0]+of[L+1][1]-o;for(int x=0;x<=m-2;x++)if(!(e.core&&e.lay[0]==L&&x==e.ct->m))put(o+x);}
      for(int i=0;i+1<e.k;i++){int s=(ct[i+1]-1)&1,s2=ct[i+1]&1;put(of[e.lay[i]][s]+E(e.rv[i])+of[e.lay[i+1]][s2]+E(e.lv[i+1]));}
      for(int x:used)if(x!=1){bad("sum missing");break;}
      if(of[e.lay[0]][0]+E(e.lv[0])!=p||of[e.lay[e.k-1]][1]+E(e.rv[e.k-1])!=q)bad("ends");
      for(int i=0;i<e.k;i++){int x0=ct[i],x1=ct[i+1];int z[2]={a[x1]-a[x0],b[x1]-b[x0]};int L=E(e.lv[i]),Rr=E(e.rv[i]),s=x0&1,s2=(x1-1)&1;bool inc=e.core&&(i==0||i==e.k-1);
        if(e.P[i]->small){if(e.P[i]->txt!=ws.substr(x0,x1-x0))bad("small piece text");else if(!inc&&!memo.get(e.P[i]->txt,L,Rr))bad("small piece");}
        else{if(z[0]+z[1]<20)bad("long piece short");auto T=[&](int l0,int r0){int m=min(l0,r0),M=max(l0,r0);return m>=0&&m<=4&&(m>0||M>=5)&&!(s==s2&&l0==r0);};if(L<0||L>=z[s]||Rr<0||Rr>=z[s2])bad("place does not exist");if(!T(L,Rr)&&!T(z[s]-1-L,z[s2]-1-Rr))bad("pair not of T");}}
    }}
  printf("C=%d\n",C);for(auto&x:R)printf("  %s: %ld\n",x.first.c_str(),x.second);}
