#include "fastcut.h"
// Seam: for every word of S with n nodes and every node: usable cut (either direction) into two pieces of >= m nodes?
// Grouped: outside the middle only (length, zeros, end letters, node position class) matter, but here every word is run in full.
unordered_map<string,array<u64,2>> G; // good pieces of 20..30 nodes: bit s for spine node / leaf of step s
bool gp(const string&p,int s,int lf){auto it=G.find(p);return it!=G.end()&&(it->second[lf]>>s&1);}
int main(int ac,char**a){int n=atoi(a[1]),m=atoi(a[2]); long wc=0,np=0,bad=0,sm=0; if(ac>3){ifstream f(a[3]);string p;int s,l;while(f>>p>>s>>l)G[p][l]|=1ull<<s;} string ex; 
  // split the words by their first letters for parallel generation
  vector<string> pre; { function<void(string,int,int)> g=[&](string s,int k,int p){ if(k>=22){pre.push_back(s);return;} int i=s.size(); g(s+'1',k+2,p); if(i==0)g(s+'0',k+1,p); else if(p<0||p==(i&1))g(s+'0',k+1,i&1);}; g("",0,-1);}
  #pragma omp parallel for schedule(dynamic,1) reduction(+:wc,np,bad,sm)
  for(size_t q=0;q<pre.size();q++){ string s=pre[q]; int par=-1; for(int i=1;i<(int)s.size();i++)if(s[i]=='0')par=i&1;
    function<void(int,int)> g=[&](int left,int p){ if(left==0){ string rv(s.rbegin(),s.rend()); if(rv<s)return; wc++; Ctx C,D;C.set(s);D.set(rv);int L=s.size(); 
        for(int lf=0;lf<2;lf++)for(int t=0;t<L;t++){ if(lf&&s[t]!='1')continue; np++; bool ok=false; for(int k=0;k<=10&&!ok;k++)for(int sg=-1;sg<=1&&!ok;sg+=2){int c=L/2+sg*k;if(c<4||c>L-4)continue;int x=C.pe[c]+C.po[c];if(x<m||n-x<m)continue;ok=t>c-1?C.usable(t,lf,c):D.usable(L-1-t,lf,L-c);}
          if(!ok)for(int c=4;c<=L-4&&!ok;c++){int x=C.pe[c]+C.po[c];if(x<m||n-x<m)continue;ok=C.usable(t,lf,c)||D.usable(L-1-t,lf,L-c);}
          if(!ok&&ac>3){ // allow known good pieces of 20 to 30 nodes
            for(int c=4;c<=L-4&&!ok;c++){int x=C.pe[c]+C.po[c],y=n-x;if(x<20||y<20)continue; bool r=C.usable(t,lf,c); 
              if(r) ok=(x>=31||gp(s.substr(0,c),c-1,0))&&(y>=31||gp(s.substr(c),t-c,lf));
              else if(D.usable(L-1-t,lf,L-c)) ok=(y>=31||gp(s.substr(c),0,0))&&(x>=31||gp(s.substr(0,c),t,lf)); }
            if(ok)sm++; }
          if(!ok){bad++;
          #pragma omp critical
          if(ex.empty())ex=s+" step "+to_string(t+1)+(lf?" leaf":"");} } return;}
      int i=s.size(); if(left>=2){s.push_back('1');g(left-2,p);s.pop_back();} 
      if(left==1){s.push_back('0');g(0,p);s.pop_back();} else if(p<0||p==(i&1)){s.push_back('0');g(left-1,i&1);s.pop_back();} };
    int k=0;for(char c:s)k+=c=='1'?2:1; g(n-k,par); }
  printf("n=%d pieces>=%d: words %ld pairs %ld (needing a good piece of 20-30: %ld) without a cut %ld %s\n",n,m,wc,np,sm,bad,ex.c_str()); }
