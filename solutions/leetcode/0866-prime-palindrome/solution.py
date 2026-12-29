class Solution:
    def primePalindrome(self,n):
        from math import isqrt
        if 8<=n<=11: return 11
        for i in range(1,100000):
            s=str(i)
            x=int(s+s[-2::-1])
            if x<n or x<2: continue
            if x==2: return x
            if x%2 and all(x%d for d in range(3,isqrt(x)+1,2)):
                return x
