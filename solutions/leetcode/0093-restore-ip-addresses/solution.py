class Solution:
    def restoreIpAddresses(self, s):
        ans=[]
        def dfs(i,a):
            if len(a)==4:
                if i==len(s): ans.append('.'.join(a))
                return
            for j in range(i+1,min(i+3,len(s))+1):
                x=s[i:j]
                if str(int(x))==x and int(x)<256:
                    dfs(j,a+[x])
        dfs(0,[])
        return ans
