class Solution:
    def kBitFlips(self, arr, k):
        n = len(arr)
        flipped = [0] * n
        valid_flips = 0
        ans = 0

        for i in range(n):
            if i >= k:
                valid_flips ^= flipped[i - k]

            if valid_flips ^ arr[i] == 0:
                if i + k > n:
                    return -1
                ans += 1
                valid_flips ^= 1
                flipped[i] = 1

        return ans
