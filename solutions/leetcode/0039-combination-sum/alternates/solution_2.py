class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        out=[]
        def dfs(i,left,path):
            if left==0:out.append(path[:]);return
            if i==len(candidates) or left<0:return
            dfs(i,left-candidates[i],path+[candidates[i]])
            dfs(i+1,left,path)
        dfs(0,target,[]);return out
