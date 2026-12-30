class Solution:
    def minStable(self,nums,maxC):
        n=len(nums)
        table=[nums]
        while 2**len(table)<=n:
            a=table[-1]
            step=1<<(len(table)-1)
            table.append([gcd(x,y) for x,y in zip(a,a[step:])])
        def feasible(w):
            j=w.bit_length()-1
            a=table[j]
            shift=w-(1<<j)
            i=cnt=0
            while i+w<=n:
                if gcd(a[i],a[i+shift])>1:
                    cnt+=1
                    if cnt>maxC: return False
                    i+=w
                else: i+=1
            return True
        l,r=0,n
        while l<r:
            mid=(l+r)//2
            if feasible(mid+1): r=mid
            else: l=mid+1
        return l
