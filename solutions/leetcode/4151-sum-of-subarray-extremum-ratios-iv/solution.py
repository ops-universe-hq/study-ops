class Solution:
    def extremumRatioSum(self,nums):
        n=len(nums)
        high=max(nums)
        def links(indices,default):
            small=[default]*n
            big=[default]*n
            a=[]
            b=[]
            for i in indices:
                while a and nums[a[-1]]>nums[i]: a.pop()
                while b and nums[b[-1]]<nums[i]: b.pop()
                if a: small[i]=a[-1]
                if b: big[i]=b[-1]
                a.append(i)
                b.append(i)
            up=[big]
            for j in range(n.bit_length()):
                t=up[-1]
                up.append([t[x] if x!=default else default for x in t])
            return small,up
        left,L=links(range(n),-1)
        right,R=links(range(n-1,-1,-1),n)
        ans=n*(n+1)//2
        for i,x in enumerate(nums):
            l,r=left[i],right[i]
            a=b=i
            total=(i-l)*(r-i)
            for t in range(2*x,high+1,x):
                if a>l and nums[a]<t:
                    for row in reversed(L):
                        j=row[a]
                        if j>l and nums[j]<t: a=j
                    a=max(l,L[0][a])
                if b<r and nums[b]<t:
                    for row in reversed(R):
                        j=row[b]
                        if j<r and nums[j]<t: b=j
                    b=min(r,R[0][b])
                if a==l and b==r: break
                ans+=total-(i-a)*(b-i)
        return ans
