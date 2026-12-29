class Solution:
    def findTheLongestSubstring(self,s):
        first={0:-1}
        mask=best=0
        for i,c in enumerate(s):
            j='aeiou'.find(c)
            if j>=0: mask^=1<<j
            best=max(best,i-first.setdefault(mask,i))
        return best
