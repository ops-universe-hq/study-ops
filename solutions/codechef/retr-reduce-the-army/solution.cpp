#include<bits/stdc++.h>
using namespace std;
int main(){
 map<int,int>f;
 function<int(int)>solve=[&](int x){
 if(x<=1)return 0;
 if(f.count(x))return f[x];
 return f[x]=1+min(x%2+solve(x/2),x%3+solve(x/3));
 };
 int n;while(cin>>n)cout<<solve(n)<<endl;
 return 0;
}
