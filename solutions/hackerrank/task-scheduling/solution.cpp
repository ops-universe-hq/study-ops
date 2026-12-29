#include <bits/stdc++.h>
using namespace std;
struct Seg{int n;vector<long long>mx,lazy;const vector<long long>&v;Seg(const vector<long long>&vals):n(vals.size()),mx(4*n),lazy(4*n),v(vals){build(1,0,n-1);}void build(int x,int l,int r){if(l==r){mx[x]=-v[l];return;}int mid=(l+r)/2;build(x*2,l,mid);build(x*2+1,mid+1,r);mx[x]=max(mx[x*2],mx[x*2+1]);}void add(int x,int l,int r,int ql,int qr,long long z){if(qr<l||r<ql)return;if(ql<=l&&r<=qr){mx[x]+=z;lazy[x]+=z;return;}int mid=(l+r)/2;if(lazy[x]){mx[x*2]+=lazy[x];lazy[x*2]+=lazy[x];mx[x*2+1]+=lazy[x];lazy[x*2+1]+=lazy[x];lazy[x]=0;}add(x*2,l,mid,ql,qr,z);add(x*2+1,mid+1,r,ql,qr,z);mx[x]=max(mx[x*2],mx[x*2+1]);}};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n;cin>>n;vector<pair<long long,long long>>tasks(n);vector<long long> deadlines;deadlines.reserve(n);
 for(auto &task:tasks){cin>>task.first>>task.second;deadlines.push_back(task.first);}
 sort(deadlines.begin(),deadlines.end());deadlines.erase(unique(deadlines.begin(),deadlines.end()),deadlines.end());Seg tree(deadlines);
 for(auto task:tasks){int pos=lower_bound(deadlines.begin(),deadlines.end(),task.first)-deadlines.begin();tree.add(1,0,tree.n-1,pos,tree.n-1,task.second);cout<<max(0LL,tree.mx[1])<<'\n';}
}
