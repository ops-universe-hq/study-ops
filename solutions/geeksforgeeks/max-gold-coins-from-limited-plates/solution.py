class Solution:
    def maxCoins(self, t, a, b):
        ans = 0
        for value,n in sorted(zip(b,a),reverse=True):
            k = min(t,n)
            ans += k*value
            t -= k
            if not t:
                break
        return ans
