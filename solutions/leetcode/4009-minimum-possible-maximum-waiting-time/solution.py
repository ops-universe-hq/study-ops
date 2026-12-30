class Solution:
    def minMaxWaitingTime(self,demand,fuel):
        dp={(fuel[0],fuel[1],0,0):0}
        ans=-1
        for x in demand:
            nxt={}
            for (a,b,u,v),w in dp.items():
                if a>=x:
                    key=a-x,b,x,max(0,v-u)
                    nxt[key]=min(nxt.get(key,inf),max(w,u))
                if b>=x:
                    key=a,b-x,max(0,u-v),x
                    nxt[key]=min(nxt.get(key,inf),max(w,v))
            if not nxt: break
            dp=nxt
            ans=min(dp.values())
        return ans
