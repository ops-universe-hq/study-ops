class Solution:
    def countSuffix(self,nums,target):
        n=len(nums)
        a=nums+[0]+target
        z=[0]*len(a)
        l=r=0
        for i in range(1,len(a)):
            if i<r: z[i]=min(r-i,z[i-l])
            while i+z[i]<len(a) and a[z[i]]==a[i+z[i]]: z[i]+=1
            if i+z[i]>r: l,r=i,i+z[i]
        diff=Counter(nums)
        def add(x,t):
            diff[x]+=t
            if not diff[x]: del diff[x]
        ans=[]
        start=0
        for j,x in enumerate(target):
            if j and x>target[j-1]: start=j
            add(x,-1)
            if j>=n: add(target[j-n],1)
            k=j+1-n
            if k>=0:
                lo=max(0,start-k)
                hi=min(n-1,z[n+1+k])
                ans.append(0 if diff else max(0,hi-lo+1))
        return ans
