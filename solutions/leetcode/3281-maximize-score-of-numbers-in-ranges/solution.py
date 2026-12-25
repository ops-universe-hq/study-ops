from typing import List

class Solution:
    def maxPossibleScore(self, start: List[int], d: int) -> int:
        start.sort()
        n = len(start)

        def check(score: int) -> bool:
            curr = start[0]
            for i in range(1, n):
                nxt = curr + score
                if nxt > start[i] + d:
                    return False
                curr = max(start[i], nxt)
            return True

        left = 0
        right = start[-1] + d - start[0]
        ans = 0

        while left <= right:
            mid = (left + right) // 2
            if check(mid):
                ans = mid
                left = mid + 1
            else:
                right = mid - 1

        return ans
