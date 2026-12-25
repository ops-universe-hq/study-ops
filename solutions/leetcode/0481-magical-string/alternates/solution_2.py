class Solution:
    def magicalString(self, n: int) -> int:
        if n<=0:return 0
        s=[1,2,2];read=2;digit=1
        while len(s)<n:
            s.extend([digit]*s[read]);digit=3-digit;read+=1
        return s[:n].count(1)
