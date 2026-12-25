import math
from typing import List

class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        last = nums2[-1]

        # Base cost to transform each element of nums1 to the corresponding element in nums2[:n]
        base_ops = 0
        for i in range(n):
            base_ops += abs(nums1[i] - nums2[i])

        # The last element of nums2 must be produced by appending some nums1[i]
        # and then adjusting it to nums2[n].
        # Cost to append nums1[i] and adjust it to last is abs(nums1[i] - last) + 1.
        # But wait, nums1[i] is ALREADY being adjusted to nums2[i] with cost abs(nums1[i] - nums2[i]).
        # Can we pick an index i such that we also "choose" nums1[i] to be the one we duplicate?
        # When we duplicate nums1[i], we get a copy of nums1[i] in the array.
        # Then we change that copy to `last`.
        # The cost to change the copy from nums1[i] to `last` is abs(nums1[i] - last).
        # Plus 1 for the append operation.
        # So for a chosen i, the extra cost added (beyond transforming nums1[i] to nums2[i]) is:
        # 1 (for append) + abs(nums1[i] - last) - abs(nums1[i] - nums2[i]) ?
        # Wait, let's be precise.
        # Total cost for element i if it is NOT the one appended:
        #   abs(nums1[i] - nums2[i])
        # Total cost if element i IS the one appended:
        #   abs(nums1[i] - nums2[i]) + abs(nums1[i] - last) + 1
        # Wait, does the appended element have to be nums1[i] BEFORE or AFTER modification?
        # "Append nums1[i] to the end of the array." This means we append the current value of nums1[i].
        # If we do the adjustments first, nums1[i] becomes nums2[i]. Then appending it appends nums2[i].
        # Then we adjust that appended element from nums2[i] to `last`.
        # Cost: abs(nums1[i] - nums2[i]) [to fix nums1[i]]
        #       + 1 [to append]
        #       + abs(nums2[i] - last) [to adjust the appended copy to `last`].
        # Let's check:
        # Normal cost for all i: sum(abs(nums1[i] - nums2[i]))
        # Plus for the chosen i: 1 + abs(nums2[i] - last).
        # We want to minimize 1 + abs(nums2[i] - last) over all i from 0 to n-1.
        # Wait, is that always correct?
        # What if the best element to append is one where we don't strictly need nums1[i] to be close to nums2[i]?
        # We transform ALL n elements of nums1 to nums2[0..n-1]. That's mandatory.
        # One of them is also appended. When we append it, we append its current value (which can be anything, but we already pay abs(nums1[i] - nums2[i]) to make nums1[i] match nums2[i]).
        # Alternatively, we could append nums1[i] BEFORE modifying it?
        # If we append before modifying, we append nums1[i], then we modify nums1[i] to nums2[i] (cost abs(nums1[i]-nums2[i])), and we modify the appended copy to `last` (cost abs(nums1[i]-last)).
        # Total cost for this i: abs(nums1[i] - nums2[i]) + abs(nums1[i] - last) + 1.
        # Which one is better?
        # Case A (modify then append): abs(nums1[i] - nums2[i]) + abs(nums2[i] - last) + 1
        # Case B (append then modify): abs(nums1[i] - nums2[i]) + abs(nums1[i] - last) + 1
        # Actually, since we can modify nums1[i] to *anything* and then append, or append then modify,
        # notice that `last` is just a target value for the appended element.
        # We can also consider that we could append *any* nums1[i], and then adjust that appended copy to `last`.
        # The cost to adjust a value starting at nums1[i] to `last` is abs(nums1[i] - last).
        # Wait, if we modify nums1[i] to nums2[i], its value is nums2[i], then we append it (value nums2[i]), then adjust to `last` (cost abs(nums2[i] - last)).
        # If we append nums1[i] first, its value is nums1[i], then adjust to `last` (cost abs(nums1[i] - last)).
        # Since we are already paying abs(nums1[i] - nums2[i]) to transform nums1[i] to nums2[i] anyway,
        # we can just take the minimum over all i of:
        # min(abs(nums1[i] - last), abs(nums2[i] - last)) + 1.
        # Is that true? Let's check Example 3:
        # nums1 = [2], nums2 = [3, 4]. n = 1, last = 4.
        # base_ops = abs(2 - 3) = 1.
        # i = 0: nums1[0] = 2, nums2[0] = 3.
        # If we modify nums1[0] to 3 (cost 1), append it (cost 1), adjust to 4 (cost abs(3-4)=1). Total = 1 + 1 + 1 = 3.
        # Formula gives: base_ops + min(abs(2-4), abs(3-4)) + 1 = 1 + min(2, 1) + 1 = 1 + 1 + 1 = 3. Correct.

        # Wait, what if the optimal element to append is NOT one of the n elements directly,
        # but we can also choose an element whose target in nums2 is *between* nums1[i] and last?
        # Actually, can we pick *any* value from nums2[0...n-1] to be the source of the append?
        # Yes, we must choose one index i in 0..n-1 to be duplicated.
        # For that chosen i, we pay 1 for the append operation, plus the cost to bridge nums1[i] to nums2[i], plus the cost to bridge from something to `last`.
        # Specifically, we can choose to branch off at nums2[i] (after making nums1[i] equal to nums2[i]) or branch off directly from nums1[i].
        # Thus, the extra cost for choosing index i is:
        # min(abs(nums1[i] - last), abs(nums2[i] - last)) + 1.
        # Wait, is there any case where we don't even need to fully transform nums1[i] to nums2[i] if we append it?
        # No, nums1[i] is an element of nums1, its final destination in the first n elements of nums2 is nums2[i].
        # So nums1[i] MUST be transformed to nums2[i]. That costs abs(nums1[i] - nums2[i]).
        # Then we make a copy of it. The copy starts at whatever value nums1[i] had (if we copy before modifying) or nums2[i] (if we copy after modifying).
        # Then we transform that copy to `last`.
        # So the extra cost for index i is indeed min(abs(nums1[i] - last), abs(nums2[i] - last)) + 1.
        # Wait, can we also bridge via a value *between* nums1[i] and nums2[i]?
        # Since we modify nums1[i] step by step, its value passes through all integers between nums1[i] and nums2[i].
        # We could append it at *any* intermediate value!
        # If we append it at an intermediate value `x` (where `x` is between nums1[i] and nums2[i]),
        # the cost to reach `x` from nums1[i] is abs(nums1[i] - x).
        # Then we continue modifying nums1[i] to nums2[i] (remaining cost abs(x - nums2[i])).
        # And we modify the appended copy from `x` to `last` (cost abs(x - last)).
        # Total cost for this choice of `x`:
        #   abs(nums1[i] - x) + abs(x - nums2[i])  [which is abs(nums1[i] - nums2[i])]
        #   + 1 (append)
        #   + abs(x - last)
        # To minimize this over all possible intermediate `x` between nums1[i] and nums2[i],
        # we want to minimize abs(x - last) where `x` is in the interval [min(nums1[i], nums2[i]), max(nums1[i], nums2[i])].
        # The value of `x` in this interval that is closest to `last` is simply `last` clamped to the interval [min(nums1[i], nums2[i]), max(nums1[i], nums2[i])]!
        # Let `clamped_last` be `last` clamped between nums1[i] and nums2[i].
        # If `last` is already inside the interval, abs(clamped_last - last) = 0, so extra cost is just 0 + 1 = 1?
        # Wait! If `last` is inside the interval between nums1[i] and nums2[i], does that mean extra cost is 1?
        # Let's check: if `last` is between nums1[i] and nums2[i], we can just append when nums1[i] reaches `last`!
        # Then the copy is already at `last`, requiring 0 operations to reach `last`!
        # And the original nums1[i] continues to nums2[i].
        # In that case, the extra cost for the append is just 1 (just the append operation itself, 0 adjustment needed for the copy)!
        # Let's verify this logic:
        # If `last` is within [min(nums1[i], nums2[i]), max(nums1[i], nums2[i])], we can set `x = last`.
        # Then abs(x - last) = 0. The extra operations = 1 (just the append).
        # Otherwise, the best `x` is the endpoint of the interval closest to `last`, which gives abs(x - last) = min(abs(nums1[i] - last), abs(nums2[i] - last)).
        # So in general, for a fixed i, the extra operations needed (on top of base_ops) is:
        # If `last` is between nums1[i] and nums2[i] (inclusive): 1
        # Otherwise: 1 + min(abs(nums1[i] - last), abs(nums2[i] - last))

        base_ops = 0
        min_extra = float('inf')

        for i in range(n):
            u1 = nums1[i]
            u2 = nums2[i]
            base_ops += abs(u1 - u2)

            # Check if last is between u1 and u2
            if min(u1, u2) <= last <= max(u1, u2):
                extra = 1
            else:
                extra = 1 + min(abs(u1 - last), abs(u2 - last))

            if extra < min_extra:
                min_extra = extra

        return base_ops + min_extra
