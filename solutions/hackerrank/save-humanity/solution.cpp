#include <bits/stdc++.h>
using namespace std;
vector<int> zfun(const string&s){int n=s.size();vector<int> z(n);for(int i=1,l=0,r=0;i<n;i++){if(i<=r)z[i]=min(r-i+1,z[i-l]);while(i+z[i]<n&&s[z[i]]==s[i+z[i]])z[i]++;if(i+z[i]-1>r){l=i;r=i+z[i]-1;}}return z;}
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int t;cin>>t;
 while(t--){
  string p,v;cin>>p>>v;int n=p.size(),m=v.size();
  if(m>n){cout<<"No Match!\n";continue;}
  auto f=zfun(v+"#"+p);reverse(p.begin(),p.end());reverse(v.begin(),v.end());auto b=zfun(v+"#"+p);
  bool any=false;
  for(int i=0;i+m<=n;i++){
   int left=min(m,f[m+1+i]);int right=min(m,b[m+1+n-i-m]);
   if(left+right>=m-1){if(any)cout<<' ';cout<<i;any=true;}
  }
  if(!any)cout<<"No Match!";cout<<'\n';
 }
}
