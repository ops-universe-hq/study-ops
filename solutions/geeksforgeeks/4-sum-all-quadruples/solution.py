class Solution:
    def fourSum(self,arr,target):
        a=sorted(arr)
        out=[]
        n=len(a)
        for i,x in enumerate(a):
            if i and a[i-1]==x: continue
            if 4*x>target: break
            for j in range(i+1,n-2):
                if j>i+1 and a[j]==a[j-1]: continue
                t=target-x-a[j]
                if 2*a[j]>t: break
                if a[-1]+a[-2]<t: continue
                l,r=j+1,n-1
                while l<r:
                    v=a[l]+a[r]
                    if v<t: l+=1
                    elif v>t: r-=1
                    else:
                        out.append([x,a[j],a[l],a[r]])
                        l+=1
                        r-=1
                        while l<r and a[l]==a[l-1]: l+=1
        return out
