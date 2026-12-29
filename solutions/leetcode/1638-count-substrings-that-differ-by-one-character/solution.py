class Solution:
    def countSubstrings(self,s,t):
        ans=0
        for k in range(1-len(t),len(s)):
            prev=last=-1
            for i,(a,b) in enumerate(zip(s[max(k,0):],t[max(-k,0):])):
                if a!=b: prev,last=last,i
                ans+=last-prev
        return ans
