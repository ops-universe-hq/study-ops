import math
from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # For each element, find the max length of arithmetic subarray ending at i
        # and starting at i.
        # But since we can change AT MOST ONE element, we can merge two arithmetic subarrays
        # separated by at most one element.

        # Let's compute:
        # left[i]: max length of AP ending at i (exact AP)
        # right[i]: max length of AP starting at i (exact AP)

        left = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1
            else:
                left[i] = 2 if i >= 1 else 1

        right = [1] * n
        for i in range(n-2, -1, -1):
            if i + 2 < n and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1
            else:
                right[i] = 2 if i + 1 < n else 1

        ans = 0
        for i in range(n):
            ans = max(ans, left[i], right[i])
            if i > 0:
                ans = max(ans, left[i-1] + 1)
            if i < n - 1:
                ans = max(ans, right[i+1] + 1)

        # Now consider changing one element to bridge two segments.
        # Case 1: bridge nums[i-2] and nums[i] by changing nums[i-1]
        for i in range(2, n):
            d = nums[i] - nums[i-2]
            if d % 2 == 0:
                # We can set nums[i-1] = nums[i-2] + d // 2
                # Then we can combine left[i-2] and right[i] if they are compatible
                # Actually, left[i-2] ends at i-2 with some diff, but wait,
                # we need the diff to match d // 2.
                pass

        # Let's use a more systematic approach for max length with at most one change.
        # An AP is defined by its start and common difference, or we can check all possible diffs.
        # However, n is up to 10^5, so O(n^2) is too slow. We need O(n) or O(n log n).

        # Let's rethink:
        # We can compute the longest arithmetic sequence by grouping by difference? No, too many diffs.
        # Wait, if we change at most one element, any resulting AP can be formed by:
        # 1. Taking an existing AP (length L) -> max length found by left/right.
        # 2. Merging left[i-2] and right[i] by changing nums[i-1].
        #    For left[i-2] to be valid, it needs a difference. Let's call it d1.
        #    For right[i] to be valid, it needs a difference. Let's call it d2.
        #    If we change nums[i-1], can we connect left ending at i-2 (with diff d) and right starting at i (with diff d)?
        #    Specifically, we need nums[i] - new_val = new_val - nums[i-2] = d?
        #    Not necessarily d, but the new element can bridge them if (nums[i] - nums[i-2]) is even,
        #    and we set nums[i-1] = nums[i-2] + (nums[i] - nums[i-2]) // 2.
        #    In that case, the common difference becomes (nums[i] - nums[i-2]) // 2.
        #    Does left[i-2] have this difference? And does right[i] have this difference?
        #    left[i-2] ends at i-2, its last step has some diff. But to have a length > 1, the whole segment has a diff.
        #    Wait, left[i] is the max length of an AP *ending* at i. Does an AP ending at i-2 have a unique difference? Yes, if length >= 2, nums[i-2] - nums[i-3], etc.
        #    If length == 1, difference can be anything.

        # Let's refine the bridge at index `i-1`:
        # We want nums[i-2], new_val, nums[i] to form an AP of difference D = (nums[i] - nums[i-2]) / 2.
        # For this to extend left[i-2], left[i-2] must also have difference D (if left[i-2] >= 2).
        # For this to extend right[i], right[i] must also have difference D (if right[i] >= 2).
        # So length would be:
        # (left[i-2] if left[i-2]>=2 and diff matches else 1) + 1 (for new_val) + (right[i] if right[i]>=2 and diff matches else 1)
        # Wait, let's check carefully.

        for i in range(2, n):
            if (nums[i] - nums[i-2]) % 2 == 0:
                d = (nums[i] - nums[i-2]) // 2

                l_len = 1
                if left[i-2] >= 2:
                    # check if the AP ending at i-2 has difference d
                    # The difference of left[i-2] is nums[i-2] - nums[i-3]
                    if nums[i-2] - nums[i-3] == d:
                        l_len = left[i-2]
                elif left[i-2] == 1:
                    l_len = 1

                r_len = 1
                if right[i] >= 2:
                    # check if the AP starting at i has difference d
                    if nums[i+1] - nums[i] == d:
                        r_len = right[i]
                elif right[i] == 1:
                    r_len = 1

                # But wait, if left[i-2] == 1, can it contribute? If length is 1, it's just nums[i-2], which is already included in the bridge or can be part of the new AP of length 3 (nums[i-2], new_val, nums[i]).
                # Actually, if left[i-2] >= 2 and its diff == d, it contributes left[i-2].
                # If left[i-2] == 1, does it contribute 1? nums[i-2], new_val, numss[i] has length 3. So 1 + 1 + 1 = 3.
                # Formula for total length with bridge at i-1:
                # If left[i-2] >= 2 and nums[i-2] - nums[i-3] == d: l_part = left[i-2]
                # else: l_part = 1 (just nums[i-2])

                # Similarly for right:
                # If right[i] >= 2 and nums[i+1] - nums[i] == d: r_part = right[i]
                # else: r_part = 1 (just nums[i])

                # Total = l_part + 1 (for nums[i-1]) + r_part ... wait.
                # left[i-2] includes nums[i-2]. right[i] includes nums[i].
                # If we combine them with nums[i-1] in between:
                # length = l_part + 1 + r_part.
                # Let's trace: left[i-2] elements + nums[i-1] + right[i] elements.
                # Since left[i-2] ends at i-2 and right[i] starts at i, they don't overlap.

                current_len = 0
                l_val = left[i-2] if (left[i-2] == 1 or nums[i-2] - nums[i-3] == d) else 1
                r_val = right[i] if (right[i] == 1 or nums[i+1] - nums[i] == d) else 1

                # Wait, if left[i-2] >= 2, its elements are nums[i-2 - left[i-2] + 1 ... i-2].
                # Adding nums[i-1] and right[i...].
                total = l_val + 1 + r_val
                ans = max(ans, total)

        # Case 2: We can change nums[0] to match nums[1] and right[2] (if right[2] exists, etc., handled by right[1] + 1 or similar)
        # Actually, changing nums[0] or nums[n-1] can always extend right[1] or left[n-2] by 1.
        for i in range(n):
            ans = max(ans, left[i], right[i])

        # Also, changing one element can extend any segment of length L to L+1 (by matching neighbor) or to 2 (if isolated).
        # Our code already checks left[i-1] + 1 and right[i+1] + 1.

        return ans
