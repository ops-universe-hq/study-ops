class Solution:
    def longestCommonSubpath(self, n, paths):
        paths.sort(key=len)
        base = n+1
        mod = (1<<89)-1
        def ok(k):
            p = pow(base,k,mod)
            common = None
            for path in paths:
                seen = set()
                h = 0
                for i,x in enumerate(path):
                    h = h*base+x
                    if i>=k:
                        h -= path[i-k]*p
                    h %= mod
                    if i>=k-1 and (common is None or h in common):
                        seen.add(h)
                if not seen:
                    return False
                common = seen
            return True
        l,r = 0,len(paths[0])
        while l<r:
            m = (l+r+1)//2
            if ok(m):
                l = m
            else:
                r = m-1
        return l
