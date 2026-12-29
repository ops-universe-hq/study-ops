class Solution:
    def checkIfPrerequisite(self,numCourses,prerequisites,queries):
        n=numCourses
        reach=[0]*n
        for a,b in prerequisites: reach[a]|=1<<b
        for k in range(n):
            for i in range(n):
                if reach[i]>>k&1: reach[i]|=reach[k]
        return [bool(reach[a]>>b&1) for a,b in queries]
