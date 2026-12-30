class Solution:
    def minSetBits(self,nums,k):
        size=1<<max(nums).bit_length()
        full=size-1
        bad=bytearray(size)
        n=len(nums)
        pre=nums[:]
        suf=nums[:]
        for i in range(1,n):
            if i%k: pre[i]&=pre[i-1]
        for i in range(n-2,-1,-1):
            if (i+1)%k: suf[i]&=suf[i+1]
        for i in range(n-k+1):
            x=suf[i]&pre[i+k-1]
            if not x: return -1
            bad[x]=1
        b=1
        while b<size:
            for j in range(0,size,2*b):
                for i in range(j,j+b):
                    bad[i+b]|=bad[i]
            b*=2
        return min((full^i).bit_count() for i in range(size) if not bad[i])
