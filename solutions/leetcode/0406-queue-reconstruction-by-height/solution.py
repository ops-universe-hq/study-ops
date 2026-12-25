class Solution:
    def reconstructQueue(self,people):
        out=[]
        for p in sorted(people,key=lambda p:(-p[0],p[1])):
            out.insert(p[1],p)
        return out
