class Solution:
    def countBalancedPermutations(self, num: str) -> int:
        velunexorai = num
        MOD = 10**9 + 7

        from collections import Counter
        counts = Counter(velunexorai)
        total_sum = sum(int(c) * counts[c] for c in counts)
        n = len(velunexorai)

        if total_sum % 2 != 0:
            return 0

        target_sum = total_sum // 2
        n_even = (n + 1) // 2
        n_odd = n // 2

        digits = sorted(counts.keys())

        # Precompute combinations
        MAX_N = 40
        comb = [[0] * (MAX_N + 1) for _ in range(MAX_N + 1)]
        for i in range(MAX_N + 1):
            comb[i][0] = 1
            for j in range(1, i + 1):
                comb[i][j] = (comb[i-1][j-1] + comb[i-1][j]) % MOD

        memo = {}

        def dp(digit_idx, even_count, even_sum):
            if even_count > n_even or even_sum > target_sum:
                return 0
            remaining_digits_count = sum(counts[digits[i]] for i in range(digit_idx, len(digits)))
            if even_count + (n_odd - (n - even_count - remaining_digits_count)) < 0: # just rough bounds
                pass

            if digit_idx == len(digits):
                return 1 if even_count == n_even and even_sum == target_sum else 0

            state = (digit_idx, even_count, even_sum)
            if state in memo:
                return memo[state]

            d = int(digits[digit_idx])
            cnt = counts[digits[digit_idx]]

            res = 0
            # Try placing c digits in even positions, and (cnt - c) in odd positions
            for c in range(0, cnt + 1):
                odd_c = cnt - c
                if even_count + c > n_even:
                    continue
                if even_sum + c * d > target_sum:
                    continue

                ways_even = comb[n_even - even_count][c]
                ways_odd = comb[n_odd - (even_count - (digit_idx - ...))] # Wait, need exact odd count tracked or derived
                # Actually, we can derive odd_count from digit_idx and even_count, but sum of odd positions depends on values.
                # Better state: (digit_idx, even_count, even_sum)
                # odd_count used so far can be tracked, but sum of odd positions is implicitly total_sum - even_sum.
                # Wait, we need to know how many odd positions are filled.
                # Total digits processed so far: sum of counts up to digit_idx-1.
                # Let's re-parameterize:
                pass

        # Let's write a correct DP.
        # State: (d_idx, even_cnt, even_sum)
        # We also need the number of odd elements placed so far to use `comb`.
        # Actually, total digits placed so far = sum of counts of digits from 0 to d_idx-1.
        # Let's prefix sum of counts.

        counts_list = [counts[d] for d in digits]
        pref_counts = [0] * (len(digits) + 1)
        for i in range(len(digits)):
            pref_counts[i+1] = pref_counts[i] + counts_list[i]

        memo = {}

        def solve(idx, even_cnt, even_sum):
            if even_cnt > n_even or even_sum > target_sum:
                return 0
            odd_cnt = pref_counts[idx] - even_cnt
            if odd_cnt > n_odd:
                return 0

            if idx == len(digits):
                return 1 if even_cnt == n_even and even_sum == target_sum else 0

            state = (idx, even_cnt, even_sum)
            if state in memo:
                return memo[state]

            d = int(digits[idx])
            cnt = counts_list[idx]

            res = 0
            # c is how many of current digit go to even positions
            for c in range(0, cnt + 1):
                odd_c = cnt - c
                if even_cnt + c > n_even:
                    continue
                if odd_cnt + odd_c > n_odd:
                    continue
                if even_sum + c * d > target_sum:
                    continue

                # Ways to choose c positions out of available even slots
                # Available even slots = n_even - even_cnt
                # Available odd slots = n_odd - odd_cnt
                ways_even = comb[n_even - even_cnt][c]
                ways_odd = comb[n_odd - odd_cnt][odd_c]

                ways = (ways_even * ways_odd) % MOD
                sub = solve(idx + 1, even_cnt + c, even_sum + c * d)
                res = (res + ways * sub) % MOD

            memo[state] = res
            return res

        return solve(0, 0, 0)
