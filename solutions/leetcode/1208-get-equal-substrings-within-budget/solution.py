class Solution:
    def equalSubstring(self,s,t,maxCost):
        l=ans=0
        for i,(a,b) in enumerate(zip(s,t)):
            maxCost-=abs(ord(a)-ord(b))
            while maxCost<0:
                maxCost+=abs(ord(s[l])-ord(t[l]))
                l+=1
            ans=max(ans,i-l+1)
        return ans
