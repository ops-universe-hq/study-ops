class Solution:
    def countHillValley(self, nums: list[int]) -> int:
        a=[nums[0]]
        for x in nums[1:]:
            if x!=a[-1]:a.append(x)
        return sum((a[i]>a[i-1] and a[i]>a[i+1]) or (a[i]<a[i-1] and a[i]<a[i+1]) for i in range(1,len(a)-1))
