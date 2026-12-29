class Solution:
    def countHomogenous(self,s):
        prev=''
        ans=run=0
        for x in s:
            run=run+1 if prev==x else 1
            ans+=run
            prev=x
        return ans%1000000007
