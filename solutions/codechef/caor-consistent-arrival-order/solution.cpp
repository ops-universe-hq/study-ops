#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,k;cin>>n>>k;
 vector<vector<int>>p(k,vector<int>(n+1));
 vector<int>a(n),f(n,1);
 for(int i=0;i<k;i++)
 for(int j=0;j<n;j++){
 int x;cin>>x;p[i][x]=j;
 if(!i)a[j]=x;
 }
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){
 bool ok=true;
 for(int q=1;q<k;q++)if(p[q][a[j]]>p[q][a[i]]){ok=false;break;}
 if(ok)f[i]=max(f[i],1+f[j]);
 }
 cout<<*max_element(f.begin(),f.end());
 return 0;
}
