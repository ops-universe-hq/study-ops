class Solution:
    def countSubarray(self, arr, k):
        if k <= 1:
            return 0

        n = len(arr)
        prod = 1
        ans = 0
        left = 0

        for right in range(n):
            prod *= arr[right]
            while prod >= k and left <= right:
                prod //= arr[left]
                left += 1
            ans += right - left + 1

        return ans
