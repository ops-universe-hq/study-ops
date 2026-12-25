class Solution:
    def minimizeResult(self, expression: str) -> str:
        a,b=expression.split('+');best=10**20;ans=''
        for i in range(len(a)):
            for j in range(1,len(b)+1):
                value=(int(a[:i]) if i else 1)*(int(a[i:])+int(b[:j]))*(int(b[j:]) if j<len(b) else 1)
                if value<best:best=value;ans=a[:i]+'('+a[i:]+'+'+b[:j]+')'+b[j:]
        return ans
