class NumArray:
    def __init__(self, nums):
        self.n=n=len(nums)
        self.t=t=[0]*n+nums
        for i in range(n-1,0,-1):
            t[i]=t[2*i]+t[2*i+1]
    def update(self, index, val):
        i=index+self.n
        t=self.t
        t[i]=val
        while i>1:
            i//=2
            t[i]=t[2*i]+t[2*i+1]
    def sumRange(self, left, right):
        l,r=left+self.n,right+self.n+1
        ans=0
        while l<r:
            if l%2:
                ans+=self.t[l]
                l+=1
            if r%2:
                r-=1
                ans+=self.t[r]
            l//=2
            r//=2
        return ans
