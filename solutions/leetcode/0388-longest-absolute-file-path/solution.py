class Solution:
    def lengthLongestPath(self,input):
        sizes={0:0}
        ans=0
        for s in input.splitlines():
            name=s.lstrip(chr(9))
            d=len(s)-len(name)
            length=sizes[d]+len(name)
            if '.' in name: ans=max(ans,length)
            else: sizes[d+1]=length+1
        return ans
