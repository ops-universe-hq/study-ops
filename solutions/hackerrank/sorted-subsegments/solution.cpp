#include <bits/stdc++.h>
using namespace std;
struct Seg{
 int n;vector<int>sum,lazy;Seg(int n):n(n),sum(4*n),lazy(4*n,-1){}
 void apply(int v,int l,int r,int x){sum[v]=(r-l+1)*x;lazy[v]=x;}
 void push(int v,int l,int r){if(lazy[v]<0||l==r)return;int mid=(l+r)/2;apply(v*2,l,mid,lazy[v]);apply(v*2+1,mid+1,r,lazy[v]);lazy[v]=-1;}
 void build(int v,int l,int r,const vector<int>&a,int threshold){lazy[v]=-1;if(l==r){sum[v]=a[l]>=threshold;return;}int mid=(l+r)/2;build(v*2,l,mid,a,threshold);build(v*2+1,mid+1,r,a,threshold);sum[v]=sum[v*2]+sum[v*2+1];}
 void setRange(int v,int l,int r,int ql,int qr,int x){if(ql>qr||qr<l||r<ql)return;if(ql<=l&&r<=qr){apply(v,l,r,x);return;}push(v,l,r);int mid=(l+r)/2;setRange(v*2,l,mid,ql,qr,x);setRange(v*2+1,mid+1,r,ql,qr,x);sum[v]=sum[v*2]+sum[v*2+1];}
 int query(int v,int l,int r,int ql,int qr){if(qr<l||r<ql)return 0;if(ql<=l&&r<=qr)return sum[v];push(v,l,r);int mid=(l+r)/2;return query(v*2,l,mid,ql,qr)+query(v*2+1,mid+1,r,ql,qr);}
};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,q,k;cin>>n>>q>>k;vector<int>a(n),values;for(int &x:a)cin>>x;values=a;sort(values.begin(),values.end());values.erase(unique(values.begin(),values.end()),values.end());
 vector<pair<int,int>> ops(q);for(auto &op:ops)cin>>op.first>>op.second;
 Seg tree(n);int lo=0,hi=(int)values.size()-1;
 while(lo<hi){int mid=(lo+hi+1)/2;tree.build(1,0,n-1,a,values[mid]);for(auto op:ops){int l=op.first,r=op.second;int ones=tree.query(1,0,n-1,l,r);tree.setRange(1,0,n-1,l,r-ones,0);tree.setRange(1,0,n-1,r-ones+1,r,1);}if(tree.query(1,0,n-1,k,k))lo=mid;else hi=mid-1;}
 cout<<values[lo]<<'\n';
}
