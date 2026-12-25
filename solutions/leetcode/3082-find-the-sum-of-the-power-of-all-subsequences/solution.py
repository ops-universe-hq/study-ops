class Solution:
    def sumOfPower(self, nums: List[int], k: int) -> int:
        MOD = 10**9 + 7
        n = len(nums)

        dp = [0] * (k + 1)
        dp[0] = 1

        ans = 0

        for x in nums:
            # We iterate backwards to update the number of ways to form each sum
            # For each existing sum j (from k down to x), we can either not include x
            # or include x. If we include x, any subsequence of the remaining array
            # that summed to j - now also contributes to sum j.
            # Actually, using a 2D DP or tracking the power:
            # Let dp[j] be the sum of (2^(remaining elements) * number of ways to form sum j)
            # When we process a new element x:
            # For all j from k down to x:
            # new_dp[j] = dp[j] * 2 + dp[j - x]
            # Wait, let's derive carefully.
            pass

        # Let's use the standard DP approach:
        # dp[j] = number of subsequences of the processed elements that sum to j,
        # weighted by 2^(number of unprocessed elements).
        # Actually, it's easier to think of it as:
        # dp[j] stores the sum of 2^(n - i) for all subsets of the first i elements that sum to j? No.

        # Let's define dp[j] as: sum over all subsets of the *current* prefix that sum to j,
        # of 2^(number of elements not yet considered).
        # Wait, if we process elements one by one:
        # Initially, before any elements, dp[0] = 2^n, dp[j] = 0 for j > 0.
        # When we process element x:
        # For each sum j from k down to x:
        # dp[j] becomes dp[j] (without x) + dp[j - x] (with x, but wait, the 2 power changes).

        # Let's maintain dp[j] as the actual count of subsequences summing to j for the *subset of nums processed so far*,
        # and then at the end we multiply by 2 for each element not included?
        # No, the power of a subsequence $S$ is the number of subsequences of $S$ that sum to $k$.
        # Sum of powers over all subsequences $T$ of `nums`:
        # = sum_{T} (number of $S \subseteq T$ s.t. sum(S) = k)
        # = sum_{S: sum(S)=k} (number of $T$ such that $S \subseteq T$)
        # For a fixed valid subsequence $S$, the number of supersets $T$ of $S$ in `nums` is $2^{n - |S|}$.
        # So we want to compute:
        # sum_{S: sum(S)=k} 2^{n - |S|}

        # This can be computed with DP!
        # Let dp[j][c] be the number of subsequences with sum j and length c.
        # But $n \le 100$ and $k \le 100$, so we can use generating functions or DP.
        # dp[j] = array of size k+1, where dp[j] stores $\sum_{S: sum(S)=j} x^{|S|}$ evaluated at something?
        # No, we want $\sum_{S: sum(S)=k} 2^{n - |S|}$.

        # Let's maintain a DP table where dp[j] is a polynomial in variable $y$ (where $y=2^{-1}$? No).
        # Let dp[j] be $\sum_{S: sum(S)=j} 2^{-|S|}$.
        # Then at the end, the answer is $dp[k] \times 2^n \pmod{10^9+7}$.
        # Let's check this:
        # $\sum_{S: sum(S)=k} 2^{-|S|} \times 2^n = \sum_{S: sum(S)=k} 2^{n - |S|}$. This is exact!

        # Now, how does dp[j] update when we consider a new element `val`?
        # For each subsequence $S$ that sums to $j$:
        # We can either not include `val` (weight remains the same)
        # or include `val` (sum becomes $j + val$, length increases by 1, so weight is multiplied by $2^{-1}$).

        # So for a new element `val`:
        # For $j$ from $k$ down to `val`:
        # dp[j] = dp[j] + dp[j - val] * (1/2)
        # To avoid division modulo $10^9+7$, we can either use modular inverse of 2,
        # or we can scale everything by $2^n$ at the end,
        # or even simpler: keep counts with powers of 2.

        # Alternatively, let dp[j][c] be the number of subsequences with sum j and length c.
        # Since $c \le n \le 100$ and $k \le 100$, the state space is $100 \times 100 = 10,000$,
        # and each transition takes $O(1)$. Total time $O(n \cdot k \cdot n) = O(n^2 k)$,
        # which is $100^3 = 1,000,000$ operations. Very fast!

        # Let's use dp[j][c]: number of subsequences with sum j and length c.
        # dp[j][c] = dp[j][c] (not taking nums[i]) + dp[j - nums[i]][c - 1] (taking nums[i])

        # Base case:
        # dp[0][0] = 1, all other dp[j][c] = 0.

        # Dimensions: dp[j][c] for j from 0 to k, c from 0 to n.
        dp = [[0] * (n + 1) for _ in range(k + 1)]
        dp[0][0] = 1

        for x in nums:
            for j in range(k, x - 1, -1):
                for c in range(n, 0, -1):
                    dp[j][c] = (dp[j][c] + dp[j - x][c - 1]) % MOD

        ans = 0
        inv2 = [1] * (n + 1)
        # Precompute powers of 2 if needed, but we need 2^{n - c}.
        # 2^0, 2^1, ..., 2^n
        pow2 = [1] * (n + 1)
        for i in range(1, n + 1):
            pow2[i] = (pow2[i - 1] * 2) % MOD

        for c in range(n + 1):
            ways = dp[k][c]
            if ways > 0:
                term = (ways * pow2[n - c]) % MOD
                ans = (ans + term) % MOD

        return ans
