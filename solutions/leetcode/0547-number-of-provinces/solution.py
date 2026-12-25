class Solution:
    def findCircleNum(self,isConnected):
        unseen=set(range(len(isConnected)))
        total=0
        while unseen:
            total+=1
            stack=[unseen.pop()]
            while stack:
                i=stack.pop()
                for j,v in enumerate(isConnected[i]):
                    if v and j in unseen:
                        unseen.remove(j)
                        stack.append(j)
        return total
