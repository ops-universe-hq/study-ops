from collections import deque

class Solution:
    def maximumRobots(self, chargeTimes: list[int], runningCosts: list[int], budget: int) -> int:
        n = len(chargeTimes)
        max_q = deque()
        left = 0
        current_sum = 0
        max_len = 0

        for right in range(n):
            current_sum += runningCosts[right]
            while max_q and chargeTimes[max_q[-1]] <= chargeTimes[right]:
                max_q.pop()
            max_q.append(right)

            k = right - left + 1
            while max_q and chargeTimes[max_q[0]] + k * current_sum > budget:
                if max_q[0] == left:
                    max_q.popleft()
                current_sum -= runningCosts[left]
                left += 1
                k = right - left + 1

            max_len = max(max_len, right - left + 1)

        return max_len
