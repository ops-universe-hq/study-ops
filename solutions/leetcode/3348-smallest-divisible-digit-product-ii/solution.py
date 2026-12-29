class Solution:
    def smallestNumber(self, num, t):
        from math import gcd
        def tail(x):
            digits = []
            for d in range(9,1,-1):
                while x%d==0:
                    digits.append(str(d))
                    x //= d
            if x!=1:
                return None
            return ''.join(reversed(digits))
        suffix = tail(t)
        if suffix is None:
            return '-1'
        need = [t]
        for c in num:
            if c=='0':
                break
            need.append(need[-1]//gcd(need[-1],int(c)))
        n = len(num)
        if len(need)==n+1 and need[-1]==1:
            return num
        for i in range(min(len(need)-1,n-1),-1,-1):
            for d in range(int(num[i])+1,10):
                s = tail(need[i]//gcd(need[i],d))
                if len(s)<n-i:
                    return num[:i]+str(d)+s.rjust(n-i-1,'1')
        return suffix.rjust(n+1,'1')
