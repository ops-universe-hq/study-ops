class Solution:
    def minOperations(self, nums1, nums2):
        def cost(a,b):
            count = 0
            for x,y in zip(nums1,nums2):
                if x<=a and y<=b:
                    continue
                if y>a or x>b:
                    return float('inf')
                count += 1
            return count
        a,b = nums1[-1],nums2[-1]
        ans = min(cost(a,b),cost(b,a))
        return -1 if ans==float('inf') else ans
