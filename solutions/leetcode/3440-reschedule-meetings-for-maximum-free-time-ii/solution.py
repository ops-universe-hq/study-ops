from typing import List

class Solution:
    def maxFreeTime(self, eventTime: int, startTime: List[int], endTime: List[int]) -> int:
        n = len(startTime)
        gaps = [0] * (n + 1)
        gaps[0] = startTime[0]
        for i in range(1, n):
            gaps[i] = startTime[i] - endTime[i - 1]
        gaps[n] = eventTime - endTime[n - 1]

        durations = [endTime[i] - startTime[i] for i in range(n)]

        pref_max = [0] * (n + 1)
        curr = 0
        for i in range(n + 1):
            curr = max(curr, gaps[i])
            pref_max[i] = curr

        suff_max = [0] * (n + 1)
        curr = 0
        for i in range(n, -1, -1):
            curr = max(curr, gaps[i])
            suff_max[i] = curr

        # Find the 3 largest gaps and their indices
        gap_with_idx = [(gaps[i], i) for i in range(n + 1)]
        gap_with_idx.sort(key=lambda x: x[0], reverse=True)

        ans = 0
        for i in range(n):
            d = durations[i]
            # Option A: Merge gap i and gap i+1 by moving meeting i
            combined = gaps[i] + gaps[i + 1] + d

            # Option B: Just merge gap i and gap i+1 without moving meeting i
            ans = max(ans, gaps[i] + gaps[i + 1])

            # Check if there is ANY gap other than i and i+1 that is >= d
            can_fit = False
            for g_val, g_idx in gap_with_idx:
                if g_val < d:
                    break
                if g_idx != i and g_idx != i + 1:
                    can_fit = True
                    break

            if can_fit:
                ans = max(ans, combined)

        return ans
