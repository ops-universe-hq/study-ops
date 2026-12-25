class Solution:
    def minMoves(self, nums: list[int], k: int) -> int:
        arr = []
        for i, x in enumerate(nums):
            if x == 1:
                arr.append(i - len(arr))

        n = len(arr)
        pfx = [0] * (n + 1)
        for i in range(n):
            pfx[i+1] = pfx[i] + arr[i]

        ans = float('inf')
        # We want to group k elements in arr
        # The median strategy: choose the middle element of the window as the target position
        for i in range(n - k + 1):
            j = i + k
            mid = i + k // 2
            median = arr[mid]

            # Cost for elements to the left of mid
            # sum(median - arr[l]) for l from i to mid
            left_cost = median * (mid - i) - (pfx[mid] - pfx[i])

            # Cost for elements to the right of mid
            # sum(arr[r] - median) for r from mid + 1 to j - 1
            right_cost = (pfx[j] - pfx[mid + 1]) - median * (j - (mid + 1))

            cost = left_cost + right_cost
            if cost < ans:
                ans = cost

        return ans
