#include <bits/stdc++.h>
using namespace std;
int main(){
 int n,m; cin>>n; vector<long long>a(n);
 for(auto &v:a)cin>>v;
 cin>>m; vector<long long>b(m);
 for(auto &v:b)cin>>v;
 merge(a.begin(),a.end(),b.begin(),b.end(),ostream_iterator<long long>(cout," "));
}
