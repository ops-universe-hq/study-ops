class Solution:
    def specialPalindrome(self,n):
        s=str(n)
        ans=inf
        for mask in range(1,512):
            digits=[i for i in range(1,10) if mask>>(i-1)&1]
            odds=[str(i) for i in digits if i%2]
            length=sum(digits)
            if len(odds)>1 or length<len(s) or length>len(str(ans)) and ans!=inf: continue
            center=''.join(odds)
            a=''.join(str(i)*(i//2) for i in digits)
            def go(prefix,left):
                if length==len(s) and prefix<s[:len(prefix)]: return inf
                if not left:
                    v=int(prefix+center+prefix[::-1])
                    return v if v>n else inf
                for j,c in enumerate(left):
                    if j and left[j-1]==c: continue
                    v=go(prefix+c,left[:j]+left[j+1:])
                    if v!=inf: return v
                return inf
            ans=min(ans,go('',a))
        return ans
