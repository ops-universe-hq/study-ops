#include<bits/stdc++.h>
using namespace std;
int main(){
 vector<int>a(100001);
 for(int i=1;i<=100000;i++)
 for(int j=i;j<=100000;j+=i)++a[j];
 int n;
 while(cin>>n){
 vector<int>f(300001);
 int ans=0;
 while(n--){
 int x;cin>>x;
 int v=max({f[x-1],f[x+1],f[2*x],f[3*x]});
 if(x%2==0)v=max(v,f[x/2]);
 if(x%3==0)v=max(v,f[x/3]);
 f[x]=max(f[x],v+a[x]);
 ans=max(ans,f[x]);
 }
 cout<<ans<<endl;
 }
 return 0;
}
