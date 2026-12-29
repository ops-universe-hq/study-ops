class Solution:
    def rangeSum(self,nums,n,left,right):
        sums=[]
        for i in range(n):
            s=0
            for j in range(i,n):
                s+=nums[j]
                sums.append(s)
        sums.sort()
        return sum(sums[left-1:right])%1000000007
