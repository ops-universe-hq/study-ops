class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        def solve(a):
            if len(a)<=1:return a,0
            mid=len(a)//2;l,x=solve(a[:mid]);r,y=solve(a[mid:]);ans=x+y;j=0
            for v in l:
                while j<len(r) and v>2*r[j]:j+=1
                ans+=j
            out=[];i=j=0
            while i<len(l) and j<len(r):
                if l[i]<=r[j]:out.append(l[i]);i+=1
                else:out.append(r[j]);j+=1
            return out+l[i:]+r[j:],ans
        return solve(nums)[1]
