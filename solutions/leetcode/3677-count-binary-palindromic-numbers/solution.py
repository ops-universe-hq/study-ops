class Solution:
    def countBinaryPalindromes(self,n):
        if n==0: return 1
        s=bin(n)[2:]
        m=len(s)
        a=s[:(m+1)//2]
        ans=1+sum(1<<((i-1)//2) for i in range(1,m))
        ans+=int(a,2)-(1<<(len(a)-1))
        return ans+int(a+s[:m//2][::-1]<=s)
