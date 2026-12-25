class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        out=[]
        def dfs(path,rest):
            if not rest:out.append(path);return
            for i,x in enumerate(rest):dfs(path+[x],rest[:i]+rest[i+1:])
        dfs([],nums);return out
