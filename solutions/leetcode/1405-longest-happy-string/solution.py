class Solution:
    def longestDiverseString(self,a,b,c):
        counts={'a':a,'b':b,'c':c}
        s=''
        while True:
            for x in sorted(counts,key=counts.get,reverse=True):
                if counts[x] and not s.endswith(x+x):
                    counts[x]-=1
                    s+=x
                    break
            else: return s
