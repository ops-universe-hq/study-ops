#include<bits/stdc++.h>
using namespace std;
int main(){
 string s;while(cin>>s){
 int n=s.size(),f[105][105]={};
 for(int i=n-1;i>=0;i--)
 for(int j=i;j<n;j++){
 f[i][j]=1+f[i+1][j];
 for(int k=i+1;k<=j;k++)if(s[k]==s[i])
 f[i][j]=min(f[i][j],f[i+1][k-1]+f[k][j]);
 }
 cout<<f[0][n-1]<<endl;
 }
 return 0;
}
