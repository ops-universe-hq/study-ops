#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n;cin>>n;
 vector<int>h(n),q(n),f(n,1);
 for(int&x:h)cin>>x;
 for(int&x:q)cin>>x;
 for(int i=0;i<n;i++)
 for(int j=0;j<i;j++)
 if(h[i]>h[j]&&q[i]<q[j])
 f[i]=max(f[i],f[j]+1);
 cout<<*max_element(f.begin(),f.end())<<endl;
 }
 return 0;
}
