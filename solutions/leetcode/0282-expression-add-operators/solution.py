class Solution:
    def addOperators(self, num, target):
        ans = []
        def dfs(i,path,total,last):
            if i == len(num):
                if total == target:
                    ans.append(path)
                return
            for j in range(i+1,len(num)+1):
                if j>i+1 and num[i]=='0':
                    break
                s = num[i:j]
                x = int(s)
                if not i:
                    dfs(j,s,x,x)
                else:
                    dfs(j,path+'+'+s,total+x,x)
                    dfs(j,path+'-'+s,total-x,-x)
                    dfs(j,path+'*'+s,total-last+last*x,last*x)
        dfs(0,'',0,0)
        return ans
