#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,m;string s,t;cin>>n>>m>>s>>t;
 vector<int>a(n);
 long long rem[26]={};
 for(int i=0;i<n;i++){cin>>a[i];rem[s[i]-'a']+=a[i];}
 long long total[26];copy(rem,rem+26,total);
 vector<long long> z(m+1),u(m+1,1LL<<55);
 u[0]=0;z[0]=1LL<<55;
 for(int i=0;i<n;i++){
 int x=s[i]-'a';rem[x]-=a[i];
 for(int j=m;j>0;j--)if(t[j-1]==s[i]){
 z[j]=min(z[j]+a[i],z[j-1]);
 long long v=u[j-1]+total[x]-a[i];
 if(j<m){
 int y=t[j]-'a';
 v-=total[y]-rem[y];
 }
 u[j]=min(u[j],v);
 }
 }
 cout<<min(z[m],u[m]);
 return 0;
}
