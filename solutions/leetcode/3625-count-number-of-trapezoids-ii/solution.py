class Solution:
    def countTrapezoids(self,points):
        slopes=Counter()
        lines=Counter()
        centers=Counter()
        both=Counter()
        ans=0
        for (x,y),(u,v) in combinations(points,2):
            a,b=u-x,v-y
            g=gcd(a,b)
            if a<0 or a==0 and b<0: g=-g
            a//=g
            b//=g
            s=(a,b)
            line=(s,a*y-b*x)
            mid=(x+u,y+v)
            ans+=slopes[s]-lines[line]-centers[mid]+both[mid,s]
            slopes[s]+=1
            lines[line]+=1
            centers[mid]+=1
            both[mid,s]+=1
        return ans
