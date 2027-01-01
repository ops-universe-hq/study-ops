#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n;cin>>n;
 int p[49][49]={},f[49]={};
 while(n--){
 int a,b,x;cin>>a>>b>>x;
 p[a][b]=max(p[a][b],x);
 }
 for(int j=1;j<=48;j++)
 for(int i=0;i<j;i++)
 f[j]=max(f[j],f[i]+p[i][j]);
 cout<<f[48]<<endl;
 }
 return 0;
}
