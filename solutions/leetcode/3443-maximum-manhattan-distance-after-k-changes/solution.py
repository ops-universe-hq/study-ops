class Solution:
    def maxDistance(self, s: str, k: int) -> int:
        ans = 0
        n = c = s_count = e = w = 0

        for char in s:
            if char == 'N': n += 1
            elif char == 'S': s_count += 1
            elif char == 'E': e += 1
            elif char == 'W': w += 1

            # Try all 4 pairs of dominant directions: (N/S, E/W)
            # For each pair, we want to maximize (vert_diff + horiz_diff)
            # using at most k changes.
            for v1, v2 in [(n, s_count), (s_count, n)]:
                for h1, h2 in [(e, w), (w, e)]:
                    # v1 is the dominant vertical direction, v2 is the minor
                    # We can change up to min(v2, k) minor directions to v1
                    # Remaining changes can be used on horizontal
                    changes_used_v = min(v2, k)
                    rem_k = k - changes_used_v

                    curr_v = v1 - v2 + 2 * changes_used_v

                    changes_used_h = min(h2, rem_k)
                    curr_h = h1 - h2 + 2 * changes_used_h

                    ans = max(ans, curr_v + curr_h)

        return ans
