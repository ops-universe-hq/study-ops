class Solution:
    def lexPalindromicPermutation(self,s,target):
        count=Counter(s)
        mid=''.join(c for c,v in count.items() if v%2)
        if len(mid)>1: return ''
        for c in count: count[c]//=2
        def pal(h): return h+mid+h[::-1]
        best=''
        for i,c in enumerate(target[:len(s)//2]):
            for x in sorted(count):
                if x>c and count[x]:
                    count[x]-=1
                    best=pal(target[:i]+x+''.join(sorted(count.elements())))
                    count[x]+=1
                    break
            if not count[c]: return best
            count[c]-=1
        exact=pal(target[:len(s)//2])
        return exact if exact>target else best
