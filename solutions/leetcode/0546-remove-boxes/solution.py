class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:
        memo = {}

        def dp(l, r, k):
            if l > r:
                return 0

            # Optimization: compress adjacent identical boxes
            while l < r and boxes[l] == boxes[l + 1]:
                l += 1
                k += 1

            if (l, r, k) in memo:
                return memo[(l, r, k)]

            # Option 1: Remove the current group of boxes immediately
            res = (k + 1) * (k + 1) + dp(l + 1, r, 0)

            # Option 2: Find another box with the same color to merge with `boxes[l]`
            for m in range(l + 1, r + 1):
                if boxes[m] == boxes[l]:
                    res = max(res, dp(l + 1, m - 1, 0) + dp(m, r, k + 1))

            memo[(l, r, k)] = res
            return res

        return dp(0, len(boxes) - 1, 0)
