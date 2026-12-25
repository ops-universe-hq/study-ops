class Solution:
    def partition(self,s):
        out=[]
        def dfs(i,path):
            if i==len(s): out.append(path)
            for j in range(i+1,len(s)+1):
                a=s[i:j]
                if a==a[::-1]: dfs(j,path+[a])
        dfs(0,[])
        return out
