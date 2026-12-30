class Solution:
    def minOperations(self,nums,k,queries):
        a=[x//k for x in nums]
        pref=list(accumulate(a,initial=0))
        bad=list(accumulate((int((y-x)%k!=0) for x,y in pairwise(nums)),initial=0))
        vals=sorted(set(a))
        index={x:i for i,x in enumerate(vals)}
        tree=[]
        def build(arr,l,r):
            if l==r: return None
            m=(l+r)//2
            small,large=[],[]
            count,sums=[0],[0]
            for x in arr:
                if index[x]<=m: small.append(x)
                else: large.append(x)
                count.append(len(small))
                sums.append(sums[-1]+(x if index[x]<=m else 0))
            return count,sums,build(small,l,m),build(large,m+1,r)
        root=build(a,0,len(vals)-1)
        ans=[]
        for i,j in queries:
            if bad[i]!=bad[j]:
                ans.append(-1)
                continue
            total=pref[j+1]-pref[i]
            n=j-i+1
            target=n//2
            j+=1
            node=root
            l,r=0,len(vals)-1
            cnt=s=0
            while l<r:
                m=(l+r)//2
                c,v,left,right=node
                x,y=c[i],c[j]
                if cnt+y-x>target:
                    i,j=x,y
                    r=m
                    node=left
                else:
                    s+=v[j]-v[i]
                    cnt+=y-x
                    i,j=i-x,j-y
                    l=m+1
                    node=right
            ans.append(total-2*s+(2*cnt-n)*vals[l])
        return ans
