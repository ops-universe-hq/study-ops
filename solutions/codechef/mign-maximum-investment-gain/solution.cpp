#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;
 while(cin>>n){
 vector<long long>a(n);
 for(auto&x:a)cin>>x;
 int k=(n+1)/2;
 long long v=0;
 for(int j=0;j<k;j++)v+=a[n-1-2*j];
 long long ans=v;
 for(int i=0;i<k;i++){
 v+=a[2*i]-a[n-1-2*(k-i-1)];
 ans=max(ans,v);
 }
 cout<<ans<<endl;
 }
 return 0;
}
