class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        n = len(s)
        zeros = []
        for i, ch in enumerate(s):
            if ch == '0':
                zeros.append(i)

        num_zeros = len(zeros)
        ans = 0

        # Precompute next zero indices or just use the zeros list
        # For each starting position i, we can iterate over the number of zeros z
        # z^2 <= ones => ones >= z^2
        # Since total length len = z + ones >= z + z^2

        # To optimize, we can fix the left endpoint i (or right endpoint)
        # Actually, iterating over all i and all possible counts of zeros z is efficient enough
        # if we jump from one zero to the next.

        # Let's iterate over each possible starting index i from 0 to n-1.
        # But wait, n up to 40,000. O(N^2) is too slow. We need something like O(N sqrt(N)).
        # Notice that number of zeros z can be at most ~ sqrt(N). sqrt(40000) = 200.
        # So for a fixed left endpoint, we only need to check z from 0 up to about 200.

        # Next zero array
        next_zero = [n] * (n + 1)
        curr = n
        for i in range(n - 1, -1, -1):
            if s[i] == '0':
                curr = i
            next_zero[i] = curr

        # Also let's precompute prefix sums of zeros or just use the zeros list
        # zeros contains indices of all '0's.

        # Better approach: Iterate over left endpoint i.
        # Find the index of the first zero at or after i, say zeros[k].
        # Zeros are at zeros[k], zeros[k+1], ...
        # For a fixed number of zeros `z`:
        # If z == 0:
        #   The substrings have 0 zeros. They are blocks of '1's.
        #   From each position i, the number of consecutive '1's is (next_zero[i] - i).
        #   All these substrings have 0 zeros and >= 0 ones, which is always dominant (0 >= 0^2).
        #   Wait, 0 ones? Substring of length 0? No, length >= 1.
        #   If substring has 0 zeros, it consists entirely of '1's. Number of ones = length >= 1. 0^2 = 0. 1 >= 0 is true.
        #   So all all-1 substrings are dominant. Number of such substrings starting at i is (next_zero[i] - i).

        # If z > 0:
        #   We need z zeros. The zeros will be at zeros[k], zeros[k+1], ..., zeros[k+z-1].
        #   The right endpoint j must be at least the last zero: `r_min = zeros[k+z-1]`.
        #   The right endpoint can extend up to the next zero minus 1: `r_max = next_zero[zeros[k+z-1] + 1] - 1` (or simply before the next zero after the z-th zero, which is `zeros[k+z] - 1`).
        #   So for a fixed `i` and fixed `z` (starting zero index `k` where `zeros[k] >= i`):
        #   The number of zeros is fixed to `z`.
        #   The minimum right endpoint to include `z` zeros is `min_j = zeros[k + z - 1]`.
        #   The maximum right endpoint before hitting the next zero is `max_j = (zeros[k + z] if k + z < num_zeros else n) - 1`.
        #   For any `j` in `[max(min_j, i + z*z - z + sum_ones_adjustment...), max_j]`:
        #   Wait, number of ones in `s[i...j]` is `(j - i + 1) - z`.
        #   We need `ones >= z * z`
        #   `==> (j - i + 1) - z >= z * z`
        #   `==> j >= i + z + z * z - 1`.
        #   So for a fixed `i` and `z`:
        #   The valid `j`'s must satisfy:
        #   1. `j >= i + z + z * z - 1` (for dominance)
        #   2. `j >= zeros[k + z - 1]` (to include at least `z` zeros, where `k` is the index of the first zero >= i)
        #   3. `j < (zeros[k + z] if k + z < num_zeros else n)` (so we don't include the `z+1`-th zero)
        #   4. `j >= i` (automatically satisfied if `z >= 1` and `z*z >= 0`? Wait, if `z=1`, `i + 1 + 1 - 1 = i + 1`, but `j` can start at `i` if `z=0`. For `z >= 1`, `i + z + z*z - 1 >= i` since `z + z*z - 1 >= 1 + 1 - 1 = 1 > 0`).

        for i in range(n):
            # z = 0 case
            nz = next_zero[i]
            ans += (nz - i)

            # Find the position in `zeros` array of the first zero >= i
            # We can use bisect
            import bisect
            k = bisect.bisect_left(zeros, i)

            # Now iterate over z >= 1
            z = 1
            while k + z - 1 < num_zeros:
                # z zeros are at zeros[k] to zeros[k+z-1]
                last_zero_pos = zeros[k + z - 1]
                next_zero_pos = zeros[k + z] if k + z < num_zeros else n

                # Condition on j:
                # j >= i + z + z*z - 1
                # j >= last_zero_pos
                # j < next_zero_pos

                lower_j = max(i + z + z * z - 1, last_zero_pos)
                upper_j = next_zero_pos - 1

                if lower_j <= upper_j:
                    ans += (upper_j - lower_j + 1)

                # Optimization: if lower_j >= n, we can break because increasing z will only increase lower_j
                if i + z + z * z - 1 >= n:
                    break

                z += 1

        return ans
