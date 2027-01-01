#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n,m;cin>>n>>m;
 vector<int>f(n+1);f[0]=1;
 while(m--){
 int l,h;cin>>l>>h;
 vector<int>g(n+1);
 for(int i=0;i<=n;i++)
 for(int j=l;j<=min(i,h);j++)
 g[i]=(g[i]+f[i-j])%1000000007;
 f.swap(g);
 }
 cout<<f[n]<<endl;
 }
 return 0;
}
