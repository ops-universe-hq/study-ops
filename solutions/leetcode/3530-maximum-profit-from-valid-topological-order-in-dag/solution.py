class Solution:
    def maxProfit(self,n,edges,score):
        need = [0]*n
        for u,v in edges:
            need[v] |= 1<<u
        full = (1<<n)-1
        dp = [-1]*(full+1)
        dp[0] = 0
        for mask,val in enumerate(dp):
            if val<0: continue
            pos = mask.bit_count()+1
            bits = full^mask
            while bits:
                b = bits & -bits
                bits -= b
                i = b.bit_length()-1
                if need[i]&mask == need[i]:
                    nxt = mask|b
                    cand = val+score[i]*pos
                    if cand>dp[nxt]: dp[nxt]=cand
        return dp[-1]
