class Solution:
    def computeValue(self, n):
        mod = 1000000007
        if not hasattr(Solution,'fac'):
            f = [1]
            for i in range(1,200001):
                f.append(f[-1]*i%mod)
            Solution.fac = f
        f = self.fac
        return f[2*n]*pow(f[n]*f[n],mod-2,mod)%mod
