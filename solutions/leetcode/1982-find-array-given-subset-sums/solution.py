class Solution:
    def recoverArray(self, n, sums):
        from collections import Counter
        a = sorted(sums)
        ans = []
        for _ in range(n):
            d = a[1]-a[0]
            count = Counter(a)
            lo,hi = [],[]
            for x in a:
                if count[x]:
                    count[x] -= 1
                    count[x+d] -= 1
                    lo.append(x)
                    hi.append(x+d)
            if 0 in lo:
                a = lo
                ans.append(d)
            else:
                a = hi
                ans.append(-d)
        return ans
