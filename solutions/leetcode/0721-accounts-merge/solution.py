class Solution:
    def accountsMerge(self,accounts):
        from collections import defaultdict
        graph=defaultdict(set)
        names={}
        for name,*emails in accounts:
            for e in emails:
                names[e]=name
                graph[e].add(emails[0])
                graph[emails[0]].add(e)
        ans=[]
        while graph:
            first=next(iter(graph))
            stack=[first]
            group=[]
            while stack:
                e=stack.pop()
                if e in graph:
                    group.append(e)
                    stack.extend(graph.pop(e))
            ans.append([names[first]]+sorted(group))
        return ans
