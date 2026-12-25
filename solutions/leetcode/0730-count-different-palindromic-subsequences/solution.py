class Solution:
    def countPalindromicSubsequences(self, s):
        from functools import cache
        @cache
        def count(i,j):
            if i>j:
                return 0
            total = 0
            for c in 'abcd':
                a = s.find(c,i,j+1)
                if a<0:
                    continue
                b = s.rfind(c,i,j+1)
                total += 1 if a==b else 2+count(a+1,b-1)
            return total%1000000007
        return count(0,len(s)-1)
