#include <bits/stdc++.h>
using namespace std;
struct Node{int go[10],fail=0,out=0;Node(){fill(go,go+10,-1);}};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 vector<Node> trie(1);string power="1";
 for(int p=0;p<=800;p++){
  int v=0;for(char c:power){int d=c-'0';if(trie[v].go[d]<0){trie[v].go[d]=trie.size();trie.emplace_back();}v=trie[v].go[d];}trie[v].out++;
  int carry=0;for(int i=(int)power.size()-1;i>=0;i--){int x=2*(power[i]-'0')+carry;power[i]=char('0'+x%10);carry=x/10;}if(carry)power.insert(power.begin(),char('0'+carry));
 }
 queue<int> q;for(int d=0;d<10;d++){int u=trie[0].go[d];if(u<0)trie[0].go[d]=0;else q.push(u);}
 while(!q.empty()){
  int v=q.front();q.pop();trie[v].out+=trie[trie[v].fail].out;
  for(int d=0;d<10;d++){int u=trie[v].go[d];if(u<0)trie[v].go[d]=trie[trie[v].fail].go[d];else{trie[u].fail=trie[trie[v].fail].go[d];q.push(u);}}
 }
 int t;cin>>t;while(t--){string s;cin>>s;int v=0;long long ans=0;for(char c:s){v=trie[v].go[c-'0'];ans+=trie[v].out;}cout<<ans<<'\n';}
}
