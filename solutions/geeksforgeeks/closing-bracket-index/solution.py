class Solution:
    def closing(self, s, pos):
        depth = 0
        for i in range(pos,len(s)):
            depth += (s[i]=='[')-(s[i]==']')
            if depth==0:
                return i
