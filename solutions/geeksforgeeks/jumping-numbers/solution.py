from collections import deque

class Solution:
    def jumpingNums(self, n: int) -> int:
        ans = 0
        q = deque()

        for i in range(1, 10):
            if i <= n:
                q.append(i)
                ans = max(ans, i)

        while q:
            num = q.popleft()
            last_digit = num % 10

            if last_digit > 0:
                next_num = num * 10 + (last_digit - 1)
                if next_num <= n:
                    q.append(next_num)
                    ans = max(ans, next_num)

            if last_digit < 9:
                next_num = num * 10 + (last_digit + 1)
                if next_num <= n:
                    q.append(next_num)
                    ans = max(ans, next_num)

        return ans
