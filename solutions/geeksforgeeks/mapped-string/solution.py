class Solution:
    def mapStr(self, n):
        if not hasattr(Solution,'fact'):
            a = [1]
            for i in range(1,100001):
                a.append(a[-1]*i%1000000007)
            Solution.fact = a
        return self.fact[n]
