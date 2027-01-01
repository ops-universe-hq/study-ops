#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,k;
 while(cin>>n>>k){
 vector<int>a(n),f(n+1,-1000000000);
 for(auto&x:a)cin>>x;
 f[0]=0;
 for(int i=0;i+k<=n;i++)if(f[i]>=0){
 int u[17]={},v=0;
 for(int j=i;j<n;j++){
 int x=a[j];
 for(int h=16;h>=0;h--)if((x>>h)&1){
 if(u[h])x^=u[h];
 else{u[h]=x;v=0;
 for(int t=16;t>=0;t--)v=max(v,v^u[t]);
 break;}
 }
 if(j+1-i>=k)f[j+1]=max(f[j+1],f[i]+v);
 }
 }
 cout<<f[n]<<endl;
 }
 return 0;
}
