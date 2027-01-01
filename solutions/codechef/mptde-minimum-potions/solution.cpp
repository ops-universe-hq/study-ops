#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,m,k;
 while(cin>>n>>m>>k){
 using P=pair<int,int>;
 P inf={n+1,m+1};
 vector<P>f(k+1,inf);
 f[0]={0,0};
 while(n--){
 int x;cin>>x;
 for(int j=k;j>=0;j--){
 auto [p,v]=f[j];
 P t=inf;
 if(x<=m&&p<inf.first)t=(v+x>m?P{p+1,x}:P{p,v+x});
 f[j]=j?min(t,f[j-1]):t;
 }
 }
 int ans=min_element(f.begin(),f.end())->first;
 cout<<(ans==inf.first?-1:ans)<<endl;
 }
 return 0;
}
