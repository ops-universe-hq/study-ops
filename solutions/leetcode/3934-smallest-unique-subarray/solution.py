class Solution:
    def smallestUniqueSubarray(self,nums):
        go=[{}]
        link=[-1]
        length=[0]
        count=[0]
        last=0
        for x in nums:
            cur=len(go)
            go.append({})
            length.append(length[last]+1)
            count.append(1)
            link.append(0)
            p=last
            last=cur
            while p!=-1 and x not in go[p]:
                go[p][x]=cur
                p=link[p]
            if p<0: continue
            q=go[p][x]
            if length[p]+1==length[q]:
                link[cur]=q
                continue
            clone=len(go)
            go.append(go[q].copy())
            length.append(length[p]+1)
            count.append(0)
            link.append(link[q])
            while p!=-1 and go[p].get(x)==q:
                go[p][x]=clone
                p=link[p]
            link[q]=link[cur]=clone
        ans=len(nums)
        for i in sorted(range(1,len(go)),key=length.__getitem__,reverse=True):
            count[link[i]]+=count[i]
            if count[i]==1: ans=min(ans,length[link[i]]+1)
        return ans
