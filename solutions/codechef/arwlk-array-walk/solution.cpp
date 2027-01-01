#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,k,z;
 while(cin>>n>>k>>z){
 vector<long long>a(n);for(auto&x:a)cin>>x;
 long long best=0,sum=0,ans=0;
 for(int j=0;j<=k;j++){
 sum+=a[j];
 if(j+1<n)best=max(best,a[j]+a[j+1]);
 int rem=k-j;
 if(rem%2==0&&rem/2<=z)ans=max(ans,sum+best*(rem/2));
 }
 cout<<ans<<endl;
 }
 return 0;
}
