class Solution:
    def countEffective(self,nums):
        mod=10**9+7
        mask=0
        for x in nums: mask|=x
        size=1<<mask.bit_length()
        f=[0]*size
        for x in nums: f[x]+=1
        step=1
        while step<size:
            if mask&step:
                for i in range(0,size,2*step):
                    for j in range(i,i+step):
                        f[j+step]+=f[j]
            step*=2
        powers=[1]
        for _ in nums: powers.append(2*powers[-1]%mod)
        ans=0
        b=mask
        while b:
            v=powers[f[mask^b]]
            ans+=v if b.bit_count()%2 else -v
            b=(b-1)&mask
        return ans%mod
