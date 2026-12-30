class Solution:
    def elevatorRequests(self,n,start,requests):
        a=[start]+sorted((x for x in requests if x<start),reverse=True)
        b=[start]+sorted(x for x in requests if x>start)
        m=len(b)
        left=[inf]*m
        right=[inf]*m
        left[0]=right[0]=0
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                rem=len(a)+m-1-i-j
                if i:
                    left[j]=min(left[j]+(a[i-1]-x)*rem,right[j]+(y-x)*rem)
                if j:
                    right[j]=min(right[j-1]+(y-b[j-1])*rem,left[j-1]+(y-x)*rem)
                elif i: right[j]=inf
        return min(left[-1],right[-1])
