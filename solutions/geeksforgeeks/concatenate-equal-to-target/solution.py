class Solution:
    def countPairs(self, arr, target):
        from collections import Counter
        c = Counter(arr)
        ans = 0
        for i in range(1,len(target)):
            a,b = target[:i],target[i:]
            ans += c[a]*(c[b]-(a==b))
        return ans
