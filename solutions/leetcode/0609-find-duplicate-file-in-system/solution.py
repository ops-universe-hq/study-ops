class Solution:
    def findDuplicate(self,paths):
        from collections import defaultdict
        groups=defaultdict(list)
        for path in paths:
            directory,*files=path.split()
            for f in files:
                name,data=f.split('(',1)
                groups[data].append(directory+'/'+name)
        return [v for v in groups.values() if len(v)>1]
