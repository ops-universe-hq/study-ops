class Solution:
    def minimumGroups(self,words):
        def rotate(s):
            n=len(s)
            a=s+s
            i,j,t=0,1,0
            while i<n and j<n and t<n:
                if a[i+t]==a[j+t]:
                    t+=1
                    continue
                if a[i+t]>a[j+t]:
                    i+=t+1
                    if i==j: i+=1
                else:
                    j+=t+1
                    if i==j: j+=1
                t=0
            k=min(i,j)
            return a[k:k+n]
        return len({(rotate(w[::2]),rotate(w[1::2])) for w in words})
