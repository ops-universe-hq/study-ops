class Solution:
    def countKReducibleNumbers(self, s, k):
        from math import comb
        n = len(s)
        steps = [0]*(n+1)
        for i in range(2,n+1):
            steps[i] = 1+steps[i.bit_count()]
        m = 1000000007
        ans = ones = 0
        for i,c in enumerate(s):
            if c=='1':
                left = n-i-1
                ways = 1
                for j in range(left+1):
                    if ones+j and steps[ones+j]<k:
                        ans += ways
                    ways = ways*(left-j)//(j+1)
                ones += 1
        return ans%m
