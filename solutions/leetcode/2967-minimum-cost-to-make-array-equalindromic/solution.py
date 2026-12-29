class Solution:
    def minimumCost(self, nums):
        nums.sort()
        s = str(nums[len(nums)//2])
        n = len(s)
        prefix = int(s[:(n+1)//2])
        options = {10**(n-1)-1,10**n+1}
        for i in range(prefix-1,prefix+2):
            half = str(i)
            options.add(int(half+half[::-1][n%2:]))
        return min(sum(abs(x-y) for x in nums) for y in options if 0<y<10**9)
