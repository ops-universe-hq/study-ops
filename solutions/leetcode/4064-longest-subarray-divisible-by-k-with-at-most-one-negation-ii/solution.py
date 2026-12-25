import bisect

class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i+1] = pref[i] + nums[i]

        ans = 0

        # Case 1: No negation needed
        min_idx = {}
        for j in range(n + 1):
            r = pref[j] % k
            if r in min_idx:
                ans = max(ans, j - min_idx[r])
            else:
                min_idx[r] = j

        # Case 2: Exactly one negation at index m (i <= m < j)
        pos = [[] for _ in range(k)]
        for i, val in enumerate(pref):
            pos[val % k].append(i)

        m_pos = [[] for _ in range(k)]
        for m in range(n):
            m_pos[(2 * nums[m]) % k].append(m)

        for r_i in range(k):
            list_i = pos[r_i]
            if not list_i:
                continue
            min_i = list_i[0]

            for r_b in range(k):
                list_m = m_pos[r_b]
                if not list_m:
                    continue

                r_j = (r_i + r_b) % k
                list_j = pos[r_j]
                if not list_j:
                    continue

                max_j = list_j[-1]
                if min_i >= max_j:
                    continue

                idx1 = bisect.bisect_left(list_m, min_i)
                idx2 = bisect.bisect_left(list_m, max_j)
                if idx1 < idx2:
                    ans = max(ans, max_j - min_i)

        return ans
