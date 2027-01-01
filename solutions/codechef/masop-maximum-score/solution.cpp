#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,x,y,z;
 while(cin>>n>>x>>y>>z){
 vector<int>a(n);for(int&v:a)cin>>v;
 vector<long long>f(y+1,-(1LL<<60));f[0]=0;
 for(long long v:a){
 int b;cin>>b;
 for(int j=min(x+z,y);j>=0;j--){
 f[j]-=b;
 if(!j)continue;
 int t=x+z-j,u=min({x,z,t/2});
 f[j]=max(f[j],f[j-1]+v*(y-j)*u*(t-u));
 }
 }
 long long m=1000000007;
 cout<<(*max_element(f.begin(),f.end())%m+m)%m<<endl;
 }
 return 0;
}
