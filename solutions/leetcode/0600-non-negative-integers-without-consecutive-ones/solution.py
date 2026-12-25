class Solution:
    def findIntegers(self, n):
        a,b = 1,2
        f = []
        for _ in range(n.bit_length()):
            f.append(a)
            a,b = b,a+b
        ans = prev = 0
        for i in reversed(range(len(f))):
            bit = (n>>i)&1
            if bit:
                ans += f[i]
                if prev:
                    return ans
            prev = bit
        return ans+1
