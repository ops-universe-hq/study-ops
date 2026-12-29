class Solution:
    def groupThePeople(self,groupSizes):
        groups={}
        ans=[]
        for i,size in enumerate(groupSizes):
            group=groups.setdefault(size,[])
            group.append(i)
            if len(group)==size: ans.append(groups.pop(size))
        return ans
