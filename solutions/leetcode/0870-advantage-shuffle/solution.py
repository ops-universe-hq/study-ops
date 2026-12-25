import collections

class Solution:
    def advantageCount(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1.sort()
        sorted_nums2 = sorted(nums2)

        assigned = collections.defaultdict(list)
        for x in sorted_nums2:
            assigned[x] = []

        unassigned = []

        i = 0
        for x in nums1:
            if x > sorted_nums2[i]:
                assigned[sorted_nums2[i]].append(x)
                i += 1
            else:
                unassigned.append(x)

        res = []
        for x in nums2:
            if assigned[x]:
                res.append(assigned[x].pop())
            else:
                res.append(unassigned.pop())

        return res
