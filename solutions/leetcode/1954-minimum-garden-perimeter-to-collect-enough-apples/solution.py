class Solution:
    def minimumPerimeter(self, neededApples: int) -> int:
        def totalApples(n: int) -> int:
            return 2 * n * (n + 1) * (2 * n + 1)

        left = 1
        right = 100000
        ans = right

        while left <= right:
            mid = (left + right) // 2
            if totalApples(mid) >= neededApples:
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        return 8 * ans
