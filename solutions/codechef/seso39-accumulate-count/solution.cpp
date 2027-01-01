#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,k;cin>>n;
 vector<int>a(n);
 for(int&x:a)cin>>x;
 cin>>k;
 vector<int>c(k);
 for(int x:a)++c[x];
 int sum=0;
 for(int f:c)cout<<(sum+=f)<<" ";
}
