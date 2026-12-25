class Solution:
    def countVowelPermutation(self, n):
        a=e=i=o=u=1
        m = 10**9+7
        for _ in range(n-1):
            a,e,i,o,u = (e+i+u)%m,(a+i)%m,(e+o)%m,i,(i+o)%m
        return (a+e+i+o+u)%m
