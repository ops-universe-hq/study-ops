class Solution:
    def kIncreasing(self, arr, k):
        from bisect import bisect_right
        ans = len(arr)
        for i in range(k):
            tails = []
            for x in arr[i::k]:
                j = bisect_right(tails,x)
                tails[j:j+1] = [x]
            ans -= len(tails)
        return ans
