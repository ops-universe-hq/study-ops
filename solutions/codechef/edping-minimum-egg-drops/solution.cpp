#include<bits/stdc++.h>
using namespace std;
int main(){
 int e,n;while(cin>>e>>n){
 vector<int>f(e+1);
 int k=0;
 while(f[e]<n){
 ++k;
 for(int i=e;i>0;--i)f[i]+=f[i-1]+1;
 }
 cout<<k<<endl;
 }
 return 0;
}
