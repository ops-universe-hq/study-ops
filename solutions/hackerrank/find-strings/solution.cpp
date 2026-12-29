#include <bits/stdc++.h>
using namespace std;
struct State{array<int,26> go;int link=-1,len=0;long long cnt=0;State(){go.fill(-1);}};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 vector<State> st(1);
 auto extend=[&](int last,int c){
  int p=last;
  if(st[p].go[c]!=-1){int q=st[p].go[c];if(st[q].len==st[p].len+1)return q;int clone=st.size();st.push_back(st[q]);st[clone].len=st[p].len+1;while(p!=-1&&st[p].go[c]==q){st[p].go[c]=clone;p=st[p].link;}st[q].link=clone;return clone;}
  int cur=st.size();st.emplace_back();st[cur].len=st[last].len+1;
  while(p!=-1&&st[p].go[c]==-1){st[p].go[c]=cur;p=st[p].link;}
  if(p==-1)st[cur].link=0;
  else{int q=st[p].go[c];if(st[q].len==st[p].len+1)st[cur].link=q;else{int clone=st.size();st.push_back(st[q]);st[clone].len=st[p].len+1;while(p!=-1&&st[p].go[c]==q){st[p].go[c]=clone;p=st[p].link;}st[q].link=st[cur].link=clone;}}
  return cur;
 };
 int n;cin>>n;for(int i=0;i<n;i++){string s;cin>>s;int last=0;for(char c:s)last=extend(last,c-'a');}
 vector<int> order(st.size());iota(order.begin(),order.end(),0);sort(order.begin(),order.end(),[&](int a,int b){return st[a].len>st[b].len;});
 for(int v:order){for(int c=0;c<26;c++){int u=st[v].go[c];if(u!=-1)st[v].cnt+=1+st[u].cnt;}}
 int q;cin>>q;while(q--){long long k;cin>>k;if(k<1||k>st[0].cnt){cout<<"INVALID\n";continue;}string ans;int v=0;while(k>0){for(int c=0;c<26;c++){int u=st[v].go[c];if(u==-1)continue;long long block=1+st[u].cnt;if(k>block){k-=block;continue;}ans.push_back(char('a'+c));v=u;k--;break;}}cout<<ans<<'\n';}
}
