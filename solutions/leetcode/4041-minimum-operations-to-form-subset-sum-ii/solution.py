class Solution:
    def minOperations(self,nums,sum):
        mask=(1<<(sum+1))-1
        dp=[1]
        best=300
        for x in nums:
            options={}
            d=0
            while x:
                y=x
                c=d
                while y<=sum and c<best:
                    options[y]=min(options.get(y,300),c)
                    c+=1
                    y*=2
                x//=2
                d+=1
            nxt=dp[:]+[0]*max(0,min(best,len(dp)+21)-len(dp))
            for v,c in options.items():
                for i,b in enumerate(dp):
                    if i+c>=best: break
                    nxt[i+c]|=(b<<v)&mask
            for i,b in enumerate(nxt):
                if b>>sum:
                    best=i
                    break
            if best==0: return 0
            dp=nxt[:best]
        return best if best<300 else -1
