class Solution:
    def elevatorRequests(self,n,start,requests):
        last={}
        for t,x in requests: last[x]=max(last.get(x,0),t)
        a=list(last)
        m=len(a)
        full=(1<<m)-1
        dp=[[inf]*m for _ in range(full+1)]
        for i,x in enumerate(a): dp[1<<i][i]=max(last[x],abs(x-start))
        for mask in range(1,full):
            row=dp[mask]
            bits=mask
            while bits:
                b=bits&-bits
                bits-=b
                i=b.bit_length()-1
                rem=full^mask
                while rem:
                    c=rem&-rem
                    rem-=c
                    j=c.bit_length()-1
                    t=max(last[a[j]],row[i]+abs(a[i]-a[j]))
                    if t<dp[mask|c][j]: dp[mask|c][j]=t
        return min(dp[full])
