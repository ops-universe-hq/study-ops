#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,k;cin>>n>>k;
 vector<long long>a(n+1),f(n+1,-(1LL<<60)),g(n+1);
 for(int i=1;i<=n;i++)cin>>a[i];
 f[k]=0;
 for(int i=k+1;i<=n;i++)
 f[i]=a[i]+max(f[i-1],f[i-2]);
 long long ans=0;
 for(int i=2;i<=n;i++){
 g[i]=g[i-1]+a[i-1];
 if(i>2)g[i]=max(g[i],g[i-2]+a[i-2]);
 }
 ans=g[k];
 for(int i=k;i<=n;i++)ans=max(ans,g[i]+f[i]);
 cout<<ans<<endl;
 return 0;
}
