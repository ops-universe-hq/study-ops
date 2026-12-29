class Solution:
    def minGroupsForValidAssignment(self, nums):
        from collections import Counter
        counts = Counter(nums).values()
        for size in range(min(counts),0,-1):
            total = 0
            for n in counts:
                groups = (n+size)//(size+1)
                if groups*size>n:
                    break
                total += groups
            else:
                return total
