class Solution:
    def replace(self, s, idx, src, tar):
        out = []
        start = 0
        for i,a,b in sorted(zip(idx,src,tar)):
            if i>=start and s.startswith(a,i):
                out.extend([s[start:i],b])
                start = i+len(a)
        return ''.join(out)+s[start:]
