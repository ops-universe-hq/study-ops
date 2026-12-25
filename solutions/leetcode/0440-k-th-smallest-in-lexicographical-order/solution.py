class Solution:
    def findKthNumber(self, n, k):
        prefix=1
        k-=1
        while k:
            a,b=prefix,prefix+1
            count=0
            while a<=n:
                count+=min(n+1,b)-a
                a*=10
                b*=10
            if count<=k:
                k-=count
                prefix+=1
            else:
                prefix*=10
                k-=1
        return prefix
