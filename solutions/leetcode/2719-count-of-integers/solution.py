class Solution:
    def count(self, num1: str, num2: str, min_sum: int, max_sum: int) -> int:
        MOD = 10**9 + 7

        def solve(s: str) -> int:
            memo = {}

            def dp(index: int, tight: bool, current_sum: int) -> int:
                if current_sum > max_sum:
                    return 0
                if index == len(s):
                    return 1 if min_sum <= current_sum <= max_sum else 0

                state = (index, tight, current_sum)
                if state in memo:
                    return memo[state]

                limit = int(s[index]) if tight else 9
                ans = 0
                for d in range(limit + 1):
                    ans = (ans + dp(index + 1, tight and (d == limit), current_sum + d)) % MOD

                memo[state] = ans
                return ans

            return dp(0, True, 0)

        def is_valid(s: str) -> bool:
            ds = sum(int(c) for c in s)
            return min_sum <= ds <= max_sum

        ans2 = solve(num2)
        ans1 = solve(num1)
        valid_num1 = 1 if is_valid(num1) else 0

        return (ans2 - ans1 + valid_num1) % MOD
