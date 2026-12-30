class Solution:
    def countMagicalPairs(self, s):
        n = len(s)
        left = {}
        right = {}
        nextpos = [n]*n
        for i in range(n-1,-1,-1):
            nextpos[i] = right.get(s[i],n)
            right[s[i]] = i
        ans = 0
        for i,c in enumerate(s):
            left[c] = i
            right[c] = nextpos[i]
            a = sorted(left.values(),reverse=True)+[-1]
            b = sorted(right.values())+[n]
            for j in range(len(a)-1):
                ans += (a[j]-a[j+1])*(b[j+1]-b[j])
        return ans
