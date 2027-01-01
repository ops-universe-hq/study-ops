#include <bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n,l;cin>>n>>l;
 vector<int> f(n+1);f[0]=1;
 for(int i=2;i<=n;i+=2)
 for(int j=2;j<=min(i,l);j+=2)
 f[i]=(f[i]+f[i-j])%1000000007;
 cout<<f[n]<<endl;
 }
 return 0;
}
