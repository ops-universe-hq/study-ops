class Solution {
public:
 bool canSegmentString(string s,vector<string>& words){
 vector<bool>ok(s.size()+1);
 ok[0]=true;
 for(int i=0;i<s.size();++i)if(ok[i])
 for(auto &v:words)
 if(s.compare(i,v.size(),v)==0)ok[i+v.size()]=true;
 return ok[s.size()];
 }
};
