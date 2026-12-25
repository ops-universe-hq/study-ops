class Solution:
    def countSteppingNumbers(self, low: str, high: str) -> int:
        MOD = 10**9 + 7

        def count(s: str) -> int:
            memo = {}

            def dp(index: int, tight: bool, is_leading: bool, prev_digit: int) -> int:
                if index == len(s):
                    return 0 if is_leading else 1

                state = (index, tight, is_leading, prev_digit)
                if state in memo:
                    return memo[state]

                limit = int(s[index]) if tight else 9
                ans = 0

                for d in range(limit + 1):
                    new_tight = tight and (d == limit)
                    if is_leading:
                        if d == 0:
                            ans = (ans + dp(index + 1, new_tight, True, -1)) % MOD
                        else:
                            ans = (ans + dp(index + 1, new_tight, False, d)) % MOD
                    else:
                        if abs(d - prev_digit) == 1:
                            ans = (ans + dp(index + 1, new_tight, False, d)) % MOD

                memo[state] = ans
                return ans

            return dp(0, True, True, -1)

        def is_stepping(s: str) -> bool:
            for i in range(len(s) - 1):
                if abs(int(s[i]) - int(s[i+1])) != 1:
                    return False
            return True

        high_count = count(high)
        low_count = count(low)

        ans = (high_count - low_count + (1 if is_stepping(low) else 0)) % MOD
        return ans
