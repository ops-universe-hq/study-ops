class Solution:
    def originalDigits(self,s):
        from collections import Counter
        c=Counter(s)
        words='zero one two three four five six seven eight nine'.split()
        d=[0]*10
        for i,x in zip([0,2,4,6,8,3,5,7,1,9],'zwuxghfsoi'):
            d[i]=c[x]
            for ch in words[i]: c[ch]-=d[i]
        return ''.join(str(i)*v for i,v in enumerate(d))
