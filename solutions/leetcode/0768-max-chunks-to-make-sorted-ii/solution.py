class Solution:
    def maxChunksToSorted(self, arr):
        left = right = ans = 0
        for a,b in zip(arr,sorted(arr)):
            left += a
            right += b
            ans += left==right
        return ans
