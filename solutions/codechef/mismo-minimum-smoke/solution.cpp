#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;while(cin>>n){
 int p[105]={},f[105][105]={};
 for(int i=1;i<=n;i++){cin>>p[i];p[i]+=p[i-1];}
 for(int i=n-1;i>=0;--i)
 for(int j=i+2;j<=n;++j){
 f[i][j]=1000000000;
 for(int k=i+1;k<j;k++)
 f[i][j]=min(f[i][j],f[i][k]+f[k][j]+(p[k]-p[i])%100*((p[j]-p[k])%100));
 }
 cout<<f[0][n]<<endl;
 }
 return 0;
}
