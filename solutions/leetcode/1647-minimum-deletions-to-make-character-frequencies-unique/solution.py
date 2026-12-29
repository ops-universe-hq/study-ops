class Solution:
    def minDeletions(self,s):
        from collections import Counter
        seen=set()
        ans=0
        for v in Counter(s).values():
            while v and v in seen:
                v-=1
                ans+=1
            seen.add(v)
        return ans
