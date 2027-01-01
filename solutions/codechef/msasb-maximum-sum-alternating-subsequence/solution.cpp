#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;while(cin>>n){
 vector<long long>a(n),u(n,-1e15),v=u;
 for(auto&x:a)cin>>x;
 long long ans=u[0]=a[0];
 for(int i=1;i<n;i++){
 for(int j=0;j<i;j++){
 if(a[i]<a[j])v[i]=max(v[i],u[j]+a[i]);
 if(a[i]>a[j])u[i]=max(u[i],v[j]+a[i]);
 }
 ans=max(ans,max(u[i],v[i]));
 }
 cout<<ans<<endl;
 }
 return 0;
}
